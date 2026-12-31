/* Bahan tambahan untuk model yang memerlukan rincian laporan (web/data/saham/*.json), diringkas menjadi satu berkas kecil saat situs dibangun.
   Pakai: node alat/bahan_model.js _site  -> _site/data/saham-model.js
   Tiap saham: [penjualan setahun, akrual ÷ aset, pertumbuhan aset, kejutan laba, bagian Altman Z tanpa nilai pasar, kewajiban, dividen + pembelian kembali saham]
   Uang dalam miliar rupiah atau juta dolar. null = tidak dapat dihitung. */
"use strict";
const HR = 864e5, bulat = (v, n) => (v == null || !isFinite(v) ? null : +v.toPrecision(n));
function hitung(s, j) {                                                              // s = {us, bank, sek, mc: nilai pasar (miliar rupiah atau juta dolar) pada harga acuan laporan, d: dividen per saham, lb: jumlah saham dalam satuan yang sama}
  const n = j.th.length, L = n - 1, Y = (k, i = L) => (j[k] ? j[k][i] ?? null : null), aset = Y("aset"), kw = j.kw || [];
  /* penjualan: AS empat kuartal terakhir, Indonesia dari harga terhadap penjualan di Makmur bila cocok dengan laporan tahunan */
  const k4 = kw.slice(-4), utuh = s.us && k4.length === 4 && k4.every((x) => x[2] != null) && (Date.parse(k4[3][0]) - Date.parse(k4[0][0])) / HR < 285, acu = (j.jl && j.jl.rev) || Y("rev"), pm = !s.us && j.rs && j.rs.ps ? s.mc / j.rs.ps : null;
  const jual = utuh ? k4.reduce((a, x) => a + x[2], 0) : pm && acu && pm / acu < 1.6 && pm / acu > 0.6 ? pm : Y("rev");
  const ak = Y("ni") != null && Y("ocf") != null && aset > 0 ? (Y("ni") - Y("ocf")) / aset : null, a0 = L > 0 && j.th[L] - j.th[L - 1] === 1 ? Y("aset", L - 1) : null, ag = aset > 0 && a0 > 0 ? aset / a0 - 1 : null;
  /* kejutan laba: laba kuartal terakhir dikurangi kuartal yang sama tahun lalu, dibagi simpangan baku selisih serupa pada kuartal-kuartal sebelumnya (paling sedikit empat) */
  const lalu = (i) => (s.us ? kw.findIndex((y) => Math.abs((Date.parse(kw[i][0]) - Date.parse(y[0])) / HR - 365) < 21) : kw.findIndex((y) => y[0] === kw[i][0].replace(/\d{4}$/, (t) => t - 1)));
  const S = kw.map((x, i) => { const p = lalu(i); return p < 0 || x[1] == null || kw[p][1] == null ? null : x[1] - kw[p][1]; }), akhir = S.length ? S[S.length - 1] : null, U = S.slice(0, -1).filter((v) => v !== null);
  let su = null; if (akhir !== null && U.length >= 4) { const r = U.reduce((a, b) => a + b, 0) / U.length, sd = Math.sqrt(U.reduce((a, b) => a + (b - r) ** 2, 0) / (U.length - 1)); if (sd > 0) su = Math.max(-20, Math.min(20, akhir / sd)); }
  const z = s.us && !s.bank && aset > 0 && Y("liab") > 0 && [Y("al"), Y("kl"), Y("rl"), Y("op"), Y("rev")].every((v) => v !== null) ? (1.2 * (Y("al") - Y("kl")) + 1.4 * Y("rl") + 3.3 * Y("op") + Y("rev")) / aset : null;
  const dv = Y("divb") ?? (s.d ? s.d * s.lb : 0), py = s.us ? Math.abs(dv) + Math.max(0, Y("beli") ?? 0) : null;
  return [jual > 0 ? bulat(jual, 4) : null, ak !== null && Math.abs(ak) <= 1 ? bulat(ak, 4) : null, bulat(ag, 4), bulat(su, 3), bulat(z, 4), z === null ? null : bulat(Y("liab"), 4), bulat(py, 4)];
}
function semua(LP, baca) {                                                          // baca(us, kode) -> isi berkas rincian, atau null
  const o = { id: {}, us: {} };
  for (const r of LP.id) { const j = baca(0, r[0]); if (j) o.id[r[0]] = hitung({ us: 0, bank: r[17], sek: r[2], mc: r[15] * 1000, d: r[7], lb: (r[15] * 1000) / r[4] }, j); }
  for (const r of LP.us) { const j = baca(1, r[0]); if (j) o.us[r[0]] = hitung({ us: 1, bank: r[16], sek: r[2], mc: r[14] * 1000, d: r[7], lb: (r[14] * 1000) / r[3] }, j); }
  return o;
}
module.exports = { hitung, semua };
if (require.main === module) {
  const fs = require("fs"), path = require("path"), S = path.join(process.argv[2] || "_site", "data"); globalThis.window = globalThis; (0, eval)(fs.readFileSync(path.join(S, "saham-laporan.js"), "utf8"));
  const o = semua(globalThis.SAHAM_LAPORAN, (us, k) => { try { return JSON.parse(fs.readFileSync(path.join(S, us ? "saham-as" : "saham", k + ".json"), "utf8")); } catch (e) { return null; } });
  const t = "window.SAHAM_MODEL=" + JSON.stringify(o) + ";"; fs.writeFileSync(path.join(S, "saham-model.js"), t); console.log("data/saham-model.js", Math.round(t.length / 1024) + " KB");
}
