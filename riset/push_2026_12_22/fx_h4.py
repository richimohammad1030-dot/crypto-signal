import os, sys, pickle, numpy as np
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]; import fx_h1 as A, fx_h2 as G, inti
E = "/home/claude/ext/"; B = [x for x in pickle.load(open(E + "fx_base10.pkl", "rb")) if x["t0"] < 1794441600]; O = pickle.load(open(E + "h6_mentah.pkl", "rb")); HB = pickle.load(open(E + "h_bahan.pkl", "rb")); US = lambda x: x["d"] * (1 if x["pair"].startswith("USD") else -1)
def tp1(L, strat, mb, tp=1.0, jam=14):
    out = []
    for x in L:
        if x["strat"] not in strat or (x["strat"] != "B3" and x["t0"] % 86400 >= jam * 3600) or x["sp"] > mb: continue
        t, o, h, l, c = A.M(x["pair"]); i, j = np.searchsorted(t, x["t0"]) + 1, np.searchsorted(t, x["t1"]); d, e = x["d"], float(x["e"]); q = e + d * tp * float(x["r0"]); r, u = float(x["r"]), x["t1"]
        if j > i:
            b = (h[i:j - 1] >= q) if d > 0 else (l[i:j - 1] <= q)
            if b.any(): r, u = tp - float(x["sp"]), int(t[i + b.argmax()]) + 300
        out.append(dict(t0=x["t0"], t1=u, r=r, pair=x["pair"], strat=x["strat"], u=US(x) if "USD" in x["pair"] and x["pair"][:3] not in ("WTI", "BCO") else 0))
    return out
def cetak(nm, t, st=.05): s = A.ringkas(t, st); print(f"{nm:<26} n/thn {s['n']:.0f} WR {s['wr']:.2f} PF {s['pf']:.2f} avgR {s['avg']:+.3f} Sharpe {s['sh']:.2f} (stres {s['shs']:.2f}) | 11-14 {s['p1']:+.1f}R 15-18 {s['p2']:+.1f}R"); return s
def rata2(t): return [round(float(np.mean([x["r"] for x in t if a <= inti.tahun(x["t0"]) <= b])), 3) for a, b in ((2011, 2014), (2015, 2018))]
if __name__ == "__main__":
    for mb in (.10, .08, .12, 9): a, b = tp1(B, ("SUS", "B3"), mb), tp1(O["SX"] + O["OIL"], ("SUS", "B3"), mb); cetak(f"major biaya<={mb}", a); cetak(f"tambahan biaya<={mb}", b); print("     rata tambahan per paruh", rata2(b)); cetak(f"SUS14 biaya<={mb}", a + b)
    for mb in (.10, .08, .12): cetak(f"UTAMA TP1 biaya<={mb}", tp1(B, ("N3",), mb, jam=24))
