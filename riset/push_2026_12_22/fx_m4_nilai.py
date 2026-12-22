import os, sys, itertools, pickle, numpy as np, pandas as pd
os.environ.setdefault("EXT", "/home/claude/extx"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_m2 as M, fx_h2 as G, fx_f1 as F, inti, bongkar as K
def sh(t, a, b=2027, q="r"): y = [x for x in t if G.TS(a) <= x["t0"] < G.TS(b)]; s = pd.Series([x[q] for x in y], [x["t1"] // 86400 for x in y]).groupby(level=0).sum(); D = (b - a) * 365.25 - (48 if b == 2027 else 0); return s.sum() / D / np.sqrt((s ** 2).sum() / D) * 365.25 ** .5
def lapor(P, D=15, dasar=2003, **k):
    t, TB = M.wf(P, D, dasar=dasar, **k)
    for y in (2015, 2019, 2023, 2026): print("bobot", y, {a: round(float(b), 2) for a, b in sorted(TB[y].items(), key=lambda q: -q[1])})
    for a in (2019, 2015): o = M.nilai(t, a); print(a, "normal", F.fmt(o[0])); print(a, "stres ", F.fmt(o[1]))
    print("Sharpe 2015-26", round(sh(t, 2015), 2), "2019-26", round(sh(t, 2019), 2)); return t
def dataran(P, DD=(12, 15, 18), dasar=2003, **k):
    ok = 0
    for D, j, am in itertools.product(DD, (None, 6), (0, .3)):
        t2, _ = M.wf(P, D, j, am, dasar=dasar, **k); o, o9 = M.nilai(t2, 2015), M.nilai(t2, 2019); ok += o[0]["n_lolos"] == 7; g = lambda o: [a for a, v in o[0]["lolos"].items() if not v]
        print("dataran", D, j, am, f"2015-26 {o[0]['n_lolos']}/7 {g(o)} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus {o[0]['minus']} | 2019-26 {o9[0]['n_lolos']}/7 {g(o9)} {o9[0]['persen']:+.1f}% DD {o9[0]['dd']:.1f} | stres {o[1]['persen']:+.1f}%")
    print("dataran lolos", ok, "/12")
if __name__ == "__main__": P = pickle.load(open(K.EXT + "/kolam4.pkl", "rb")); lapor(P); dataran(P)
