import os, sys, pickle, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "fx", "eksperimen")]
import t7_keluar_fx as T, backtest as B, inti
SP = dict(SPXUSD=.6, NSXUSD=2, GRXEUR=3, UKXGBP=2, FRXEUR=2, JPXJPY=10, HKXHKD=10, AUXAUD=3, WTIUSD=.04, BCOUSD=.04, XAGUSD=.03, XAUUSD=.40); KL = {**{k: "IDX" for k in list(SP)[:8]}, "WTIUSD": "OIL", "BCOUSD": "OIL", "XAGUSD": "LOG", "XAUUSD": "LOG"}
LP = {"0": None, "k75": (.75, .4, 1.5, .5), "k50": (.5, .2, None, 0), "k30": (.3, .15, None, 0)}; O = {l: [] for l in LP}
for p, s in SP.items():
    z = np.load(f"/home/claude/ext/m5/{p}.npz"); B.PIP[p] = 1.0; B.SPREAD[p] = s; P = B.Pair(p, np.column_stack([z[k] for k in "tohlc"])); P.spread = s; b = [x for x in T.mentah([P]) if x["t0"] < 1794441600]; jl = T.pembuat_jalur([P])
    for l, a in LP.items(): O[l] += [dict(t0=int(x["t0"]), t1=int(x["t1"]), r=float(x["r"]), strat=x["strat"], pair=p, w=1.0, kl=KL[p], sp=float(x["sp"])) for x in (b if a is None else T.lapis(b, jl, *a))]
    y = [x for x in O["0"] if x["pair"] == p and x["t0"] < 1546300800]; print(p, {q: (len([1 for x in y if x["strat"] == q]), round(sum(x["r"] for x in y if x["strat"] == q), 1)) for q in ("N3", "SUS", "B3")}, "biaya/R", round(np.median([x["sp"] for x in y]), 3), flush=True)
pf = lambda r: sum(v for v in r if v > 0) / max(-sum(v for v in r if v < 0), 1e-9)
for k in ("IDX", "LOG", "OIL"):
    for q in ("N3", "SUS", "B3"):
        t = [x for x in O["0"] if x["kl"] == k and x["strat"] == q]; a = [x["r"] for x in t if x["t0"] < 1420070400]; b = [x["r"] for x in t if 1420070400 <= x["t0"] < 1546300800]
        print(k, q, f"IS PF {pf(a + b):.2f} n {len(a + b)} | 11-14 {sum(a):+.1f}R | 15-18 {sum(b):+.1f}R", "<== LOLOS" if pf(a + b) > 1.1 and sum(a) > 0 and sum(b) > 0 else "")
pickle.dump(O, open("/home/claude/ext/f2_bahan.pkl", "wb"))
