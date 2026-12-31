/* Saham di aplikasi: pantauan, cari, dan ringkasan satu saham. Dimuat hanya saat tab Saham dibuka, atau di Beranda bila pengguna sudah punya pantauan.
   Data: ../data/hp-id.json dan hp-us.json (disusun saat situs dibangun oleh alat/bangun_web.js); grafik: ../data/saham/KODE.json. Analisis lengkap tetap di situs. */
"use strict";
const SHM = (() => {
  const P = {}, muat = (p) => (P[p] ||= fetch(`../data/hp-${p}.json`).then((r) => { if (!r.ok) throw new Error("hp " + r.status); return r.json(); }).then((j) => { const I = {}; j.s.forEach((x) => { I[x[0]] = x; }); return { ...j, I, p }; }).catch((e) => { delete P[p]; throw e; }));
  const BNT = '<svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="m12 3.6 2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8L3.6 9.7l5.8-.8z"/></svg>';
  const hg = (p, v) => (v < 0 ? "−" : "") + (p === "us" ? "$" + n(Math.abs(v), 2) : "Rp" + n(Math.abs(v), Math.abs(v) < 10 && v % 1 ? 1 : 0)), pc = (v, d = 2) => (v == null ? "–" : `${v > 0 ? "+" : v < 0 ? "−" : ""}${n(Math.abs(v), d)}%`), wn = (v) => (v > 0 ? "naik" : v < 0 ? "turun" : "");
  const pantau = () => ambil("pantau", []), ada = (id) => pantau().includes(id), ubah = (id) => { const L = pantau(); simpan("pantau", L.includes(id) ? L.filter((x) => x !== id) : [...L, id]); };
  const uang = (p, m) => (p === "us" ? (m >= 1e6 ? "$" + n(m / 1e6, 2) + " triliun" : m >= 1e3 ? "$" + n(m / 1e3, 1) + " miliar" : "$" + n(m, 0) + " juta") : m >= 1e3 ? "Rp" + n(m / 1e3, m >= 1e5 ? 0 : 1) + " triliun" : "Rp" + n(m, 0) + " miliar");   // m: juta dolar atau miliar rupiah
  let tab = null, q = "", urut = "besar", N = 30, D = null;
  const UR = { besar: ["Terbesar", (a, b) => b[12] - a[12]], naik: ["Naik", (a, b) => (b[4] ?? -99) - (a[4] ?? -99)], turun: ["Turun", (a, b) => (a[4] ?? 99) - (b[4] ?? 99)], murah: ["Di bawah nilai wajar", (a, b) => (b[9] ? b[9] / b[3] : 0) - (a[9] ? a[9] / a[3] : 0)], dividen: ["Dividen", (a, b) => b[8] - a[8]], lolos: ["Model lolos", (a, b) => b[10] - a[10] || b[12] - a[12]] };
  const baris = (p, x) => { const id = p + ":" + x[0], ket = urut === "dividen" ? `dividen ${n(x[8], 1)}%` : urut === "murah" && x[9] ? `nilai wajar ${pc((x[9] / x[3] - 1) * 100, 0)}` : urut === "lolos" ? `${x[10]} dari ${x[11]} model` : ""; return `<div class="shm"><button class="shb" data-u="${esc(id)}"><span><b>${esc(x[0])}</b><small>${esc(x[1])}</small></span><span><b>${hg(p, x[3])}</b><small class="${ket ? "" : wn(x[4])}">${ket || pc(x[4])}</small></span></button><button class="btg" data-p="${esc(id)}" aria-pressed="${ada(id)}" aria-label="Pantau ${esc(x[0])}">${BNT}</button></div>`; };
  const daftar = async () => {
    const E = $("shmL"), t = tab; if (!E) return; if (!E.innerHTML) E.innerHTML = '<div class="tulang"></div><div class="tulang"></div><div class="tulang"></div>';
    try {
      const Q = q.trim().toLowerCase(), cr = (x) => x[0].toLowerCase().startsWith(Q) || (" " + x[1].toLowerCase()).includes(" " + Q); let L = [], jd = "";
      $("shmU").hidden = !Q && t === 0;
      if (Q || t === 0) { const pf = pantau(), butuh = Q ? ["id", "us"] : [...new Set(pf.map((x) => x.slice(0, 2)))]; D = await Promise.all(butuh.map(muat)); L = Q ? D.flatMap((d) => d.s.filter(cr).map((x) => [d.p, x])).sort((a, b) => (b[1][0].toLowerCase() === Q) - (a[1][0].toLowerCase() === Q)) : pf.map((i) => { const [p, k] = i.split(":"), d = D.find((z) => z.p === p); return d && d.I[k] ? [p, d.I[k]] : null; }).filter(Boolean); if (Q) $("shmU").hidden = true; }
      else { const d = await muat(t === 1 ? "id" : "us"); D = [d]; L = [...d.s].sort(UR[urut][1]).map((x) => [d.p, x]); }
      if (t !== tab) return; jd = D.length ? "Penutupan " + D.map((d) => d.tgl + (D.length > 1 ? (d.p === "id" ? " (Indonesia)" : " (Amerika)") : "")).join(", ") : "";
      E.innerHTML = L.slice(0, N).map((x) => baris(...x)).join("") || (Q ? '<p class="k" style="padding:18px 0">Tidak ada yang cocok. Coba kode lain, misalnya BBCA atau AAPL.</p>' : '<div class="bid kosong"><h2>Belum ada saham pantauan</h2><p class="k">Cari saham, lalu tekan bintang. Harganya akan muncul di sini dan di Beranda.</p></div>');
      if (L.length > N) { E.insertAdjacentHTML("beforeend", `<button class="lain">Tampilkan 30 lagi dari ${n(L.length, 0)}</button>`); E.lastChild.onclick = () => { N += 30; daftar(); }; } $("shmK").textContent = jd;
    } catch (e) { E.innerHTML = '<div class="bid kosong"><h2>Data saham belum bisa dimuat</h2><p class="k">Periksa koneksi internet, lalu buka tab ini lagi.</p></div>'; }
  };
  const chipU = () => { $("shmU").innerHTML = Object.entries(UR).map(([k, x]) => `<button data-k="${k}" aria-pressed="${k === urut}">${x[0]}</button>`).join(""); };
  const buka = async () => {
    const S = $("saham").firstElementChild;
    if (!S.dataset.siap) {
      S.dataset.siap = 1; S.innerHTML = '<h1>Saham</h1><input id="shmQ" type="search" placeholder="Kode atau nama saham" aria-label="Cari saham" autocomplete="off" enterkeyhint="search"><div class="seg" id="segM" style="--n:3;--i:0"></div><div class="cip" id="shmU" role="group" aria-label="Urutkan"></div><div id="shmL"></div><p class="k" id="shmK"></p>';
      tab = pantau().length ? 0 : 1; const ps = (i) => { tab = i; N = 30; $("shmQ").value = q = ""; $("shmL").innerHTML = ""; daftar(); }; seg("segM", ["Pantauan", "Indonesia", "Amerika"], tab, ps); chipU();
      let j; $("shmQ").oninput = (e) => { clearTimeout(j); j = setTimeout(() => { q = e.target.value; N = 30; daftar(); }, 160); };
      $("shmU").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; urut = b.dataset.k; N = 30; const x = $("shmU").scrollLeft; chipU(); $("shmU").scrollLeft = x; daftar(); };
      $("shmL").onclick = klik;
    }
    daftar();
  };
  const klik = (e) => { const s = e.target.closest("[data-p]"), b = e.target.closest("[data-u]"); if (s) { ubah(s.dataset.p); s.setAttribute("aria-pressed", ada(s.dataset.p)); beranda(); if (tab === 0 && !q) daftar(); } else if (b) rinci(b.dataset.u); };
  /* ringkasan satu saham di lembar bawah */
  const tiang = (jd, T, V, p) => { const L = V.map((v, i) => [T[i], v]).slice(-6).filter((x) => x[1] != null); if (L.length < 2) return ""; const m = Math.max(...L.map((x) => Math.abs(x[1]))) || 1, a = L[L.length - 1], b = L[L.length - 2], g = b[1] > 0 ? (a[1] / b[1] - 1) * 100 : null; return `<div class="bid tng"><header><h2>${jd}</h2><span><b>${(a[1] < 0 ? "−" : "") + uang(p, Math.abs(a[1]))}</b>${g == null ? "" : `<small class="${wn(g)}">${pc(g, 0)} dari ${b[0]}</small>`}</span></header><div>${L.map((x, i) => `<span><i style="height:${Math.max(3, (Math.abs(x[1]) / m) * 64)}px;background:var(--${x[1] < 0 ? "rugi" : i === L.length - 1 ? "ink" : "mati"})"></i><small>${x[0]}</small></span>`).join("")}</div></div>`; };
  const rinci = async (id) => {
    const [p, k] = id.split(":"), d = await muat(p), x = d.I[k]; if (!x) return; const w = x[9], s = w ? (w / x[3] - 1) * 100 : null, mx = Math.max(x[3], w || 0) * 1.08, f = (a, b) => `<div><small>${a}</small><b>${b}</b></div>`, ps = x[13] && x[14] ? Math.max(0, Math.min(100, ((x[3] - x[14]) / (x[13] - x[14] || 1)) * 100)) : null;
    tampil(`<div class="shj"><div><h2>${esc(x[1])}</h2><small>${esc(k)}, ${esc(d.sek[x[2]])}</small></div><button class="btg" data-p="${esc(id)}" aria-pressed="${ada(id)}" aria-label="Pantau ${esc(k)}">${BNT}</button></div>
<div class="shh"><b>${hg(p, x[3])}</b><span class="${wn(x[4])}">${pc(x[4])}</span><small>${d.tgl}</small></div>
${w ? `<div class="bid tng"><h2>${s > 5 ? "Harga di bawah nilai wajar" : s < -5 ? "Harga di atas nilai wajar" : "Harga mendekati nilai wajar"}</h2><div class="bnd"><span>Harga</span><u><i style="width:${(x[3] / mx) * 100}%;background:var(--ink)"></i></u><b>${hg(p, x[3])}</b><span>Nilai wajar</span><u><i style="width:${(w / mx) * 100}%;background:var(--${s >= 0 ? "untung" : "rugi"})"></i></u><b>${hg(p, w)}</b></div><small>${x[16] ? `Kurang dapat diandalkan, karena ${x[16]}.` : "Hasil hitungan model, bukan ramalan harga."}</small></div>` : `<div class="catatan2">Nilai wajar tidak dihitung untuk saham ini: ${esc(x[16] || "data belum lengkap")}.</div>`}
<div class="shf">${f("PER", x[5] == null ? (x[16] === "masih rugi" ? "Rugi" : "–") : n(x[5], 1) + "x")}${f("PBV", x[6] == null ? "–" : n(x[6], 2) + "x")}${f("ROE", x[7] == null ? "–" : (x[7] < 0 ? "−" : "") + n(Math.abs(x[7]), 1) + "%")}${f("Dividen", n(x[8], 1) + "%")}${f("Model lolos", `${x[10]} dari ${x[11]}`)}${f("Nilai pasar", uang(p, x[12]))}</div>
${ps == null ? "" : `<div class="bid tng"><h2>Kisaran setahun</h2><div class="kis"><i style="left:${ps}%"></i></div><div class="ujungM" style="margin:0"><span>${hg(p, x[14])}</span><span>${hg(p, x[13])}</span></div></div>`}
<div id="shG"></div><a class="utama lk" href="/saham.html#${p === "us" && kembar(k) ? "us-" : ""}${k.toLowerCase()}" target="_blank" rel="noopener">Analisis lengkap di situs</a><p class="k">Informasi, bukan ajakan membeli atau menjual. Cocokkan dengan laporan resmi.</p>`);
    $("lIsi").querySelector("[data-p]").onclick = (e) => { e.stopPropagation(); const b = e.currentTarget; ubah(id); b.setAttribute("aria-pressed", ada(id)); if ($("shmL")) daftar(); beranda(); };
    fetch(`../data/saham${p === "us" ? "-as" : ""}/${k}.json`).then((r) => r.json()).then((j) => { const G = $("shG"); if (G) G.innerHTML = tiang("Pendapatan", j.th, j.rev || [], p) + tiang("Laba bersih", j.th, j.ni || [], p); }).catch(() => {});
  };
  /* kode yang sama di dua bursa: alamat saham Amerika di situs berawalan us- */
  const kembar = (k) => DUA.has(k), DUA = new Set(); const cekDua = async () => { try { const [a, b] = await Promise.all([muat("id"), muat("us")]); b.s.forEach((x) => { if (a.I[x[0]]) DUA.add(x[0]); }); } catch (e) { /* tanpa penanda */ } };
  /* Beranda: paling banyak lima saham pantauan */
  const beranda = async () => {
    const E = $("shmB"), L = pantau(); E.hidden = !L.length; if (!L.length) return; if (L.some((x) => x.startsWith("us"))) cekDua();
    try { const D = Object.fromEntries((await Promise.all([...new Set(L.map((x) => x.slice(0, 2)))].map(muat))).map((d) => [d.p, d])); E.innerHTML = `<h2>Saham pantauan</h2><div>${L.slice(0, 5).map((i) => { const [p, k] = i.split(":"), x = D[p].I[k]; return x ? `<button class="shb" data-u="${esc(i)}"><span><b>${esc(k)}</b><small>${esc(x[1])}</small></span><span><b>${hg(p, x[3])}</b><small class="${wn(x[4])}">${pc(x[4])}</small></span></button>` : ""; }).join("")}</div>${L.length > 5 ? `<button class="lain" data-smua>Lihat ${L.length} saham</button>` : ""}`; E.onclick = (e) => { if (e.target.closest("[data-smua]")) pergi("saham"); else klik(e); }; } catch (e) { E.hidden = true; }
  };
  return { buka: () => { cekDua(); buka(); }, beranda };
})();
