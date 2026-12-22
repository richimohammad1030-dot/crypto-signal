"""Nilai gabungan komponen babak 3 (bobot vol IS sama). lapor(daftar komponen, a, b)."""
import os, sys, pickle, numpy as np, pandas as pd
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "riset/massal", "riset"]; import inti, fx_f1 as F
E = "/home/claude/ext/"; TS = lambda y: float(inti.ts(f"{y}-01-01")); ST = dict(SUS=.05, B3=.05, BS=.05, SX=.05, OIL=.05)
def siap(t, nm): return [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - ST.get(nm, .03), s=nm, p=x["pair"], u=x.get("u", 0)) for x in t]
def vol(t): s = pd.Series([x["r"] for x in t if TS(2011) <= x["t0"] < TS(2019)], [x["t1"] // 86400 for x in t if TS(2011) <= x["t0"] < TS(2019)]).groupby(level=0).sum(); return float(np.sqrt((s ** 2).sum() / (8 * 365.25)))
def cap(t, n):
    """maks n posisi FX terbuka searah USD (u != 0)."""
    buka, out = [], []
    for x in sorted(t, key=lambda x: x["t0"]):
        buka = [y for y in buka if y["t1"] > x["t0"]]
        if n and x["u"] and sum(y["u"] == x["u"] for y in buka) >= n: continue
        buka.append(x); out.append(x)
    return out
def gabung(K, n=0, w=None): L = [siap(t, nm) for nm, t in K.items()]; return cap([dict(x, r=x["r"] / vol(t) * (w or {}).get(x["s"], 1), rs=x["rs"] / vol(t) * (w or {}).get(x["s"], 1), v=vol(t) / (w or {}).get(x["s"], 1)) for t in L for x in t], n)
def dd(t, k): v = np.cumsum([x[k] for x in sorted(t, key=lambda x: x["t1"]) if TS(2011) <= x["t0"] < TS(2019)]); return float((np.maximum.accumulate(np.r_[0, v])[1:] - v).max())
def risiko(t, TDD=15, mx=.75): return min(TDD / dd(t, "rs"), mx * min(x["v"] for x in t))
def lapor(t, rk, a, b, cetak=True):
    o = [inti.nilai([dict(t0=x["t0"], t1=x["t1"], r=x[k]) for x in t], rk, f"{a}-01-01", f"{b}-01-01", 3) for k in ("r", "rs")]
    if cetak: print(f"{a}-{b - 1} risiko/trade", {s: round(rk / next(x["v"] for x in t if x["s"] == s), 2) for s in sorted({x["s"] for x in t})}); print("  normal", F.fmt(o[0])); print("  stres ", F.fmt(o[1]))
    return o
if __name__ == "__main__":
    H = pickle.load(open(E + "h_bahan.pkl", "rb")); t = gabung({"SUS": H[("SUS", 1.0)], "DIP": H[("DIP", 10)]}); lapor(t, risiko(t), 2011, 2019)
