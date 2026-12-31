/* Aplikasi MyTradePro (beta). Sumber data sama dengan situs: tabel bot_signals (Supabase) dan catatan hasil bot di GitHub.
   Publik: tanpa nama strategi atau indikator. Semua teks dari luar lewat esc(). */
"use strict";
const SUPA = "https://nhbyarsjourxjxtigmrb.supabase.co", KUNCI = "sb_publishable_aHGGKQv3cCWOJVWjdeIGMQ_NlyjAxLR";
const RAW = "https://raw.githubusercontent.com/richimohammad1030-dot/crypto-signal/main/";
const BOT = { xau: ["XAU", "XAU/USD"], fx: ["Forex", "Forex Major"], swing: ["Swing", "Crypto Swing"], intraday: ["Intraday", "Crypto Intraday"] };
const RIWAYAT = { xau: ["gold_state.json", 3, 6], fx: ["fx_state.json", 3, 6], swing: ["state.json", 3, 6], intraday: ["intraday_state.json", 4, 7] };   // [berkas, kolom waktu selesai, kolom hasil R]

const $ = (i) => document.getElementById(i), A = Array.from, diam = matchMedia("(prefers-reduced-motion:reduce)").matches;
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const uji = (b) => b === "xau" || b === "fx";
const n = (v, d) => v.toLocaleString("id-ID", { minimumFractionDigits: d, maximumFractionDigits: d });
const R = (v, d = 1) => { const x = +v.toFixed(d); return (x > 0 ? "+" : x < 0 ? "−" : "") + n(Math.abs(x), d) + "R"; };
const dg = (s) => { const v = Math.abs(s.e); return s.b === "fx" ? (s.sym.endsWith("JPY") ? 3 : 5) : v >= 20 ? 2 : v >= 2 ? 3 : v >= 0.05 ? 4 : v >= 0.0001 ? 6 : 8; };
const hrg = (s, v) => n(+v.toFixed(dg(s)), dg(s));
const wib = (t, o) => new Date(t * 1000).toLocaleString("id-ID", { timeZone: "Asia/Jakarta", ...o });
const tgl = (t) => wib(t, { day: "numeric", month: "short" }) + " " + wib(t, { hour: "2-digit", minute: "2-digit" }).replace(".", ":");
const simpan = (k, v) => { try { localStorage.setItem("mtp-" + k, JSON.stringify(v)); } catch (e) { /* penyimpanan mati */ } };
const ambil = (k, a) => { try { return JSON.parse(localStorage.getItem("mtp-" + k)) ?? a; } catch (e) { return a; } };
const sm = (a) => a.reduce((x, y) => x + y, 0);
const hitung = (el, ke, f, ms = 900) => {
  cancelAnimationFrame(el._r); if (diam) { el.textContent = f(ke); el._v = ke; return; }
  const dr = el._v || 0, t0 = performance.now(), j = (t) => { const x = Math.min(1, (t - t0) / ms), y = 1 - (1 - x) ** 4; el._v = dr + (ke - dr) * y; el.textContent = f(el._v); if (x < 1) el._r = requestAnimationFrame(j); };
  el._r = requestAnimationFrame(j);
};

/* ---------- tema ---------- */
const IK = { m: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5z"/></svg>', s: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="4.2" fill="currentColor"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>' };
let mode = document.body.dataset.tema;
const setT = (m) => {
  mode = m; document.body.dataset.tema = m; $("tema").innerHTML = m === "gelap" ? IK.s : IK.m; $("tema").setAttribute("aria-label", m === "gelap" ? "Ganti ke tema terang" : "Ganti ke tema gelap");
  document.querySelector('meta[name="theme-color"]').content = m === "gelap" ? "#111113" : "#ffffff"; A($("pilT").children).forEach((b) => b.setAttribute("aria-pressed", b.dataset.m === m));
};
const pilihT = (m) => { setT(m); simpan("mode", m); if (!diam) $("tema").firstChild.animate([{ transform: "rotate(-90deg) scale(.4)" }, { transform: "none" }], { duration: 420, easing: "cubic-bezier(.3,1.5,.5,1)" }); };
setT(mode); $("tema").onclick = () => pilihT(mode === "gelap" ? "terang" : "gelap");
$("pilT").onclick = (e) => { const b = e.target.closest("button"); if (b) pilihT(b.dataset.m); };

/* ---------- data ---------- */
let TERISI = [], S = [], H = [], K = [], cap = "", siap = false;                                    // S sinyal, H hasil selesai [waktu, bot, instrumen, R], K kabar
const KOLOM = "id,bot,symbol,side,tf,entry,sl,tp,status,conviction,analisa,meta,created_at,updated_at,closed_at";
const supa = (p) => fetch(`${SUPA}/rest/v1/${p}`, { headers: { apikey: KUNCI, Authorization: "Bearer " + KUNCI }, cache: "no-store" }).then((r) => { if (!r.ok) throw new Error("db " + r.status); return r.json(); });
const det = (t) => (t ? Date.parse(t) / 1000 : null), nama = (s) => (s === "XAUUSD" ? "XAU" : s.endsWith("USDT") ? s.slice(0, -4) : /^(?:EUR|GBP|USD|JPY|AUD|CAD|CHF|NZD){2}$/.test(s) ? s.slice(0, 3) + "/" + s.slice(3) : s);
const jalan = (s) => s.st === "aktif" || s.st === "pending";
const bentuk = (x) => {
  const s = { id: x.id, b: x.bot, sym: x.symbol || "", k: nama(x.symbol || ""), side: x.side || "", st: x.status, tf: x.tf, e: +x.entry, sl: +x.sl, tp: x.tp == null ? null : +x.tp, kv: x.conviction, an: x.analisa || "",
    t: det(x.created_at), u: det(x.updated_at), z: det(x.closed_at), R: x.meta && x.meta.R != null ? +x.meta.R : null, d: (x.meta && x.meta.arah) || (/^SELL/.test(x.side || "") ? -1 : 1), c: x.candles && x.candles.length ? x.candles : null };
  const m = x.meta || {}; Object.assign(s, { s0: +(m.sl0 ?? s.sl), w: +(m.w ?? 1) || 1, batal: m.batal ?? null, lewat: m.lewat ?? null, akh: m.berlaku ?? null, bagi: !!m.sebagian });   // aturan pasang, sama dengan pesan Telegram
  if (jalan(s)) s.R = null;                                                             // R di sinyal berjalan = sisa transaksi sebelumnya
  if (s.st === "aktif") { const i = s.c ? s.c.findIndex((c) => c[0] >= s.t - 900 && c[3] <= s.e && c[2] >= s.e) : -1; s.f = i >= 0 ? s.c[i][0] : s.t; }
  return s;
};
const muat = async (paksa) => {
  const [u] = await supa("bot_signals?select=updated_at&order=updated_at.desc&limit=1"), baru = u ? u.updated_at : "kosong";
  if (baru === cap && !paksa) return false;
  const [A1, A2, A3, ...hs] = await Promise.all([supa(`bot_signals?select=${KOLOM},candles&status=in.(aktif,pending)&limit=60`), supa(`bot_signals?select=${KOLOM}&status=in.(tp,sl,be,kadaluarsa)&order=closed_at.desc&limit=80`), supa("bot_signals?select=bot,symbol,updated_at&status=eq.terisi&order=updated_at.desc&limit=30"),
    ...Object.entries(RIWAYAT).map(([b, [f, ti, ri]]) => fetch(`${RAW}${f}?t=${Math.floor(Date.now() / 60000)}`, { cache: "no-store" }).then((r) => r.json()).then((s) => (s.hist || []).map((h) => [h[ti], b, nama(h[0] === "XAU" ? "XAUUSD" : h[0]), +h[ri]])).catch(() => null))]);
  TERISI = A3; const X = A1.concat(A2).map(bentuk).filter((s) => isFinite(s.e) && isFinite(s.sl) && s.e !== s.s0);
  S = X.filter((s) => s.st !== "kadaluarsa").sort((a, b) => (a.st === b.st ? 0 : a.st === "aktif" ? -1 : b.st === "aktif" ? 1 : a.st === "pending" ? -1 : b.st === "pending" ? 1 : 0) || (b.z || b.t) - (a.z || a.t));
  if (hs.every(Boolean)) H = hs.flat().filter((h) => h[0] && isFinite(h[3])).sort((a, b) => a[0] - b[0]);
  kabar(X); cap = baru; return true;
};
const lilin = async (s) => { if (!s.c) { const [x] = await supa(`bot_signals?select=candles&id=eq.${encodeURIComponent(s.id)}`); s.c = (x && x.candles) || []; } return s.c; };
const akhir = (s) => (s.c && s.c.length ? s.c[s.c.length - 1][4] : s.e), Tg = (s) => s.tp ?? s.e + s.d * 3 * Math.abs(s.e - s.s0);
const pos = (s, p) => Math.max(-0.02, Math.min(1.02, (p - (s.b === "fx" ? s.s0 : s.sl)) / (Tg(s) - (s.b === "fx" ? s.s0 : s.sl)))), rn = (s, p) => (s.d * (p - s.e)) / r0(s);
const sebagian = (s) => s.b === "swing" && s.tp != null, r0 = (s) => (sebagian(s) ? Math.abs(s.tp - s.e) : Math.abs(s.e - s.s0));   // Crypto Swing: target = +1R untuk 25% posisi, SL-nya bergeser

/* ---------- beranda: lintasan ---------- */
const IM = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15a1 1 0 0 0 1.5.9l12-7.5a1 1 0 0 0 0-1.8l-12-7.5A1 1 0 0 0 7 4.5z"/></svg>', IP = '<svg viewBox="0 0 24 24" fill="currentColor"><rect x="5" y="4" width="5" height="16" rx="1.5"/><rect x="14" y="4" width="5" height="16" rx="1.5"/></svg>';
let J = [], el = [], T0 = 0, T1 = 0, jl = 0, pernah = false;
const di = (s, t) => { const c = s.c; let i = c.length - 1; while (i > 0 && c[i][0] > t) i--; const a = c[i], b = c[i + 1]; return b ? a[4] + (b[4] - a[4]) * Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0]))) : a[4]; };
const lukis = (x) => {
  const t = T0 + (T1 - T0) * x;
  J.forEach((s, i) => {
    const p = di(s, t), b = s.st === "pending" || (t < s.f && x < 1), k = el[i].k, r = rn(s, p), q = pos(s, p) * 100, z = pos(s, s.e) * 100, u = el[i].u.style;
    k.style.left = q + "%"; u.left = Math.max(0, Math.min(q, z)) + "%"; u.width = Math.abs(q - z) + "%"; u.background = b ? "var(--garis)" : q > z ? "var(--untung)" : "var(--rugi)";
    if (k.classList.contains("belum") && !b) { k.classList.remove("letup"); void k.offsetWidth; k.classList.add("letup"); }
    k.classList.toggle("belum", b); el[i].r.textContent = b ? "antre" : R(r); el[i].r.style.color = b ? "var(--ink2)" : r > 0 ? "var(--untung)" : "var(--rugi)";
  });
  $("jamT").textContent = tgl(t); $("waktu").value = x * 1000; $("waktu").style.setProperty("--p", x * 100 + "%");
};
const henti = () => { cancelAnimationFrame(jl); jl = 0; $("main").innerHTML = IM; $("main").setAttribute("aria-label", "Putar ulang pergerakan"); };
const putar = (x0) => { const t0 = performance.now() - x0 * 7000, f = (t) => { const x = Math.min(1, Math.max(0, (t - t0) / 7000)); lukis(x); if (x < 1) jl = requestAnimationFrame(f); else henti(); }; $("main").innerHTML = IP; $("main").setAttribute("aria-label", "Jeda"); jl = requestAnimationFrame(f); };
$("main").onclick = () => { if (jl) henti(); else { const x = $("waktu").value / 1000; putar(x >= 1 ? 0 : x); } };
$("waktu").oninput = (e) => { henti(); lukis(e.target.value / 1000); };
const kata = (s) => (s.k.length > 5 ? (s.k.includes("/") ? esc(s.k).replace("/", "<br>") : esc(s.k.slice(0, 4)) + "<br>" + esc(s.k.slice(4))) : esc(s.k));
const beranda = () => {
  henti(); const P = S.filter((s) => s.st === "aktif" && s.c), Q = P.length ? P : S.filter((s) => s.st === "pending" && s.c);
  J = Q.sort((a, b) => rn(b, akhir(b)) - rn(a, akhir(a))).slice(0, 7); const u = P.filter((s) => rn(s, akhir(s)) > 0).length;
  $("judul").textContent = P.length ? (u ? `${u} dari ${P.length} sinyal sedang untung` : `${P.length} sinyal berjalan, belum ada yang untung`) : Q.length ? `${Q.length} sinyal menunggu harga entry` : "Belum ada sinyal berjalan";
  $("ujung").hidden = $("putar").hidden = !J.length; $("lain").hidden = Q.length <= J.length; $("lain").textContent = `Lihat ${Q.length - J.length} sinyal lainnya`;
  $("lanes").innerHTML = J.map((s) => `<button class="jalur" data-s="${esc(s.id)}" aria-label="${esc(s.k)}, buka rincian"><span class="rel" style="--e:${pos(s, s.e) * 100}%"><u></u><span class="koin">${kata(s)}</span></span><b></b></button>`).join("");
  el = A($("lanes").children).map((b) => ({ k: b.querySelector(".koin"), r: b.querySelector("b"), u: b.querySelector("u") }));
  if (J.length) { T1 = Math.max(...J.map((s) => s.c[s.c.length - 1][0])); T0 = T1 - 36 * 3600; lukis(1); if (!pernah && !diam) { pernah = true; setTimeout(() => { if (!jl && $("waktu").value === "1000") putar(0); }, 500); } }
  const jml = sm(H.map((h) => h[3])), L = H.slice(-30), mx = Math.max(1, ...L.map((h) => Math.abs(h[3])));
  $("denyut").hidden = !H.length; $("total").className = jml > 0 ? "naik" : "turun"; hitung($("total"), jml, (v) => R(v)); $("ket").textContent = `${L.length} transaksi, sentuh batangnya`;
  $("btg").innerHTML = L.map((h, i) => { const t = Math.max(5, (Math.abs(h[3]) / mx) * 48), a = h[3] > 0; return `<button aria-label="${esc(h[2])} ${R(h[3])}" data-i="${i}"><i style="height:${t}%;${a ? "bottom" : "top"}:50%;--o:${a ? "bottom" : "top"};--w:var(--${a ? "untung" : "rugi"});animation-delay:${i * 22}ms"></i></button>`; }).join("");
  $("btg").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; A($("btg").children).forEach((x) => x.classList.toggle("on", x === b)); const h = L[b.dataset.i]; $("ket").textContent = `${h[2]}, ${tgl(h[0])}: ${R(h[3], 2)}`; };
  insight();
};
$("lanes").onclick = (e) => { const b = e.target.closest("[data-s]"); if (b) buka(b.dataset.s); };
$("lain").onclick = () => { st = 0; seg("segS", STT, 0, pilST); pergi("sinyal"); };

