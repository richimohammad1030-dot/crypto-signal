/* Kode bersama situs MyTradePro. Data: tabel bot_signals (Supabase) dan catatan hasil bot di GitHub, sama dengan aplikasi (web/app).
   Publik: tanpa nama strategi atau indikator. Semua teks dari luar lewat esc(). */
"use strict";
const SUPA = "https://nhbyarsjourxjxtigmrb.supabase.co", KUNCI = "sb_publishable_aHGGKQv3cCWOJVWjdeIGMQ_NlyjAxLR";
const RAW = "https://raw.githubusercontent.com/richimohammad1030-dot/crypto-signal/main/";
const BOT = { xau: "XAU/USD", fx: "Forex Major", swing: "Crypto Swing", intraday: "Crypto Intraday" }, URUT = Object.keys(BOT);
const uji = (b) => b === "xau" || b === "fx";
const TG = { xau: "https://t.me/callmyxau", fx: "https://t.me/callmyxau", swing: "https://t.me/callcoinbybot", intraday: "https://t.me/callcoinbybot" };

const $ = (i) => document.getElementById(i), diam = matchMedia("(prefers-reduced-motion:reduce)").matches, sm = (a) => a.reduce((x, y) => x + y, 0);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const n = (v, d = 0) => v.toLocaleString("id-ID", { minimumFractionDigits: d, maximumFractionDigits: d });
const R = (v, d = 1) => { const x = +v.toFixed(d); return (x > 0 ? "+" : x < 0 ? "−" : "") + n(Math.abs(x), d) + "R"; };
const wr = (v) => (v > 0.05 ? "naik" : v < -0.05 ? "turun" : ""), RH = (v, d) => `<span class="${wr(v)}">${R(v, d)}</span>`;
const wib = (t, o) => new Date(t * 1000).toLocaleString("id-ID", { timeZone: "Asia/Jakarta", ...o });
const jam = (t) => wib(t, { hour: "2-digit", minute: "2-digit" }).replace(".", ":"), hr = (t) => wib(t, { day: "numeric", month: "short" }), tgl = (t) => `${hr(t)} ${jam(t)}`;
const lama = (d) => (d < 3600 ? `${Math.max(1, Math.round(d / 60))} mnt` : d < 172800 ? `${Math.round(d / 3600)} jam` : `${Math.round(d / 86400)} hari`);
const simpan = (k, v) => { try { localStorage.setItem("mtp-" + k, JSON.stringify(v)); } catch (e) { /* penyimpanan mati */ } }, ambil = (k, a) => { try { return JSON.parse(localStorage.getItem("mtp-" + k)) ?? a; } catch (e) { return a; } };
const nama = (s) => (s === "XAUUSD" || s === "XAU" ? "XAU" : s.endsWith("USDT") ? s.slice(0, -4) : /^(?:EUR|GBP|USD|JPY|AUD|CAD|CHF|NZD){2}$/.test(s) ? s.slice(0, 3) + "/" + s.slice(3) : s);
const dgs = (b, sym, v) => { const a = Math.abs(v); return b === "fx" ? (sym.endsWith("JPY") ? 3 : 5) : a >= 20 ? 2 : a >= 2 ? 3 : a >= 0.05 ? 4 : a >= 0.0001 ? 6 : 8; };
const dg = (s) => dgs(s.b, s.sym, s.e), hrg = (s, v) => n(+v.toFixed(dg(s)), dg(s)), pct = (a, b, d = 2) => n(Math.abs(a / b - 1) * 100, d) + "%";
const JM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/></svg>', CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5 10 17.5 19.5 7"/></svg>';
const tanda = (s, x = "") => (s.st === "aktif" ? `<span class="st jalan ${x}"><i></i>Berjalan</span>` : s.st === "pending" ? `<span class="st tunggu ${x}">${JM}Menunggu</span>` : `<span class="st ${s.R > 0.05 ? "u" : s.R < -0.05 ? "r" : "n"} ${x}">${CK}Selesai${s.R == null ? "" : s.R > 0.05 ? ", untung" : s.R < -0.05 ? ", rugi" : ", impas"}</span>`);
const lbl = (b) => (uji(b) ? ' <span class="lbl">Masa uji</span>' : ""), arah = (d) => (d > 0 ? "Beli" : "Jual");

