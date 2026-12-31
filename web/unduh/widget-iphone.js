// MyTradePro untuk iPhone. Tempel di aplikasi Scriptable, lalu tambahkan widget Scriptable di layar utama atau layar kunci.
// Isinya informasi, bukan ajakan membeli atau menjual.
const SITUS = "https://mytradepro.pages.dev";
const KODE = "";   // saham pantauan, paling banyak 6, misalnya "BBCA,BBRI,AAPL". Bisa juga diisi di Edit Widget, kolom Parameter

const kode = String(args.widgetParameter || KODE).trim(), uk = config.widgetFamily || "medium", kunci = uk.startsWith("accessory");
const w2 = (t, g) => Color.dynamic(new Color(t), new Color(g)), W = { kertas: w2("#FCFBF8", "#17191E"), ink: w2("#141416", "#EDECE7"), ink3: w2("#66666E", "#A5A7B0"), garis: w2("#DAD7CB", "#363B45"), naik: w2("#047857", "#4FC99B"), turun: w2("#C81E1E", "#F58F86") };

// data terakhir disimpan, supaya widget tetap berisi saat tidak ada internet
const muat = async () => {
  const fm = FileManager.local(), f = fm.joinPath(fm.cacheDirectory(), "mytradepro-widget.json");
  try {
    const r = new Request(`${SITUS}/api/widget?s=${encodeURIComponent(kode)}`); r.timeoutInterval = 10; const j = await r.loadJSON();
    if (!j || !j.judul) throw new Error("data tidak lengkap"); fm.writeString(f, JSON.stringify(j)); return j;
  } catch (e) { return fm.fileExists(f) ? JSON.parse(fm.readString(f)) : { judul: "Belum ada data", ket: "Periksa koneksi internet", jam: "", sinyal: [], pasar: [], saham: [] }; }
};
const teks = (s, t, font, warna, baris = 1) => { const x = s.addText(String(t)); x.font = font; if (!kunci) x.textColor = warna; x.lineLimit = baris; x.minimumScaleFactor = 0.7; return x; };
const nada = (n) => (n > 0 ? W.naik : n < 0 ? W.turun : W.ink3);
const jajar = (s) => { const b = s.addStack(); b.layoutHorizontally(); b.centerAlignContent(); return b; };

const kepala = (s, kiri, kanan) => {
  const b = jajar(s), l = b.addStack(); l.layoutVertically(); l.spacing = 1.5;
  for (const y of [0, 1]) { const g = l.addStack(); g.spacing = 1.5; for (const x of [0, 1]) { const k = g.addStack(); k.size = new Size(5, 5); k.backgroundColor = x === y ? W.ink : W.ink3; } }
  b.addSpacer(6); teks(b, kiri, Font.regularSystemFont(11), W.ink3); b.addSpacer(); if (kanan) teks(b, kanan, Font.regularSystemFont(10), W.ink3);
};
const sinyal = (s, j, n) => {
  teks(s, uk === "large" ? j.judul : j.judul.replace(", ", ",\n"), Font.boldSystemFont(uk === "large" ? 18 : 15), W.ink, 2); teks(s, j.ket, Font.regularSystemFont(11), W.ink3); s.addSpacer();
  j.sinyal.slice(0, n).forEach((x, i) => { if (i) s.addSpacer(4); const b = jajar(s); teks(b, x.k, Font.semiboldSystemFont(12), W.ink); b.addSpacer(5); teks(b, x.v, Font.regularSystemFont(11), W.ink3); b.addSpacer(); teks(b, x.r, x.w ? Font.semiboldSystemFont(12) : Font.regularSystemFont(11), nada(x.w)); });
};
const harga = (s, d, n) => d.slice(0, n).forEach((x, i) => {
  if (i) s.addSpacer(); const b = jajar(s); teks(b, x.k, Font.semiboldSystemFont(12), W.ink); b.addSpacer(); const v = b.addStack(); v.layoutVertically();
  for (const [t, f, c] of [[x.v, Font.regularSystemFont(12), W.ink], [x.r, Font.semiboldSystemFont(10), nada(x.w)]]) { const r = v.addStack(); r.addSpacer(); teks(r, t, f, c); }
});

const susun = (j) => {
  const w = new ListWidget(); w.url = `${SITUS}/app/`; w.refreshAfterDate = new Date(Date.now() + 15 * 60000);
  if (kunci) {
    w.addAccessoryWidgetBackground = uk === "accessoryCircular"; const [a] = j.sinyal;
    if (uk === "accessoryInline") teks(w, j.judul, Font.regularSystemFont(12));
    else if (uk === "accessoryCircular") { const t = teks(w, (j.judul.match(/^\d+/) || ["0"])[0], Font.boldSystemFont(20)); t.centerAlignText(); const k = teks(w, "sinyal", Font.regularSystemFont(9)); k.centerAlignText(); }
    else { teks(w, j.judul, Font.semiboldSystemFont(13)); teks(w, j.ket, Font.regularSystemFont(12)); if (a) teks(w, `${a.k} ${a.v} ${a.r}`, Font.regularSystemFont(12)); }
    return w;
  }
  w.backgroundColor = W.kertas; w.setPadding(14, 14, 14, 14); const p = j.saham && j.saham.length ? ["Pantauan", j.saham] : ["Pasar", j.pasar];
  if (uk === "small") { kepala(w, "Sinyal", j.jam); w.addSpacer(6); sinyal(w, j, 2); return w; }
  if (uk === "medium") {
    const b = w.addStack(), ki = b.addStack(); ki.layoutVertically(); b.addSpacer(12); const g = b.addStack(); g.size = new Size(1, 0); g.backgroundColor = W.garis; g.layoutVertically(); g.addSpacer(); b.addSpacer(12); const ka = b.addStack(); ka.layoutVertically();
    kepala(ki, "Sinyal", j.jam); ki.addSpacer(6); sinyal(ki, j, 2); teks(ka, p[0], Font.regularSystemFont(11), W.ink3); ka.addSpacer(8); harga(ka, p[1], 3); return w;
  }
  kepala(w, "Sinyal", j.jam); w.addSpacer(6); const s = w.addStack(); s.layoutVertically(); sinyal(s, j, 6); w.addSpacer(12);
  const g = w.addStack(); g.size = new Size(0, 1); g.backgroundColor = W.garis; g.addSpacer(); w.addSpacer(10); teks(w, p[0], Font.regularSystemFont(11), W.ink3); w.addSpacer(6); const h = w.addStack(); h.layoutVertically(); h.spacing = 3; harga(h, p[1], 4); return w;
};

const widget = susun(await muat());
if (config.runsInWidget) Script.setWidget(widget); else await widget.presentMedium();
Script.complete();