/* ---------- insight harian: satu ringkasan dari hasil bot + satu pelajaran dari bank (insight.js), ganti tiap 00:00 WIB ---------- */
const hariW = (t) => Math.floor((t + 25200) / 86400), kiniD = () => Date.now() / 1000;
const gbrIn = (g) => {
  const [t, v, L] = g, W = 280, Q = 96;
  if (t === "b") { const m = Math.max(...v.map(Math.abs), 0.001), w = W / v.length, neg = v.some((x) => x < 0), h = neg ? 34 : 66, y0 = neg ? 40 : 72; return `<svg viewBox="0 0 ${W} ${Q}" aria-hidden="true">${v.map((x, i) => { const t2 = Math.max(4, (Math.abs(x) / m) * h), b = Math.min(w - 10, 84), k = neg || g[3] ? (x < 0 ? "rugi" : "untung") : "ink"; return `<rect class="nk" style="--n:${i};transform-origin:0 ${y0}px" x="${(i * w + (w - b) / 2).toFixed(1)}" y="${(x < 0 ? y0 : y0 - t2).toFixed(1)}" width="${b.toFixed(1)}" height="${t2.toFixed(1)}" rx="${Math.min(8, b / 4).toFixed(1)}" fill="var(--${k})"/><text x="${(i * w + w / 2).toFixed(1)}" y="${Q - 6}" text-anchor="middle" font-size="12.5" font-weight="600" fill="var(--ink2)">${esc((L || [])[i] || "")}</text>`; }).join("")}</svg>`; }
  if (t === "t") { const N = L, d = Math.min(46, W / N - 8), x0 = (W - N * (d + 8) + 8) / 2; return `<svg viewBox="0 0 ${W} ${Q}" aria-hidden="true">${Array.from({ length: N }, (_, i) => `<circle class="nk" style="--n:${i};transform-origin:${(x0 + i * (d + 8) + d / 2).toFixed(1)}px 46px" cx="${(x0 + i * (d + 8) + d / 2).toFixed(1)}" cy="46" r="${(d / 2 - 1.5).toFixed(1)}" fill="${i < v ? "var(--ink)" : "none"}" stroke="var(--${i < v ? "ink" : "mati"})" stroke-width="2.5"/>`).join("")}</svg>`; }
  if (t === "g") { const a = Math.min(...v), b = Math.max(...v), p = v.map((x, i) => [8 + (i / (v.length - 1)) * (W - 24), 12 + ((b - x) / (b - a || 1)) * (Q - 26)].map((q) => q.toFixed(1)).join(" ")); return `<svg viewBox="0 0 ${W} ${Q}" aria-hidden="true"><path class="garisH" pathLength="1" d="M${p.join("L")}" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${p[p.length - 1].split(" ")[0]}" cy="${p[p.length - 1].split(" ")[1]}" r="6" fill="var(--sur)" stroke="var(--ink)" stroke-width="3.5"/></svg>`; }
  return `<svg viewBox="0 0 ${W} ${Q}" aria-hidden="true"><rect x="0" y="36" width="${W}" height="24" rx="12" fill="var(--garis)"/><rect class="nx" x="0" y="36" width="${Math.max(24, (W * v) / 100)}" height="24" rx="12" fill="var(--ink)"/><text x="${W}" y="26" text-anchor="end" font-size="22" font-weight="800" fill="var(--ink)">${v}%</text></svg>`;
};
const ringkas = (d) => {                                                                // d = nomor hari WIB; memakai transaksi yang selesai sebelum hari itu
  const P = H.filter((h) => hariW(h[0]) < d), k = P.filter((h) => hariW(h[0]) === d - 1); if (P.length < 10) return null;
  if (k.length) { const t = sm(k.map((h) => h[3])), b = k.reduce((a, h) => (h[3] > a[3] ? h : a)), w = k.reduce((a, h) => (h[3] < a[3] ? h : a)); return [`Kemarin ${k.length} transaksi selesai, hasil ${R(t)}`, k.length === 1 ? `${BOT[k[0][1]][1]} di ${k[0][2]}.` : `Terbaik ${b[2]} ${R(b[3])}, terlemah ${w[2]} ${R(w[3])}.`, ["b", k.slice(-7).map((h) => h[3]), k.slice(-7).map((h) => h[2].split("/")[0]), 1]]; }
  const m = d % 3, L7 = P.filter((h) => hariW(h[0]) >= d - 7);
  if (m === 0 && L7.length) { const B = Object.keys(BOT).map((b) => sm(L7.filter((h) => h[1] === b).map((h) => h[3]))); return [`Tujuh hari terakhir: ${R(sm(B))}`, `Dari ${L7.length} transaksi yang selesai. Kemarin tidak ada yang selesai.`, ["b", B, Object.values(BOT).map((x) => x[0]), 1]]; }
  if (m === 1) { let c = 1; const u = (h) => h[3] > 0; while (c < P.length && u(P[P.length - 1 - c]) === u(P[P.length - 1])) c++; return [`${c} transaksi terakhir ${u(P[P.length - 1]) ? "untung" : "rugi"}`, "Runtun pendek seperti ini belum menunjukkan perubahan sistem. Lihat hasil per bulan di menu Kinerja.", ["b", P.slice(-7).map((h) => h[3]), P.slice(-7).map((h) => h[2].split("/")[0]), 1]]; }
  const a = P.slice(-20).filter((h) => h[3] > 0).length * 5, z = Math.round((P.filter((h) => h[3] > 0).length / P.length) * 100);
  return [`Win rate 20 transaksi terakhir ${a}%`, `Rata-rata sejak live ${z}%. Selisih sampai sekitar 20 angka masih wajar untuk jumlah sekecil ini.`, ["b", [a, z], ["20 terakhir", "Sejak live"]]];
};
let inHari = 0;
const insight = () => {
  const d = hariW(kiniD()), x = d * 1000 + H.length; if (x === inHari) return; inHari = x; const M = 20815, ke = (q) => INSIGHT[(((q - M) % INSIGHT.length) + INSIGHT.length) % INSIGHT.length], rk = ringkas(d);   // 20815 = 28 Des 2026
  const K2 = [...(rk ? [["Hasil bot", rk]] : []), ["Insight hari ini", ke(d)], ...[1, 2, 3, 4].map((q) => [q === 1 ? "Kemarin" : wib((d - q) * 86400, { weekday: "long", day: "numeric", month: "short" }), ke(d - q)])];
  $("wawas").innerHTML = K2.map(([t, v]) => `<article class="bid"><div><p class="k">${esc(t)}</p><h2>${esc(v[0])}</h2></div>${gbrIn(v[2])}<small>${esc(v[1])}</small></article>`).join(""); $("wawas").scrollLeft = 0;
};

/* ---------- jadwal keempat bot (WIB), sama dengan jadwal di kode bot: XAU hari kerja 07:00; Forex Sel-Jum 07:00-21:00 tiap 15 menit;
   Swing tiap 4 jam (03, 07, 11, ...); Intraday tiap 15 menit dengan sinyal utama 07:00. Libur sama dengan libur.py ---------- */
