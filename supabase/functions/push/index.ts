// Notifikasi aplikasi MyTradePro (Web Push). Dipanggil aplikasi (langganan, uji) dan jadwal pg_cron `push-denyut` (periksa).
// Aman dipanggil siapa pun: `periksa` hanya mengirim kejadian yang memang belum diberitakan, `uji` hanya ke HP pemanggil.
// Teks notifikasi publik: tanpa level harga, tanpa nama strategi atau indikator.
const URL_ = Deno.env.get("SUPABASE_URL")!, SK = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const CORS = { "access-control-allow-origin": "*", "access-control-allow-headers": "content-type, apikey, authorization", "access-control-allow-methods": "GET, POST, OPTIONS" };
const BOT: Record<string, string> = { xau: "XAU", fx: "Forex", swing: "Crypto Swing", intraday: "Crypto Intraday" };
const enc = new TextEncoder();
type Sub = { endpoint: string; p256dh: string; auth: string; bot: string[]; gagal: number };
type Kejadian = { id: string; bot: string; symbol: string; side: string; jenis: string; R: number | null };
type Pesan = { j: string; i: string; id?: string; t: string; bot?: string };

const jawab = (x: unknown, status = 200) => new Response(JSON.stringify(x), { status, headers: { ...CORS, "content-type": "application/json" } });
async function db(path: string, o: { method?: string; body?: unknown; prefer?: string } = {}) {
  const r = await fetch(`${URL_}/rest/v1/${path}`, { method: o.method ?? "GET", body: o.body === undefined ? undefined : JSON.stringify(o.body),
    headers: { apikey: SK, authorization: `Bearer ${SK}`, "content-type": "application/json", prefer: o.prefer ?? "" } });
  if (!r.ok) throw new Error(`db ${r.status} ${await r.text()}`);
  const t = await r.text(); return t ? JSON.parse(t) : null;
}

// ---------------------------------------------------------------- Web Push (RFC 8291 + 8292), hanya WebCrypto
export const b64 = (b: ArrayBuffer | Uint8Array) => btoa(String.fromCharCode(...new Uint8Array(b as ArrayBuffer))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
export const dari64 = (s: string) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
const gabung = (...a: Uint8Array[]) => { const o = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { o.set(x, i); i += x.length; } return o; };
async function hkdf(salt: Uint8Array, ikm: Uint8Array, info: Uint8Array, n: number) {
  const k = await crypto.subtle.importKey("raw", ikm, "HKDF", false, ["deriveBits"]);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: "HKDF", hash: "SHA-256", salt, info }, k, n * 8));
}
export async function sandikan(teks: string, p256dh: string, auth: string) {
  const ua = dari64(p256dh), eph = await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]) as CryptoKeyPair;
  const as = new Uint8Array(await crypto.subtle.exportKey("raw", eph.publicKey)), uaKey = await crypto.subtle.importKey("raw", ua, { name: "ECDH", namedCurve: "P-256" }, false, []);
  const rahasia = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: uaKey }, eph.privateKey, 256));
  const ikm = await hkdf(dari64(auth), rahasia, gabung(enc.encode("WebPush: info\0"), ua, as), 32), salt = crypto.getRandomValues(new Uint8Array(16));
  const cek = await hkdf(salt, ikm, enc.encode("Content-Encoding: aes128gcm\0"), 16), nonce = await hkdf(salt, ikm, enc.encode("Content-Encoding: nonce\0"), 12);
  const k = await crypto.subtle.importKey("raw", cek, "AES-GCM", false, ["encrypt"]);
  const isi = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv: nonce }, k, gabung(enc.encode(teks), new Uint8Array([2]))));
  return gabung(salt, new Uint8Array([0, 0, 16, 0, as.length]), as, isi);
}
export async function vapid(endpoint: string, jwk: JsonWebKey, publik: string) {
  const k = await crypto.subtle.importKey("jwk", jwk, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  const p = b64(enc.encode(JSON.stringify({ typ: "JWT", alg: "ES256" }))) + "." +
    b64(enc.encode(JSON.stringify({ aud: new URL(endpoint).origin, exp: Math.floor(Date.now() / 1000) + 43200, sub: "https://mytradepro.pages.dev" })));
  return `vapid t=${p}.${b64(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, k, enc.encode(p)))}, k=${publik}`;
}
let KUNCI: { publik: string; jwk: JsonWebKey } | null = null;
async function kunci() {
  if (KUNCI) return KUNCI;
  let r = await db("push_kunci?select=publik,jwk");
  if (!r.length) {
    const g = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]) as CryptoKeyPair;
    await db("push_kunci?on_conflict=satu", { method: "POST", prefer: "resolution=ignore-duplicates",
      body: { publik: b64(await crypto.subtle.exportKey("raw", g.publicKey)), jwk: await crypto.subtle.exportKey("jwk", g.privateKey) } });
    r = await db("push_kunci?select=publik,jwk");
  }
  return KUNCI = r[0] as { publik: string; jwk: JsonWebKey };
}
async function kirim(s: Sub, m: Pesan, ttl: number) {
  const k = await kunci(), w = `push_langganan?endpoint=eq.${encodeURIComponent(s.endpoint)}`;
  try {
    const r = await fetch(s.endpoint, { method: "POST", body: await sandikan(JSON.stringify(m), s.p256dh, s.auth), signal: AbortSignal.timeout(15000), redirect: "manual",
      headers: { authorization: await vapid(s.endpoint, k.jwk, k.publik), "content-encoding": "aes128gcm", "content-type": "application/octet-stream", ttl: String(ttl), urgency: "high" } });
    await r.body?.cancel();
    if (r.status === 404 || r.status === 410) await db(w, { method: "DELETE" });         // aplikasi dihapus atau izin dicabut
    else if (r.ok) await db(w, { method: "PATCH", body: { dipakai: new Date().toISOString(), gagal: 0 } });
    else { console.error("push", new URL(s.endpoint).host, r.status); await db(w, { method: "PATCH", body: { gagal: s.gagal + 1 } }); }
    return r.status;
  } catch (e) { console.error("push gagal", new URL(s.endpoint).host, String(e)); return 0; }
}

