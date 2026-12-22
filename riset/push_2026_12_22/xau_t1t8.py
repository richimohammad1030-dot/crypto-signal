"""X1: XAU T1-T8 di dua sumber data, seleksi WF gabungan. Tahap 1 (bahan) disimpan di $EXT/x1_bahan.pkl."""
import sys, os, itertools, pickle, importlib.util as iu, numpy as np, pandas as pd
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); X = f"{REPO}/riset/xau/eksperimen"; EXT = os.environ.get("EXT", "/home/claude/ext")
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", X, f"{REPO}/riset/xau/massal"]
import xau as B, inti, audit_mesin as m
def mod(n, f): s = iu.spec_from_file_location(n, f"{X}/{f}"); q = iu.module_from_spec(s); s.loader.exec_module(q); return q
STRES = .03
def sumber():
    D, A, F = B.muat(None); yield "duka", D, A, F
    z = np.load(EXT + "/m5/XAUUSD.npz"); k = z["t"] // 3600; u, s = np.unique(k, return_index=True); e = np.append(s[1:], len(k)); n = np.add.reduceat(z["n"], s)
    H = [x[n >= 5] for x in (u * 3600.0, z["o"][s], np.maximum.reduceat(z["h"], s), np.minimum.reduceat(z["l"], s), z["c"][e - 1])]; c = D[0] < H[0][0]
    D2 = [np.concatenate([D[i][c], H[i]]) for i in range(5)]; A2 = np.array(m.atr(list(D2[2]), list(D2[3]), list(D2[4]), B.gb.ATR_N)); yield "hist", D2, A2, m.fitur(D2, A2)
def tx(D):
    """tren emas multi-hari dari H1; keputusan memakai hari yang sudah tutup, masuk open 00:00 UTC. r dalam R (3 ATR20 D1), biaya $0,40; sw = biaya swap long 6%/thn dalam R."""
    t = np.asarray(D[0]).astype(np.int64); d = t // 86400; wd = (d + 3) % 7; d = np.where(wd == 6, d + 1, d); k = wd != 5
    f = pd.DataFrame(dict(d=d[k], o=D[1][k], h=D[2][k], l=D[3][k], c=D[4][k], a=((t % 86400 // 3600 == 0) & (wd != 6))[k])); g = f.groupby("d"); q = pd.DataFrame(dict(o=g.o.first(), h=g.h.max(), l=g.l.min(), c=g.c.last()))
    q.loc[f[f.a].d.values, "o"] = f[f.a].o.values; pc = q.c.shift(1); at = pd.concat([q.h - q.l, (q.h - pc).abs(), (q.l - pc).abs()], axis=1).max(axis=1).rolling(20).mean().shift(1).values
    s = np.sign(sum(np.sign(q.c / q.c.shift(n) - 1) for n in (20, 60, 120))).shift(1).fillna(0).values; o, h, l, c, ix = q.o.values, q.h.values, q.l.values, q.c.values, q.index.values; out = []; k = 0; mati = 0
    def tutup(i, x, jam): out.append(dict(t0=int(ix[i0]) * 86400, t1=int(ix[i]) * 86400 + jam, r=(k * (x - e) - .40) / r0, sw=(.06 if k > 0 else .01) * (ix[i] - ix[i0]) / 365 * e / r0, w=1.0, strat="TX"))
    for i in range(125, len(q)):
        if k and s[i] != k: tutup(i, o[i], 0); k = 0
        if mati and s[i] != mati: mati = 0
        if not k and s[i] and s[i] != mati and at[i] > 0: k, e, r0, i0 = int(s[i]), o[i], 3 * at[i], i; sp = e - k * r0
        if k and (l[i] <= sp if k > 0 else h[i] >= sp): tutup(i, sp if (o[i] - sp) * k > 0 else o[i], 43200); mati = k; k = 0
    return out
KUN = [None, (3, .3, .15), (5, .3, .15), (5, .5, .2)]
def tahan(D, x, hari=5, tr=1.0):
    """trade yang di 23:00 masih terbuka dilanjutkan maks `hari` hari, SL trailing tr x r0 dari harga terbaik (dinaikkan di candle berikutnya)."""
    t, o, h, l, c = D; i = int(np.searchsorted(t, x["t1"])); d, e, r0 = x["d"], x["e"], x["r0"]; best = c[i]; sl = max(e - r0, best - tr * r0) if d > 0 else min(e + r0, best + tr * r0); end = t[i] + hari * 86400; ex, t1 = c[-1], t[-1]
    for q in range(i + 1, len(t)):
        if (o[q] - sl) * d <= 0: ex, t1 = o[q], t[q]; break
        if (l[q] <= sl if d > 0 else h[q] >= sl): ex, t1 = sl, t[q]; break
        if t[q] >= end: ex, t1 = c[q], t[q]; break
        best = max(best, h[q]) if d > 0 else min(best, l[q]); sl = max(sl, best - tr * r0) if d > 0 else min(sl, best + tr * r0)
    return dict(x, ex=ex, t1=t1, why="TAHAN", R=(ex - e) * d / r0)
def bahan():
    p = EXT + "/x4_bahan.pkl"
    if os.path.exists(p): return pickle.load(open(p, "rb"))
    W = mod("w", "edge_baru_wf_2026-12-03d.py"); R = {}
    for nm, D, A, F in sumber():
        E, MD = W.LP.Eng(D, A, F), W.E2.Modul2(D, A); asli = E.L.nyata; lama = [tahan(D, x) if x["strat"] in ("MR", "SUS") and x["why"] == "TUTUP" else x for x in asli]; idt = MD.jalan([v for v in W.E2.SEMUA if W.E2.nama(v) == "ID"][0]); b = {}
        for hd, rez, mo, kn in itertools.product((0, 1), ((1, 1), (1, 0)), (.5, 1.0), KUN):
            E.L.nyata = lama if hd else asli; E.L._jl = {}
            b[f"th{hd} rez{rez[0]}{rez[1]} ID{mo} kun{'-'.join(map(str, kn)) if kn else 0}"] = [dict(t0=int(x["t0"]), t1=int(x["t1"]), r=float(x["r"]), w=float(x["w"]), strat=x.get("strat")) for x in W.gabung(E, [(idt, mo)], rez, kn)]
        R[nm] = (b, tx(D)); print(nm, len(b), {k: round(sum(x["r"] for x in b[k] if x["t0"] > 1420070400) / 11.87, 1) for k in ("th0 rez10 ID1.0 kun0", "th1 rez10 ID1.0 kun0")}, "R/thn 2015+", flush=True)
    pickle.dump(R, open(p, "wb")); return R
if __name__ == "__main__":
    R = bahan()
    for nm, (b, t) in R.items():
        for a, z in (("2005-01-01", "2015-01-01"), ("2015-01-01", "2026-11-13")):
            for sw in (0, 1): n = inti.nilai([dict(x, r=x["r"] - sw * x["sw"]) for x in t], .5, a, z); print(nm, a[:4], "TX swap" if sw else "TX", f"n {n['n']} WR {n['wr']:.2f} PF {n['pf']:.2f} {n['rthn']:+.1f}R/thn DD {n['ddR']:.1f}R")
