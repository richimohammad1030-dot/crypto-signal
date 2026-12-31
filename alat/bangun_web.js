/* Langkah terakhir membangun situs (dipanggil web/build.sh, berjalan di Cloudflare Pages).
   1. Data ringkas supaya Beranda, pencarian, dan aplikasi HP tidak perlu memuat laporan 1.500 saham:
      data/ringkas.json (Beranda), data/cari.json (pencarian), data/hp-id.json dan data/hp-us.json (aplikasi).
   2. CSS, JS, dan data diberi nama berisi sidik isi (folder a/), sehingga boleh disimpan browser setahun dan otomatis berganti saat isinya berubah.
   Pakai: node alat/bangun_web.js _site */
"use strict";
const fs = require("fs"), path = require("path"), crypto = require("crypto"), S = process.argv[2] || "_site", baca = (f) => fs.readFileSync(path.join(S, f), "utf8");
globalThis.window = globalThis;
for (const f of ["data/saham-laporan.js", "data/saham-harga.js", "data/saham-model.js", "saham-inti.js"]) (0, eval)(baca(f));
const Q = MESIN_SAHAM(globalThis.SAHAM_HARGA, globalThis.SAHAM_LAPORAN), { D, DS, M, KM, KEL, I, LW, PT, TG, urut, lulus, kata, rp, f, per, roe, ok, pr, ro } = Q, st = Q.S;
const tulis = (n, x) => { const t = JSON.stringify(x); fs.writeFileSync(path.join(S, n), t); console.log(n, Math.round(t.length / 1024) + " KB"); };
const b2 = (v, n = 2) => (v == null || !isFinite(v) ? null : +v.toFixed(n));

/* ---- Beranda ---- */
const pasar = (p) => {                                                        // Beranda hanya rekap umum; rinciannya ada di halaman Saham
  const A = DS(p), H = A.filter((s) => s.ch != null), w = ((st.mdl = "wajar"), urut(p).filter((x) => x.o.v !== null));
  return { tgl: TG(p), n: A.length, arah: [H.filter((s) => s.ch > 0).length, H.filter((s) => s.ch === 0).length, H.filter((s) => s.ch < 0).length], lolos: w.filter((x) => x.o.v === 1).length, dinilai: w.length };
};
const buka = I.filter((o) => o.bt ? false : !LW[o.k] || Date.now() < Date.parse(LW[o.k] + "T23:59:00+07:00"));
tulis("data/ringkas.json", { pasar: PT, id: pasar("id"), us: pasar("us"), model: KM.length, ipo: { id: buka.filter((o) => !o.us).length, us: buka.filter((o) => o.us).length, dekat: buka.filter((o) => o.tg).slice(0, 2).map((o) => ({ id: "ipo-" + o.k.toLowerCase(), k: o.k, tg: o.tg })) } });
tulis("data/cari.json", D.map((s) => [s.id, s.k, s.n, s.us ? 1 : 0]));