const paskah = (y) => { const f = Math.floor, a = y % 19, b = f(y / 100), c = y % 100, d = f(b / 4), e = b % 4, g = f((b - f((b + 8) / 25) + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = f(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = f((a + 11 * h + 22 * l) / 451), q = h + l - 7 * m + 114; return Date.UTC(y, f(q / 31) - 1, (q % 31) + 1); };
const liburB = (b, t) => { const x = new Date(t), g = x.getUTCDay(), m = x.getUTCMonth() + 1, d = x.getUTCDate(); if (g === 0 || g === 6 || (m === 12 && d === 25) || (m === 1 && d === 1)) return true; return b === "fx" ? g === 1 : t === paskah(x.getUTCFullYear()) - 2 * 864e5 || (m === 12 && d === 24 && g === 5) || (m === 12 && d === 26 && g === 1) || (m === 1 && d === 2 && g === 1); };   // t = 00:00 UTC = 07:00 WIB
const HR = 864e5, Q15 = 9e5, bukaL = (b, t) => { while (liburB(b, t)) t += HR; return t; };
const jadwal = (b, k) => {                                                              // [awal jeda, waktu tuju, keterangan]
  const d = Math.floor(k / HR) * HR, hari = (t) => { const q = Math.round((t - d) / HR); return q === 1 ? (k - d < 612e5 ? "Besok" : "Hari ini") : wib(t / 1e3, { weekday: "long" }); };
  if (b === "xau") { const t = bukaL("xau", d + HR); let a = t - HR; while (liburB("xau", a)) a -= HR; return [a, t, `${hari(t)} 07:00 WIB`]; }
  if (b === "fx") { if (!liburB("fx", d) && k - d < 504e5) { const t = (Math.floor(k / Q15) + 1) * Q15; return [t - Q15, t, "Harga dicek tiap 15 menit sampai 21:00"]; } const t = bukaL("fx", d + HR); let a = t - HR; while (liburB("fx", a)) a -= HR; return [a + 504e5, t, `Dipantau lagi ${hari(t).replace(/^[BH]/, (x) => x.toLowerCase())} 07:00 WIB`]; }
  if (b === "swing") { const H4 = 144e5, o = 36e5 * 0, t = (Math.floor((k - o) / H4) + 1) * H4 + o; return [t - H4, t, `Dicek tiap 4 jam, berikutnya ${wib(t / 1e3, { hour: "2-digit", minute: "2-digit" }).replace(".", ":")}`]; }
  const t = (Math.floor(k / Q15) + 1) * Q15; return [t - Q15, t, "Dicek tiap 15 menit, sinyal utama 07:00"];
};
$("jdw").innerHTML = Object.keys(BOT).map((b) => `<button data-b="${b}"><span class="n"><b>${BOT[b][1]}</b><small></small></span><span class="w"><b></b><small></small></span><i><u></u></i></button>`).join("");
const JD = A($("jdw").children).map((e) => ({ b: e.dataset.b, k: e.querySelector(".n small"), w: e.querySelector(".w b"), s: e.querySelector(".w small"), u: e.querySelector("u") }));
const detak = () => {
  const k = Date.now(), dd = (v) => String(v).padStart(2, "0");
  JD.forEach((x) => { const [a, t, q] = jadwal(x.b, k), d = Math.max(0, Math.floor((t - k) / 1e3)), h = Math.floor(d / 3600), L = S.filter((s) => s.b === x.b), m = L.filter((s) => s.st === "pending").length, l = L.filter((s) => s.st === "aktif").length;
    x.w.textContent = h >= 48 ? `${Math.floor(h / 24)} hari ${h % 24} jam` : `${h ? dd(h) + ":" : ""}${dd(Math.floor(d / 60) % 60)}:${dd(d % 60)}`; if (x.k.textContent !== q) x.k.textContent = q; const c = !siap ? "" : m || l ? [m && `${m} menunggu`, l && `${l} berjalan`].filter(Boolean).join(", ") : "belum ada sinyal"; if (x.s.textContent !== c) x.s.textContent = c; x.u.style.transform = `scaleX(${Math.min(1, Math.max(0, (k - a) / (t - a)))})`; });
};
detak(); setInterval(() => { if (!document.hidden) detak(); }, 1000);
$("jdw").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; bot = b.dataset.b; const L = S.filter((s) => s.b === bot); st = L.some((s) => s.st === "aktif") ? 0 : L.some((s) => s.st === "pending") ? 1 : 2; cip(); seg("segS", STT, st, pilST); pergi("sinyal"); };

/* ---------- navigasi ---------- */
const NAV = [["beranda", "Beranda", '<path d="M3 11.5 12 4l9 7.5M5.5 10v10h13V10"/>'], ["sinyal", "Sinyal", '<path d="M3 16l5-6 4 3 5-8 4 5M3 21h18"/>'], ["saham", "Saham", '<path d="M4 20.500h16M7 16.500v-5M12 16.500v-10M17 16.500v-7.500"/>'], ["kinerja", "Kinerja", '<path d="M5 20v-8M12 20V4M19 20v-5"/>'], ["atur", "Atur", '<path d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="2.6"/><circle cx="8" cy="17" r="2.6"/>']];
$("nav").innerHTML = NAV.map((x) => `<button data-h="${x[0]}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">${x[2]}</svg>${x[1]}</button>`).join("");
/* bagian saham dimuat terpisah supaya aplikasi tetap ringan bagi yang hanya memakai sinyal */
let _shm = null; const sahamnya = () => (_shm ||= new Promise((a, z) => { const x = document.createElement("script"); x.src = "saham.js"; x.onload = () => a(SHM); x.onerror = () => { _shm = null; z(new Error("saham.js")); }; document.body.append(x); }));
if (ambil("pantau", []).length) sahamnya().then((x) => x.beranda()).catch(() => {});
let hal = "beranda";
const pergi = (h) => {
  hal = h; const i = NAV.findIndex((x) => x[0] === h);
  NAV.forEach((x, j) => { $(x[0]).className = "hal " + (j === i ? "on" : j < i ? "kiri" : "kanan"); const b = $("nav").children[j]; if (j === i) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current"); });
  $("nav").style.setProperty("--i", i); if (h === "kinerja") kin(); if (h === "sinyal") daf(); if (h === "atur") { izin(); wid(); } if (h === "saham") sahamnya().then((x) => x.buka()).catch(() => {});
};
$("nav").onclick = (e) => { const b = e.target.closest("button"); if (b) { if (b.dataset.h === hal) $(hal).scrollTo({ top: 0, behavior: diam ? "auto" : "smooth" }); else pergi(b.dataset.h); } };

/* ---------- daftar sinyal ---------- */
let bot = "semua", st = 0; const STT = ["Berjalan", "Menunggu", "Selesai"], pilST = (i) => { st = i; daf(); };
const CIP = A(document.querySelectorAll("[data-cip]"));
const cip = () => CIP.forEach((c) => { const x = c.scrollLeft; c.innerHTML = [["semua", "Semua"], ...Object.entries(BOT).map(([k, v]) => [k, v[0]])].map(([k, t]) => `<button data-b="${k}" aria-pressed="${k === bot}">${t}</button>`).join(""); c.scrollLeft = x; });
CIP.forEach((c) => { c.onclick = (e) => { const b = e.target.closest("button"); if (!b) return; bot = b.dataset.b; cip(); if (hal === "kinerja") kin(); else daf(); }; }); cip();
const ujiH = (b) => (uji(b) ? `<div class="bid uji"><b>${BOT[b][1]} masih masa uji</b>Pantau dulu atau gunakan risiko kecil.</div>` : "");
const seg = (id, d, i, f) => { const g = $(id); g.innerHTML = d.map((t, j) => `<button aria-pressed="${j === i}">${t}</button>`).join(""); g.style.setProperty("--i", i); g.onclick = (e) => { const j = A(g.children).indexOf(e.target.closest("button")); if (j < 0) return; g.style.setProperty("--i", j); A(g.children).forEach((b, q) => b.setAttribute("aria-pressed", q === j)); f(j); }; };
const batang = (s, p) => { const e = pos(s, s.e) * 100, x = pos(s, p) * 100; return `<u style="left:${Math.max(0, Math.min(e, x))}%;width:${Math.abs(x - e)}%;--w:var(--${x > e ? "untung" : "rugi"});opacity:${s.st === "pending" ? 0.35 : 1}"></u>`; };
const spark = (s) => { if (!s.c || s.c.length < 2) return ""; const c = s.c.slice(-48).map((x) => x[4]), a = Math.min(...c), b = Math.max(...c); return `<svg viewBox="0 0 92 42" aria-hidden="true"><path class="garisH" pathLength="1" d="M${c.map((v, i) => ((i / (c.length - 1)) * 92).toFixed(1) + " " + (40 - ((v - a) / (b - a || 1)) * 38).toFixed(1)).join("L")}" fill="none" stroke="var(--ink)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>`; };
const kosong = (j, i) => `<div class="bid kosong"><svg viewBox="0 0 110 80" aria-hidden="true"><rect x="22" y="26" width="52" height="46" rx="16" fill="var(--ink)"/><path d="M35 50q5 5 10 0M52 50q5 5 10 0" stroke="var(--bg)" stroke-width="3.5" fill="none" stroke-linecap="round"/><g fill="var(--ink)" font-weight="800"><text class="z" x="78" y="34" font-size="20">Z</text><text class="z" x="92" y="20" font-size="14" style="animation-delay:.7s">z</text></g></svg><h2>${j}</h2><p class="k">${i}</p></div>`;
const daf = () => {
  if (!siap) return; const L = S.filter((s) => (bot === "semua" || s.b === bot) && (st === 0 ? s.st === "aktif" : st === 1 ? s.st === "pending" : !jalan(s)));
  $("daftar").innerHTML = ujiH(bot) + (L.map((s, i) => {
    const p = akhir(s), r = s.R ?? rn(s, p);
    const kn = st === 1 ? `${n(Math.abs(p / s.e - 1) * 100, s.b === "fx" ? 2 : 1)}%<small>lagi ke entry</small>` : `<span class="${r > 0.05 ? "naik" : r < -0.05 ? "turun" : ""}">${st === 2 && s.R == null ? "–" : R(r)}</span><small>${st === 2 ? tgl(s.z) : hrg(s, p)}</small>`;
    return `<button class="kartu bid" data-s="${esc(s.id)}" style="--n:${Math.min(i, 8)}"><span class="b"><span class="lencana">${kata(s)}</span><span class="n"><b>${esc(s.k)}</b><br><small>${esc(s.side)}<br>${BOT[s.b][1]}</small></span>${st === 2 ? "" : spark(s)}<span class="h">${kn}</span></span>${st < 2 ? `<span class="mini" style="--e:${pos(s, s.e) * 100}%;--x:${Math.max(2, Math.min(98, pos(s, p) * 100))}%">${batang(s, p)}<i></i></span><span class="ujungM"><span>SL ${hrg(s, s.sl)}</span><span>Entry ${hrg(s, s.e)}</span><span>${s.tp == null ? "Tutup 23:00" : hrg(s, s.tp)}</span></span>` : ""}</button>`;
  }).join("") || kosong("Belum ada sinyal di sini", (uji(bot) && [0, 6].includes(new Date(Date.now() + 252e5).getUTCDay()) ? "Pasar emas dan forex tutup di akhir pekan." : "Coba lihat bot atau status lain.") + " Notifikasi masuk saat sinyal baru dirilis."));
};
seg("segS", STT, 0, pilST); $("daftar").onclick = (e) => { const b = e.target.closest("[data-s]"); if (b) buka(b.dataset.s); };

/* ---------- lembar rincian ---------- */
const lem = $("lembar"), pg = $("pegang"); let asal = null, y0 = null, dy = 0, CU = null, rt = 1; const RT = [24, 60, 999];
const tampil = (h) => { if (!lem.classList.contains("on")) { asal = document.activeElement; history.pushState({ lembar: 1 }, ""); } $("lIsi").innerHTML = h; $("lIsi").scrollTop = 0; lem.style.transform = ""; lem.classList.add("on"); $("tirai").classList.add("on"); };
const turun = () => { lem.style.transform = lem.style.transition = ""; lem.classList.remove("on"); $("tirai").classList.remove("on"); CU = null; if (asal && asal.focus) asal.focus({ preventScroll: true }); };
const tutup = () => { if (!lem.classList.contains("on")) return; if (history.state && history.state.lembar) history.back(); else turun(); };     // tombol kembali HP juga menutup lembar
addEventListener("popstate", () => { if (lem.classList.contains("on")) turun(); });
$("tirai").onclick = tutup; addEventListener("keydown", (e) => { if (e.key === "Escape") tutup(); });
pg.onpointerdown = (e) => { y0 = e.clientY; dy = 0; pg.setPointerCapture(e.pointerId); lem.style.transition = "none"; };
pg.onpointermove = (e) => { if (y0 === null) return; dy = Math.max(0, e.clientY - y0); lem.style.transform = `translateY(${dy}px)`; };
pg.onpointerup = pg.onpointercancel = () => { if (y0 === null) return; y0 = null; lem.style.transition = ""; if (dy > 90 || dy < 4) tutup(); else lem.style.transform = ""; };
pg.onclick = (e) => { if (e.detail === 0) tutup(); };

const GB = {
  naik: '<path d="M4 24 12 15l5 4L26 7m-8 0h8v8" fill="none" stroke="var(--untung)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>', turun: '<path d="M4 7l8 9 5-4 9 12m-8 0h8v-8" fill="none" stroke="var(--rugi)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>',
  datar: '<path d="M4 15h22m-6-6 6 6-6 6" fill="none" stroke="var(--ink)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>', gerak: '<path d="M3 15h4l3-9 5 18 4-13 3 4h5" fill="none" stroke="var(--ink)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
  sl: '<path d="M5 5v20M25 5v20M9 15h12" stroke="var(--rugi)" stroke-width="3.4" stroke-linecap="round"/>', rasio: '<rect x="4" y="15" width="9" height="11" rx="3" fill="var(--rugi)"/><rect x="17" y="5" width="9" height="21" rx="3" fill="var(--untung)"/>',
  jam: '<circle cx="15" cy="15" r="11" fill="none" stroke="var(--ink)" stroke-width="3"/><path d="M15 9v6l4 3" fill="none" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>', harga: '<circle cx="15" cy="15" r="5" fill="var(--ink)"/><path d="M3 15h5M22 15h5" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>',
};
const gbr = (l) => GB[/^Tren: naik/.test(l) ? "naik" : /^Tren: turun/.test(l) ? "turun" : /^Tren/.test(l) ? "datar" : /^Volatilitas/.test(l) ? "gerak" : /^Harga/.test(l) ? "harga" : /^Jarak/.test(l) ? "sl" : /^Rasio/.test(l) ? "rasio" : "jam"];
const catatan = (s) => s.an.replace(/ \([^()]*(?:EMA|SMA|ATR|RSI|MACD|ADX|VWAP)\d*[^()]*\)/g, "").split("\n").filter(Boolean).map((l) => (/pukul/.test(l) ? l : l.replace(/(\d)\.(\d)/g, "$1,$2")));
const tutupnya = (s) => (uji(s.b) ? "ditutup jam 23:00 WIB" : s.akh && s.st === "aktif" ? `ditutup lewat kabar bot, paling lambat ${tgl(s.akh)} WIB` : "ditutup lewat kabar bot");
const syarat = (s) => {                                                                 // [judul, isi]: kapan order dipasang, dibatalkan, dan kedaluwarsa; isinya sama dengan Telegram
  if (s.st !== "pending") return []; const L = [], h = (v) => hrg(s, v), arah = s.d === 1 ? "Buy" : "Sell";
  if (s.batal != null) L.push(["Batalkan bila", `harga menyentuh ${h(s.batal)} sebelum order terisi. Angka itu batas batal, bukan order.`]);
  if (s.lewat != null) L.push(["Harga lewat entry", `boleh ${arah} Market selama harga belum melewati ${h(s.lewat)}.`]);
  L.push(["Berlaku", s.akh ? `sampai ${tgl(s.akh)} WIB. Hapus bila belum terisi.` : "sampai ada kabar batal di aplikasi."]);
  if (s.w < 1) L.push(["Risiko", `${Math.round(s.w * 100)}% dari biasa. Hitungan ukuran di bawah sudah menyesuaikan.`]); return L;
};
const pasangan = (s) => s.st === "pending" && S.find((x) => x.id !== s.id && x.b === s.b && x.sym === s.sym && x.st === "pending" && x.d === -s.d && Math.abs(x.t - s.t) < 1800);
const buka = async (id) => {
  let s = S.find((x) => x.id === id);
  if (!s) { try { const [x] = await supa(`bot_signals?select=${KOLOM},candles&id=eq.${encodeURIComponent(id)}`); if (x) s = bentuk(x); } catch (e) { /* jaringan */ } }
  if (!s) return banner("Sinyal tidak ditemukan", "Mungkin sudah lama selesai.");
  const p = akhir(s), sls = !jalan(s), r = s.R ?? (s.c ? rn(s, p) : null), C = catatan(s), PS = pasangan(s);
  const lv = (t, v, b) => `<button data-salin="${v.toFixed(dg(s))}" style="--b:var(--${b})"><span>${t}</span><b>${hrg(s, v)}</b></button>`;
  const kv = { HIGH: "tinggi", MEDIUM: "sedang", LOW: "rendah" }[s.kv], ST = s.st === "pending" ? "Antre" : s.st === "kadaluarsa" ? "Batal" : r == null ? "–" : R(r);
  tampil(`<div style="display:flex;align-items:center;gap:14px"><span class="lencana" style="width:58px;height:58px;font-size:14px;line-height:1.15;text-align:center">${kata(s)}</span><div style="flex:1"><h2 style="font-size:24px">${esc(s.side)} ${esc(s.k)}</h2><small>${BOT[s.b][1]}${kv ? `, keyakinan ${kv}` : ""}<br>Rilis ${tgl(s.t)} WIB</small></div><div style="text-align:right;font-weight:800;font-size:26px;line-height:1.05" class="${s.st === "pending" || s.st === "kadaluarsa" || r == null ? "" : r > 0.05 ? "naik" : r < -0.05 ? "turun" : ""}">${ST}</div></div>
${ujiH(s.b)}${PS ? `<div class="catatan2"><b>Pasang kedua order.</b> Sinyal ini dua arah. Jika salah satu terisi, batalkan yang lain.</div>` : ""}${s.st === "kadaluarsa" ? '<div class="catatan2"><b>Order ini sudah kadaluarsa.</b> Hapus bila masih terpasang di akun Anda.</div>' : ""}
${s.st === "pending" ? `<div class="bid syr"><h2>${PS ? "Cara memasang" : `Pasang satu order: ${esc(s.side)}`}</h2><dl>${syarat(s).map(([a, b]) => `<div><dt>${a}</dt><dd>${esc(b)}</dd></div>`).join("")}</dl></div>` : ""}
<div><div id="ckT" style="display:flex;justify-content:space-between;font-weight:600;font-size:14px;min-height:22px"></div><svg id="ck" role="img" aria-label="Chart ${esc(s.k)}, geser untuk melihat harga"></svg></div><p class="cerita">${cerita(s)}</p><div class="seg" id="segC" style="--n:3"></div>
<div class="lvl">${lv("Stop loss", s.sl, "rBidang")}${lv("Entry", s.e, "sur")}${s.tp != null ? lv(sebagian(s) ? "Target 25%" : "Target", s.tp, "uBidang") : `<button style="--b:var(--uBidang)" disabled><span>Target</span><b>${uji(s.b) ? "23:00 WIB" : "Lewat kabar"}</b></button>`}</div><p class="k" id="slnK" style="text-align:center;margin-top:-6px">Sentuh angka untuk menyalin</p>
${s.bagi && !sls ? '<div class="catatan2"><b>Target 25% sudah tercapai.</b> Sisa 75% berjalan tanpa target, dan SL digeser lewat kabar di aplikasi.</div>' : sebagian(s) && !sls ? '<div class="catatan2">Target ini menutup <b>25% posisi</b>. Sisanya berjalan tanpa target, dan SL digeser lewat kabar di aplikasi.</div>' : ""}
${sls ? "" : `<div class="bid" id="kal"></div>${bolehIsi(s) ? `<button class="utama" data-isi="${esc(s.id)}">Isi order di ${uji(s.b) ? "MT5" : "Binance"}</button>` : '<div class="catatan2"><b>Order sudah terisi.</b> Tunggu sinyal berikutnya. Kalau posisinya sudah ada di akun Anda, cocokkan SL dan target di atas.</div>'}`}
${C.length ? `<h2>Catatan analisa</h2><ul id="cat">${C.map((l) => `<li><svg viewBox="0 0 30 30" aria-hidden="true">${gbr(l)}</svg><span>${esc(l)}</span></li>`).join("")}</ul>` : ""}`);
  CU = s; rt = 1; seg("segC", ["24 candle", "60 candle", "Semua"], 1, (i) => { rt = i; chart(); });
  if (!sls) kalkulator(s);
  try { await lilin(s); if (CU === s) chart(); } catch (e) { if (CU === s) $("ckT").textContent = "Chart gagal dimuat."; }
};
$("lIsi").onclick = (e) => {
  const k = e.target.closest("[data-buka]"); if (k) return buka(k.dataset.buka); const o = e.target.closest("[data-isi]"); if (o) return isiOrder(o.dataset.isi); const b = e.target.closest("[data-salin]"); if (!b) return; const v = b.dataset.salin, g = () => { $("slnK").textContent = "Tidak bisa menyalin di sini: " + v; };
  if (navigator.clipboard) navigator.clipboard.writeText(v).then(() => { $("slnK").textContent = v + " tersalin"; }, g); else g();
};
/* Chart: kotak rencana dimulai dari waktu rilis. Label harga di sisi kanan supaya tidak menimpa candle. Candle netral; hijau dan merah hanya untuk target dan stop loss. */
const pct = (a, b) => n(Math.abs(b / a - 1) * 100, Math.abs(b / a - 1) < 0.01 ? 2 : 1) + "%";
const cerita = (s) => {
  const p = akhir(s), naik = s.d === 1 ? "naik" : "turun", balik = s.d === 1 ? "turun" : "naik", tg = s.tp == null ? `Tanpa target, posisi ${tutupnya(s)}.` : s.bagi ? "Target 25% sudah tercapai, sisanya berjalan dengan SL." : `${sebagian(s) ? "Target 25% posisi" : "Target"} tercapai bila harga ${naik} ke <b class="naik">${hrg(s, s.tp)}</b>.`, sl = `${s.d * (s.sl - s.e) >= 0 ? `${s.sl === s.e ? "Stop loss sudah di harga entry" : "Stop loss sudah mengunci untung di"} <b class="naik">${hrg(s, s.sl)}</b>.` : `Rugi dibatasi di <b class="turun">${hrg(s, s.sl)}</b>.`}`;
  if (s.st === "pending") return `Menunggu harga <b>${p > s.e ? "turun" : "naik"} ${pct(p, s.e)}</b> ke entry <b>${hrg(s, s.e)}</b>. ${tg} ${sl}`;
  if (s.st === "aktif") return `Sudah masuk di <b>${hrg(s, s.e)}</b>, sekarang ${rn(s, p) >= 0 ? naik : balik} ${pct(s.e, p)}. ${tg} ${sl}`;
  return s.R == null ? "Sinyal ini sudah tidak berlaku." : `Sinyal selesai dengan hasil <b class="${s.R > 0.05 ? "naik" : s.R < -0.05 ? "turun" : ""}">${R(s.R)}</b>.`;
};
const chart = () => {
  const s = CU, g = $("ck"); if (!g || !s) return; if (!s.c || !s.c.length) { $("ckT").textContent = "Chart belum tersedia."; g.style.height = "0"; return; }
  const W = g.clientWidth, Q = 330, c = s.c.slice(-RT[rt]), hid = jalan(s), kini = c[c.length - 1][4], tk = [["Target" + (sebagian(s) ? " 25%" : ""), s.tp, "untung"], ["Entry", s.e, "ink"], ["Stop loss", s.sl, "rugi"], ...(hid ? [["Sekarang", kini, "ink2"]] : [])].filter((x) => x[1] != null);
  const G = Math.max(sebagian(s) ? 80 : 70, 18 + 7.7 * Math.max(...tk.map((x) => hrg(s, x[1]).length))), P = W - G, U = P * (hid ? 0.74 : 0.86), v = [...c.flatMap((x) => [x[2], x[3]]), ...tk.map((x) => x[1])], a = Math.min(...v), b = Math.max(...v);
  const Y = (p) => 14 + ((b - p) / (b - a)) * (Q - 48), X = (i) => (i + 0.5) * (U / c.length), l = Math.max(1.6, (U / c.length) * 0.6), f = (x) => x.toFixed(1);
  let ir = c.findIndex((x) => x[0] >= s.t - 1800); const lihat = ir > 0; if (ir < 0) ir = c.length - 1; let iz = s.z ? c.findIndex((x) => x[0] >= s.z) : -1; const x0 = lihat ? X(ir) : 0, x1 = hid ? P : iz > ir ? X(iz) : P;
  const kotak = (p, w, k) => { const y0 = Math.min(Y(s.e), Y(p)), t = Math.abs(Y(s.e) - Y(p)); return `<rect x="${f(x0)}" width="${f(Math.max(2, x1 - x0))}" y="${f(y0)}" height="${f(t)}" fill="var(--${w})"/><line x1="${f(x0)}" x2="${P}" y1="${f(Y(p))}" y2="${f(Y(p))}" stroke="var(--${k})" stroke-width="2"/>`; };
  /* label kanan: dorong supaya tidak bertumpuk */
  const T = tk.map((x) => ({ x, y: Y(x[1]) })).sort((m, o) => m.y - o.y), J0 = 38; T.forEach((t, i) => { t.p = Math.max(t.y, i ? T[i - 1].p + J0 : 19); }); for (let i = T.length - 1; i >= 0; i--) T[i].p = Math.min(T[i].p, i === T.length - 1 ? Q - 19 : T[i + 1].p - J0);
  const lbl = T.map(({ x, y, p }) => { const isi = x[0] !== "Sekarang"; return `<path d="M${P} ${f(y)}L${P + 7} ${f(p)}" stroke="var(--${x[2]})" stroke-width="1.6" fill="none"/><rect x="${P + 7}" y="${f(p - 17)}" width="${f(G - 7)}" height="34" rx="9" fill="var(--${isi ? x[2] : "bg"})" ${isi ? "" : 'stroke="var(--ink2)" stroke-width="1.5"'}/><text x="${f(P + 7 + (G - 7) / 2)}" y="${f(p - 3)}" text-anchor="middle" font-size="11" font-weight="600" fill="var(--${isi ? "bg" : "ink2"})">${x[0]}</text><text x="${f(P + 7 + (G - 7) / 2)}" y="${f(p + 11)}" text-anchor="middle" font-size="12.5" font-weight="800" fill="var(--${isi ? "bg" : "ink"})">${hrg(s, x[1])}</text>`; }).join("");
  /* arah rencana di ruang kosong sebelah kanan candle */
  let ren = ""; if (hid) {
    const q = P - U, xa = X(c.length - 1) + l, xe = s.st === "pending" ? U + q * 0.4 : xa, ye = s.st === "pending" ? Y(s.e) : Y(kini), xb = P - 9, pan = (y, k) => { const u = y < ye ? 1 : -1; return `<path d="M${f(xe)} ${f(ye)}L${f(xb)} ${f(y + u * 5)}" stroke="var(--${k})" stroke-width="2.2" stroke-dasharray="4 4" fill="none"/><path d="M${f(xb - 5)} ${f(y + u * 12)}L${f(xb)} ${f(y + u * 4)}L${f(xb + 5)} ${f(y + u * 12)}" stroke="var(--${k})" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`; };
    ren = (s.st === "pending" ? `<path d="M${f(xa)} ${f(Y(kini))}L${f(xe)} ${f(ye)}" stroke="var(--ink)" stroke-width="2.2" stroke-dasharray="4 4" fill="none"/>` : "") + (s.tp != null && Math.abs(Y(s.tp) - ye) > 16 ? pan(Y(s.tp), "untung") : "") + (Math.abs(Y(s.sl) - ye) > 16 ? pan(Y(s.sl), "rugi") : "") + `<circle cx="${f(xe)}" cy="${f(ye)}" r="5" fill="var(--bg)" stroke="var(--ink)" stroke-width="2.4"/>`;
  }
  g.setAttribute("viewBox", `0 0 ${W} ${Q}`);
  g.innerHTML = (s.tp != null ? kotak(s.tp, "uBidang", "untung") : "") + kotak(s.sl, "rBidang", "rugi") + `<line x1="${f(x0)}" x2="${P}" y1="${f(Y(s.e))}" y2="${f(Y(s.e))}" stroke="var(--ink)" stroke-width="2"/>` +
    (lihat ? `<line x1="${f(x0)}" x2="${f(x0)}" y1="8" y2="${Q - 26}" stroke="var(--ink2)" stroke-width="1.2" stroke-dasharray="3 4"/><text x="${f(Math.min(Math.max(x0, 34), P - 40))}" y="${Q - 8}" text-anchor="middle" font-size="12" font-weight="600" fill="var(--ink)">Sinyal rilis</text>` : "") +
    (!lihat || x0 > 130 ? `<text x="0" y="${Q - 8}" font-size="12" fill="var(--ink2)">${tgl(c[0][0])}</text>` : "") + (x0 < U - 120 ? `<text x="${f(U)}" y="${Q - 8}" text-anchor="end" font-size="12" fill="var(--ink2)">${hid ? "Sekarang" : tgl(c[c.length - 1][0])}</text>` : "") +
    c.map((x, i) => { const k = x[4] >= x[1] ? "ink" : "mati"; return `<g class="lil" style="--n:${((i * 60) / c.length) * 1.6}"><path d="M${f(X(i))} ${f(Y(x[2]))}V${f(Y(x[3]))}" stroke="var(--${k})" stroke-width="1.3"/><rect x="${f(X(i) - l / 2)}" width="${f(l)}" y="${f(Y(Math.max(x[1], x[4])))}" height="${f(Math.max(1.5, Math.abs(Y(x[1]) - Y(x[4]))))}" rx="1" fill="var(--${k})"/></g>`; }).join("") + ren + lbl +
    `<g id="bdk" style="display:none"><line y1="0" y2="${Q - 26}" stroke="var(--ink)" stroke-width="1.5"/><circle r="6" fill="var(--bg)" stroke="var(--ink)" stroke-width="2.5"/></g>`;
  const tx = (x, t) => { $("ckT").innerHTML = `<span>${t || tgl(x[0])}</span><span>${hrg(s, x[4])}</span>`; }, akh = () => { tx(c[c.length - 1], "Geser grafik untuk melihat harga"); $("ckT").lastChild.textContent = ""; $("bdk").style.display = "none"; }; akh();
  g.onpointermove = g.onpointerdown = (e) => { const i = Math.max(0, Math.min(c.length - 1, Math.floor(((e.clientX - g.getBoundingClientRect().left) / U) * c.length))), k = $("bdk"); k.style.display = ""; k.children[0].setAttribute("x1", X(i)); k.children[0].setAttribute("x2", X(i)); k.children[1].setAttribute("cx", X(i)); k.children[1].setAttribute("cy", Y(c[i][4])); tx(c[i]); };
  g.onpointerleave = akh;
};

/* Hanya order yang masih menunggu yang boleh diisi. Pengecualian: sinyal XAU/Forex yang memang dirilis di harga pasar, 15 menit pertama. */
const bolehIsi = (s) => s.st === "pending" || (s.st === "aktif" && uji(s.b) && Date.now() / 1000 - s.t < 900 && !TERISI.some((x) => x.bot === s.b && x.symbol === s.sym && Math.abs(det(x.updated_at) - s.t) < 600));

/* ---------- kalkulator lot: semua angka dalam mata uang akun (USC, USD, USDT) ----------
   MT5: XAU 100 oz per lot, forex 100.000 unit per lot; akun Cent 1/100-nya, saldo dalam USC, sehingga nilai per lot-nya sama angkanya.
   Dicocokkan dengan transaksi asli akun Exness Cent (28 Des 2026): XAU 0,01 lot, jarak SL $20 = 20 USC. */
const RIBU = { PEPE: 1, SHIB: 1, BONK: 1, FLOKI: 1 }, RSK = [0.5, 1, 2], LOT = {};
const KEL = { BTC: 0.001, ETH: 0.001, BNB: 0.01, SOL: 0.01, HYPE: 0.01, ZEC: 0.001, LTC: 0.001, BCH: 0.001, TAO: 0.001, LINK: 0.01, ETC: 0.01, QNT: 0.1, AAVE: 0.1, INJ: 0.1, XRP: 0.1, RENDER: 0.1, SUI: 0.1, FIL: 0.1, DOT: 0.1 };   // kelipatan jumlah cadangan
const MINO = { BTC: 100, ETH: 20, BCH: 20, LTC: 20, ETC: 20, LINK: 20 };                       // nilai order minimal cadangan (USDT), selain itu 5
let ATUR = ambil("aturan", null);                                                       // {t, r: {SIMBOL: [kelipatan, nilai order minimal]}} dari data publik Binance, disimpan sehari
const aturan = async () => {
  if (ATUR && Date.now() - ATUR.t < 864e5) return; if (Date.now() < ambil("aturanNanti", 0)) return; simpan("aturanNanti", Date.now() + 36e5);
  try { const j = await fetch("https://fapi.binance.com/fapi/v1/exchangeInfo", { signal: AbortSignal.timeout(12000) }).then((r) => r.json()), o = {}; j.symbols.forEach((x) => { if (x.quoteAsset === "USDT" && x.contractType === "PERPETUAL") { const f = (t) => x.filters.find((y) => y.filterType === t) || {}; o[x.symbol] = [+f("LOT_SIZE").stepSize, +(f("MIN_NOTIONAL").notional || 5)]; } }); if (Object.keys(o).length > 50) { ATUR = { t: Date.now(), r: o }; simpan("aturan", ATUR); } } catch (e) { /* Binance tidak terjangkau: pakai tabel cadangan */ }
};
const des = (k) => Math.max(0, Math.round(-Math.log10(k))), lantai = (v, k) => Math.floor(v / k + 1e-6) * k;
const model = (s) => {
  const p = s.st === "aktif" && bolehIsi(s) ? akhir(s) : s.e;                           // harga masuk yang dipakai menghitung
  if (uji(s.b)) { const c = !!ambil("cent", 1), k = s.b === "xau" ? 100 : /USD$/.test(s.sym) ? 1e5 : /^USD/.test(s.sym) ? 1e5 / p : 0; return { p, k, mt: 1, cent: c, uang: c ? "USC" : "USD", nama: "lot", kel: 0.01, min: 0.01, m: 1 }; }
  const m = RIBU[s.k] ? 1000 : 1, sy = (m > 1 ? "1000" : "") + s.sym, h = p * m, a = ATUR && ATUR.r[sy], kl = a ? a[0] : KEL[s.k] || (h >= 100 ? 0.001 : h >= 20 ? 0.01 : 1), nt = a ? a[1] : MINO[s.k] || 5; return { p, k: m, uang: "USDT", nama: (m > 1 ? "1000" : "") + s.k, kel: kl, min: Math.ceil(nt / h / kl - 1e-9) * kl, notional: nt, m };
};
const baca = (t) => { const v = parseFloat(String(t).replace(/\s/g, "").replace(/\.(?=\d{3}(\D|$))/g, "").replace(",", ".")); return v > 0 && isFinite(v) ? v : 0; };
const duit = (v, u, tanda = true) => { const a = Math.abs(v), t = tanda ? (v > 0 ? "+" : v < 0 ? "−" : "") : "", x = n(a, a >= 1000 ? 0 : a >= 100 ? 1 : 2); return u === "USD" ? t + "$" + x : `${t}${x} ${u}`; };
const duitH = (v, u) => duit(v, u).replace(/ (USC|USDT)$/, " <em>$1</em>");
const usd = (v) => (v > 0 ? "+" : v < 0 ? "−" : "") + "$" + n(Math.abs(v) / 100, 2);
const pr = (v) => String(+v.toFixed(2)).replace(".", ","), saldoK = (M) => "saldo" + M.uang, takar = (s) => {
  const M = model(s), sal = baca(ambil(saldoK(M), "")), rs = ambil("rs", 1), ri = RSK[rs] * Math.min(1, s.w), satu = M.k * r0(s) * (s.st === "aktif" && bolehIsi(s) ? Math.abs(M.p - s.sl) / (Math.abs(s.e - s.sl) || 1) : 1), idl = sal && satu ? (sal * ri) / 100 / satu : 0, q0 = Math.max(M.min, lantai(idl, M.kel)), q = LOT[s.id] || +q0.toFixed(des(M.kel));
  const sl = q * M.k * s.d * (s.sl - M.p), tp = s.tp == null ? null : q * M.k * s.d * (s.tp - M.p) * (sebagian(s) ? 0.25 : 1), W = [];
  if (!M.k) W.push("Lot pair ini perlu dihitung manual."); else if (sal) { const x = (-sl / sal) * 100; if (!LOT[s.id] && idl < M.min * 0.999) W.push(`Saldo ini terlalu kecil untuk risiko ${pr(ri)}%. Ukuran terkecil yang diterima ${M.mt ? "MT5" : "Binance"}, ${n(M.min, des(M.kel))} ${M.nama}, berisiko ${n(x, 1)}% saldo.`); else if (x > ri * 1.15) W.push(`Risikonya ${n(x, 1)}% saldo, lebih besar dari ${s.w < 1 ? "anjuran sinyal ini" : "pilihan Anda"} ${pr(ri)}%.`); }
  return { M, sal, rs, q, teks: q.toFixed(des(M.kel)), sl, tp, satuR: q * M.k * r0(s), W };
};
const kalkulator = (s) => {
  const K = $("kal"), isi = bolehIsi(s); if (!K) return; const M0 = model(s); if (!M0.mt) { const t = ATUR; aturan().then(() => { if (ATUR !== t && $("kal") === K) gambar(); }); }
  K.innerHTML = `<h2>${isi ? "Hitung ukuran dan risikonya" : "Proyeksi posisi Anda"}</h2>${M0.mt ? '<div class="seg" id="klA" style="--n:2;background:var(--bg)"></div>' : ""}<label for="klS" id="klL"></label><input id="klS" type="text" inputmode="decimal" autocomplete="off"><div class="seg" id="klR" style="--n:3;background:var(--bg)"></div>
<div class="tak"><button id="klK" aria-label="Kurangi ukuran">−</button><div><b id="klQ"></b><small id="klN"></small></div><button id="klT" aria-label="Tambah ukuran">+</button></div><div class="dua"><div style="background:var(--rBidang)"><span id="klJ"></span><b id="klX"></b><small id="klXk"></small></div><div style="background:var(--uBidang)"><span id="klI"></span><b class="naik" id="klY"></b><small id="klYk"></small></div></div><div id="klW"></div><small>Perkiraan, belum termasuk spread, biaya, dan slippage.</small>`;
  const siapS = () => { const M = model(s); $("klL").textContent = `Saldo akun (${M.uang})`; $("klS").value = ambil(saldoK(M), ""); $("klS").placeholder = M.uang === "USC" ? "Contoh 1.000 USC" : "Contoh 100"; };
  const gambar = () => {
    const T = takar(s), { M } = T, ps = (v) => (T.sal ? `${n(Math.abs(v / T.sal) * 100, 1)}% saldo` : ""), dua = (v) => [M.cent ? usd(v) : "", ps(v)].filter(Boolean).join(", ");
    $("klQ").textContent = `${n(T.q, des(M.kel))} ${M.nama}`; $("klN").textContent = T.sal ? (M.mt ? "" : `senilai ${duit(T.q * M.p * M.m, "USDT", false)}`) : "Isi saldo supaya ukurannya dihitung otomatis";
    $("klJ").textContent = T.sl > 0 ? "Kena SL (untung terkunci)" : "Kena stop loss"; $("klX").innerHTML = duitH(T.sl, M.uang); $("klX").className = T.sl > 0 ? "naik" : "turun"; $("klXk").textContent = dua(T.sl);
    const y = T.tp == null ? T.satuR : T.tp; $("klI").textContent = T.tp == null ? "Setiap +1R" : sebagian(s) ? "Kena target (25%)" : "Kena target"; $("klY").innerHTML = duitH(y, M.uang); $("klYk").textContent = dua(y);
    $("klW").innerHTML = T.W.map((x) => `<div class="catatan2">${esc(x)}</div>`).join("");
  };
  const geser = (a) => { const { q, M } = takar(s), l = Math.max(M.kel, 10 ** (Math.floor(Math.log10(q) + 1e-9) - 1)), z = Math.max(M.min, Math.round((q + a * l) / M.kel) * M.kel); LOT[s.id] = +z.toFixed(des(M.kel)); gambar(); };
  $("klK").onclick = () => geser(-1); $("klT").onclick = () => geser(1); $("klS").oninput = () => { simpan(saldoK(model(s)), $("klS").value); delete LOT[s.id]; gambar(); };
  seg("klR", RSK.map((x) => n(x, x % 1 ? 1 : 0) + "% risiko"), ambil("rs", 1), (i) => { simpan("rs", i); delete LOT[s.id]; gambar(); });
  if (M0.mt) seg("klA", ["Akun Standar", "Akun Cent"], +!!ambil("cent", 1), (i) => { simpan("cent", i); delete LOT[s.id]; siapS(); gambar(); }); siapS(); gambar();
};

/* ---------- isi order: salin angka berurutan sesuai formulir broker ---------- */
const rencana = (s) => {
  const T = takar(s), { M } = T, jalanS = s.st === "aktif", J = jalanS ? "Market" : /LIMIT/.test(s.side) ? "Limit" : "Stop", arah = s.d === 1 ? "Buy" : "Sell", L = [], P = [], W = [...T.W];
  if (s.d * (M.p - s.sl) <= 0 || (jalanS && s.tp != null && s.d * (M.p - s.tp) >= 0)) return { tolak: "Harga sudah melewati level sinyal ini. Tunggu sinyal berikutnya." };
  if (jalanS) W.unshift("Sinyal ini dirilis di harga pasar. Harga masuk Anda bisa sedikit berbeda.");
  if (M.mt) {
    P.push(`Pilih ${s.sym}${M.cent ? " (akun Cent biasanya berakhiran c)" : ""}`, jalanS ? `Jenis order: Market, lalu tekan ${arah}` : `Jenis order: ${arah} ${J}`); L.push(["Volume (lot)", T.teks]); if (!jalanS) L.push(["Harga", s.e.toFixed(dg(s))]);
    L.push(["Stop loss", s.sl.toFixed(dg(s))]); if (s.tp != null) L.push(["Take profit", s.tp.toFixed(dg(s))]); P.push(s.tp == null ? "Tanpa take profit. Tutup posisi jam 23:00 WIB." : "Hapus order atau tutup posisi jam 23:00 WIB."); if (s.batal != null && !jalanS) P.push(`Batalkan order bila harga menyentuh ${hrg(s, s.batal)} sebelum terisi`);
  } else {
    const h = (v) => (v * M.m).toFixed(Math.max(0, dg(s) - (M.m > 1 ? 3 : 0)));
    P.push(`Futures, pilih ${M.m > 1 ? "1000" : ""}${s.sym}, mode Isolated`, `Jenis order: ${jalanS ? "Market" : J === "Stop" ? "Stop Market" : "Limit"}, ${s.d === 1 ? "Buy/Long" : "Sell/Short"}`, `Satuan jumlah: ${M.nama}, bukan USDT`);
    if (s.akh && !jalanS) P.push(`Hapus order bila belum terisi sampai ${tgl(s.akh)} WIB`);
    if (!jalanS) L.push([J === "Stop" ? "Harga pemicu (Stop)" : "Harga", h(s.e)]); L.push([`Jumlah (${M.nama})`, T.teks], ["Stop loss", h(s.sl)]);
    if (sebagian(s)) { const a = lantai(T.q * 0.25, M.kel); L.push(["Harga target 25%", h(s.tp), 1]); if (a > 0) L.push(["Jumlah target 25%", a.toFixed(des(M.kel)), 1]); else W.push("Posisi terlalu kecil untuk dibagi 25%. Tutup sebagian secara manual bila target tersentuh."); } else if (s.tp != null) L.push(["Take profit", h(s.tp)]);
  }
  return { L, P, W, T };
};
const isiOrder = (id) => {
  const s = S.find((x) => x.id === id); if (!s || !bolehIsi(s)) return banner("Order sudah tidak berlaku", "Tunggu sinyal berikutnya.");
  const Z = rencana(s), PS = pasangan(s); let ke = 0; CU = null; const { T } = Z, y = T && (T.tp == null ? T.satuR : T.tp);
  tampil(`<div style="display:flex;align-items:center;gap:12px"><button class="ikon" data-buka="${esc(s.id)}" aria-label="Kembali ke rincian"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button><h2 style="font-size:24px">${esc(s.side)} ${esc(s.k)}</h2></div>
${T ? `<button class="ringk" data-buka="${esc(s.id)}"><span><b>${n(T.q, des(T.M.kel))} ${esc(T.M.nama)}</b><small>Ubah</small></span><span>Kena SL <b class="${T.sl > 0 ? "naik" : "turun"}">${duit(T.sl, T.M.uang)}</b></span><span>${T.tp == null ? "Setiap +1R" : sebagian(s) ? "Target 25%" : "Target"} <b class="naik">${duit(y, T.M.uang)}</b></span></button>` : ""}
<div id="ioP"></div><div id="ioL"></div><div id="ioW"></div><button class="utama" id="ioB"></button>
${PS ? `<div class="catatan2"><b>Sinyal ini dua arah.</b> Pasang juga ${esc(PS.side)}. Jika salah satu terisi, batalkan yang lain.</div><button class="lain" data-isi="${esc(PS.id)}">Lanjut isi ${esc(PS.side)}</button>` : ""}<p class="k">Cocokkan lagi semua angka sebelum menekan ${s.d === 1 ? "Buy" : "Sell"}. Keputusan tetap di tangan Anda.</p>`);
  if (PS && LOT[s.id]) LOT[PS.id] = LOT[s.id];
  const B = $("ioB"), gambar = () => {
    $("ioP").innerHTML = Z.tolak ? "" : `<ol>${Z.P.map((x) => `<li>${esc(x)}</li>`).join("")}</ol>`; $("ioW").innerHTML = (Z.tolak ? [Z.tolak] : Z.W).map((x) => `<div class="catatan2">${esc(x)}</div>`).join("");
    const L = Z.L || []; $("ioL").innerHTML = L.map((x, i) => (x[2] && !(L[i - 1] || [])[2] ? '<p class="k">Setelah order terisi, pasang target sebagai Reduce-Only:</p>' : "") + `<button class="brsO${i === ke ? " kini" : ""}${i < ke ? " beres" : ""}" data-i="${i}"><span>${esc(x[0])}</span><b>${esc(x[1])}</b><i aria-hidden="true">${i < ke ? "✓" : ""}</i></button>`).join("");
    B.hidden = !L.length; B.textContent = ke < L.length ? `Salin ${L[ke][0].replace(/ \(.*/, "").toLowerCase()} ${L[ke][1]}` : "Selesai. Ulangi dari awal";
  };
  const salin = (i) => { const v = Z.L[i][1], ok = () => { ke = i + 1; gambar(); if (navigator.vibrate) navigator.vibrate(25); }, no = () => banner("Tidak bisa menyalin", "Tekan lama angkanya, lalu salin."); if (navigator.clipboard) navigator.clipboard.writeText(v).then(ok, no); else no(); };
  B.onclick = () => { if (ke < Z.L.length) salin(ke); else { ke = 0; gambar(); } }; $("ioL").onclick = (e) => { const b = e.target.closest("[data-i]"); if (b) salin(+b.dataset.i); }; gambar();
};

/* ---------- kinerja ---------- */
const kin = () => {
  if (!siap) return; const h = H.filter((x) => bot === "semua" || x[1] === bot), v = h.map((x) => x[3]); $("ujiK").innerHTML = ujiH(bot); $("ujiK").style.display = uji(bot) ? "" : "none";
  $("kurva").style.display = $("cincin").style.display = $("bln").style.display = v.length ? "" : "none"; if (!v.length) { cancelAnimationFrame($("kBesar")._r); $("kBesar").textContent = ""; $("kKet").textContent = H.length ? "Belum ada transaksi selesai untuk bot ini." : "Data kinerja belum bisa dimuat."; return; }
  const t = sm(v), g = v.filter((x) => x > 0), l = v.filter((x) => x < 0), wr = g.length / v.length;
  $("kBesar").className = t > 0 ? "naik" : "turun"; hitung($("kBesar"), t, (x) => R(x)); const ket = () => { $("kKet").textContent = `${v.length} transaksi sejak ${wib(h[0][0], { day: "numeric", month: "long", year: "numeric" })}. Geser kurvanya.`; }; ket();
  let q = 0, pc = 0, dd = 0; const cu = [0, ...v.map((x) => { q += x; pc = Math.max(pc, q); dd = Math.min(dd, q - pc); return q; })];
  const s = $("kurva"), W = s.clientWidth || 344, Q = 190, a = Math.min(...cu), b = Math.max(...cu), X = (i) => 8 + (i / (cu.length - 1)) * (W - 18), Y = (p) => 10 + ((b - p) / (b - a || 1)) * (Q - 20), d = "M" + cu.map((p, i) => X(i).toFixed(1) + " " + Y(p).toFixed(1)).join("L"), W2 = t > 0 ? "untung" : "rugi";
  s.setAttribute("viewBox", `0 0 ${W} ${Q}`);
  s.innerHTML = `<path d="${d}L${X(cu.length - 1)} ${Y(0)}L${X(0)} ${Y(0)}Z" fill="var(--${t > 0 ? "uBidang" : "rBidang"})"/><line x1="0" x2="${W}" y1="${Y(0)}" y2="${Y(0)}" stroke="var(--ink2)" stroke-dasharray="4 5" stroke-width="1.5"/><path class="garisH" pathLength="1" d="${d}" fill="none" stroke="var(--${W2})" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/><circle id="ttk" r="8" fill="var(--bg)" stroke="var(--ink)" stroke-width="3.5" cx="${X(cu.length - 1)}" cy="${Y(t)}"/>`;
  s.onpointermove = s.onpointerdown = (e) => { const i = Math.max(0, Math.min(cu.length - 1, Math.round(((e.clientX - s.getBoundingClientRect().left - 8) / (W - 18)) * (cu.length - 1)))), o = $("ttk"), B = $("kBesar"); o.setAttribute("cx", X(i)); o.setAttribute("cy", Y(cu[i])); cancelAnimationFrame(B._r); B._v = cu[i]; B.textContent = R(cu[i]); B.className = cu[i] >= 0 ? "naik" : "turun"; if (i) $("kKet").textContent = `${tgl(h[i - 1][0])}, ${h[i - 1][2]} ${R(h[i - 1][3], 2)}`; };
  s.onpointerleave = () => { const o = $("ttk"); o.setAttribute("cx", X(cu.length - 1)); o.setAttribute("cy", Y(t)); $("kBesar").className = t > 0 ? "naik" : "turun"; hitung($("kBesar"), t, (x) => R(x), 300); ket(); };
  requestAnimationFrame(() => { $("cincin").querySelector(".a").style.strokeDashoffset = 1 - wr; }); hitung($("wr"), wr * 100, (x) => Math.round(x) + "%");
  $("kDl").innerHTML = `<div><dt>Untung banding rugi</dt><dd>${l.length ? n(sm(g) / -sm(l), 2) + " kali" : "Belum ada rugi"}</dd></div><div><dt>Penurunan terdalam</dt><dd>${R(dd)}</dd></div>`;
  const kb = (x) => new Date((x + 25200) * 1e3).toISOString().slice(0, 7), M = [...new Set(H.map((x) => kb(x[0])))].slice(-6), B = M.map((k) => [new Date(k + "-15T00:00:00Z").toLocaleString("id-ID", { month: "long" }), sm(h.filter((x) => kb(x[0]) === k).map((x) => x[3]))]), m = Math.max(...B.map((x) => Math.abs(x[1]))) || 1;
  if ($("blnI").children.length !== B.length) $("blnI").innerHTML = B.map((x) => `<div class="brs">${x[0]}<span><i style="left:50%;width:0"></i></span><b></b></div>`).join("");
  requestAnimationFrame(() => A($("blnI").children).forEach((r, i) => { const x = B[i][1], p = (Math.abs(x) / m) * 48; r.querySelector("i").style.cssText = `width:${p}%;left:${x > 0 ? 50 : 50 - p}%;--w:var(--${x > 0 ? "untung" : "rugi"})`; r.lastChild.textContent = R(x); r.lastChild.className = x > 0.05 ? "naik" : x < -0.05 ? "turun" : ""; }));
};

/* ---------- kabar (lonceng) ---------- */
let bt = 0, bnId = ""; const titik = $("lonceng").querySelector("i");
const banner = (j, i, id) => { bnId = id || ""; $("bnJ").textContent = j; $("bnI").textContent = i; $("banner").classList.add("on"); clearTimeout(bt); bt = setTimeout(() => $("banner").classList.remove("on"), 4500); };
$("banner").onclick = () => { $("banner").classList.remove("on"); if (bnId) buka(bnId); };
const kabar = (X) => {
  const G = {}, L = [];
  X.forEach((s) => { if (s.st === "kadaluarsa") { const k = s.b + Math.round(s.z / 300); (G[k] ||= []).push(s); } else if (!jalan(s)) L.push([s.z, s, `${s.k} selesai${s.R == null ? "" : s.R > 0.05 ? ", profit" : s.R < -0.05 ? ", loss" : ", impas"}`, s.R == null ? "Posisi sudah ditutup." : `Hasil ${R(s.R)}`]); else L.push([s.t, s, `Sinyal ${s.k} baru`, `${s.side}, ${BOT[s.b][1]}`]); });
  Object.values(G).forEach((a) => L.push([a[0].z, a[0], a.length > 1 ? `${BOT[a[0].b][0]}: ${a.length} order kadaluarsa` : `${a[0].k}: order kadaluarsa`, "Hapus bila masih terpasang."]));
  K = L.sort((a, b) => b[0] - a[0]).slice(0, 25); titik.hidden = !K.length || K[0][0] <= ambil("lihat", 0);
};
$("lonceng").onclick = () => {
  titik.hidden = true; if (K.length) simpan("lihat", K[0][0]);
  tampil("<h1>Kabar terbaru</h1>" + (K.map((x, i) => `<button class="not" data-buka="${esc(x[1].id)}" style="--n:${Math.min(i, 9)}"><span class="lencana" style="width:44px;height:44px;font-size:11px;line-height:1.15;text-align:center">${kata(x[1])}</span><span style="flex:1"><b>${esc(x[2])}</b><small>${esc(x[3])}</small></span><small style="text-align:right">${tgl(x[0]).replace(/ (?=\d\d:)/, "<br>")}</small></button>`).join("") || '<p class="k">Belum ada kabar.</p>'));
};

/* ---------- notifikasi HP ---------- */
const FN = SUPA + "/functions/v1/push", iOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
const terpasang = () => matchMedia("(display-mode:standalone)").matches || navigator.standalone === true, bisa = () => "serviceWorker" in navigator && "PushManager" in window && "Notification" in window;
let reg = null, sub = null, on = { xau: 1, fx: 1, swing: 1, intraday: 1, ...ambil("on", {}) };
const u8 = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
const kirim = (x) => fetch(FN, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(x) }).then(async (r) => { const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.galat || "gangguan"); return j; });
const daftarkan = () => { const j = sub.toJSON(); return kirim({ aksi: "langgan", endpoint: j.endpoint, p256dh: j.keys.p256dh, auth: j.keys.auth, bot: Object.keys(BOT).filter((b) => on[b]) }).then(() => simpan("sinkron", Date.now())); };
const izin = () => {
  const b = $("izB"), t = $("izT"); b.disabled = false; b.hidden = false; $("izOff").hidden = !sub; $("sak").innerHTML = Object.keys(BOT).map((k) => `<button class="saklar" role="switch" data-b="${k}" aria-checked="${!!on[k]}">${BOT[k][1]}${uji(k) ? "<em>Masa uji</em>" : ""}<u></u></button>`).join("");
  if (sub) { t.textContent = "Notifikasi aktif di HP ini."; b.textContent = "Kirim notifikasi uji"; }
  else if (!bisa()) { t.textContent = iOS && !terpasang() ? "Di iPhone, pasang dulu aplikasinya di layar utama, lalu buka dari ikonnya." : "Browser ini tidak mendukung notifikasi. Gunakan Chrome di Android atau Safari di iPhone."; b.textContent = "Lihat cara pasang"; }
  else if (Notification.permission === "denied") { t.textContent = "Notifikasi diblokir. Izinkan lewat pengaturan notifikasi HP atau browser, lalu buka lagi aplikasinya."; b.hidden = true; }
  else { t.textContent = "Dapatkan kabar saat sinyal baru, order terisi, SL digeser, dan hasil akhir."; b.textContent = "Nyalakan notifikasi"; }
  ajak();
};
let proses = null;                                                                      // satu pendaftaran dalam satu waktu, supaya HP tidak tercatat dua kali
const nyalakan = () => (proses ||= nyalakan1().finally(() => { proses = null; }));
const nyalakan1 = async () => {
  if (await Notification.requestPermission() !== "granted") { izin(); return; }
  reg = reg || (await navigator.serviceWorker.ready); const { publik } = await fetch(FN).then((r) => r.json());
  sub = (await reg.pushManager.getSubscription()) || await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: u8(publik) });
  try { await daftarkan(); } catch (e) { await sub.unsubscribe(); sub = null; throw e; }
  izin(); banner("Notifikasi menyala", "Coba kirim notifikasi uji dari menu Atur.");
};
$("izB").onclick = async () => {
  if (!sub && !bisa()) return $("pandu").scrollIntoView({ behavior: "smooth" });
  $("izB").disabled = true;
  try { if (sub) { await kirim({ aksi: "uji", endpoint: sub.endpoint }); $("izT").textContent = "Terkirim. Notifikasinya muncul sebentar lagi."; setTimeout(() => { $("izB").disabled = false; }, 10000); return; } await nyalakan(); }
  catch (e) { izin(); $("izT").textContent = /10 detik/.test(e.message) ? "Tunggu 10 detik, lalu coba lagi." : "Belum berhasil. Periksa internet Anda, lalu coba lagi."; }
};
$("izOff").onclick = async () => { const e = sub.endpoint; try { await sub.unsubscribe(); await kirim({ aksi: "lepas", endpoint: e }); } catch (x) { /* dibersihkan server saat kirim berikutnya */ } sub = null; izin(); };
$("sak").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; const k = b.dataset.b; on[k] = on[k] ? 0 : 1; b.setAttribute("aria-checked", !!on[k]); simpan("on", on); if (sub) daftarkan().catch(() => { on[k] = on[k] ? 0 : 1; b.setAttribute("aria-checked", !!on[k]); simpan("on", on); $("izT").textContent = "Perubahan belum tersimpan. Coba lagi."; }); };