/* ---------- data ---------- */
const supa = (p) => fetch(`${SUPA}/rest/v1/${p}`, { headers: { apikey: KUNCI, Authorization: "Bearer " + KUNCI }, cache: "no-store" }).then((r) => { if (!r.ok) throw new Error("db " + r.status); return r.json(); });
const mentah = (f) => fetch(`${RAW}${f}?t=${Math.floor(Date.now() / 60000)}`, { cache: "no-store" }).then((r) => { if (!r.ok) throw new Error(f); return r.json(); });
const det = (t) => (t ? Date.parse(t) / 1000 : null), KOLOM = "id,bot,symbol,side,tf,entry,sl,tp,status,conviction,analisa,meta,created_at,updated_at,closed_at";
const jalan = (s) => s.st === "aktif" || s.st === "pending";
const bentuk = (x) => {
  const m = x.meta || {}, s = { id: x.id, b: x.bot, sym: x.symbol || "", k: nama(x.symbol || ""), side: x.side || "", st: x.status, tf: x.tf, e: +x.entry, sl: +x.sl, tp: x.tp == null ? null : +x.tp, kv: x.conviction, an: x.analisa || "", t: det(x.created_at), u: det(x.updated_at), z: det(x.closed_at),
    d: m.arah || (/^SELL/.test(x.side || "") ? -1 : 1), c: x.candles && x.candles.length ? x.candles : null, s0: +(m.sl0 ?? x.sl), w: +(m.w ?? 1) || 1, batal: m.batal ?? null, lewat: m.lewat ?? null, akh: m.berlaku ?? null, bagi: !!m.sebagian };
  s.R = !jalan(s) && m.R != null ? +m.R : null; return s;                              // R di sinyal berjalan = sisa transaksi sebelumnya
};
const sah = (s) => isFinite(s.e) && isFinite(s.sl) && s.e !== s.s0;
/* tanpa seluruh candle: hanya candle terakhir, dipakai Beranda supaya ringan */
const terbukaR = () => supa(`bot_signals?select=${KOLOM},akhir:candles->-1&status=in.(aktif,pending)&limit=60`).then((x) => x.map((s) => bentuk({ ...s, candles: s.akhir ? [s.akhir] : null })).filter(sah).sort((a, b) => (a.st === b.st ? b.t - a.t : a.st === "aktif" ? -1 : 1)));
const terbuka = () => supa(`bot_signals?select=${KOLOM},candles&status=in.(aktif,pending)&limit=60`).then((x) => x.map(bentuk).filter(sah).sort((a, b) => (a.st === b.st ? b.t - a.t : a.st === "aktif" ? -1 : 1)));
const akhir = (s) => (s.c ? s.c[s.c.length - 1][4] : s.e), sebagian = (s) => s.b === "swing" && s.tp != null;                          // Crypto Swing: target = +1R untuk 25% posisi, SL-nya bergeser
const r0 = (s) => (sebagian(s) ? Math.abs(s.tp - s.e) : Math.abs(s.e - s.s0)) || 1, rn = (s, p) => (s.d * (p - s.e)) / r0(s);
const Tg = (s) => s.tp ?? s.e + s.d * 3 * Math.abs(s.e - s.s0), pos = (s, p) => Math.max(0, Math.min(1, (p - s.sl) / (Tg(s) - s.sl))) * 100;
/* riwayat hasil: {b, k, sym, d, t0, t1, e, x, R}; kolom tiap berkas sama dengan catatan bot */
const HASIL = { xau: ["gold_state.json", 0], fx: ["fx_state.json", 0], swing: ["state.json", 0], intraday: ["intraday_state.json", 1] };
const hasil = () => Promise.all(URUT.map((b) => mentah(HASIL[b][0]).then((j) => (j.hist || []).map((h) => { const g = HASIL[b][1]; return { b, sym: h[0], k: nama(h[0]), d: h[1 + g], t0: h[2 + g], t1: h[3 + g], e: +h[4 + g], x: +h[5 + g], R: +h[6 + g] }; })))).then((L) => L.flat().filter((h) => h.t1 && isFinite(h.R)).sort((a, b) => a.t1 - b.t1));
const stat = (L) => {
  let q = 0, pk = 0, dd = 0, c = 0, cm = 0; const w = L.filter((h) => h.R > 0), l = L.filter((h) => h.R < 0), gp = sm(w.map((h) => h.R)), gl = -sm(l.map((h) => h.R));
  L.forEach((h) => { q += h.R; pk = Math.max(pk, q); dd = Math.max(dd, pk - q); c = h.R < 0 ? c + 1 : 0; cm = Math.max(cm, c); });
  const lm = L.map((h) => h.t1 - h.t0).filter((x) => x > 0).sort((a, b) => a - b);
  return { n: L.length, w: w.length, wr: L.length ? w.length / L.length : null, pf: gl ? gp / gl : null, tot: q, dd, cm, aw: w.length ? gp / w.length : null, al: l.length ? -gl / l.length : null, rt: L.length ? q / L.length : null, lm: lm.length ? lm[lm.length >> 1] : null };
};
const pfT = (s) => (s.pf == null ? "–" : n(s.pf, 2)), wrT = (s) => (s.wr == null ? "–" : n(s.wr * 100) + "%");

