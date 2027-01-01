/* Kalender di aplikasi: kartu "Jadwal berikutnya" di Beranda dan daftar lengkap di lembar bawah.
   Data: ../data/hp-kalender.json (disusun saat situs dibangun oleh alat/bangun_web.js): [tanggal, jam WIB, pasar (s, f, k), judul, keterangan, mata uang, tautan, kelompok]. */
"use strict";
const KAL = (() => {
  const PS = [["f", "Forex"], ["k", "Kripto"], ["s", "Saham"]], HR = ["Minggu", "Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"], BL = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"];
  let J = null, pasar = 0, N = 14;
  const wib = () => new Date(Date.now() + 252e5).toISOString(), geser = (t, k) => new Date(Date.parse(t) + k * 864e5).toISOString().slice(0, 10);
  const muat = () => (J ||= fetch("../data/hp-kalender.json").then((r) => { if (!r.ok) throw new Error("kalender " + r.status); return r.json(); }).catch((e) => { J = null; throw e; }));
  const hari = (t) => { const k = wib().slice(0, 10), d = new Date(t); return (t === k ? "Hari ini" : t === geser(k, 1) ? "Besok" : HR[d.getUTCDay()]) + `, ${d.getUTCDate()} ${BL[d.getUTCMonth()]}`; };
  const lewat = (x) => { const s = wib(); return x[0] < s.slice(0, 10) || (x[0] === s.slice(0, 10) && x[1] && x[1] < s.slice(11, 16)); };
  const baris = (x) => { const i = `<span><b>${esc(x[3])}</b><small>${esc(x[4])}</small></span><span><b>${x[1].replace(":", ".") || ""}</b><small>${esc(x[5])}</small></span>`; return x[6] ? `<a class="klb" href="/saham.html#${esc(x[6])}" target="_blank" rel="noopener">${i}</a>` : `<div class="klb">${i}</div>`; };
  const daftar = async () => {
    const E = $("kalL"); if (!E) return;
    try {
      const p = PS[pasar][0], L = (await muat()).a.filter((x) => x[2].includes(p) && !lewat(x)), G = {}; L.forEach((x) => (G[x[0]] = G[x[0]] || []).push(x)); const T = Object.keys(G);
      if (!$("kalL")) return; E.innerHTML = T.slice(0, N).map((t) => `<div class="bid kld"><h2>${hari(t)}</h2>${G[t].map(baris).join("")}</div>`).join("") || '<div class="bid kosong"><h2>Belum ada jadwal</h2></div>';
      if (T.length > N) { E.insertAdjacentHTML("beforeend", '<button class="lain">Tampilkan berikutnya</button>'); E.lastChild.onclick = () => { N += 14; daftar(); }; }
    } catch (e) { E.innerHTML = '<div class="bid kosong"><h2>Kalender belum bisa dimuat</h2><p class="k">Periksa koneksi internet, lalu buka lagi.</p></div>'; }
  };
  const buka = () => {
    N = 14; tampil('<h2 class="klj">Kalender</h2><div class="seg" id="kalS" style="--n:3;--i:0"></div><div id="kalL"><div class="tulang"></div><div class="tulang"></div></div><p class="k">Semua jam dalam WIB. Jadwal bisa berubah mengikuti sumbernya, dan pembaruan jaringan kripto masih berupa target.</p>');
    seg("kalS", PS.map((x) => x[1]), pasar, (i) => { pasar = i; N = 14; $("lIsi").scrollTop = 0; daftar(); }); daftar();
  };
  /* Beranda: tiga jadwal forex dan kripto berikutnya */
  const beranda = async () => {
    const E = $("kalB"); if (!E) return;
    try { const L = (await muat()).a.filter((x) => /[fk]/.test(x[2]) && x[1] && !lewat(x)).slice(0, 3); E.hidden = !L.length; E.innerHTML = `<h2>Jadwal berikutnya</h2><div>${L.map((x) => `<div class="klb"><span><b>${esc(x[3])}</b><small>${hari(x[0])}</small></span><span><b>${x[1].replace(":", ".")}</b><small>${esc(x[5])}</small></span></div>`).join("")}</div><button class="lain" id="kalO">Lihat kalender</button>`; $("kalO").onclick = buka; } catch (e) { E.hidden = true; }
  };
  beranda(); document.addEventListener("visibilitychange", () => { if (!document.hidden) beranda(); });
  return { buka, beranda };
})();
