"""H6: mesin SUSULAN + LANJUT yang sama di 7 silang & minyak, TP penuh 1,0R, isi s.d. 21:00 WIB."""
import os, sys, pickle, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "fx", "eksperimen"), os.path.join(H, "..", "massal")]
import t7_keluar_fx as T, backtest as B, fx_h1 as A, bongkar as K, fx_h2 as G
KEL = dict(SX=dict(EURJPY=.025, GBPJPY=.025, AUDJPY=.025, EURGBP=.00025, EURCHF=.00025, AUDNZD=.00025, AUDCAD=.00025), OIL=dict(WTIUSD=.04, BCOUSD=.04)); O = {}
for g, S in KEL.items():
    L = []
    for p, s in S.items():
        z = np.load(f"{K.EXT}/m5/{p}.npz"); B.PIP[p] = 1.0; B.SPREAD[p] = s; P = B.Pair(p, np.column_stack([z[k] for k in "tohlc"])); P.spread = s; L += [x for x in T.mentah([P]) if x["t0"] < 1794441600]
    O[g] = L
pickle.dump(O, open(K.EXT + "/h6_mentah.pkl", "wb"))
def tp1(B_, tp=1.0):
    out = []
    for x in B_:
        if not (x["strat"] == "B3" or (x["strat"] == "SUS" and x["t0"] % 86400 < 50400)): continue
        t, o, h, l, c = A.M(x["pair"]); i, j = np.searchsorted(t, x["t0"]) + 1, np.searchsorted(t, x["t1"]); d, e = x["d"], float(x["e"]); q = e + d * tp * float(x["r0"]); r, u = float(x["r"]), x["t1"]
        if j > i:
            b = (h[i:j - 1] >= q) if d > 0 else (l[i:j - 1] <= q)
            if b.any(): r, u = tp - float(x["sp"]), int(t[i + b.argmax()]) + 300
        out.append(dict(t0=x["t0"], t1=u, r=r, pair=x["pair"], strat=x["strat"], u=0))
    return out
R = {g: tp1(L) for g, L in O.items()}; pickle.dump(R, open(K.EXT + "/h6_bahan.pkl", "wb"))
for g, t in R.items():
    s = A.ringkas(t, .05); print(g, f"n/thn {s['n']:.0f} WR {s['wr']:.2f} PF {s['pf']:.2f} avgR {s['avg']:+.3f} Sharpe {s['sh']:.2f} (stres {s['shs']:.2f}) 2011-14 {s['p1']:+.1f}R 2015-18 {s['p2']:+.1f}R | biaya/R", round(float(np.median([x["sp"] for x in O[g]])), 3))
    for p in KEL[g]: q = A.ringkas([x for x in t if x["pair"] == p], .05); print("   ", p, f"n/thn {q['n']:.0f} WR {q['wr']:.2f} avgR {q['avg']:+.3f}")