// ---------------------------------------------------------------- isi pesan
export const nama = (s: string) => s === "XAUUSD" ? "XAU" : s.endsWith("USDT") ? s.slice(0, -4) : /^[A-Z]{6}$/.test(s) ? s.slice(0, 3) + "/" + s.slice(3) : s;
const hasil = (r: number) => { const x = Math.round(r * 10) / 10; return (x > 0 ? "+" : x < 0 ? "−" : "") + Math.abs(x).toFixed(1).replace(".", ",") + "R"; };
export function susun(E: Kejadian[]): Pesan[] {
  const g = new Map<string, Kejadian[]>();
  for (const e of E) { const k = e.jenis === "selesai" ? e.id : `${e.bot}|${e.jenis}`; g.set(k, [...(g.get(k) ?? []), e]); }
  return [...g.values()].map((L) => {
    const e = L[0], S = [...new Set(L.map((x) => nama(x.symbol)))], satu = S.length === 1, n = nama(e.symbol), daftar = S.slice(0, 6).join(", ") + (S.length > 6 ? ", dan lainnya" : "");
    const uji = e.bot === "xau" || e.bot === "fx" ? " Masa uji." : "", arah = e.side?.split(" ")[0] ?? "", d = { id: satu ? e.id : undefined, t: `${e.jenis}-${satu ? e.id : e.bot}`, bot: e.bot };
    if (e.jenis === "baru") return { ...d, j: satu ? `${n}: sinyal baru` : `${BOT[e.bot]}: ${S.length} sinyal baru`, i: (satu ? (L.length > 1 ? "Dua arah. " : `${e.side}. `) + "Buka untuk melihat entry, SL, dan target." : `${daftar}. Buka untuk melihat levelnya.`) + uji };
    if (e.jenis === "terisi") return { ...d, j: satu ? `${n}: order terisi` : `${BOT[e.bot]}: ${S.length} order terisi`, i: satu ? `Posisi ${arah} mulai berjalan.` : `${daftar} mulai berjalan.` };
    if (e.jenis === "sl") return { ...d, j: satu ? `${n}: SL digeser` : `${BOT[e.bot]}: SL digeser`, i: satu ? "Buka untuk melihat stop loss terbaru." : `${daftar}. Buka untuk melihat stop loss terbaru.` };
    if (e.jenis === "kadaluarsa") return { ...d, j: satu ? `${n}: order kadaluarsa` : `${BOT[e.bot]}: ${S.length} order kadaluarsa`, i: (satu ? "" : `${daftar}. `) + "Hapus ordernya bila masih terpasang." };
    const R = e.R == null ? null : Number(e.R), a = R == null ? "" : R > 0.05 ? ", profit" : R < -0.05 ? ", loss" : ", impas";
    return { ...d, j: `${n}: selesai${a}`, i: R == null ? "Posisi sudah ditutup." : `Hasil ${hasil(R)}.` };
  });
}