/* ---- Kalender: jadwal tetap (saham/kalender.json) + IPO, dividen Indonesia, dan perkiraan laporan Amerika dari data yang sama dengan halaman Saham.
   Baris: [tanggal WIB, jenis, bursa, judul, keterangan, tautan, jam WIB]; laporan Amerika: {tanggal: [id, ...]} menurut nilai pasar ---- */
{
  const K = JSON.parse(fs.readFileSync(path.join(__dirname, "../saham/kalender.json"), "utf8")), out = [], hr = 864e5, awal = new Date(Date.now() + 252e5 - 7 * hr).toISOString().slice(0, 10);
  const wib = (tgl, jam) => { for (const z of ["-05:00", "-04:00"]) { const t = new Date(`${tgl}T${jam}:00${z}`); if (t.toLocaleTimeString("en-GB", { timeZone: "America/New_York", hour: "2-digit", minute: "2-digit" }) === jam) return new Date(+t + 252e5).toISOString().slice(0, 16).split("T"); } throw new Error("jam " + tgl); };
  const eko = (L, jam, judul, ket) => L.forEach((t) => { const [a, b] = wib(t, jam); out.push([a, "ekonomi", "us", judul, ket, "", b]); });
  eko(K.fomc, "14:00", "Keputusan suku bunga The Fed", "Sering menggerakkan saham, emas, dolar, dan kripto"); eko(K.cpi, "08:30", "Inflasi Amerika Serikat (CPI)", "Data inflasi bulan sebelumnya");
  eko(K.nfp, "08:30", "Data tenaga kerja Amerika Serikat", "Jumlah pekerjaan baru dan tingkat pengangguran"); eko(K.pce, "08:30", "Inflasi PCE Amerika Serikat", "Ukuran inflasi yang dipakai The Fed");
  K.rdg.forEach((t) => out.push([t, "ekonomi", "id", "Keputusan suku bunga Bank Indonesia", "Hari kedua Rapat Dewan Gubernur", "", ""]));
  { const L = new Set(K.libur_id.map((x) => x[0])); for (let b = 0; b < 12; b++) { let t = Date.UTC(2027, b, 1), s; while ([0, 6].includes(new Date(t).getUTCDay()) || L.has((s = new Date(t).toISOString().slice(0, 10)))) t += hr; out.push([new Date(t).toISOString().slice(0, 10), "ekonomi", "id", "Inflasi dan neraca perdagangan Indonesia", "Perkiraan: BPS biasanya merilisnya pada hari kerja pertama", "", ""]); } }
  K.lapor.forEach((x) => out.push([x[0], "laporan", "id", x[1], x[2], "", ""])); K.libur_id.forEach((x) => out.push([x[0], "libur", "id", "Bursa Indonesia libur", x[1], "", ""])); K.libur_us.forEach((x) => out.push([x[0], "libur", "us", /tutup lebih awal/.test(x[1]) ? "Bursa Amerika tutup lebih awal" : "Bursa Amerika libur", x[1].replace(/, tutup lebih awal/, ", tutup"), "", ""]));
  const BL = { Jan: 1, Feb: 2, Mar: 3, Apr: 4, Mei: 5, Jun: 6, Jul: 7, Agt: 8, Agu: 8, Ags: 8, Sep: 9, Okt: 10, Nov: 11, Des: 12 }, tg = (s) => { const m = /^(\d+) (\w{3})\w* (\d{4})$/.exec(s || ""); return m && BL[m[2]] ? `${m[3]}-${String(BL[m[2]]).padStart(2, "0")}-${m[1].padStart(2, "0")}` : ""; };
  for (const o of buka) if (o.tg) out.push([tg(o.tg), "ipo", o.us ? "us" : "id", `IPO ${o.k} mulai diperdagangkan`, o.n, "ipo-" + o.k.toLowerCase(), ""]);
  for (const s of DS("id")) for (const [ex, byr, rpn] of JSON.parse(baca(`data/saham/${s.k}.json`)).dv || []) { const a = tg(ex), b = tg(byr); if (a >= awal) out.push([a, "dividen", "id", `${s.k} ex-dividen ${rpn}`, `${s.n}. Pembeli mulai hari ini tidak mendapat dividen ini`, s.id, ""]); if (b >= awal) out.push([b, "dividen", "id", `${s.k} membayar dividen ${rpn}`, s.n, s.id, ""]); }
  const lapor = {}, pt = []; for (const s of [...DS("us")].sort((a, b) => b.mc - a.mc)) { const L = (JSON.parse(baca(`data/saham-as/${s.k}.json`)).lp || []).filter((x) => /^10-[KQ]$/.test(x[0])).map((x) => new Date(Date.parse(x[1]) + 364 * hr).toISOString().slice(0, 10)).filter((t) => t >= awal).sort(); if (L.length) { const i = pt.push([s.id, s.k, s.n]) - 1; L.forEach((t) => (lapor[t] = lapor[t] || []).push(i)); } }
  tulis("data/kalender.json", { ditinjau: K.ditinjau, a: out.filter((x) => x[0] >= awal).sort((a, b) => (a[0] + a[6] < b[0] + b[6] ? -1 : 1)), pt, lapor });
}