/* ajakan di Beranda: pasang dulu, lalu nyalakan notifikasi */
let tawar = null; addEventListener("beforeinstallprompt", (e) => { e.preventDefault(); tawar = e; $("pasang").hidden = false; ajak(); }); addEventListener("appinstalled", () => { tawar = null; $("pasang").hidden = true; ajak(); });
const pasang = async () => { if (!tawar) { pergi("atur"); setTimeout(() => $("pandu").scrollIntoView({ behavior: diam ? "auto" : "smooth" }), 450); return; } const t = tawar; tawar = null; $("pasang").hidden = true; await t.prompt(); ajak(); };
const RESMI = "https://mytradepro.pages.dev/app/", LAMA = location.hostname.startsWith("beta-aplikasi.");   // alamat uji sudah pindah
const ajak = () => {
  if (LAMA) {
    $("ajak").hidden = false; $("ajNo").hidden = true; $("ajJ").textContent = "Aplikasi pindah alamat"; $("ajI").textContent = "Buka alamat resmi, pasang dari sana, lalu hapus ikon yang lama. Notifikasi di alamat ini akan dimatikan."; $("ajOk").textContent = "Buka alamat resmi";
    $("ajOk").onclick = async () => { if (sub) await $("izOff").onclick(); location.href = RESMI; }; return;
  }
  const p = !terpasang(), q = !sub && bisa() && Notification.permission !== "denied"; $("ajak").hidden = sub || Date.now() < ambil("nanti", 0) || !(p || q);
  $("ajJ").textContent = p ? "Pasang di layar utama" : "Nyalakan notifikasi"; $("ajI").textContent = p ? "Buka seperti aplikasi biasa, dan notifikasi sinyal bisa masuk." : "Supaya sinyal baru tidak terlewat."; $("ajOk").textContent = p ? "Pasang" : "Nyalakan";
  $("ajOk").onclick = p ? pasang : () => { pergi("atur"); nyalakan().catch(() => { izin(); $("izT").textContent = "Belum berhasil. Periksa internet Anda, lalu coba lagi."; }); };
};
$("ajNo").onclick = () => { simpan("nanti", Date.now() + 3 * 864e5); ajak(); }; $("pasang").onclick = pasang;
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.addEventListener("message", (e) => { const m = e.data || {}; if (m.kabar) { banner(m.kabar.j, m.kabar.i, m.kabar.id); segar(true); } if (m.buka) buka(m.buka); });
  navigator.serviceWorker.register("sw.js").then(() => navigator.serviceWorker.ready).then(async (r) => { reg = r; if (r.pushManager) sub = await r.pushManager.getSubscription(); if (sub && Notification.permission !== "granted") sub = null; if (sub && Date.now() - ambil("sinkron", 0) > 864e5) daftarkan().catch(() => {}); izin(); }).catch(() => izin());
}