// ---------------------------------------------------------------- pintu masuk
const HOST = /(^|\.)(googleapis\.com|push\.apple\.com|push\.services\.mozilla\.com|notify\.windows\.com)$/;
const bersihBot = (b: unknown) => Array.isArray(b) ? Object.keys(BOT).filter((k) => b.includes(k)) : Object.keys(BOT);
async function layani(req: Request) {
  if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
  if (req.method === "GET") return jawab({ publik: (await kunci()).publik });
  if (Number(req.headers.get("content-length") ?? 0) > 6000) return jawab({ galat: "terlalu besar" }, 413);
  const x = await req.json().catch(() => ({}));
  if (x.aksi === "periksa") {
    const M = susun(await db("rpc/push_kejadian", { method: "POST", body: {} }));
    if (!M.length) return jawab({ kejadian: 0 });
    const S: Sub[] = await db("push_langganan?select=endpoint,p256dh,auth,bot,gagal&gagal=lt.20&order=dibuat&limit=5000"), T: [Sub, Pesan][] = [];
    for (const m of M) for (const s of S) if (s.bot.includes(m.bot!)) T.push([s, m]);
    let ok = 0, i = 0;
    await Promise.all(Array.from({ length: 25 }, async () => { while (i < T.length) { const [s, m] = T[i++], r = await kirim(s, m, 3600); if (r >= 200 && r < 300) ok++; } }));
    return jawab({ kejadian: M.length, terkirim: ok, dari: T.length });
  }
  const ep = String(x.endpoint ?? ""); let h = "";
  try { const u = new URL(ep); if (u.protocol === "https:" && !u.port) h = u.hostname; } catch { /* alamat rusak */ }
  if (!HOST.test(h)) return jawab({ galat: "alamat notifikasi tidak dikenal" }, 400);
  const w = `push_langganan?endpoint=eq.${encodeURIComponent(ep)}`;
  if (x.aksi === "langgan") {
    try { if (dari64(String(x.p256dh)).length !== 65 || dari64(String(x.auth)).length !== 16) throw 0; } catch { return jawab({ galat: "kunci tidak sah" }, 400); }
    await db("push_langganan?on_conflict=endpoint", { method: "POST", prefer: "resolution=merge-duplicates", body: { endpoint: ep, p256dh: x.p256dh, auth: x.auth, bot: bersihBot(x.bot), dipakai: new Date().toISOString(), gagal: 0 } });
    return jawab({ ok: true });
  }
  if (x.aksi === "lepas") { await db(w, { method: "DELETE" }); return jawab({ ok: true }); }
  if (x.aksi === "uji") {
    const [s] = await db("rpc/push_boleh_uji", { method: "POST", body: { p_endpoint: ep } });
    if (!s) return jawab({ galat: "tunggu 10 detik" }, 429);
    const r = await kirim(s, { j: "Notifikasi berfungsi", i: "Sinyal baru akan muncul seperti ini.", t: "uji" }, 60);
    return r >= 200 && r < 300 ? jawab({ ok: true }) : jawab({ galat: `ditolak layanan notifikasi (${r})` }, 502);
  }
  return jawab({ galat: "aksi tidak dikenal" }, 400);
}
Deno.serve((req) => layani(req).catch((e) => { console.error(e); return jawab({ galat: "gangguan server" }, 500); }));
