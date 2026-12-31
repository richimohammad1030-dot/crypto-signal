/* Data ringkas untuk widget HP (Android dan iPhone): GET /api/widget?s=BBCA,us:AAPL
   Semua angka sudah berbentuk teks siap tampil supaya widgetnya tetap sederhana. Hanya membaca data yang memang publik di situs. Disimpan 60 detik. */
const SUPA = "https://nhbyarsjourxjxtigmrb.supabase.co", KUNCI = "sb_publishable_aHGGKQv3cCWOJVWjdeIGMQ_NlyjAxLR";
const n = (v, d = 0) => Math.abs(v).toLocaleString("id-ID", { minimumFractionDigits: d, maximumFractionDigits: d }), td = (v) => (v > 0 ? "+" : v < 0 ? "−" : "");
const nama = (s) => (/^XAU/.test(s) ? "XAU" : s.endsWith("USDT") ? s.slice(0, -4) : /^[A-Z]{6}$/.test(s) ? s.slice(0, 3) + "/" + s.slice(3) : s);

export const kode = (t) => [...new Set((t || "").split(",").map((x) => x.trim().toUpperCase()).filter((x) => /^((ID|US):)?[A-Z][A-Z0-9-]{0,7}$/.test(x)))].slice(0, 6);

/* sinyal: R = jarak dari entry dibagi risiko; sama dengan rn() di web/situs.js */
export function sinyal(L) {
  const A = [], P = [];
  for (const x of L) {
    const m = x.meta || {}, d = m.arah || (/^SELL/.test(x.side || "") ? -1 : 1), e = +x.entry, s0 = +(m.sl0 ?? x.sl), tp = x.tp == null ? null : +x.tp; if (!isFinite(e) || !isFinite(s0) || e === s0) continue;
    const r0 = (x.bot === "swing" && tp != null ? Math.abs(tp - e) : Math.abs(e - s0)) || 1, p = x.akhir ? +x.akhir[4] : e, R = (d * (p - e)) / r0, a = d > 0 ? "Beli" : "Jual";
    if (x.status === "aktif") A.push({ k: nama(x.symbol || ""), a, R }); else P.push({ k: nama(x.symbol || ""), a, j: Math.abs(p / e - 1) });
  }
  A.sort((a, b) => b.R - a.R); P.sort((a, b) => a.j - b.j); const bl = (R) => (Math.abs(R) < 0.05 ? 0 : R);
  return { judul: A.length ? `${A.length} berjalan, ${P.length} menunggu` : P.length ? `${P.length} sinyal menunggu` : "Belum ada sinyal", ket: A.length ? `${A.filter((x) => bl(x.R) > 0).length} dari ${A.length} sedang untung` : P.length ? "Menunggu harga entry" : "Sinyal baru muncul di sini",
    sinyal: [...A.map((x) => ({ k: x.k, v: x.a, r: td(bl(x.R)) + n(bl(x.R), 1) + "R", w: Math.sign(bl(x.R)) })), ...P.map((x) => ({ k: x.k, v: x.a, r: "menunggu", w: 0 }))].slice(0, 6) };
}
const pct = (c) => (c == null ? "–" : td(c) + n(c, 2) + "%");
export const pasar = (P) => ["IHSG", "S&P 500", "Nasdaq", "USD/IDR"].map((k) => P.find((x) => x[0] === k)).filter(Boolean).map((x) => ({ k: x[0], v: x[1], r: pct(x[2]), w: Math.sign(x[2] || 0) }));
export const saham = (K, id, us) => K.map((x) => { const [p, k] = x.includes(":") ? x.split(":") : ["", x], a = p !== "US" && id && id.s.find((s) => s[0] === k), b = !a && p !== "ID" && us && us.s.find((s) => s[0] === k), s = a || b; return s ? { k, v: a ? "Rp" + n(s[3], s[3] < 10 && s[3] % 1 ? 1 : 0) : "$" + n(s[3], 2), r: pct(s[4]), w: Math.sign(s[4] || 0) } : null; }).filter(Boolean);

export async function onRequestGet({ request, env, waitUntil }) {
  const u = new URL(request.url), K = kode(u.searchParams.get("s")), kunci = new Request(`${u.origin}/api/widget?s=${K.join(",")}`), c = caches.default, ada = await c.match(kunci); if (ada) return ada;
  const aset = (f) => env.ASSETS.fetch(new URL("/data/" + f, u.origin)).then((r) => (r.ok ? r.json() : null)).catch(() => null), H = { apikey: KUNCI, Authorization: "Bearer " + KUNCI };
  const [S, Q, id, us] = await Promise.all([fetch(`${SUPA}/rest/v1/bot_signals?select=bot,symbol,side,entry,sl,tp,status,meta,akhir:candles->-1&status=in.(aktif,pending)&limit=60`, { headers: H }).then((r) => (r.ok ? r.json() : null)).catch(() => null), aset("ringkas.json"),
    K.some((x) => !x.startsWith("US:")) ? aset("hp-id.json") : null, K.some((x) => !x.startsWith("ID:")) ? aset("hp-us.json") : null]);
  const j = { v: 1, jam: new Date().toLocaleTimeString("id-ID", { timeZone: "Asia/Jakarta", hour: "2-digit", minute: "2-digit" }), ...(S ? sinyal(S) : { judul: "Sinyal belum terbaca", ket: "Dicoba lagi sebentar lagi", sinyal: [] }), pasar: Q ? pasar(Q.pasar) : [], saham: saham(K, id, us), tgl: Q ? Q.id.tgl : "" };
  const r = new Response(JSON.stringify(j), { headers: { "content-type": "application/json; charset=utf-8", "cache-control": "public, max-age=60", "access-control-allow-origin": "*" } }); if (S && Q) waitUntil(c.put(kunci, r.clone())); return r;
}