/* ---------- widget: tombolnya hanya ada di aplikasi Android (dibuka dengan ?apk=1) ---------- */
const APK = (() => { try { if (/[?&]apk=1/.test(location.search)) sessionStorage.setItem("mtp-apk", 1); return !!sessionStorage.getItem("mtp-apk"); } catch (e) { return /[?&]apk=1/.test(location.search); } })();
const wid = () => {
  if (!APK) return; const L = ambil("pantau", []).slice(0, 6), s = encodeURIComponent(L.join(",")); $("wid").hidden = false; $("widW").hidden = true; $("widS").hidden = !L.length;
  $("widT").textContent = L.length ? `Berisi sinyal dan ${L.length} saham pantauan: ${L.map((x) => x.slice(3)).join(", ")}.` : "Berisi sinyal dan indeks pasar. Tambahkan saham pantauan di menu Saham untuk menampilkannya."; $("widL").textContent = "Tambah widget lebar";
  $("widL").href = "mytradepro://widget?u=lebar&s=" + s; $("widK").href = "mytradepro://widget?u=kecil&s=" + s; $("widS").href = "mytradepro://pantauan?s=" + s;
};

/* ---------- panduan pasang ---------- */
const hpS = (x) => `<svg viewBox="0 0 240 176" aria-hidden="true"><rect x="70" y="14" width="100" height="190" rx="16" fill="#fff"/><rect x="70" y="14" width="100" height="190" rx="16" fill="none" stroke="#161618" stroke-width="5"/>${x}</svg>`, kt = (x, y) => `<circle class="ketuk" cx="${x}" cy="${y}" r="7" fill="#bf3a2b"/>`;
const lg = (x, y, z) => ["#161618", "#8d8d93", "#8d8d93", "#161618"].map((c, i) => `<rect x="${x + (i % 2) * z}" y="${y + (i >> 1) * z}" width="${z - 2}" height="${z - 2}" rx="2" fill="${c}"/>`).join("");
const web = '<rect x="80" y="30" width="80" height="14" rx="7" fill="#dedcd5"/><rect x="80" y="52" width="80" height="44" rx="8" fill="#161618"/><rect x="80" y="102" width="80" height="26" rx="8" fill="#ececea"/>', ly = '<g fill="#dedcd5"><rect x="84" y="34" width="20" height="20" rx="6"/><rect x="110" y="34" width="20" height="20" rx="6"/><rect x="136" y="34" width="20" height="20" rx="6"/><rect x="84" y="62" width="20" height="20" rx="6"/></g>', buk = ly + '<g class="lompat">' + lg(110, 62, 10) + "</g>" + kt(120, 72);
const PD = [[["Buka halaman ini di Chrome.", hpS(web + kt(120, 37))], ['Tekan menu titik tiga, lalu "Tambahkan ke layar utama".', hpS(web + '<g fill="#161618"><circle cx="154" cy="33" r="1.8"/><circle cx="154" cy="38" r="1.8"/><circle cx="154" cy="43" r="1.8"/></g>' + kt(154, 38))], ["Buka dari ikonnya, lalu nyalakan notifikasi di menu Atur.", hpS(buk)]],
  [["Buka halaman ini di Safari.", hpS(web + kt(120, 37))], ['Tekan tombol Bagikan, lalu "Tambah ke Layar Utama".', hpS(web + '<path d="M120 158v-18m-6 6 6-6 6 6M112 150v12h16v-12" stroke="#161618" stroke-width="2.6" fill="none"/>' + kt(120, 150))], ["Buka dari ikonnya, lalu nyalakan notifikasi di menu Atur. Butuh iOS 16.4 ke atas.", hpS(buk)]]];
