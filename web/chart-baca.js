/* Pembaca gambar chart untuk asisten saham: mengukur lilin dari piksel, mencocokkannya dengan angka pada sumbu, lalu menghitung titik balik dan indikator.
   Murni hitungan (tanpa DOM dan tanpa jaringan) supaya bisa diuji: BacaChart.piksel({w,h,data}) -> lilin dan letak tulisan sumbu; BacaChart.hitung(p, sumbu) -> angka atau null. */
(function (R) {
  "use strict";
  const med = a => { const b = [...a].sort((x, y) => x - y); return b.length ? b[b.length >> 1] : 0; };
  const modus = a => { const c = {}; let k = null; for (const v of a) { c[v] = (c[v] || 0) + 1; if (k === null || c[v] > c[k]) k = v; } return k === null ? 0 : +k; };
  /* 1 = lilin naik (hijau atau toska), 2 = lilin turun (merah), 0 = lainnya */
  function warna(r, g, b, jn = .42) {
    const x = Math.max(r, g, b), n = Math.min(r, g, b); if (x < 45 || (x - n) / x < jn) return 0;
    let h = x === r ? (g - b) / (x - n) : x === g ? 2 + (b - r) / (x - n) : 4 + (r - g) / (x - n); h = (h * 60 + 360) % 360;
    return h >= 85 && h <= 185 ? 1 : h >= 335 || h <= 14 ? 2 : 0;
  }
  function piksel(G) {
    const { w, h, data: d } = G, K = new Uint8Array(w * h), T = new Uint8Array(w * h), H = {};
    for (let i = 0; i < w * h; i += 7) { const k = (d[i * 4] >> 3) << 10 | (d[i * 4 + 1] >> 3) << 5 | d[i * 4 + 2] >> 3; H[k] = (H[k] || 0) + 1; }
    const lt = +Object.keys(H).reduce((a, b) => H[a] >= H[b] ? a : b), L = [(lt >> 10) * 8 + 4, (lt >> 5 & 31) * 8 + 4, (lt & 31) * 8 + 4];
    for (let i = 0; i < w * h; i++) { const r = d[i * 4], g = d[i * 4 + 1], b = d[i * 4 + 2]; K[i] = warna(r, g, b); T[i] = Math.abs(r - L[0]) + Math.abs(g - L[1]) + Math.abs(b - L[2]) > 150 ? 1 : 0; }
    // warna lilin = warna pekat yang paling jauh dari latar; batang volume biasanya warna yang sama tetapi setengah tembus pandang
    const jl = i => Math.hypot(d[i * 4] - L[0], d[i * 4 + 1] - L[1], d[i * 4 + 2] - L[2]), W = [0, 0, 0];
    for (const k of [1, 2]) { const h2 = {}; let m = 0; for (let i = 0; i < w * h; i++) if (K[i] === k) { const q = Math.round(jl(i) / 8); h2[q] = (h2[q] || 0) + 1; m++; } W[k] = Math.max(0, ...Object.keys(h2).filter(q => h2[q] >= m * .05).map(Number)) * 8; }
    const K0 = K.slice(), Kv = new Uint8Array(w * h); for (let i = 0; i < w * h; i++) { const k = K[i] || warna(d[i * 4], d[i * 4 + 1], d[i * 4 + 2], .2); if (k && jl(i) < W[k] * .74) { K[i] = 0; if (jl(i) > W[k] * .2) Kv[i] = k; } }
    // bagian yang menyatu dan sewarna
    const satukan = K => { const S = new Int32Array(w * h), B = [], tum = [];
    for (let i = 0; i < w * h; i++) {
      if (!K[i] || S[i]) continue; const k = K[i], n = B.length + 1, o = { k, x0: w, x1: 0, y0: h, y1: 0, n: 0, L: {} }; tum.push(i); S[i] = n;
      while (tum.length) {
        const p = tum.pop(), x = p % w, y = (p - x) / w; o.n++; if (x < o.x0) o.x0 = x; if (x > o.x1) o.x1 = x; if (y < o.y0) o.y0 = y; if (y > o.y1) o.y1 = y; o.L[y] = (o.L[y] || 0) + 1;
        for (let a = -1; a < 2; a++) for (let c = -1; c < 2; c++) { const X = x + a, Y = y + c, q = Y * w + X; if (X >= 0 && Y >= 0 && X < w && Y < h && K[q] === k && !S[q]) { S[q] = n; tum.push(q); } }
      }
      B.push(o);
    } return B; };
    const B = satukan(K);
    let C = B.map(o => ({ ...o, lb: o.x1 - o.x0 + 1, tg: o.y1 - o.y0 + 1, xc: (o.x0 + o.x1) / 2 })).filter(o => o.lb >= 3 && o.lb < w * .06 && o.n >= 3);
    // tulisan berwarna sebaris (keterangan O H L C) dibuang: deretan bagian setinggi huruf yang rapat pada garis yang sama
    const huruf = satukan(K0).filter(o => { const t = o.y1 - o.y0 + 1; return t >= 5 && t <= Math.max(14, h * .03) && o.y1 < h * .3; }), brs = {}; huruf.forEach(o => (brs[o.y1] = brs[o.y1] || []).push(o));
    const pitaT = []; for (const q in brs) { const a = [-1, 0, 1].flatMap(u => brs[+q + u] || []).sort((x, y) => x.x0 - y.x0); let dk = 0; for (let i = 1; i < a.length; i++) if (a[i].x0 - a[i - 1].x1 < 7) dk++; if (dk >= 4) pitaT.push([Math.min(...a.map(o => o.y0)) - 2, +q + 3, a[0].x0 - 40, a[a.length - 1].x1 + 40]); }
    C = C.filter(o => !pitaT.some(([a, z, p, q]) => o.y0 >= a && o.y1 <= z && o.xc >= p && o.xc <= q));
    if (C.length < 20) return null;
    // lebar badan lilin yang umum
    const lb = modus(C.map(o => o.lb)); C = C.filter(o => Math.abs(o.lb - lb) <= Math.max(1, Math.round(lb * .2)));
    // batang volume: berbagi garis dasar yang sama
    const ds = modus(C.map(o => o.y1)), V = C.filter(o => Math.abs(o.y1 - ds) <= 1); let vol = [];
    if (V.length >= C.length * .3) { vol = V; C = C.filter(o => Math.abs(o.y1 - ds) > 1); }
    // satu lilin per kolom; potongan sewarna yang terpisah garis tipis disambung
    C.sort((a, b) => a.xc - b.xc); const Z = [];
    for (const o of C) { const a = Z[Z.length - 1]; if (a && Math.abs(a.xc - o.xc) <= lb * .5) { const j = Math.max(o.y0 - a.y1, a.y0 - o.y1); if (j <= 4 && o.k === a.k) { a.y0 = Math.min(a.y0, o.y0); a.y1 = Math.max(a.y1, o.y1); for (const y in o.L) a.L[y] = (a.L[y] || 0) + o.L[y]; a.n += o.n; } else (a.lain = a.lain || []).push(o); } else Z.push(o); }
    // bila satu kolom berisi beberapa bagian, pilih yang terdekat dengan tetangganya
    const tY = o => (o.y0 + o.y1) / 2; for (let i = 0; i < Z.length; i++) if (Z[i].lain) { const t = med(Z.slice(Math.max(0, i - 4), i + 5).filter(o => !o.lain).map(tY)); if (t) Z[i] = [Z[i], ...Z[i].lain].sort((a, b) => Math.abs(tY(a) - t) - Math.abs(tY(b) - t))[0]; }
    // huruf yang tersisa: bagian pendek yang melayang jauh dari lilin di kiri dan kanannya
    const mt = med(Z.map(o => o.tg)), apung = i => { const o = Z[i], N = Z.slice(Math.max(0, i - 5), i + 6).filter(a => a !== o), a = med(N.map(q => q.y0)), z = med(N.map(q => q.y1)), j = Math.max(a - o.y1, o.y0 - z); return o.y1 < h * .25 && o.tg <= Math.max(12, h * .03) && j > Math.max(mt * 2, h * .04); };
    for (let u = 0; u < 3; u++) { const X = Z.map((_, i) => apung(i)); if (!X.some(Boolean)) break; for (let i = Z.length - 1; i >= 0; i--) if (X[i]) Z.splice(i, 1); }
    const lilin = Z.map(o => { const b = Object.keys(o.L).map(Number).filter(y => o.L[y] >= lb * .7).sort((a, c) => a - c), a = b.length ? b[0] : o.y0, z = b.length ? b[b.length - 1] : o.y1; return { x: o.xc, naik: o.k === 1, hi: o.y0, lo: o.y1, at: a, bw: z }; });
    if (lilin.length < 20) return null;
    if (!vol.length) { const v = satukan(Kv).filter(o => o.x1 - o.x0 >= 2 && o.x1 - o.x0 < w * .06 && o.n > 5), q = modus(v.map(o => o.y1)), a = v.filter(o => Math.abs(o.y1 - q) <= 1); if (a.length > lilin.length * .5) vol = a.map(o => ({ ...o, xc: (o.x0 + o.x1) / 2, tg: o.y1 - o.y0 + 1 })); }
    const jr = med(lilin.slice(1).map((o, i) => o.x - lilin[i].x)), rapi = lilin.slice(1).filter((o, i) => { const q = (o.x - lilin[i].x) / jr; return Math.abs(q - Math.round(q)) < .3 && q < 3.5; }).length / (lilin.length - 1);
    if (rapi < .8) return null;
    const xk = lilin[lilin.length - 1].x + lb;
    // tulisan di sumbu harga (kanan): kelompok baris yang bukan latar
    const kel = (n, ada, celah) => { const O = []; let a = -1, z = -1; for (let i = 0; i < n; i++) if (ada(i)) { if (a < 0) a = i; z = i; } else if (a >= 0 && i - z > celah) { O.push([a, z]); a = -1; } if (a >= 0) O.push([a, z]); return O; };
    const sm = [Math.round(xk + (w - xk) * .35), Math.round(w * .985)], baris = kel(h, y => { let n = 0; for (let x = sm[0]; x < sm[1]; x++) n += T[y * w + x]; return n >= 3; }, 2).filter(([a, z]) => z - a >= 5 && z - a < h * .06).map(([a, z]) => (a + z) / 2);
    // tulisan sumbu waktu (bawah): baris tulisan terakhir yang melebar di bawah lilin terendah
    const x0 = Math.max(0, Math.round(lilin[0].x - lb / 2)), yb = Math.max(...lilin.map(o => o.lo), ...vol.map(o => o.y1)), pita = kel(h, y => { if (y <= yb + 3) return false; let n = 0; for (let x = x0; x < xk; x++) n += T[y * w + x]; return n >= 6 && n < w * .5; }, 2).filter(([a, z]) => z - a >= 6 && z - a < h * .05);
    let kolom = []; for (const [a, z] of pita) { const k = kel(w, x => { if (x < x0) return false; for (let y = a; y <= z; y++) if (T[y * w + x]) return true; return false; }, Math.max(6, (z - a) * .8)).filter(([p, q]) => q - p >= 8 && q - p < w * .12).map(([p, q]) => (p + q) / 2).filter(v => v <= xk + w * .035); if (k.length >= 3 && k.length >= kolom.length) kolom = k; }
    return { w, h, lilin, jarak: jr, baris, kolom, xk, volume: vol.map(o => ({ x: o.xc, t: o.tg, naik: o.k === 1 })) };
  }
  /* garis lurus yang paling banyak dilewati pasangan (letak, angka); angka yang salah baca tersisih sendiri */
  function garis(P, N, tol, min) {
    let T = null; for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) for (let a = 0; a < N.length; a++) for (let b = a + 1; b < N.length; b++) {
      const m = (N[b] - N[a]) / (P[j] - P[i]); if (!m) continue; const c = N[a] - m * P[i]; let n = 0, e = 0, q = 0; const pakai = new Set();
      for (const v of N) { let t = 1e9, k = -1; for (let u = 0; u < P.length; u++) { const z = Math.abs((v - c) / m - P[u]); if (z < t) { t = z; k = u; } } if (t <= tol && !pakai.has(k)) { pakai.add(k); n++; e += t; } } q = n - e / (n || 1) / tol;   // satu letak hanya untuk satu angka
      if (!T || q > T.q) T = { q, n, m, c, e: e / (n || 1) };
    } return T && T.n >= min ? T : null;
  }
  const BL = { jan: 0, feb: 1, peb: 1, mar: 2, apr: 3, may: 4, mei: 4, jun: 5, jul: 6, aug: 7, agu: 7, ags: 7, agt: 7, sep: 8, oct: 9, okt: 9, nov: 10, dec: 11, des: 11 }, NB = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"];
  /* tinggi batang volume: hari terakhir dan rata-rata 5 hari dibandingkan 20 hari sebelumnya */
  function volume(p, Q) { const V = Q.map(q => { const v = p.volume.filter(o => Math.abs(o.x - q.x) <= p.jarak * .5); return v.length ? Math.max(...v.map(o => o.t)) : 0; }), rr = a => a.reduce((x, y) => x + y, 0) / a.length, n = V.length; if (n < 26) return null; const d = rr(V.slice(-21, -1)); return d ? { akhir: V[n - 1] / d, lima: rr(V.slice(-5)) / rr(V.slice(-25, -5)) } : null; }
  function hitung(p, s) {
    if (!p) return null; const N = [...new Set((s?.harga || []).map(Number).filter(v => isFinite(v) && v > 0))]; if (N.length < 3) return null;
    const lin = garis(p.baris, N, 2.2, 3), lg = garis(p.baris, N.map(Math.log), 2.2, 4); let f = lin, F = y => lin.m * y + lin.c;
    if (lg && (!lin || lg.n > lin.n + 1)) { f = lg; F = y => Math.exp(lg.m * y + lg.c); }
    if (!f || f.n < Math.max(3, N.length * .55) || (f === lin && lin.m >= 0)) return null;
    const Q = p.lilin.map(o => ({ x: o.x, naik: o.naik, h: F(o.hi - .5), l: F(o.lo + .5), o: F(o.naik ? o.bw : o.at), c: F(o.naik ? o.at : o.bw) })), n = Q.length, ak = Q[n - 1].c; if (!(ak > 0)) return null;
    // tanggal: label bulan pada sumbu waktu, dicocokkan dengan cara yang sama
    let bulan = () => ""; const W = []; let th = 0, lalu = -1, thn = null; for (const t of s?.waktu || []) { const a = String(t).toLowerCase().match(/[a-z]{3}/), y = String(t).match(/^\s*(20\d\d)\s*$/), b = y ? 0 : a && a[0] in BL && !/\d/.test(t) ? BL[a[0]] : null; if (b !== null) { if (b <= lalu) th++; lalu = b; if (y) thn = +y[1] - th; } W.push(b === null ? null : th * 12 + b); }
    // jumlah tulisan yang dibaca harus sama dengan yang terlihat, kalau tidak bulannya bisa bergeser satu
    if (W.length >= 3 && W.length === p.kolom.length) {
      const A = W.map((v, i) => [p.kolom[i], v]).filter(a => a[1] !== null), k = A.length, sx = A.reduce((a, b) => a + b[0], 0) / k, sy = A.reduce((a, b) => a + b[1], 0) / k, m = A.reduce((a, b) => a + (b[0] - sx) * (b[1] - sy), 0) / A.reduce((a, b) => a + (b[0] - sx) ** 2, 0), c = sy - m * sx, e = Math.max(...A.map(a => Math.abs(m * a[0] + c - a[1])));
      if (k >= 3 && m > 0 && e < Math.max(.45, 1.2 * (A[k - 1][1] - A[0][1]) / k * .4)) bulan = x => { let i = A.findIndex(a => a[0] > x); i = i < 0 ? k - 1 : Math.max(i, 1); const [a, b] = [A[i - 1], A[i]], v = a[1] + (x - a[0]) / (b[0] - a[0]) * (b[1] - a[1]), n = Math.floor(v), q = v - n; return `${q < .34 ? "awal" : q < .67 ? "pertengahan" : "akhir"} ${NB[((n % 12) + 12) % 12]}${thn === null ? "" : " " + (thn + Math.floor(n / 12))}`; };
    }
    // titik balik (zigzag): berbalik sedikitnya 4 kali gerak harian rata-rata
    const atr = Q.slice(1).reduce((a, q, i) => a + Math.max(q.h, Q[i].c) - Math.min(q.l, Q[i].c), 0) / (n - 1), amb = Math.max(atr * 2.6, ak * .025), Z = []; let hi = 0, lo = 0, ar = 0;
    for (let i = 1; i < n; i++) { if (Q[i].h > Q[hi].h) hi = i; if (Q[i].l < Q[lo].l) lo = i; if (ar >= 0 && Q[hi].h - Q[i].l > amb && i > hi) { Z.push({ i: hi, v: Q[hi].h, t: 1 }); ar = -1; lo = i; hi = i; } else if (ar <= 0 && Q[i].h - Q[lo].l > amb && i > lo) { Z.push({ i: lo, v: Q[lo].l, t: -1 }); ar = 1; hi = i; lo = i; } }
    const Pk = Z.filter(z => z.t > 0), Lb = Z.filter(z => z.t < 0), grup = (a, naik) => { const O = []; for (const z of [...a].sort((x, y) => x.v - y.v)) { const g = O[O.length - 1]; if (g && z.v - g.v[0] <= ak * .018) { g.v.push(z.v); g.i.push(z.i); } else O.push({ v: [z.v], i: [z.i] }); } return O.map(g => ({ a: Math.min(...g.v), b: Math.max(...g.v), n: g.v.length, t: Math.max(...g.i) })).sort((x, y) => naik ? x.a - y.a : y.b - x.b); };
    const semua = grup(Z), atas = semua.filter(g => g.b > ak + atr * .25).sort((x, y) => x.a - y.a).slice(0, 3), bawah = semua.filter(g => g.a < ak - atr * .25).sort((x, y) => y.b - x.b).slice(0, 3);
    const rt = k => n >= k ? Q.slice(-k).reduce((a, q) => a + q.c, 0) / k : null; let rsi = null; if (n > 30) { let u = 0, d = 0; for (let i = 1; i <= 14; i++) { const g = Q[i].c - Q[i - 1].c; g > 0 ? u += g : d -= g; } u /= 14; d /= 14; for (let i = 15; i < n; i++) { const g = Q[i].c - Q[i - 1].c; u = (u * 13 + Math.max(g, 0)) / 14; d = (d * 13 + Math.max(-g, 0)) / 14; } rsi = d ? 100 - 100 / (1 + u / d) : 100; }
    const mx = Q.reduce((a, q, i) => q.h > Q[a].h ? i : a, 0), mn = Q.reduce((a, q, i) => q.l < Q[a].l ? i : a, 0); let jt = 1; for (let i = 2; i < n; i++) if (Q[i].c / Q[i - 1].c < Q[jt].c / Q[jt - 1].c) jt = i;
    return { n, akhir: ak, naikAkhir: Q[n - 1].naik, tertinggi: { v: Q[mx].h, w: bulan(Q[mx].x) }, terendah: { v: Q[mn].l, w: bulan(Q[mn].x) }, puncak: Pk.slice(-4).map(z => ({ v: z.v, w: bulan(Q[z.i].x) })), lembah: Lb.slice(-4).map(z => ({ v: z.v, w: bulan(Q[z.i].x) })), atas: atas.map(g => ({ ...g, w: bulan(Q[g.t].x) })), bawah: bawah.map(g => ({ ...g, w: bulan(Q[g.t].x) })),
      ma20: rt(20), ma50: rt(50), rsi, atr: atr / ak * 100, u20: n > 20 ? (ak / Q[n - 21].c - 1) * 100 : null, u5: (ak / Q[n - 6].c - 1) * 100, jatuh: { v: (Q[jt].c / Q[jt - 1].c - 1) * 100, w: bulan(Q[jt].x) }, awal: Q[0].c, mulai: bulan(Q[0].x), selesai: bulan(Q[n - 1].x), cocok: f.n, galat: f.e, log: f === lg, lilin: Q, vol: p.volume.length > n * .6 ? volume(p, Q) : null };
  }
  /* hasil hitungan -> kalimat untuk asisten. o = {kode, jangka, id: saham Indonesia, harga: harga terakhir di situs} */
  function uraikan(r, o = {}) {
    const f = (v, d = 0) => v.toLocaleString("id-ID", { minimumFractionDigits: d, maximumFractionDigits: d }), tik = v => { if (o.id) { const t = v < 200 ? 1 : v < 500 ? 2 : v < 2000 ? 5 : v < 5000 ? 10 : 25; return "Rp" + f(Math.round(v / t) * t); } return f(v, v < 10 ? 3 : v < 1000 ? 1 : 0); };
    const ps = v => (v < 0 ? "turun " : "naik ") + f(Math.abs(v), 1) + "%", kp = x => x.w ? ` (${x.w})` : "", ar = g => (tik(g.a) === tik(g.b) ? tik(g.a) : `${tik(g.a)} sampai ${tik(g.b)}`) + ` (${g.n > 1 ? g.n + " kali harga berbalik di sini, terakhir" : "titik balik"}${g.w ? " " + g.w : ""})`;
    const P = r.puncak, L = r.lembah, n = P.length, m = L.length, a = r.akhir; let pola = "titik baliknya terlalu sedikit untuk menilai pola";
    if (n > 1 && m > 1) { const hh = P[n - 1].v > P[n - 2].v * 1.004, hl = L[m - 1].v > L[m - 2].v * 1.004; pola = hh && hl ? "puncak dan lembah terbaru sama-sama lebih tinggi, tren jangka pendek NAIK" : !hh && !hl ? "puncak dan lembah terbaru sama-sama lebih rendah, tren jangka pendek TURUN" : hl ? "lembah naik tetapi puncak turun, harga MENYEMPIT dan belum memilih arah" : "puncak naik tetapi lembah turun, gerak harga MELEBAR dan tidak stabil"; }
    const rg = (a - r.terendah.v) / (r.tertinggi.v - r.terendah.v) * 100, ma = [["rata-rata 20 lilin", r.ma20], ["rata-rata 50 lilin", r.ma50]].filter(x => x[1]);
    return ["BACAAN CHART (diukur dari piksel gambar dan dicocokkan dengan " + r.cocok + " angka pada sumbu harga, jadi angkanya boleh dipakai langsung)",
      `Gambar: ${o.kode || "kode tidak terbaca"}, jangka waktu ${o.jangka || "tidak terbaca"}, ${r.n} lilin${r.mulai ? `, dari ${r.mulai} sampai ${r.selesai}` : ""}.`,
      `Harga terakhir ${tik(a)}, ${ps(r.u5)} dari 5 lilin sebelumnya${r.u20 === null ? "" : ` dan ${ps(r.u20)} dari 20 lilin sebelumnya`}.`,
      `Tertinggi pada gambar ${tik(r.tertinggi.v)}${kp(r.tertinggi)}, terendah ${tik(r.terendah.v)}${kp(r.terendah)}. Harga sekarang berada di ${f(rg)}% dari rentang itu (0% = terendah, 100% = tertinggi).`,
      `Puncak berurutan: ${P.map(x => tik(x.v) + kp(x)).join(", ") || "tidak ada"}. Lembah berurutan: ${L.map(x => tik(x.v) + kp(x)).join(", ") || "tidak ada"}. Pola: ${pola}.`,
      `Area resisten dari yang terdekat: ${r.atas.map(ar).join("; ") || "tidak ada, harga di atas semua titik balik pada gambar"}.`,
      `Area support dari yang terdekat: ${r.bawah.map(ar).join("; ") || "tidak ada, harga di bawah semua titik balik pada gambar"}.`,
      ma.length ? `${ma.map(x => `${x[0]} ${tik(x[1])} (harga ${a > x[1] ? "di atas" : "di bawah"}nya)`).join(", ")}${r.rsi === null ? "" : `. RSI 14: ${f(r.rsi)} (${r.rsi >= 70 ? "jenuh beli" : r.rsi <= 30 ? "jenuh jual" : r.rsi >= 55 ? "momentum cukup kuat, belum jenuh beli" : r.rsi <= 45 ? "momentum lemah, belum jenuh jual" : "netral"})`}.` : "",
      `Gerak rata-rata per lilin ${f(r.atr, 1)}% dari harga. Penurunan satu lilin terbesar ${f(Math.abs(r.jatuh.v), 1)}%${kp(r.jatuh)}.`,
      r.vol ? `Volume lilin terakhir ${f(r.vol.akhir, 1)} kali rata-rata 20 lilin; lima lilin terakhir ${f(r.vol.lima, 1)} kali rata-ratanya.` : "Batang volume tidak terlihat pada gambar.",
      o.harga ? (Math.abs(a / o.harga - 1) < .03 ? "Harga terakhir pada gambar cocok dengan harga di situs." : Math.abs(a / o.harga - 1) < .1 ? "" : `Harga terakhir pada gambar berbeda ${f(Math.abs(a / o.harga - 1) * 100)}% dari harga di situs, jadi gambarnya mungkin bukan data terbaru.`) : ""].filter(Boolean).join("\n");
  }
  R.BacaChart = { piksel, hitung, uraikan, garis };
})(typeof window === "undefined" ? globalThis : window);