/* ---- aplikasi HP: [kode, nama, sektor, harga, perubahan, PER, PBV, ROE, dividen %, nilai wajar, model lolos, model dihitung, nilai pasar (miliar), tertinggi, terendah, laba 12 bulan terhadap tahun buku %] ---- */
for (const p of ["id", "us"]) {
  const A = [...DS(p)].sort((a, b) => b.mc - a.mc), sek = [...new Set(A.map((s) => s.sek))].sort();
  tulis(`data/hp-${p}.json`, { tgl: TG(p), sek, s: A.map((s) => { const l = lulus(s), w = M.wajar.x(s); return [s.k, s.n, sek.indexOf(s.sek), s.p, b2(s.ch), s.cat !== "beda" && s.e > 0 ? b2(per(s), 1) : null, s.b > 0 ? b2(s.p / s.b) : null, ok(s) ? b2(roe(s), 1) : null, b2((s.d / s.p) * 100, 1), w.n ? b2(w.n, s.us ? 2 : 0) : null, l[0], l[1], b2(s.mc * 1000, 0), s.hi || null, s.lo || null, s.e0 > 0 && s.cat !== "beda" ? b2((s.e / s.e0 - 1) * 100, 0) : null, w.v === null ? w.b : w.pk === 2 ? "modal bersihnya sangat kecil" : w.pk ? "labanya sedang jauh di atas biasanya" : null]; }) });
}

/* ---- kepala semua halaman: ikon, alamat resmi, dan pratinjau saat tautannya dibagikan; peta situs untuk mesin pencari ---- */
const ALAMAT = "https://mytradepro.pages.dev/", peta1 = [];
for (const h of fs.readdirSync(S).filter((x) => x.endsWith(".html"))) {
  const t = baca(h), jd = (/<title>([^<]*)<\/title>/.exec(t) || [])[1] || "MyTradePro", ds = (/<meta name="description" content="([^"]*)"/.exec(t) || [])[1] || "", u = ALAMAT + (h === "index.html" ? "" : h.replace(".html", "")), alih = /http-equiv="refresh"/.test(t), k404 = h === "404.html";
  if (!alih && !k404) peta1.push(u);
  const kp = `<link rel="icon" href="/ikon.svg" type="image/svg+xml"><link rel="icon" href="/ikon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/app/ikon-180.png">` + (alih || k404 ? '<meta name="robots" content="noindex">' : `<link rel="canonical" href="${u}"><meta property="og:type" content="website"><meta property="og:site_name" content="MyTradePro"><meta property="og:locale" content="id_ID"><meta property="og:title" content="${jd}"><meta property="og:description" content="${ds}"><meta property="og:url" content="${u}"><meta property="og:image" content="${ALAMAT}pratinjau.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="MyTradePro, riset saham dan sinyal trading di satu tempat"><meta name="twitter:card" content="summary_large_image">`);
  fs.writeFileSync(path.join(S, h), t.replace("</head>", kp + "\n</head>"));
}
fs.writeFileSync(path.join(S, "sitemap.xml"), `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${peta1.map((u) => `<url><loc>${u}</loc></url>`).join("")}</urlset>\n`);
fs.writeFileSync(path.join(S, "robots.txt"), `User-agent: *\nAllow: /\nSitemap: ${ALAMAT}sitemap.xml\n`);

/* ---- nama berkas dengan sidik isi ---- */
fs.mkdirSync(path.join(S, "a"), { recursive: true });
const peta = {}, cap = (n) => { if (peta[n]) return peta[n]; const isi = fs.readFileSync(path.join(S, n)), e = path.extname(n), h = crypto.createHash("sha256").update(isi).digest("hex").slice(0, 10); fs.writeFileSync(path.join(S, "a", `${path.basename(n, e)}.${h}${e}`), isi); return (peta[n] = `a/${path.basename(n, e)}.${h}${e}`); };
const ada = (n) => fs.existsSync(path.join(S, n));
for (const h of fs.readdirSync(S).filter((x) => x.endsWith(".html"))) {
  const t = baca(h), u = t.replace(/\b(src|href|data-json)="([\w./-]+\.(?:js|css|json))"/g, (m, a, n) => (ada(n) ? `${a}="${cap(n)}"` : m));
  if (u !== t) fs.writeFileSync(path.join(S, h), u);
}
/* versi simpanan aplikasi = sidik seluruh isi folder app/ */
const A = path.join(S, "app"), sd = crypto.createHash("sha256"); for (const f of fs.readdirSync(A).sort()) if (f !== "sw.js") sd.update(fs.readFileSync(path.join(A, f)));
fs.writeFileSync(path.join(A, "sw.js"), fs.readFileSync(path.join(A, "sw.js"), "utf8").replace("mtp-app-VERSI", "mtp-app-" + sd.digest("hex").slice(0, 10)));
console.log(Object.keys(peta).length, "berkas diberi nama tetap");