/* ---------- jadwal bot (WIB), sama dengan aplikasi dan libur.py ---------- */
const paskah = (y) => { const f = Math.floor, a = y % 19, b = f(y / 100), c = y % 100, d = f(b / 4), e = b % 4, g = f((b - f((b + 8) / 25) + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = f(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = f((a + 11 * h + 22 * l) / 451), q = h + l - 7 * m + 114; return Date.UTC(y, f(q / 31) - 1, (q % 31) + 1); };
const HR = 864e5, Q15 = 9e5, liburB = (b, t) => { const x = new Date(t), g = x.getUTCDay(), m = x.getUTCMonth() + 1, d = x.getUTCDate(); if (g === 0 || g === 6 || (m === 12 && d === 25) || (m === 1 && d === 1)) return true; return b === "fx" ? g === 1 : t === paskah(x.getUTCFullYear()) - 2 * HR || (m === 12 && d === 24 && g === 5) || (m === 12 && d === 26 && g === 1) || (m === 1 && d === 2 && g === 1); };
const bukaL = (b, t) => { while (liburB(b, t)) t += HR; return t; };
const jadwal = (b, k) => {
  const d = Math.floor(k / HR) * HR, hari = (t) => { const q = Math.round((t - d) / HR); return q === 1 ? (k - d < 612e5 ? "besok" : "hari ini") : wib(t / 1e3, { weekday: "long" }); };
  if (b === "xau") { const t = bukaL("xau", d + HR); return [t, `Sinyal utama ${hari(t)} 07:00`]; }
  if (b === "fx") { if (!liburB("fx", d) && k - d < 504e5) return [(Math.floor(k / Q15) + 1) * Q15, "Dicek tiap 15 menit sampai 21:00"]; const t = bukaL("fx", d + HR); return [t, `Dipantau lagi ${hari(t)} 07:00`]; }
  if (b === "swing") { const t = (Math.floor(k / 144e5) + 1) * 144e5; return [t, `Dicek tiap 4 jam, berikutnya ${jam(t / 1e3)}`]; }
  return [(Math.floor(k / Q15) + 1) * Q15, "Dicek tiap 15 menit, sinyal utama 07:00"];
};
const mundur = (ms) => { const d = Math.max(0, Math.floor(ms / 1e3)), h = Math.floor(d / 3600), q = (v) => String(v).padStart(2, "0"); return h >= 48 ? `${Math.floor(h / 24)} hari ${h % 24} jam` : `${h ? h + ":" : ""}${q(Math.floor(d / 60) % 60)}:${q(d % 60)}`; };

/* ---------- komponen ---------- */
const jalur = (s) => {                                                                  // stop loss di kiri, target di kanan, titik = harga terakhir
  const p = akhir(s), a = pos(s, s.e), z = pos(s, p), t = s.st === "pending";
  return `<div class="jl${t ? " tunggu" : ""}" role="img" aria-label="Harga ${hrg(s, p)}, antara stop loss ${hrg(s, s.sl)} dan target ${s.tp == null ? "belum ditentukan" : hrg(s, s.tp)}"><i data-l="${Math.min(a, z)}" data-w="${Math.abs(z - a)}" style="left:${a}%;width:0;background:var(--${t ? "garis" : z >= a ? "untung" : "rugi"})"></i><u style="left:${a}%"></u><b data-l="${z}" style="left:${a}%"></b></div>`;
};
const gerak = (el) => requestAnimationFrame(() => requestAnimationFrame(() => el.querySelectorAll(".jl [data-l]").forEach((x) => { x.style.left = x.dataset.l + "%"; if (x.dataset.w) x.style.width = x.dataset.w + "%"; })));
const seg = (el, d, i, f) => { el.className = "seg"; el.innerHTML = d.map(([k, t]) => `<button data-k="${k}" aria-pressed="${k === i}">${t}</button>`).join(""); el.onclick = (e) => { const b = e.target.closest("button"); if (!b) return; [...el.children].forEach((x) => x.setAttribute("aria-pressed", x === b)); f(b.dataset.k); }; };
const percik = (L, W = 120, Q = 34) => { let q = 0; const v = [0, ...L.map((h) => (q += h.R))], a = Math.min(...v), b = Math.max(...v), y = (x) => 2 + ((b - x) / (b - a || 1)) * (Q - 4); return `<svg width="${W}" height="${Q}" viewBox="0 0 ${W} ${Q}" aria-hidden="true"><path d="M0 ${y(0)}H${W}" stroke="var(--garis)"/><path d="M${v.map((x, i) => `${((i / (v.length - 1 || 1)) * W).toFixed(1)} ${y(x).toFixed(1)}`).join("L")}" fill="none" stroke="var(--ink)" stroke-width="1.6" stroke-linejoin="round"/></svg>`; };
/* kurva hasil kumulatif; geser untuk melihat tiap transaksi */
const kurva = (el, L, Q = 250) => {
  if (!L.length) { el.innerHTML = '<p class="kosong">Belum ada transaksi selesai di pilihan ini.</p>'; return; }
  let q = 0; const v = L.map((h) => (q += h.R)), W = Math.max(280, el.clientWidth - 36), kn = 46, A = Math.min(0, ...v), B = Math.max(0, ...v), j = B - A || 1, a = A - j * 0.06, b = B + j * 0.06;
  const X = (i) => ((i + 1) / L.length) * (W - kn), Y = (x) => 8 + ((b - x) / (b - a)) * (Q - 34), lk = [1, 2, 5, 10, 20, 50, 100].find((x) => j / x <= (Q < 140 ? 3 : 5)) || 200, gr = []; for (let x = Math.ceil(a / lk) * lk; x <= b; x += lk) gr.push(x);
  const P = `M0 ${Y(0).toFixed(1)}L` + v.map((x, i) => `${X(i).toFixed(1)} ${Y(x).toFixed(1)}`).join("L"), tk = []; let lx = -90; L.forEach((h, i) => { const m = hr(h.t1); if (X(i) - lx > 92 && X(i) < W - kn - 20) { tk.push([X(i), m]); lx = X(i); } });
  el.innerHTML = `<p class="tip" aria-live="off"></p><svg viewBox="0 0 ${W} ${Q}" height="${Q}" role="img" aria-label="Kurva hasil kumulatif, akhir ${R(q)}">${gr.map((x) => `<path d="M0 ${Y(x)}H${W - kn}" stroke="var(--garis)" ${x ? "" : 'stroke-width="1.6"'}/><text x="${W}" y="${Y(x) + 4}" text-anchor="end">${R(x, 0).replace("R", "")}R</text>`).join("")}${tk.map(([x, t]) => `<text x="${x}" y="${Q - 4}" text-anchor="middle">${t}</text>`).join("")}<path d="${P}L${X(L.length - 1)} ${Y(0)}Z" fill="var(--ink)" opacity=".06"/><path class="tarik" pathLength="1" d="${P}" fill="none" stroke="var(--ink)" stroke-width="2" stroke-linejoin="round"/><g style="display:none"><path stroke="var(--ink3)" stroke-dasharray="3 3"/><circle r="5" fill="var(--ink)" stroke="var(--sur)" stroke-width="2"/></g></svg>`;
  const tip = el.firstChild, sv = el.lastChild, g = sv.lastChild, awal = () => { g.style.display = "none"; tip.innerHTML = `<b>${R(q)}</b> dari ${L.length} transaksi, ${hr(L[0].t1)} sampai ${hr(L[L.length - 1].t1)}`; }; awal();
  sv.onpointermove = sv.onpointerdown = (e) => { const r = sv.getBoundingClientRect(), i = Math.max(0, Math.min(L.length - 1, Math.round((((e.clientX - r.left) / r.width) * W) / (W - kn) * L.length) - 1)), h = L[i]; g.style.display = ""; g.firstChild.setAttribute("d", `M${X(i)} 8V${Q - 26}`); g.lastChild.setAttribute("cx", X(i)); g.lastChild.setAttribute("cy", Y(v[i])); tip.innerHTML = `<b>${R(v[i])}</b> setelah ${esc(h.k)} ${RH(h.R, 2)}, ${BOT[h.b]}, ${tgl(h.t1)}`; };
  sv.onpointerleave = awal;
};
const gagal = (e) => { console.error(e); const g = $("galat"); if (g) g.hidden = false; };
const ulang = (f, d = 60000) => { f(); setInterval(() => { if (!document.hidden) f(); }, d); };

/* ---------- kerangka ---------- */
const HAL = [["index.html", "beranda", "Beranda", '<path d="M3 11.5 12 4l9 7.5M5.5 10v10h13V10"/>'], ["saham.html", "saham", "Saham", '<path d="M4 20h16M7 16v-4M12 16V6M17 16v-7"/><path d="M5.5 12h3M10.5 6h3M15.5 9h3"/>'], ["sinyal.html", "sinyal", "Sinyal", '<path d="M3 16l5-6 4 3 5-8 4 5M3 21h18"/>'], ["kinerja.html", "kinerja", "Kinerja", '<path d="M5 20v-8M12 20V4M19 20v-5"/>'], ["sistem.html", "sistem", "Tentang", '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5M12 8v.1"/>']];
const ikon = (p) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const KACA = '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>';
const kerangka = () => {
  const ak = document.body.dataset.hal, tt = (x, i) => `<a href="${x[0]}"${x[1] === (document.body.dataset.menu || ak) ? ' aria-current="page"' : ""}>${i ? ikon(x[3]) : ""}${x[2]}</a>`;
  document.body.insertAdjacentHTML("afterbegin", `<header class="atas"><div><a class="merek" href="index.html"><i><b></b><b></b><b></b><b></b></i>MyTradePro</a><nav class="nav" aria-label="Menu utama">${HAL.map((x) => tt(x)).join("")}</nav><div class="ujung"><small class="segar" id="segar"></small><button class="crt" id="crt" aria-label="Cari saham atau halaman">${ikon(KACA)}<span>Cari</span><kbd>/</kbd></button>
<details class="menu" id="tg"><summary class="btn">Telegram</summary><div><a href="${TG.xau}" target="_blank" rel="noopener">@callmyxau<small>Sinyal emas dan forex</small></a><a href="${TG.swing}" target="_blank" rel="noopener">@callcoinbybot<small>Sinyal crypto swing dan intraday</small></a></div></details><button class="ikon" id="tema"></button></div></div></header>`);
  document.body.insertAdjacentHTML("beforeend", `<footer class="kaki"><p>Informasi dan edukasi, bukan ajakan membeli atau menjual. Trading dan investasi berisiko, dan hasil masa lalu tidak menjamin hasil berikutnya.</p><nav aria-label="Tautan lain"><a href="sistem.html#sumber">Sumber data</a><a href="sistem.html#pembaruan">Pembaruan</a><a href="privasi.html">Privasi dan ketentuan</a><a href="sistem.html#aplikasi">Aplikasi HP</a><a href="jurnal.html">Jurnal akun (segera)</a><a href="${TG.xau}" target="_blank" rel="noopener">@callmyxau</a><a href="${TG.swing}" target="_blank" rel="noopener">@callcoinbybot</a></nav></footer><nav class="bawah" aria-label="Menu utama">${HAL.map((x) => tt(x, 1)).join("")}</nav>`);
  const D = document.documentElement, g = () => { const m = D.dataset.theme === "gelap"; document.querySelector('meta[name="theme-color"]')?.setAttribute("content", m ? "#111318" : "#F6F5F0"); $("tema").innerHTML = ikon(m ? '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>' : '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5z"/>'); $("tema").setAttribute("aria-label", m ? "Ganti ke tema terang" : "Ganti ke tema gelap"); }; g();
  $("tema").onclick = () => { D.dataset.theme = D.dataset.theme === "gelap" ? "terang" : "gelap"; try { localStorage.setItem("tema", D.dataset.theme); } catch (e) { /* penyimpanan mati */ } g(); document.dispatchEvent(new Event("tema")); };
  document.addEventListener("click", (e) => { if (!$("tg").contains(e.target)) $("tg").open = false; if (e.target.closest("[data-cari], #crt")) cariBuka(); });
  addEventListener("keydown", (e) => { if (e.key === "/" && !e.ctrlKey && !e.metaKey && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || "")) { e.preventDefault(); cariBuka(); } });
  // halaman lain disiapkan browser saat kursor mendekati tautannya, sehingga terasa langsung terbuka
  if (HTMLScriptElement.supports?.("speculationrules")) { const x = document.createElement("script"); x.type = "speculationrules"; x.textContent = JSON.stringify({ prefetch: [{ where: { selector_matches: ".nav a, .bawah a" }, eagerness: "moderate" }] }); document.head.append(x); }
};
/* pencarian: 1.500 saham dan halaman situs; daftarnya baru dimuat saat pertama kali dibuka */
const TUJU = [["index.html", "Beranda", "Ringkasan pasar, sinyal, dan hasil"], ["saham.html", "Saham", "Peta pasar, peringkat model, dan IPO"], ["saham.html#semua-saham", "Semua saham Indonesia", "Urutkan dan saring"], ["saham.html#semua-saham-as", "Semua saham Amerika Serikat", "Urutkan dan saring"], ["saham.html#ipo", "IPO Indonesia", "Calon emiten di Bursa Efek Indonesia"], ["saham.html#ipo-as", "IPO Amerika Serikat", "Calon emiten di NYSE dan Nasdaq"], ["saham.html#pantauan", "Saham pantauan", "Daftar saham yang Anda ikuti"], ["saham.html#banding", "Bandingkan saham", "Dua sampai empat saham berdampingan"], ["kalender.html", "Kalender saham", "Dividen, laporan, IPO, data ekonomi, libur bursa"], ["kalender.html#forex", "Kalender forex", "Suku bunga, inflasi, dan tenaga kerja delapan mata uang"], ["kalender.html#kripto", "Kalender kripto", "Data ekonomi, jatuh tempo opsi, pembaruan jaringan"], ["sinyal.html", "Sinyal", "Emas, forex, dan kripto"], ["kinerja.html", "Kinerja", "Rekam jejak seluruh transaksi"], ["sistem.html", "Tentang", "Tujuan, sumber data, dan cara pakai"], ["sistem.html#pembaruan", "Pembaruan", "Catatan perubahan"], ["privasi.html", "Privasi dan ketentuan", "Data yang dipakai dan batasannya"], ["app/", "Aplikasi HP", "Pasang di Android dan iPhone"]];
/* saham pantauan: disimpan di perangkat, dipakai bersama aplikasi HP (alamat situsnya sama). Isi: "id:BBCA", "us:AAPL" */
/* baris tab digeser sampai tab yang aktif terlihat, tanpa menggulir halaman */
const tabTampak = (el) => { const a = el && el.querySelector("[aria-current]"); if (a) el.scrollLeft = Math.max(0, a.offsetLeft - el.offsetLeft - (el.clientWidth - a.offsetWidth) / 2); };
const BINTANG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true"><path d="m12 3.6 2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8L3.6 9.7l5.8-.8z"/></svg>';
const pantau = () => ambil("pantau", []), ubahPantau = (id) => { const L = pantau(), a = L.includes(id); simpan("pantau", a ? L.filter((x) => x !== id) : [...L, id]); return !a; };
let cariD = null, cariL = null;
const keSaham = (id) => (document.body.dataset.hal === "saham" ? "#" + id : "saham.html#" + id);
const cariBuka = () => {
  if (!cariD) {
    cariD = document.createElement("dialog"); cariD.className = "crd"; cariD.setAttribute("aria-label", "Pencarian");
    cariD.innerHTML = '<form><input type="search" placeholder="Kode atau nama saham" aria-label="Kode atau nama saham" autocomplete="off" role="combobox" aria-expanded="true" aria-controls="crl"><button type="button">Tutup</button></form><div role="listbox" id="crl"></div>'; document.body.append(cariD);
    const [fo, ls] = cariD.children, x = fo.firstChild; let P = 0;
    const isi = () => {
      const q = x.value.trim().toLowerCase(), S = (cariL || []).map((s) => { const k = s[1].toLowerCase(), m = s[2].toLowerCase(); return [k === q ? 4 : k.startsWith(q) ? 3 : m.startsWith(q) ? 2 : (" " + m).includes(" " + q) ? 1 : 0, s]; }), H = q ? S.filter((s) => s[0]).sort((a, b) => b[0] - a[0]).slice(0, 8) : [], T = TUJU.filter((t) => !q || (t[1] + " " + t[2]).toLowerCase().includes(q));
      ls.innerHTML = H.map(([, s]) => `<a role="option" href="${keSaham(s[0])}"><b>${esc(s[1])}</b><span>${esc(s[2])}</span><small>${s[3] ? "Amerika Serikat" : "Indonesia"}</small></a>`).join("") + T.slice(0, q ? 4 : 10).map((t) => `<a role="option" href="${t[0]}" style="grid-template-columns:auto minmax(0,1fr)"><b>${t[1]}</b><small>${t[2]}</small></a>`).join("") || `<p>${cariL ? "Tidak ada yang cocok. Coba kode lain, misalnya BBCA atau AAPL." : "Memuat daftar saham…"}</p>`;
      P = 0; tandaiC();
    };
    const tandaiC = () => [...ls.querySelectorAll("a")].forEach((a, i) => { a.setAttribute("aria-selected", i === P); if (i === P) a.scrollIntoView({ block: "nearest" }); });
    x.oninput = isi; fo.lastChild.onclick = () => cariD.close(); cariD.onclick = (e) => { if (e.target === cariD || e.target.closest("a")) cariD.close(); };
    x.onkeydown = (e) => { const n1 = ls.querySelectorAll("a").length; if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); P = (P + (e.key === "ArrowDown" ? 1 : -1) + n1) % (n1 || 1); tandaiC(); } }; fo.onsubmit = (e) => { e.preventDefault(); ls.querySelectorAll("a")[P]?.click(); };
    fetch(document.querySelector('meta[name="data-cari"]')?.content || "data/cari.json").then((r) => r.json()).then((j) => { cariL = j; isi(); }).catch(() => { cariL = []; isi(); }); cariD.isi = isi;
  }
  cariD.firstChild.reset(); cariD.isi(); cariD.showModal();
};
const segar = (t, k = "Diperbarui") => { $("segar").textContent = `${k} ${tgl(t)} WIB`; };
document.addEventListener("DOMContentLoaded", kerangka);
