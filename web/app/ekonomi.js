/* Kalender interaktif MyTradePro, dipakai bersama oleh aplikasi (tab Kalender) dan situs (kalender.html).
   Data: /data/hp-ekonomi.json (alat/kalender_ekonomi.py), /data/hp-kalender.json (alat/bangun_web.js), dan /api/rilis untuk hasil yang baru keluar.
   Arah bullish/bearish: hasil dibandingkan perkiraan, dikali arah tiap jenis data. Angka ketepatannya dari riset/kalender_arah/hasil.txt. */
"use strict";
const EKO = (() => {
  const UJI = { 3: [25, 38], 2: [46, 91], 1: [52, 105] };                                     // benar dan jumlah rilis, satu jam, Okt-Des 2026
  const HR = ["Minggu", "Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"], BL = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"];
  const DM = ["", "rendah", "sedang", "tinggi"], MU = "USD EUR GBP JPY AUD CAD NZD CHF".split(" "), NMU = { USD: "dolar AS", EUR: "euro", GBP: "pound", JPY: "yen", AUD: "dolar Australia", CAD: "dolar Kanada", NZD: "dolar Selandia Baru", CHF: "franc Swiss" };
  const KEL = [["", "Semua jenis"], ["bunga", "Suku bunga"], ["inflasi", "Inflasi"], ["kerja", "Tenaga kerja"], ["tumbuh", "Pertumbuhan dan bisnis"], ["belanja", "Konsumen dan ritel"], ["dagang", "Perdagangan"], ["rumah", "Perumahan"], ["energi", "Energi"], ["pidato", "Pidato dan pertemuan"], ["libur", "Libur"]];
  const KELK = [["", "Semua jenis"], ["bunga", "Suku bunga"], ["inflasi", "Inflasi"], ["kerja", "Tenaga kerja"], ["tumbuh", "Pertumbuhan dan bisnis"], ["belanja", "Konsumen dan ritel"], ["opsi", "Jatuh tempo opsi"], ["jaringan", "Pembaruan jaringan"]];
  const KELS = [["", "Semua jenis"], ["ekonomi", "Data ekonomi"], ["dividen", "Dividen"], ["laporan", "Laporan keuangan"], ["ipo", "IPO"], ["libur", "Libur bursa"]];
  const PAIR = { USD: [["EUR/USD", -1], ["GBP/USD", -1], ["USD/JPY", 1], ["Emas, XAU/USD", -1]], EUR: [["EUR/USD", 1], ["EUR/GBP", 1], ["EUR/JPY", 1]], GBP: [["GBP/USD", 1], ["EUR/GBP", -1], ["GBP/JPY", 1]], JPY: [["USD/JPY", -1], ["EUR/JPY", -1], ["GBP/JPY", -1]], AUD: [["AUD/USD", 1], ["AUD/JPY", 1], ["EUR/AUD", -1]], CAD: [["USD/CAD", -1], ["CAD/JPY", 1], ["EUR/CAD", -1]], NZD: [["NZD/USD", 1], ["AUD/NZD", -1], ["NZD/JPY", 1]], CHF: [["USD/CHF", -1], ["EUR/CHF", -1], ["CHF/JPY", 1]] };
  const es = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const wib = (ms = Date.now()) => new Date(ms + 252e5).toISOString(), kini = () => wib().slice(0, 10), geser = (t, k) => new Date(Date.parse(t) + k * 864e5).toISOString().slice(0, 10), iso = (y, m, d) => new Date(Date.UTC(y, m, d)).toISOString().slice(0, 10);
  const simpan = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* penyimpanan dimatikan */ } }, ambil = (k, v) => { try { return JSON.parse(localStorage.getItem(k)) ?? v; } catch (e) { return v; } };
  const hari = (t) => { const d = new Date(t), h = `${HR[d.getUTCDay()]}, ${d.getUTCDate()} ${BL[d.getUTCMonth()]}`; return t === kini() ? `Hari ini, ${d.getUTCDate()} ${BL[d.getUTCMonth()]}` : t === geser(kini(), 1) ? `Besok, ${d.getUTCDate()} ${BL[d.getUTCMonth()]}` : h; };
  const fmt = (v, x, pjg) => {                                                                // 44 -> "44 rb" di daftar, "44 ribu" di rincian
    if (v === null || v === undefined) return "";
    const [s, k] = x.sat.split("|"), d = s === "$" ? (Math.abs(v) >= 1000 ? 0 : Math.min(x.des, 1)) : x.des, a = Math.abs(v).toLocaleString("id-ID", { minimumFractionDigits: Math.min(d, 1), maximumFractionDigits: s === "$" ? d : 2 });
    return (v < 0 ? "\u2212" : "") + a + (s === "%" ? "%" : "") + (k ? " " + (pjg ? { r: "ribu", j: "juta", m: "miliar", t: "triliun" } : { r: "rb", j: "jt", m: "M", t: "T" })[k] : "") + (pjg && s !== "%" && s !== "$" ? s : "");
  };
  const batang = (d) => `<svg class="ek-bt" viewBox="0 0 14 14" role="img" aria-label="Dampak ${DM[d] || "tidak dinilai"}">${[[0, 9, 5], [5, 5, 9], [10, 1, 13]].map(([x, y, h], i) => `<rect x="${x}" y="${y}" width="4" height="${h}" rx="1"${i < d ? "" : ' opacity=".22"'}/>`).join("")}</svg>`;
  const lama = (s) => { const h = Math.floor(s / 86400), j = Math.floor((s % 86400) / 3600), m = Math.floor((s % 3600) / 60), d = s % 60; return h ? `${h} hari ${j} jam` : j ? `${j} jam ${m} menit` : `${m} menit ${String(d).padStart(2, "0")} detik`; };
  const tanda = (x) => (x.hs === null || x.pk === null ? null : Math.sign(x.hs - x.pk));        // hasil dibanding perkiraan; tanpa perkiraan arahnya tidak dinilai
  const nilai = (x) => { const s = tanda(x); return s === null || !x.ar ? null : s * x.ar; };
  const lewat = (x) => (x.t ? x.t * 1000 < Date.now() : x.tg < kini());

  /* ---- data ---- */
  let J = null, A = [], H = {}, waktu = 0, akhir = "";
  const brs = (o) => ({ t: 0, tg: "", jm: "", ps: "f", jd: "", kt: "", mu: "", dm: 0, kel: "", ar: 0, hs: null, pk: null, sb: null, sat: "|", des: 0, bln: "", kd: "", tau: "", bur: "", ...o });
  const js = (u) => fetch(u, { cache: "no-cache" }).then((r) => { if (!r.ok) throw new Error(u + " " + r.status); return r.json(); });
  const muat = () => (J ||= Promise.all([js("/data/hp-kalender.json"), js("/data/hp-ekonomi.json").catch(() => ({ j: {}, k: [], a: [], h: {} }))]).then(([K, E]) => {
    A = E.a.map(([t, kd, mu, dm, hs, pk, sb, bln, pas]) => { const [jd, kel, ar, k, sat, des] = E.j[kd], w = wib(t * 1000); return brs({ t: pas ? t : 0, tg: pas ? w.slice(0, 10) : new Date(t * 1000).toISOString().slice(0, 10), jm: pas ? w.slice(11, 16) : "", ps: "f" + (mu === "USD" && /bunga|inflasi|kerja|tumbuh|belanja/.test(kel) ? "k" : ""), jd, kt: E.k[k], mu, dm, kel, ar, hs, pk, sb, sat, des, bln, kd }); });
    const ada = new Set(A.map((x) => x.tg + x.mu + x.kel)); akhir = A.length ? A[A.length - 1].tg : ""; H = E.h;
    for (const [tg, jm, ps, jd, kt, mu, tau, kel, bur] of K.a) {
      const t = jm ? Date.parse(`${tg}T${jm}:00Z`) / 1000 - 25200 : 0, eko = /bunga|inflasi|kerja/.test(kel), o = { t, tg, jm, jd, kt, mu, tau, bur: bur || "" };
      if (ps.includes("s")) A.push(brs({ ...o, ps: "s", dm: eko ? (mu === "USD" || /Bank Indonesia/.test(jd) ? 3 : 2) : 0, kel: eko ? "ekonomi" : /^ipo-/.test(tau) ? "ipo" : /dividen/.test(jd) ? "dividen" : kel === "libur" || /libur|tutup/i.test(jd) ? "libur" : "laporan" }));
      const p = ps.replace("s", ""); if (!p) continue;
      if (kel === "libur" && mu) A = A.filter((x) => !(x.kel === "libur" && x.ps === "f" && x.tg === tg && x.mu === mu && x.kd));
      if (eko && ada.has(tg + mu + kel)) {                                                    // sudah ada di sumber yang memuat angka; jam keputusan bunga mengikuti pengumuman bank sentralnya
        if (t && kel === "bunga") for (const x of A) if (x.kd && x.tg === tg && x.mu === mu && /^Keputusan/.test(x.jd) && x.t !== t) { x.t = t; x.jm = jm; }
        continue;
      }
      A.push(brs({ ...o, ps: p, dm: eko ? 3 : kel === "opsi" ? (/triwulan/.test(jd) ? 3 : 2) : kel === "jaringan" ? 2 : 0, kel, ar: eko ? 1 : 0 }));
    }
    A.sort((a, b) => (a.tg + (a.jm || "99") < b.tg + (b.jm || "99") ? -1 : a.tg + (a.jm || "99") > b.tg + (b.jm || "99") ? 1 : b.dm - a.dm)); waktu = Date.now(); return A;
  }).catch((e) => { J = null; throw e; }));
  const segar = async () => {                                                                 // hasil yang baru keluar; gagal = angka dari berkas tetap dipakai
    try { const r = await js("/api/rilis"); let n = 0; for (const [kd, t, hs, pk, sb] of r.r) { const x = A.find((y) => y.kd === kd && Math.abs((y.t || Date.parse(y.tg) / 1000) - t) < 43200); if (!x) continue; if (x.hs !== hs || x.pk !== pk || x.sb !== sb) { n++; x.hs = hs ?? x.hs; x.pk = pk ?? x.pk; x.sb = sb ?? x.sb; } } return n; } catch (e) { return 0; }
  };
  const perlu = () => { const s = Date.now() / 1000; return A.some((x) => x.kd && x.t && x.hs === null && x.sat !== "" && x.sb !== null && x.t < s + 30 && x.t > s - 2400); };

  /* ---- potongan tampilan ---- */
  const kata = (n, mu) => (n > 0 ? `<b class="ek-u">${mu} bullish</b>` : n < 0 ? `<b class="ek-r">${mu} bearish</b>` : "<b>Sesuai perkiraan</b>");
  const nada = (x) => !/^Keputusan/.test(x.jd) && (x.kel !== "bunga" || x.kd) && x.hs === null && x.pk === null && x.sb === null && /bunga|pidato/.test(x.kel);          // pidato, konferensi pers, notulen: tanpa angka
  const baris = (x) => {
    const n = nilai(x), ang = x.hs !== null || x.pk !== null || x.sb !== null, k = `<span class="ek-jm">${x.jm.replace(":", ".")}</span>${x.dm ? batang(x.dm) : '<i class="ek-bt"></i>'}`;
    const ket = ang || (x.kd && x.dm === 3 && x.kel !== "pidato" && !nada(x)) ? (n !== null ? kata(n, x.mu) : x.hs !== null && x.pk === null && x.sb !== null ? (x.hs === x.sb ? "Tetap seperti sebelumnya" : `${x.hs > x.sb ? "Naik" : "Turun"} dari sebelumnya`) : x.dm === 3 && x.ar && !lewat(x) ? `<span>Di ${x.ar > 0 ? "atas" : "bawah"} ${x.pk !== null ? fmt(x.pk, x) : "perkiraan"} <b class="ek-u">bullish</b>, di ${x.ar > 0 ? "bawah" : "atas"} <b class="ek-r">bearish</b></span>` : "") : nada(x) && x.dm === 3 && x.ar && !lewat(x) ? '<span>Nada ketat <b class="ek-u">bullish</b>, nada longgar <b class="ek-r">bearish</b></span>' : x.kd && x.kel !== "libur" ? "" : es(x.kt);
    const isi = `${k}<span class="ek-jd"><b>${x.mu && x.ps !== "s" ? `<em>${es(x.mu)}</em>` : ""}${es(x.jd)}</b>${ket ? `<small>${ket}</small>` : ""}</span>${ang ? `<span class="ek-ag">${[["Hasil", x.hs, n > 0 ? "ek-u" : n < 0 ? "ek-r" : ""], ["Perkiraan", x.pk, ""], ["Sebelumnya", x.sb, ""]].map(([t, v, c]) => `<span class="${v === null ? "ks " : ""}${c}"><small>${t}</small> ${fmt(v, x) || "\u2013"}</span>`).join("")}</span>` : ""}`;
    return x.tau ? `<a class="ek-b" href="/saham.html#${es(x.tau)}"${location.pathname.startsWith("/app") ? ' target="_blank" rel="noopener"' : ""}>${isi}</a>` : x.ps === "s" && x.kel !== "ekonomi" || x.kel === "libur" ? `<div class="ek-b">${isi}</div>` : `<button type="button" class="ek-b${lewat(x) ? " lw" : ""}" data-x="${A.indexOf(x)}">${isi}</button>`;
  };

  /* ---- rincian satu jadwal ---- */
  const rinci = (x, p) => {
    const nd = nada(x), s0 = tanda(x), kr = p === "k", ang = x.hs !== null || x.pk !== null || x.sb !== null, arah = x.ar && PAIR[x.mu], U = UJI[x.dm], r = (H[x.kd] || []).slice().reverse();
    let skn = "";
    if (arah) {
      const lb = nd ? ["Nada lebih ketat", "Netral", "Nada lebih longgar"] : ["Di atas perkiraan", "Sesuai", "Di bawah perkiraan"], pl = s0 === null ? 0 : s0 > 0 ? 0 : s0 < 0 ? 2 : 1;
      skn = `<section><h3>${s0 !== null ? "Dampak dari hasilnya" : nd ? "Bila isinya" : "Bila hasilnya"}</h3>${x.hs !== null && x.pk === null ? '<p class="ek-k" style="margin:0 0 8px">Angka perkiraannya tidak tersedia, jadi arah untuk hasil ini tidak dinilai.</p>' : ""}<div class="ek-sg" data-skn="${A.indexOf(x)}" data-p="${p}">${lb.map((t, i) => `<button type="button" aria-pressed="${i === pl}">${t}</button>`).join("")}</div><div class="ek-pr">${pasangan(x, pl, kr)}</div>${nd ? '<p class="ek-k">Nada ketat berarti mengisyaratkan bunga naik atau bertahan tinggi. Nada longgar berarti sebaliknya.</p>' : ""}
      <p class="ek-k">${x.dm === 3 && nd ? "Ketepatan arah untuk jadwal tanpa angka seperti ini belum bisa kami ukur." : x.dm === 3 ? `Kecenderungan, bukan kepastian. Pada ${U[1]} rilis berdampak tinggi antara Oktober dan Desember 2026, mata uangnya bergerak searah ${U[0]} kali dalam satu jam pertama. Setelah empat jam hasilnya setara menebak.` : nd ? "Jadwal seperti ini sering lewat tanpa pergerakan yang berarti." : `Arah untuk dampak ${DM[x.dm]} belum terbukti: pada uji kami hanya benar ${U[0]} dari ${U[1]} kali, setara menebak.`}</p></section>`;
    }
    const bd = x.pk !== null && x.sb !== null && x.hs === null ? Math.sign(x.pk - x.sb) : null, mn = x.t ? Math.floor(x.t - Date.now() / 1000) : 0, gk = x.t && !lewat(x) ? `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent((x.mu ? x.mu + " " : "") + x.jd)}&dates=${[0, 1800].map((d) => new Date((x.t + d) * 1000).toISOString().replace(/[-:]|\.\d+/g, "")).join("/")}` : "";
    return `<div class="ek-rc"><header><p class="ek-k">${batang(x.dm)} Dampak ${DM[x.dm] || "belum dinilai"}${x.mu && NMU[x.mu] ? `, ${NMU[x.mu]}` : ""}</p><h2>${es(x.jd)}</h2><p>${hari(x.tg)}${x.jm ? ` pukul ${x.jm.replace(":", ".")} WIB` : ", jam belum pasti"}${x.bln && ang ? `. Data ${BL[+x.bln.slice(5) - 1]} ${x.bln.slice(0, 4)}` : ""}</p>${mn > 0 ? `<p class="ek-hm" data-hm="${x.t}">${lama(mn)} lagi</p>` : ""}</header>
      ${ang ? `<div class="ek-tg"><div><small>Sebelumnya</small><b>${fmt(x.sb, x, 1) || "\u2013"}</b></div><div><small>Perkiraan</small><b>${fmt(x.pk, x, 1) || "\u2013"}</b></div><div><small>Hasil</small><b class="${nilai(x) > 0 ? "ek-u" : nilai(x) < 0 ? "ek-r" : ""}">${fmt(x.hs, x, 1) || (lewat(x) ? "\u2013" : "Menunggu")}</b></div></div>` : ""}
      ${bd !== null && x.ar ? `<p>${bd ? `Perkiraannya ${bd > 0 ? "lebih tinggi" : "lebih rendah"} daripada sebelumnya, yang secara teori ${bd * x.ar > 0 ? `<b class="ek-u">bullish</b>` : `<b class="ek-r">bearish</b>`} untuk ${x.mu}.` : "Perkiraannya sama dengan sebelumnya."} Perkiraan biasanya sudah tercermin di harga, jadi yang menggerakkan pasar adalah selisih hasilnya.</p>` : ang && x.pk === null && x.hs === null ? '<p class="ek-k">Perkiraan belum tersedia. Biasanya muncul satu sampai dua pekan sebelum rilis.</p>' : ""}
      ${skn}
      ${x.kt ? `<section><h3>Apa artinya</h3><p>${es(x.kt)}</p>${x.mu === "USD" && x.dm === 3 && x.kd && !/pidato/.test(x.kel) ? `<p>Dalam satu jam sesudah rilis seperti ini, EUR/USD biasanya bergerak 0,08%, emas 0,24%, dan Bitcoin 0,40%. Pada jam biasa 0,04%, 0,14%, dan 0,25%.</p>` : ""}</section>` : ""}
      ${r.length ? `<section><h3>Hasil sebelumnya</h3><table class="ek-rw"><thead><tr><th>Tanggal</th><th>Perkiraan</th><th>Hasil</th><th></th></tr></thead><tbody>${r.slice(0, 8).map(([t, hs, pk]) => { const n = pk === null || !x.ar ? null : Math.sign(hs - pk) * x.ar; const d = new Date(t * 1000); return `<tr><td>${d.getUTCDate()} ${BL[d.getUTCMonth()].slice(0, 3)}</td><td>${fmt(pk, x) || "\u2013"}</td><td><b>${fmt(hs, x)}</b></td><td>${n === null ? "" : n > 0 ? '<b class="ek-u">Bullish</b>' : n < 0 ? '<b class="ek-r">Bearish</b>' : "Sesuai"}</td></tr>`; }).join("")}</tbody></table></section>` : ""}
      ${gk ? `<a class="ek-gk" href="${es(gk)}" target="_blank" rel="noopener">Tambahkan ke Google Kalender</a>` : ""}</div>`;
  };
  const pasangan = (x, i, kr) => {
    const s = (1 - i) * x.ar, L = [[x.mu, 1], ...PAIR[x.mu]].map(([n, a]) => [n, a * s]); if (x.mu === "USD") L.splice(kr ? 0 : L.length, 0, ["Bitcoin", null]);
    return L.map(([n, a]) => `<div><span>${n}</span>${a === null ? '<small>Arah tidak jelas, 12 dari 23 kali pada uji kami</small>' : a > 0 ? '<b class="ek-u">Cenderung bullish</b>' : a < 0 ? '<b class="ek-r">Cenderung bearish</b>' : "<b>Tidak banyak berubah</b>"}</div>`).join("");
  };
  /* dipasang pada wadah rincian: tombol skenario */
  document.addEventListener("click", (e) => { const b = e.target.closest(".ek-sg[data-skn] button"); if (!b) return; const g = b.parentNode, i = [...g.children].indexOf(b); [...g.children].forEach((y, j) => y.setAttribute("aria-pressed", j === i)); g.nextElementSibling.innerHTML = pasangan(A[+g.dataset.skn], i, g.dataset.p === "k"); });
  setInterval(() => { document.querySelectorAll("[data-hm]").forEach((e) => { const s = Math.floor(+e.dataset.hm - Date.now() / 1000); e.textContent = s > 0 ? `${lama(s)} lagi` : "Sudah dirilis"; }); }, 1000);

  /* ---- kalender ---- */
  const pasang = (R, { pasar = "f", buka }) => {
    const S = { p: pasar, d: new Set([3, 2]), m: new Set(), k: "", v: "daftar", b: kini().slice(0, 7), t: null, n: 7, l: 0, bur: "", ...(() => { const a = ambil("kalF", {}); return { ...(a.d ? { d: new Set(a.d) } : {}), ...(a.m ? { m: new Set(a.m) } : {}), ...(a.v ? { v: a.v } : {}) }; })() };
    R.classList.add("ek"); R.innerHTML = '<div class="ek-dp" hidden></div><div class="ek-al"></div><div class="ek-isi"><div class="ek-gr"></div><div class="ek-df" tabindex="0" aria-label="Daftar jadwal"></div></div>';
    const q = (s) => R.querySelector(s), catat = () => simpan("kalF", { d: [...S.d], m: [...S.m], v: S.v });
    const saring = (abai) => A.filter((x) => x.ps.includes(S.p) && (S.p === "s" ? !S.bur || !x.bur || x.bur === S.bur : (!x.dm || abai || S.d.has(x.dm)) && (S.p !== "f" || !S.m.size || S.m.has(x.mu))) && (!S.k || x.kel === S.k));
    const alat = () => {
      const C = saring(true).filter((x) => (S.v === "tanggal" ? x.tg.startsWith(S.b) : x.tg >= kini() && x.tg < geser(kini(), 7))), jl = S.p === "s" ? KELS : S.p === "k" ? KELK : KEL;
      q(".ek-al").innerHTML = (S.p === "s" ? `<div class="ek-dm">${[["", "Semua bursa"], ["id", "Indonesia"], ["us", "Amerika"]].map(([k, t]) => `<button type="button" data-u="${k}" aria-pressed="${S.bur === k}">${t}</button>`).join("")}</div>` : `<div class="ek-dm" role="group" aria-label="Saring menurut dampak">${[3, 2, 1].map((d) => `<button type="button" data-d="${d}" aria-pressed="${S.d.has(d)}">${batang(d)}${DM[d][0].toUpperCase() + DM[d].slice(1)}<small>${C.filter((x) => x.dm === d).length}</small></button>`).join("")}</div>`)
        + (S.p === "f" ? `<div class="ek-mu" role="group" aria-label="Saring menurut mata uang"><button type="button" data-m="" aria-pressed="${!S.m.size}">Semua</button>${MU.map((m) => `<button type="button" data-m="${m}" aria-pressed="${S.m.has(m)}">${m}</button>`).join("")}</div>` : "")
        + `<div class="ek-br"><select aria-label="Jenis jadwal">${jl.map(([k, t]) => `<option value="${k}"${k === S.k ? " selected" : ""}>${t}</option>`).join("")}</select><div class="ek-sg ek-vw" role="group" aria-label="Bentuk tampilan"><button type="button" data-v="daftar" aria-pressed="${S.v === "daftar"}">Daftar</button><button type="button" data-v="tanggal" aria-pressed="${S.v === "tanggal"}">Tanggalan</button></div></div>`;
      q("select").onchange = (e) => { S.k = e.target.value; S.n = 7; gambar(); };
    };
    const depan = () => {                                                                     // jadwal besar berikutnya dengan hitung mundur
      const E = q(".ek-dp"), x = S.p === "s" ? null : saring(true).find((y) => y.dm === 3 && y.t * 1000 > Date.now()); E.hidden = !x; if (!x) return;
      E.innerHTML = `<button type="button" data-x="${A.indexOf(x)}"><small>Dampak tinggi berikutnya</small><b>${x.mu ? `<em>${es(x.mu)}</em>` : ""}${es(x.jd)}</b><span><span>${hari(x.tg)} ${x.jm.replace(":", ".")}</span><strong data-hm="${x.t}">${lama(Math.floor(x.t - Date.now() / 1000))} lagi</strong></span></button>`;
    };
    const kotak = (L) => {
      const G = {}; for (const x of L) if (x.tg.startsWith(S.b)) (G[x.tg] = G[x.tg] || []).push(x);
      const [y, m] = S.b.split("-").map(Number), n = new Date(Date.UTC(y, m, 0)).getUTCDate(), ks = (new Date(iso(y, m - 1, 1)).getUTCDay() + 6) % 7, aw = (A[0]?.tg || kini()).slice(0, 7), pn = (a, d) => `<button type="button" data-g="${d}" aria-label="Bulan ${d < 0 ? "sebelumnya" : "berikutnya"}"${a ? "" : " disabled"}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="${d < 0 ? "M15 5l-7 7 7 7" : "M9 5l7 7-7 7"}"/></svg></button>`;
      let h = `<header><h2>${BL[m - 1]} ${y}</h2>${S.t || S.b !== kini().slice(0, 7) ? '<button type="button" data-g="0" class="ek-hi">Hari ini</button>' : ""}${pn(S.b > aw, -1)}${pn(S.b < "2027-12", 1)}</header><div class="ek-kt">${["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"].map((x) => `<span>${x}</span>`).join("")}${"<i></i>".repeat(ks)}`;
      for (let d = 1; d <= n; d++) {
        const t = iso(y, m - 1, d), X = G[t] || [], c = [0, 0, 0, 0]; X.forEach((x) => c[x.dm]++); const lb = X.some((x) => x.kel === "libur"), w = (ks + d - 1) % 7 > 4, atas = X.filter((x) => x.dm === 3).filter((x, i, a) => a.findIndex((z) => z.mu + z.kel === x.mu + x.kel) === i).slice(0, 2);
        const isi = S.p === "s" ? (X.length ? `<u>${X.length}</u>` : "") : [3, 2, 1].filter((k) => c[k]).slice(0, 2).map((k) => `<u>${batang(k)}${c[k]}</u>`).join("");
        h += `<button type="button" data-t="${t}" class="${t === kini() ? "kini " : ""}${t < kini() ? "lw " : ""}${w || lb ? "lb" : ""}" aria-pressed="${t === S.t}" aria-label="${d} ${BL[m - 1]}, ${S.p === "s" ? X.length + " jadwal" : `${c[3]} tinggi, ${c[2]} sedang, ${c[1]} rendah`}" style="--h:${Math.min(c[3], 6) * 3}%"><b>${d}</b>${isi}${atas.map((x) => `<s>${es(ringkas(x))}</s>`).join("")}</button>`;
      }
      q(".ek-gr").innerHTML = h + "</div>";
    };
    const daftar = (L) => {
      const E = q(".ek-df"), G = {}, k0 = kini(), lbr = R.clientWidth > 900, satu = S.t && (S.v === "tanggal" || lbr), bln = !satu && (S.v === "tanggal" || lbr) && S.b !== k0.slice(0, 7);
      for (const x of L) if (satu ? x.tg === S.t : bln ? x.tg.startsWith(S.b) : S.v === "tanggal" && !lbr ? x.tg.startsWith(S.b) && x.tg >= k0 : x.tg >= geser(k0, -S.l)) (G[x.tg] = G[x.tg] || []).push(x);
      if (satu && !G[S.t]) G[S.t] = []; const T = Object.keys(G).sort(), n = satu ? 1 : S.n + S.l;
      E.innerHTML = (satu || bln || S.v === "tanggal" && !lbr || S.l >= 35 || S.p === "s" ? "" : `<button type="button" class="ek-ln" data-l="1">${S.l ? "Lihat pekan sebelumnya" : "Lihat yang sudah lewat"}</button>`) + T.slice(0, n).map((t) => {
        let sk = false, jam = ""; const L0 = G[t].filter((x) => x.kel === "libur" && x.kd), X = [...(L0.length > 1 ? [{ ...L0[0], mu: "", jd: `Libur di ${L0.map((x) => x.jd.replace("Libur di ", "")).join(", ").replace(/, ([^,]*)$/, ", dan $1")}`, kt: "Bank tutup, perdagangan biasanya lebih sepi" }] : L0), ...G[t].filter((x) => !L0.includes(x))], ada = t === k0 && X.some((x) => x.t && lewat(x));
        return `<section data-h="${t}"><h3>${hari(t)}</h3>${X.map((x) => { const g = ada && !sk && x.t && !lewat(x) ? ((sk = true), `<p class="ek-sk"><span>Sekarang ${wib().slice(11, 16).replace(":", ".")}</span></p>`) : ""; const b = baris(x).replace('class="ek-b', x.jm && x.jm === jam ? 'class="sm ek-b' : 'class="ek-b'); jam = x.jm; return g + b; }).join("") || '<p class="ek-ks">Tidak ada jadwal untuk pilihan ini.</p>'}</section>`;
      }).join("") + (!T.length ? `<p class="ek-ks">${!S.d.size && S.p !== "s" ? "Pilih paling sedikit satu tingkat dampak." : "Tidak ada jadwal untuk pilihan ini."}</p>` : T.length > n ? '<button type="button" class="ek-ln" data-n="1">Tampilkan berikutnya</button>' : "");
      const s = E.querySelector("[data-n]"); if (s && "IntersectionObserver" in window) { const o = new IntersectionObserver((z) => { if (z.some((a) => a.isIntersecting)) { o.disconnect(); S.n += 7; const y = E.scrollTop; daftar(saring()); E.scrollTop = y; } }, { rootMargin: "300px" }); o.observe(s); }
    };
    const gambar = () => { R.dataset.v = S.v; R.dataset.p = S.p; alat(); depan(); const L = saring(); kotak(L); daftar(L); };
    R.onclick = (e) => {
      const b = e.target.closest("button"); if (!b || !R.contains(b)) return; const d = b.dataset, y = R.querySelector(".ek-mu")?.scrollLeft || 0;
      if (d.x) return buka(rinci(A[+d.x], S.p));
      if (d.d) { S.d.has(+d.d) ? S.d.delete(+d.d) : S.d.add(+d.d); S.n = 7; } else if ("m" in d) { if (!d.m) S.m.clear(); else S.m.has(d.m) ? S.m.delete(d.m) : S.m.add(d.m); S.n = 7; } else if ("u" in d) S.bur = d.u;
      else if (d.v) { S.v = d.v; S.t = d.v === "tanggal" ? kini() : null; S.b = kini().slice(0, 7); S.n = 7; } else if (d.g) { if (d.g === "0") { S.b = kini().slice(0, 7); S.t = S.v === "tanggal" ? kini() : null; } else { const [a, m] = S.b.split("-").map(Number); S.b = iso(a, m - 1 + +d.g, 1).slice(0, 7); S.t = null; } S.n = 31; }
      else if (d.t) { S.t = S.t === d.t ? null : d.t; S.n = 7; } else if (d.l) S.l += 7; else if (d.n) S.n += 7; else return;
      catat(); gambar(); const C = R.querySelector(".ek-mu"); if (C) C.scrollLeft = y;
      const f = Object.entries(d)[0], z = f && R.querySelector(`[data-${f[0]}="${f[1]}"]`); if (z && !d.n && !d.l) z.focus({ preventScroll: true });
    };
    R.innerHTML && (q(".ek-df").innerHTML = '<p class="ek-ks">Memuat jadwal\u2026</p>');
    const mulai = () => muat().then(() => { if (S.v === "tanggal" && !S.t) S.t = kini(); gambar(); segar().then((n) => n && gambar()); }).catch(() => { q(".ek-df").innerHTML = '<p class="ek-ks">Kalender belum bisa dimuat. Periksa koneksi internet, lalu buka lagi.</p>'; });
    mulai(); let lalu = Date.now(), sdh = -1;
    setInterval(async () => { if (document.hidden || !R.offsetParent || !A.length) return; let u = 0; if (perlu() || Date.now() - lalu > 6e5) { lalu = Date.now(); u = await segar(); } const n = A.filter(lewat).length; if (u || n !== sdh) { sdh = n; const y = q(".ek-df").scrollTop; gambar(); q(".ek-df").scrollTop = y; } }, 30e3);
    return { pasar: (p) => { S.p = p; S.k = S.bur = ""; S.t = S.v === "tanggal" ? kini() : null; S.b = kini().slice(0, 7); S.n = 7; S.l = 0; if (A.length) gambar(); }, segar: () => { if (Date.now() - waktu > 36e5) { J = null; mulai(); } else if (A.length) segar().then((n) => n && gambar()); } };
  };
  const ringkas = (x) => ({ bunga: "Bunga", inflasi: "Inflasi", kerja: "Kerja", tumbuh: "Ekonomi", belanja: "Ritel", opsi: "Opsi", jaringan: "Jaringan" })[x.kel] ? `${x.mu.split(" ")[0]} ${{ bunga: "bunga", inflasi: "inflasi", kerja: "kerja", tumbuh: "ekonomi", belanja: "ritel", opsi: "opsi", jaringan: "jaringan" }[x.kel]}` : x.jd;
  /* tiga jadwal berikutnya untuk Beranda aplikasi */
  const berikut = (n = 3) => muat().then(() => A.filter((x) => /[fk]/.test(x.ps) && x.dm === 3 && x.t * 1000 > Date.now()).slice(0, n));
  return { pasang, berikut, rinci, hari, batang, lama, es, fmt };
})();
