import os, sys, itertools, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_m6 as M6, fx_m7 as M7, fx_m4_nilai as V, fx_m2 as M, fx_h2 as G, fx_f1 as F
BL = {"DIP", "Q1", "Q2", "Q4", "Q5", "N1", "N2", "N7", "ML"}; ARAH = {"K1": 1, "K2": -1, "N4": 1}
def siap(P): return {k: [x for x in v if not (k in BL and x["p"] != "NSXUSD")] for k, v in P.items()}
def lapis(t, idx=1, usd=3):
    buka, out = [], []
    for x in sorted(t, key=lambda x: (x["t0"], x["s"])):
        buka = [y for y in buka if y["t1"] > x["t0"]]; k = "I" if x["s"] in BL else None; u = 0 if k or "USD" not in x["p"] or x["p"][:3] in ("NSX", "SPX", "WTI", "BCO") else x["u"] or (ARAH.get(x["s"], 0) if x["p"] == "USDJPY" else 0)
        if k and sum(y["_k"] == "I" for y in buka) >= idx: continue
        if u and sum(y["_u"] == u for y in buka) >= usd: continue
        x = dict(x, _k=k, _u=u); buka.append(x); out.append(x)
    return out
def satu(P, D=15, j=None, am=.5, nm=150): t, TB = M7.satu(P, D, j, am, nm); return lapis(t), TB
def cetak(t, nm, js=(2015, 2019)):
    for a in js: o = M.nilai(t, a); print(nm, a, "normal", F.fmt(o[0])); print(nm, a, "stres ", F.fmt(o[1]))
    print(nm, "Sharpe", [round(V.sh(t, a), 2) for a in js])
def dataran(P, js=(2015, 2019)):
    ok = 0
    for D, j, am in itertools.product((12, 15, 18), (None, 6), (.3, .5)):
        t, _ = satu(P, D, j, am); L = [M.nilai(t, a) for a in js]; ok += L[0][0]["n_lolos"] == 7; print("dataran", D, j, am, " | ".join(f"{a}-26 {o[0]['n_lolos']}/7 {[q for q, v in o[0]['lolos'].items() if not v]} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus { {y: float(o[0]['thn'][y]) for y in o[0]['minus']} } stres {o[1]['persen']:+.1f}%" for a, o in zip(js, L)))
    print("dataran lolos", ok, "/12")
if __name__ == "__main__":
    P = siap(M6.kolam()); t, TB = satu(P); print("bobot 2026", {a: round(float(b), 2) for a, b in sorted(TB[2026].items(), key=lambda q: -q[1])}); cetak(t, "HistData"); dataran(P)
