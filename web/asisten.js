/* Asisten MyTradePro: tombol bantuan di pojok kanan bawah. Halaman yang memakainya mengisi window.ASISTEN = { konteks(tanya) -> {judul, teks}, saham() -> {kode, nama} | null }.
   Pertanyaan dikirim ke /api/tanya (functions/api/tanya.js). Percakapan hanya ada di layar dan hilang saat halaman ditutup. */
(() => {
"use strict";
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const SVG = (d, w = 20) => `<svg width="${w}" height="${w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const IK = { chat: SVG('<path d="M20 11.5a7.5 7.5 0 0 1-11 6.6L4 19.5l1.4-4.6A7.5 7.5 0 1 1 20 11.5Z"/><path d="M9 13.5v-2M12.5 13.5V9M16 13.5v-3"/>', 22), tutup: SVG('<path d="M6 6l12 12M18 6 6 18"/>'), gambar: SVG('<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="m4 16 4.5-4.5 3.5 3.5 2.5-2.5 5.5 5"/><circle cx="15.5" cy="9" r="1.3"/>'), kirim: SVG('<path d="M12 19V5M6 11l6-6 6 6"/>'), ulang: SVG('<path d="M4 12a8 8 0 1 0 2.6-5.9M4 4v4.5h4.5"/>', 18) };
/* pertanyaan istilah, atau tren dan volume milik laporan keuangan, bukan permintaan membaca chart */
const ISTILAH = /\b(apa itu|itu apa|apaan|arti\w*|berarti|maksud\w*|dimaksud|pengertian|definisi|istilah|beda\w*|perbedaan|cara (membaca|baca|kerja|menghitung|hitung)|fundamental)\b|(tren|trend|volume)\s+(laba|pendapatan|penjualan|dividen|utang|arus kas|margin|roe|kinerja|usaha|bisnis|produksi)/i;
const TEKNIKAL = /teknikal|technical|chart|grafik harga|support|suport|resist|\btren\b|trend|candle|\brsi\b|macd|moving average|\bma ?\d{2,3}\b|breakout|bollinger|volume|pola harga/i;

const gaya = document.createElement("style");
gaya.textContent = `
.as-buka{position:fixed;right:22px;bottom:22px;z-index:31;display:flex;align-items:center;gap:9px;min-height:50px;padding:0 19px 0 15px;border:0;border-radius:25px;background:var(--ink);color:var(--bg);font:600 15px/1 var(--teks);cursor:pointer;box-shadow:0 6px 22px rgba(0,0,0,.22)}
.as-buka:hover{opacity:.9}.as-buka[hidden]{display:none}
.as{position:fixed;right:22px;bottom:22px;z-index:60;width:400px;height:min(640px,calc(100dvh - 44px));display:flex;flex-direction:column;background:var(--sur);color:var(--ink);border:1px solid var(--garis);border-radius:12px;box-shadow:0 18px 50px rgba(0,0,0,.26);overflow:hidden;font:400 15px/1.55 var(--teks)}
.as[hidden]{display:none}
.as header{all:unset;display:flex;align-items:center;gap:4px;padding:11px 8px 11px 16px;border-bottom:1px solid var(--garis)}
.as header div{flex:1;min-width:0}.as header b{display:block;font:600 18px/1.25 var(--judul)}.as header small{display:block;font-size:13px;color:var(--ink3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.as .ik{width:44px;height:44px;flex:none;display:grid;place-items:center;border:0;border-radius:8px;background:none;color:var(--ink2);cursor:pointer;padding:0}.as .ik:hover{background:var(--isi)}.as .ik:disabled{opacity:.4;cursor:default}
.as-isi{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:16px;display:flex;flex-direction:column;gap:14px}
.as-isi p,.as-isi ul{margin:0 0 9px!important;font-size:15px!important;max-width:none!important;color:inherit!important}.as-isi ul{padding-left:19px}.as-isi li{margin:0 0 4px}.as-isi li.d{margin-left:17px;list-style:circle}.as-isi>div>:last-child{margin-bottom:0!important}
.as-p{align-self:flex-end;max-width:86%;background:var(--isi);border-radius:12px 12px 3px 12px;padding:9px 13px;overflow-wrap:anywhere}.as-p img{display:block;max-width:100%;max-height:170px;border-radius:6px;margin-bottom:7px}
.as-j{overflow-wrap:anywhere}.as-j.salah{border:1px solid var(--garis);border-radius:8px;padding:10px 13px;color:var(--ink2)}
.as-t{display:flex;flex-direction:column;gap:8px}.as-t button{text-align:left;min-height:44px;padding:9px 13px;border:1px solid var(--garis);border-radius:8px;background:none;color:var(--ink);font:500 15px/1.4 var(--teks);cursor:pointer}.as-t button:hover{background:var(--isi)}
.as-uk{margin-left:9px}.as-tg{display:inline-flex;gap:5px;align-items:center;color:var(--ink3)}.as-tg i{width:6px;height:6px;border-radius:50%;background:currentColor;animation:asd 1.1s infinite}.as-tg i:nth-child(2){animation-delay:.18s}.as-tg i:nth-child(3){animation-delay:.36s}@keyframes asd{0%,60%,100%{opacity:.25}30%{opacity:1}}
.as form{border-top:1px solid var(--garis);padding:10px 10px 8px}.as-br{display:flex;align-items:flex-end;gap:4px;border:1px solid var(--garis);border-radius:10px;background:var(--bg);padding:3px}.as-br:focus-within{border-color:var(--ink)}
.as textarea{flex:1;min-width:0;border:0;outline:0;resize:none;background:none;color:var(--ink);font:400 16px/1.45 var(--teks);padding:10px 4px;max-height:120px}.as textarea::placeholder{color:var(--ink3)}
.as .krm{background:var(--ink);color:var(--bg)}.as .krm:hover{background:var(--ink)}
.as-lam{display:flex;align-items:center;gap:10px;padding:0 2px 9px;font-size:13.5px;color:var(--ink2)}.as-lam[hidden]{display:none}.as-lam img{height:46px;max-width:90px;object-fit:cover;border-radius:5px;border:1px solid var(--garis)}.as-lam span{flex:1}
.as-ct{margin:7px 4px 0!important;font-size:12.5px!important;line-height:1.45!important;color:var(--ink3)!important;max-width:none!important}
.as.seret{outline:2px dashed var(--ink);outline-offset:-6px}
@media(max-width:899px){.as-buka{right:14px;bottom:calc(74px + env(safe-area-inset-bottom))}main{padding-bottom:70px}.as-buka.ringkas{width:50px;padding:0;justify-content:center}.as-buka.ringkas span{display:none}}
@media(max-width:600px){.as{inset:0;width:auto;height:100dvh;border:0;border-radius:0;padding-bottom:env(safe-area-inset-bottom)}}
@media(prefers-reduced-motion:reduce){.as-tg i{animation:none}}@media print{.as,.as-buka{display:none}}`;
document.head.append(gaya);

const buka = document.createElement("button");
buka.type = "button"; buka.className = "as-buka"; buka.innerHTML = IK.chat + "<span>Tanya saham</span>"; buka.setAttribute("aria-label", "Tanya saham"); addEventListener("scroll", () => buka.classList.toggle("ringkas", scrollY > 240), { passive: true }); buka.setAttribute("aria-haspopup", "dialog");
const P = document.createElement("section");
P.className = "as"; P.hidden = true; P.setAttribute("role", "dialog"); P.setAttribute("aria-label", "Asisten saham");
P.innerHTML = `<header><div><b>Asisten saham</b><small></small></div><button type="button" class="ik ul" aria-label="Mulai percakapan baru" title="Percakapan baru">${IK.ulang}</button><button type="button" class="ik tt" aria-label="Tutup asisten">${IK.tutup}</button></header>
<div class="as-isi" aria-live="polite"></div>
<form><div class="as-lam" hidden><img alt="Chart yang akan dikirim"><span>Chart siap dikirim</span><button type="button" class="ik hpg" aria-label="Hapus gambar">${IK.tutup}</button></div>
<div class="as-br"><button type="button" class="ik gb" aria-label="Unggah tangkapan layar chart" title="Unggah tangkapan layar chart">${IK.gambar}</button><textarea rows="1" maxlength="600" placeholder="Tulis pertanyaan" aria-label="Pertanyaan"></textarea><button class="ik krm" aria-label="Kirim">${IK.kirim}</button></div>
<input type="file" accept="image/*" hidden><p class="as-ct">Jawaban dibuat AI dan bisa keliru. Bukan saran membeli atau menjual. Jangan unggah gambar yang memuat saldo atau data pribadi.</p></form>`;
document.body.append(buka, P);
const q = (s) => P.querySelector(s), isi = q(".as-isi"), tx = q("textarea"), fl = q("input"), lam = q(".as-lam"), krm = q(".krm");
let gambar = "", mentah = null, lalu = [], sibuk = null, sejak = 0;

/* teks model -> HTML aman: paragraf, daftar, tebal */
const rapi = (t) => {
  const tb = (s) => esc(s).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/\*\*/g, "").replace(/(^|[\s(])\*(\S(?:[^*]*\S)?)\*(?=$|[\s).,;:])/g, "$1$2"), o = []; let L = [], G = [];
  const tuang = () => { if (L.length) { o.push(`<ul>${L.map((x) => `<li${x[0] ? ' class="d"' : ""}>${tb(x[1])}</li>`).join("")}</ul>`); L = []; } if (G.length) { o.push(`<p>${G.map(tb).join("<br>")}</p>`); G = []; } };
  for (const b of t.replace(/\r/g, "").split("\n")) {
    const l = b.match(/^(\s*)(?:[-*•]|\d+[.)])\s+(.*)/);
    if (l) { if (G.length) tuang(); L.push([l[1].length > 0 && L.length > 0, l[2]]); } else if (!b.trim()) tuang(); else { if (L.length) tuang(); G.push(b.replace(/^#+\s*/, "")); }
  }
  tuang(); return o.join("");
};
const bawah = (paksa) => { if (paksa || isi.scrollHeight - isi.scrollTop - isi.clientHeight < 130) isi.scrollTop = isi.scrollHeight; };
const balon = (k, html) => { const e = document.createElement("div"); e.className = k; e.innerHTML = html; isi.append(e); bawah(true); return e; };
const S = () => window.ASISTEN?.saham?.() || null;

function sambut() {
  const s = S(), n = s ? s.kode : "";
  isi.innerHTML = ""; q("header small").textContent = s ? `Membahas ${s.kode}, ${s.nama}` : "Fundamental dan pembacaan chart";
  balon("as-j", `<p>${s ? `Ada yang ingin Anda ketahui tentang ${esc(s.nama)}?` : "Sebutkan kode saham yang ingin dibahas, misalnya BBCA atau AAPL."}</p><p>Untuk analisis teknikal, unggah tangkapan layar chart saham tersebut.</p>`);
  const T = s ? [[`Jelaskan fundamental ${n}`], [`Apa risiko utama ${n}?`], [`Mengapa hasil tiap model berbeda untuk ${n}?`]] : [["Jelaskan fundamental BBCA"], ["Bandingkan BBRI dan BMRI"], ["Apa arti PER, PBV, dan ROE?"]];
  const e = balon("as-t", T.map((t) => `<button type="button">${esc(t[0])}</button>`).join("") + `<button type="button" data-g>Baca chart (unggah tangkapan layar)</button>`);
  e.onclick = (v) => { const b = v.target.closest("button"); if (!b) return; if ("g" in b.dataset) fl.click(); else tanya(b.textContent); };
  isi.scrollTop = 0; sejak = 0;
}
const pasang = (g) => { gambar = g; lam.hidden = !g; if (g) q(".as-lam img").src = g; else { fl.value = ""; mentah = null; } };

/* gambar dikecilkan di perangkat pengguna: sisi terpanjang 1400 piksel, JPG, di bawah 1 MB */
async function muat(f) {
  if (!f || !f.type.startsWith("image/")) return balon("as-j salah", "Berkas itu bukan gambar. Pilih tangkapan layar berformat JPG atau PNG.");
  try {
    const b = await createImageBitmap(f); mentah = b; let s = Math.min(1, 1400 / Math.max(b.width, b.height)), m = .88, u = "";
    for (let i = 0; i < 5; i++) { const c = document.createElement("canvas"); c.width = Math.round(b.width * s); c.height = Math.round(b.height * s); const k = c.getContext("2d"); k.fillStyle = "#fff"; k.fillRect(0, 0, c.width, c.height); k.drawImage(b, 0, 0, c.width, c.height); u = c.toDataURL("image/jpeg", m); if (u.length < 1e6) break; s *= .8; m -= .08; }
    pasang(u); if (!tx.value) tx.placeholder = "Tambahkan pertanyaan"; tx.focus();
  } catch (e) { balon("as-j salah", "Gambar tidak dapat dibuka. Coba simpan sebagai JPG atau PNG, lalu unggah lagi."); }
}

/* mengukur chart di perangkat pengguna: lilin dari piksel, angka sumbu dibaca AI, lalu dicocokkan. -> [kalimat hasil, kode saham pada gambar] */
async function ukur(g, b, sinyal, kabar) {
  let s = null, kd = "";
  try {
    kabar("Mengukur chart Anda");
    if (!window.BacaChart) await new Promise((a, z) => { const e = document.createElement("script"); e.src = "chart-baca.js"; e.onload = a; e.onerror = z; document.head.append(e); });
    let p = null; const m = fetch("/api/tanya", { method: "POST", signal: sinyal, headers: { "content-type": "application/json" }, body: JSON.stringify({ sumbu: true, gambar: g }) }).then((r) => r.json()).catch(() => null);
    if (b) { const q = Math.min(1, 2200 / b.width), c = document.createElement("canvas"); c.width = Math.round(b.width * q); c.height = Math.round(b.height * q); const x = c.getContext("2d", { willReadFrequently: true }); x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); x.drawImage(b, 0, 0, c.width, c.height); await new Promise((a) => setTimeout(a, 30)); p = window.BacaChart.piksel({ w: c.width, h: c.height, data: x.getImageData(0, 0, c.width, c.height).data }); }
    s = await m; if (!s || s.salah) return ["", ""]; const i = window.ASISTEN?.cari?.(s.kode); kd = i ? i.kode : "";
    if (!p || !s.chart) return [`Pengukuran chart tidak tersedia. Kode pada gambar: ${s.kode || "tidak terbaca"}, jangka waktu ${s.jangka || "tidak terbaca"}.`, kd];
    let r = window.BacaChart.hitung(p, s); if (r && i) for (const k of [1000, .001]) if (Math.abs(r.akhir * k / i.harga - 1) < .1) r = window.BacaChart.hitung(p, { ...s, harga: s.harga.map((v) => v * k) });
    window.ASISTEN_CHART = { s, r }; return [r ? window.BacaChart.uraikan(r, { kode: s.kode, jangka: s.jangka, id: i ? i.id : r.akhir >= 50 && Number.isInteger(s.harga[0]) && s.harga.every(Number.isInteger) && !i, harga: i?.harga }) : `Pengukuran chart tidak tersedia. Kode pada gambar: ${s.kode}, jangka waktu ${s.jangka}. Angka sumbu harga yang terbaca: ${s.harga.join(", ")}.`, kd];
  } catch (x) { if (x.name === "AbortError") throw x; return ["", kd]; }
}

/* jawaban dari kamus, ditambah angka saham yang sedang dibuka */
const jelas = (L) => { const s = S(), a = window.ASISTEN?.angka?.([...new Set(L.flatMap((x) => x.s))]) || ""; return L.map((x) => `**${x.n}**\n${x.t}`).join("\n\n") + (s && a ? `\n\n**Pada ${s.kode}**\n${a}` : ""); };
const istilahK = (t) => { const L = window.KAMUS ? KAMUS.sebut(t) : []; return L.length ? "\n\nArti istilah di situs ini: " + L.map((x) => `${x.n}: ${x.t}`).join(" ") : ""; };

async function tanya(t) {
  t = (t || "").trim(); if (sibuk || (!t && !gambar)) return;
  const g = gambar, bm = mentah; isi.querySelector(".as-t")?.remove();
  if (!g && TEKNIKAL.test(t) && !ISTILAH.test(t) && !lalu.some((x) => x.g)) {            // hemat jatah: chart memang wajib
    balon("as-p", esc(t)); tx.value = ""; tinggi();
    const e = balon("as-j", "<p>Untuk analisis teknikal, saya perlu melihat chart-nya. Unggah tangkapan layar dari aplikasi sekuritas atau TradingView, dengan harga di sumbu kanan dan jangka waktunya terlihat.</p>"), b = document.createElement("div"); b.className = "as-t"; b.innerHTML = `<button type="button">Unggah tangkapan layar chart</button>`; b.onclick = () => fl.click(); e.append(b); bawah(true); return;
  }
  const ist = !g && window.KAMUS ? KAMUS.cari(t) : [];
  if (ist.length) { balon("as-p", esc(t)); tx.value = ""; tinggi(); const h = jelas(ist); balon("as-j", rapi(h)); lalu.push({ p: t, j: h }); sejak++; bawah(true); return; }
  balon("as-p", (g ? `<img src="${g}" alt="Chart yang Anda kirim">` : "") + esc(t || "Analisis chart ini"));
  tx.value = ""; tinggi(); pasang(""); tx.placeholder = "Tulis pertanyaan";
  const e = balon("as-j", `<span class="as-tg" role="status" aria-label="Sedang menyusun jawaban"><i></i><i></i><i></i></span>`), n = ++sejak;
  sibuk = new AbortController(); krm.disabled = true; isi.setAttribute("aria-busy", "true"); const jam = setTimeout(() => sibuk?.abort(), 90000); let h = "", gagal = "", banding = false;
  try {
    let bc = "", kd = ""; if (g) { [bc, kd] = await ukur(g, bm, sibuk.signal, (x) => { const u = e.querySelector(".as-tg"); if (u) u.insertAdjacentHTML("afterend", `<small class="as-uk">${x}</small>`); }); }
    await window.ASISTEN?.siap?.(t + (kd ? " " + kd : ""));
    const k = window.ASISTEN?.konteks?.(t + (kd ? " " + kd : ""), kd) || { teks: "" }; banding = k.teks.includes("Perbandingan yang sudah dihitung");
    const r = await fetch("/api/tanya", { method: "POST", signal: sibuk.signal, headers: { "content-type": "application/json" }, body: JSON.stringify({ tanya: t, konteks: k.teks + istilahK(t) + (bc ? "\n\n" + bc : ""), gambar: g || undefined, lalu: lalu.slice(-3).map(({ p, j }) => ({ p, j })) }) });
    if (!r.ok || !(r.headers.get("content-type") || "").includes("event-stream")) { let j = {}; try { j = await r.json(); } catch (x) { /* bukan JSON */ } gagal = j.salah || "Asisten belum tersedia. Coba lagi nanti."; }
    else {
      const baca = r.body.getReader(), td = new TextDecoder(); let sisa = "", tunda = 0;
      for (;;) {
        const { done, value } = await baca.read(); if (done) break;
        sisa += td.decode(value, { stream: true }); const B = sisa.split("\n"); sisa = B.pop();
        for (const b of B) { if (!b.startsWith("data:")) continue; const d = b.slice(5).trim(); if (!d || d === "[DONE]") continue; try { const j = JSON.parse(d); h += j.choices?.[0]?.delta?.content ?? j.response ?? ""; } catch (x) { /* potongan rusak */ } }
        const w = performance.now(); if (h.trim() && w - tunda > 70) { tunda = w; if (n === sejak) { e.innerHTML = rapi(h); bawah(); } }
      }
      if (!h.trim()) gagal = "Jawaban kosong. Coba tulis pertanyaannya dengan cara lain.";
    }
  } catch (x) { gagal = h.trim() ? "" : x.name === "AbortError" ? "Jawaban terlalu lama. Coba lagi sebentar lagi." : "Tidak dapat terhubung. Periksa koneksi internet Anda, lalu coba lagi."; }
  /* AI kadang menolak pertanyaan istilah, atau jatahnya habis: penjelasan dari kamus dipakai sebagai gantinya */
  const kk = !g && window.KAMUS ? KAMUS.sebut(t) : [];
  if (kk.length && (gagal && !h.trim() && !/menit/.test(gagal) || h.length < 330 && /hanya (dapat|bisa|akan) (membantu|membahas|menjawab)|di luar (topik|cakupan|bahasan)/i.test(h))) { h = jelas(kk.slice(0, 2)); gagal = ""; }
  clearTimeout(jam); sibuk = null; krm.disabled = false; isi.removeAttribute("aria-busy"); if (n !== sejak) return;
  /* rangkuman penutup pada perbandingan saham sering tertukar tinggi rendahnya: dibuang, angkanya sudah ada di atasnya */
  if (banding && !gagal) { const p = h.trim().split(/\n\s*\n/), i = p.findIndex((x, n) => n > 1 && /^[\s#*]*(perbedaan utama|kesimpulan|singkatnya|secara (keseluruhan|ringkas|umum)|ringkasan)/i.test(x)); if (i > 0) h = p.slice(0, i).join("\n\n"); }
  if (gagal) { e.className = "as-j salah"; e.textContent = gagal; if (!tx.value) tx.value = t; if (g && !gambar) { pasang(g); mentah = bm; } tinggi(); }
  else { e.innerHTML = rapi(h); lalu.push({ p: (g ? "[mengirim gambar chart] " : "") + (t || "Analisis chart ini"), j: h, g: !!g }); }
  bawah();
}

const tinggi = () => { tx.style.height = "auto"; tx.style.height = Math.min(120, tx.scrollHeight) + "px"; };
let muatK = 0; const kamus = () => { if (muatK) return; muatK = 1; const e = document.createElement("script"); e.src = "kamus.js"; document.head.append(e); };
const tampil = (v) => { if (v) kamus(); P.hidden = !v; buka.hidden = v; if (v) { if (!lalu.length && !sibuk) sambut(); if (matchMedia("(min-width:601px)").matches) tx.focus(); } else buka.focus({ preventScroll: true }); };
buka.onclick = () => tampil(true); q(".tt").onclick = () => tampil(false);
q(".ul").onclick = () => { sibuk?.abort(); lalu = []; sejak++; pasang(""); sambut(); tx.focus(); };
q(".gb").onclick = () => fl.click(); q(".hpg").onclick = () => pasang(""); fl.onchange = () => { if (fl.files[0]) muat(fl.files[0]); };
q("form").onsubmit = (e) => { e.preventDefault(); tanya(tx.value); };
tx.oninput = tinggi; tx.onkeydown = (e) => { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); tanya(tx.value); } };
P.addEventListener("keydown", (e) => { if (e.key === "Escape") { e.stopPropagation(); tampil(false); } });
P.addEventListener("paste", (e) => { const f = [...(e.clipboardData?.files || [])].find((x) => x.type.startsWith("image/")); if (f) { e.preventDefault(); muat(f); } });
P.addEventListener("dragover", (e) => { e.preventDefault(); P.classList.add("seret"); }); P.addEventListener("dragleave", () => P.classList.remove("seret"));
P.addEventListener("drop", (e) => { e.preventDefault(); P.classList.remove("seret"); if (e.dataTransfer.files[0]) muat(e.dataTransfer.files[0]); });
addEventListener("hashchange", () => setTimeout(() => { const s = S(); if (!P.hidden && !lalu.length && !sibuk) sambut(); else q("header small").textContent = s ? `Membahas ${s.kode}, ${s.nama}` : "Fundamental dan pembacaan chart"; }));
})();
