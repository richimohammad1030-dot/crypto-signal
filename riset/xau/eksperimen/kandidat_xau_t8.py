"""KANDIDAT XAU-T8 untuk bayangan harian (uji maju sejak 23 Des 2026). Emas saja: mesin live v2 + modul ID + kunci saat runtun + revenge/susulan
+ tren emas multi-hari (TX). Rata-rata 5 konfigurasi (kandidat_xau_t8.json: 2026 & 2027, DIPILIH ULANG & dibekukan 22 Des 2026 sore dgn data 2023 yang
sudah diperbaiki; aturan pilih tidak berubah: riset/push_2026_12_22/xau_t8_pilih.py; 2028 dst dipilih tiap 1 Jan).
Risiko nyata maks 1,0%/trade (DISETUJUI pemilik 22 Des 2026 khusus versi ini; bot live tidak berubah). Bukti: riset/push_2026_12_22/LAPORAN_T1T8.md."""
import os, sys, json, importlib.util as iu, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RISET = os.path.abspath(os.path.join(HERE, "..", "..")); sys.path[:0] = [RISET, os.path.join(RISET, "massal"), HERE, os.path.join(RISET, "xau", "massal")]
import cepat_t8 as Q, inti
TX_MAKS = 1794441600
def tx(D, terbuka=False):
    t = np.asarray(D[0]).astype(np.int64); d = t // 86400; wd = (d + 3) % 7; d = np.where(wd == 6, d + 1, d); k = wd != 5
    f = pd.DataFrame(dict(d=d[k], o=D[1][k], h=D[2][k], l=D[3][k], c=D[4][k], a=((t % 86400 // 3600 == 0) & (wd != 6))[k])); g = f.groupby("d"); q = pd.DataFrame(dict(o=g.o.first(), h=g.h.max(), l=g.l.min(), c=g.c.last()))
    q.loc[f[f.a].d.values, "o"] = f[f.a].o.values; pc = q.c.shift(1); at = pd.concat([q.h - q.l, (q.h - pc).abs(), (q.l - pc).abs()], axis=1).max(axis=1).rolling(20).mean().shift(1).values
    s = np.sign(sum(np.sign(q.c / q.c.shift(n) - 1) for n in (20, 60, 120))).shift(1).fillna(0).values; o, h, l, ix = q.o.values, q.h.values, q.l.values, q.index.values; out = []; k = 0; mati = 0
    def tutup(i, x, jam): out.append(dict(t0=int(ix[i0]) * 86400, t1=int(ix[i]) * 86400 + jam, r=(k * (x - e) - .40) / r0, w=1.0, strat="TX"))
    for i in range(125, len(q)):
        if k and s[i] != k: tutup(i, o[i], 0); k = 0
        if mati and s[i] != mati: mati = 0
        if not k and s[i] and s[i] != mati and at[i] > 0: k, e, r0, i0 = int(s[i]), o[i], 3 * at[i], i; sp = e - k * r0
        if k and (l[i] <= sp if k > 0 else h[i] >= sp): tutup(i, sp if (o[i] - sp) * k > 0 else o[i], 43200); mati = k; k = 0
    return out                                        # posisi yang masih terbuka tidak dihitung
def trades(D, A, F, mulai_thn, akhir=None):
    s = iu.spec_from_file_location("wt8", os.path.join(HERE, "edge_baru_wf_2026-12-03d.py")); W = iu.module_from_spec(s); s.loader.exec_module(W)
    CF = json.load(open(os.path.join(HERE, "kandidat_xau_t8.json"))); E, MD = W.LP.Eng(D, A, F), W.E2.Modul2(D, A); idt = MD.jalan([v for v in W.E2.SEMUA if W.E2.nama(v) == "ID"][0]); T = tx(D); out = []
    for Y in range(mulai_thn, inti.tahun(D[0][-1]) + 1):
        K = CF.get(str(Y)) or CF[max(CF)]; gb = {}
        for c in K:
            z, ID, ku = c["basis"].split(); kn = None if ku == "kun0" else tuple(float(v) if i else int(v) for i, v in enumerate(ku[3:].split("-")))
            X = [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), s=x.get("strat")) for x in W.gabung(E, [(idt, float(ID[2:]))], (int(z[3]), int(z[4])), kn)] + ([dict(t0=float(x["t0"]), t1=float(x["t1"]), r=x["r"] * c["tx"], s="TX") for x in T] if c["tx"] else [])
            X = sorted([x for x in X if akhir is None or x["t0"] < akhir], key=lambda x: x["t0"]); a, b, r = (np.array([x[k] for x in X]) for k in ("t0", "t1", "r")); y0 = np.array([inti.tahun(v) for v in a]); y1 = np.array([inti.tahun(v) for v in b]); w = r * Q.pipa(a, b, r, y0, y1, c["jeda"], c["kunci"][0], float(c["kunci"][1]), c["kunci"][2], True, 10)
            for i in np.flatnonzero((y0 == Y) & (w != 0)): v = gb.setdefault((a[i], X[i]["s"]), [0.0, 0.0]); v[0] += w[i] * c["m"] / len(K); v[1] = max(v[1], b[i])
        out += [dict(t0=k[0], t1=v[1], R=float(v[0]), r0=1e12, w=1.0, strat=k[1], d=0) for k, v in gb.items()]
    return sorted(out, key=lambda x: x["t0"])
