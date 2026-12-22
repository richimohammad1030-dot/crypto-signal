import os, sys, pickle, numpy as np, pandas as pd
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "riset/massal", "riset"]; import inti, cepat as Q
E = "/home/claude/ext/"; AK = 1794441600; TS = lambda y: float(inti.ts(f"{y}-01-01")); B = pickle.load(open(E + "fx_base10.pkl", "rb")); O2 = pickle.load(open(E + "f2_bahan.pkl", "rb"))["0"]; G = pickle.load(open(E + "g2_bahan.pkl", "rb"))
import fx_f1 as F
def T(t, st, nm): return [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - st, sw=float(x.get("sw", 0)), s=nm, p=x["pair"]) for x in t if x["t0"] < AK]
KP = {"FX": T([x for x in B if x["strat"] == "B3" or (x["strat"] == "SUS" and x["t0"] % 86400 < 50400)], .05, "FX"), "OIL": T([x for x in O2 if x["kl"] == "OIL" and x["strat"] == "SUS"], .05, "OIL"),
      "DI": T(F.DI, .03, "DI"), "NO": T(G["NO"][((.6, .2), None)], .03, "NO"), "TR": T(G["TR"][(.5, 1)], .03, "TR")}
hd = np.arange(14975, 20770)
def hr(t, k="r"):
    a = np.zeros(len(hd))
    for x in t:
        i = int(x["t1"]) // 86400 - 14975
        if 0 <= i < len(a): a[i] += x[k]
    return a
I0 = hd < TS(2019) // 86400; V = {k: hr(t)[I0].std() for k, t in KP.items()}
def gabung(bobot):
    X = []
    for k, w in bobot.items():
        if w: X += [dict(x, r=x["r"] * w / V[k], rs=x["rs"] * w / V[k], sw=x["sw"] * w / V[k]) for x in KP[k]]
    return sorted(X, key=lambda x: x["t1"])
def dd(t, k, a, b): v = np.cumsum([x[k] for x in t if TS(a) <= x["t0"] < TS(b)]); return float((np.maximum.accumulate(np.r_[0, v])[1:] - v).max())
def lapor(nm, bobot, a, b, risk=None, TDD=12, cetak=True):
    t = gabung(bobot); rk = risk or TDD / dd(t, "rs", 2011, 2019); o = []
    for k in ("r", "rs"): o.append(inti.nilai([dict(t0=x["t0"], t1=x["t1"], r=x[k]) for x in t], rk, f"{a}-01-01", f"{b}-01-01", 3))
    if cetak: print(f"{nm} {a}-{b-1} risiko/unit {rk:.3f}% (FX per trade {rk * bobot.get('FX', 0) / V['FX']:.2f}%)"); print("   normal", F.fmt(o[0])); print("   stres ", F.fmt(o[1]))
    return rk, o
if __name__ == "__main__":
    print("korelasi harian IS", pd.DataFrame({k: hr(t)[I0] for k, t in KP.items()}).corr().round(2).to_dict()); [print(k, "IS Sharpe", round(hr(t)[I0].mean() / V[k] * 365.25 ** .5, 2)) for k, t in KP.items()]
    W = {k: 1.0 for k in KP}; rk, _ = lapor("G2 1/N", W, 2011, 2019)
    if "BUKA" in sys.argv: lapor("G2 1/N", W, 2019, 2027, rk); [print(k, "OOS Sharpe", round(hr(t)[~I0].mean() / hr(t)[~I0].std() * 365.25 ** .5, 2), {y: round(sum(x["r"] for x in t if inti.tahun(x["t1"]) == y), 1) for y in range(2019, 2027)}) for k, t in KP.items()]
