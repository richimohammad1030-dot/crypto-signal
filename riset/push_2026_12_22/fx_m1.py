"""M1 = H12 + sleeve arus dana (K1 K2 K5 K6)."""
import os, sys, pickle, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_h12 as Z, fx_h2 as G, fx_h1 as A, inti
KB = pickle.load(open(A.E + "k_bahan.pkl", "rb")); UT = [("K1", (18,)), ("K2", (3, 0)), ("K5", (0,)), ("K6", (12,))]
def k(nm, a): return [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - .05, s=nm, p=x["pair"], u=0, v=1.0) for x in KB[(nm, a)] if x["t0"] < 1794441600]
def sh(t, a, b, q="r"):
    y = [x for x in t if G.TS(a) <= x["t0"] < G.TS(b)]; s = pd.Series([x[q] for x in y], [x["t1"] // 86400 for x in y]).groupby(level=0).sum(); D = (b - a) * 365.25 - (48 if b == 2027 else 0); return float(s.sum() / D / np.sqrt((s ** 2).sum() / D) * 365.25 ** .5)
def mesin(L=UT, dasar=True): return (Z.mesin(3, 1.0) if dasar else []) + [y for q in L for y in k(*q)]
def th(t, s): return {y: round(sum(x["r"] for x in t if x["s"] == s and inti.tahun(x["t1"]) == y), 1) for y in range(2019, 2027)}
if __name__ == "__main__":
    t = mesin(); rk = G.risiko(t); o = G.lapor([x for x in t if not (x['t0'] < G.TS(2019) <= x['t1'])], rk, 2011, 2019); S = sh(t, 2011, 2019); ok = o[0]["n_lolos"] == 7 and S > 1.75; print(f"Sharpe IS {S:.2f} ->", "OOS BOLEH dibuka" if ok else "OOS TIDAK dibuka")
    if ok and "BUKA" in sys.argv:
        for a in (2019, 2015): G.lapor([dict(x, t0=max(x['t0'], G.TS(2019))) if x['t0'] < G.TS(2019) <= x['t1'] else x for x in t], rk, a, 2027)
        print("Sharpe OOS", round(sh(t, 2019, 2027), 2))
        for s in ("SUS", "DIP", "NO", "K1", "K2", "K5", "K6"): z = [dict(x, pair=x["p"]) for x in t if x["s"] == s]; q = A.ringkas(z, .05, 2019, 2027); print("OOS", s, f"n/thn {q['n']:.0f} WR {q['wr']:.2f} PF {q['pf']:.2f} avgR {q['avg']:+.3f} Sharpe {q['sh']:.2f}", th(t, s))
