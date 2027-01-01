/* Kalender di aplikasi: kartu "Jadwal berikutnya" di Beranda dan tab Kalender. Isi dan tampilannya dari ekonomi.js, yang dipakai bersama dengan situs. */
"use strict";
const KAL = (() => {
  const PS = [["f", "Forex"], ["k", "Kripto"], ["s", "Saham"]]; let E = null;
  const buka = () => { if (E) return E.segar(); E = EKO.pasang($("kalE"), { pasar: "f", buka: tampil }); };
  seg("kalS", PS.map((x) => x[1]), 0, (i) => { buka(); E.pasar(PS[i][0]); $("kalender").scrollTop = 0; });
  /* Beranda: tiga jadwal berdampak tinggi berikutnya */
  const beranda = async () => {
    const B = $("kalB"); if (!B) return;
    try {
      const L = await EKO.berikut(3); B.hidden = !L.length;
      B.innerHTML = `<h2>Jadwal penting berikutnya</h2><div>${L.map((x, i) => `<button class="klb" data-i="${i}"><span><b>${x.mu ? esc(x.mu) + " " : ""}${esc(x.jd)}</b><small>${EKO.hari(x.tg)}${x.pk !== null ? `, perkiraan ${EKO.fmt(x.pk, x)}` : ""}</small></span><span><b>${x.jm.replace(":", ".")}</b><small data-hm="${x.t}"></small></span></button>`).join("")}</div><button class="lain" id="kalO">Lihat kalender</button>`;
      B.querySelectorAll(".klb").forEach((b) => (b.onclick = () => tampil(EKO.rinci(L[+b.dataset.i], "f")))); $("kalO").onclick = () => pergi("kalender");
    } catch (e) { B.hidden = true; }
  };
  beranda(); document.addEventListener("visibilitychange", () => { if (!document.hidden) { beranda(); if (hal === "kalender") buka(); } });
  return { buka, beranda };
})();