let hpI = iOS ? 1 : 0, lk = 0; const pd = () => { $("gmb").innerHTML = PD[hpI][lk][1]; $("lgk").textContent = `${lk + 1} dari 3. ${PD[hpI][lk][0]}`; $("lanjut").textContent = lk < 2 ? "Langkah berikutnya" : "Ulangi dari awal"; };
seg("segH", ["Android", "iPhone"], hpI, (i) => { hpI = i; lk = 0; pd(); }); $("lanjut").onclick = () => { lk = (lk + 1) % 3; pd(); }; pd(); if (terpasang() || APK) $("pandu").hidden = true;

/* ---------- mulai dan segarkan ---------- */
let sibuk = false; const jamD = () => (cap && cap !== "kosong" ? `Data sinyal terakhir ${tgl(det(cap))} WIB` : "");
const segar = async (paksa) => {
  if (sibuk) return; sibuk = true;
  try {
    const ada = await muat(paksa); $("segarK").textContent = jamD();
    if (ada || !siap) { siap = true; if (!jl) beranda(); if (hal === "sinyal") daf(); if (hal === "kinerja") kin(); }
  } catch (e) {
    if (!siap) { $("judul").textContent = "Sinyal belum bisa dimuat"; $("lanes").innerHTML = '<button class="utama" onclick="segar(true)" style="margin:14px 0">Coba lagi</button>'; $("ujung").hidden = $("putar").hidden = $("denyut").hidden = true; $("daftar").innerHTML = kosong("Belum terhubung", "Periksa internet Anda. Aplikasi mencoba lagi sendiri."); }
    else $("segarK").textContent = "Tidak terhubung. " + jamD();
  } finally { sibuk = false; }
};
pergi("beranda"); izin(); if (navigator.clearAppBadge) navigator.clearAppBadge().catch(() => {});
segar().then(() => { const q = new URLSearchParams(location.search).get("s"); if (q) { history.replaceState(null, "", location.pathname); buka(q); } });
setInterval(() => { if (!document.hidden) { segar(); if (siap) insight(); } }, 60000); document.addEventListener("visibilitychange", () => { if (!document.hidden) { segar(); if (navigator.clearAppBadge) navigator.clearAppBadge().catch(() => {}); } });
let lw = 0; const ro = new ResizeObserver(() => { const x = $("hp").clientWidth; if (x === lw) return; lw = x; if (CU) chart(); if (hal === "kinerja") kin(); }); ro.observe($("hp"));
