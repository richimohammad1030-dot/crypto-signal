/* Langkah terakhir membangun situs (dipanggil web/build.sh, berjalan di Cloudflare Pages).
   1. Data ringkas supaya Beranda, pencarian, dan aplikasi HP tidak perlu memuat laporan 1.500 saham:
      data/ringkas.json (Beranda), data/cari.json (pencarian), data/hp-id.json dan data/hp-us.json (aplikasi).
   2. CSS, JS, dan data diberi nama berisi sidik isi (folder a/), sehingga boleh disimpan browser setahun dan otomatis berganti saat isinya berubah.
   Pakai: node alat/bangun_web.js _site */
"use strict";
const fs = require("fs"), path = require("path"), crypto = require("crypto"), S = process.argv[2] || "_site", baca = (f) => fs.readFileSync(path.join(S, f), "utf8");
globalThis.window = globalThis;
for (const f of ["data/saham-laporan.js", "data/saham-harga.js", "saham-inti.js"]) (0, eval)(baca(f));
const Q = MESIN_SAHAM(globalThis.SAHAM_HARGA, globalThis.SAHAM_LAPORAN), { D, DS, M, KM, KEL, I, LW, PT, TG, urut, lulus, kata, rp, f, per, roe, ok, pr, ro } = Q, st = Q.S;
const tulis = (n, x) => { const t = JSON.stringify(x); fs.writeFileSync(path.join(S, n), t); console.log(n, Math.round(t.length / 1024) + " KB"); };
const b2 = (v, n = 2) => (v == null || !isFinite(v) ? null : +v.toFixed(n));

/* ---- Beranda ---- */
const baris = (s) => [s.id, s.k, s.n, rp(s.p, s), b2(s.ch)];
const pasar = (p) => {
  const A = DS(p), H = A.filter((s) => s.ch != null), L = H.filter((s) => s.mc >= (p === "us" ? 0 : 2)), Z = [...L].sort((a, b) => b.ch - a.ch), sek = {};
  for (const s of H) { const x = (sek[s.sek] = sek[s.sek] || { v: 0, m: 0, n: 0 }); x.v += s.ch * s.mc; x.m += s.mc; x.n++; }
  return { tgl: TG(p), n: A.length, arah: [H.filter((s) => s.ch > 0).length, H.filter((s) => s.ch === 0).length, H.filter((s) => s.ch < 0).length],
    sektor: Object.entries(sek).map(([k, x]) => [k, b2(x.v / x.m), x.n]).sort((a, b) => b[1] - a[1]), naik: Z.slice(0, 9).map(baris), turun: Z.slice(-9).reverse().map(baris), besar: [...A].sort((a, b) => b.mc - a.mc).slice(0, 9).map(baris) };
};
const model = {};
for (const k of KM) {
  st.mdl = k; model[k] = {};
  for (const p of ["id", "us"]) model[k][p] = urut(p).filter((x) => x.o.v !== null).slice(0, 10).map(({ s, o }) => [...baris(s), o.a + (o.n ? ` (${o.b.split(" ")[0]})` : ""), kata(k, o), o.v, pr(s), ro(s), f((s.d / s.p) * 100, 1) + "%"]);
}
st.mdl = "wajar";
const buka = I.filter((o) => !LW[o.k] || Date.now() < Date.parse(LW[o.k] + "T23:59:00+07:00"));
tulis("data/ringkas.json", { pasar: PT, id: pasar("id"), us: pasar("us"), kel: KEL.map(([g, a]) => [g, a.map((k) => [k, M[k].n, M[k].q])]), model, ipo: buka.map((o) => ({ id: "ipo-" + o.k.toLowerCase(), k: o.k, n: o.n, s: o.s, h: o.h || null, us: !!o.us, tg: o.tg || "", bursa: o.bursa || (o.us ? "Amerika Serikat" : "BEI"), z: o.z[0] })) });
tulis("data/cari.json", D.map((s) => [s.id, s.k, s.n, s.us ? 1 : 0]));

/* ---- aplikasi HP: [kode, nama, sektor, harga, perubahan, PER, PBV, ROE, dividen %, nilai wajar, model lolos, model dihitung, nilai pasar (miliar), tertinggi, terendah, laba 12 bulan terhadap tahun buku %] ---- */
for (const p of ["id", "us"]) {
  const A = [...DS(p)].sort((a, b) => b.mc - a.mc), sek = [...new Set(A.map((s) => s.sek))].sort();
  tulis(`data/hp-${p}.json`, { tgl: TG(p), sek, s: A.map((s) => { const l = lulus(s), w = M.wajar.x(s); return [s.k, s.n, sek.indexOf(s.sek), s.p, b2(s.ch), s.cat !== "beda" && s.e > 0 ? b2(per(s), 1) : null, s.b > 0 ? b2(s.p / s.b) : null, ok(s) ? b2(roe(s), 1) : null, b2((s.d / s.p) * 100, 1), w.n ? b2(w.n, s.us ? 2 : 0) : null, l[0], l[1], b2(s.mc * 1000, 0), s.hi || null, s.lo || null, s.e0 > 0 && s.cat !== "beda" ? b2((s.e / s.e0 - 1) * 100, 0) : null]; }) });
}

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
