import os, sys, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_m4 as Q, fx_m4_nilai as V
A, KK, H4, X, G, K = Q.A, Q.KK, Q.H4, Q.X, Q.G, Q.K; IDX = Q.IDX
def gab(LL, nm, st):
    """rata-rata varian; trade tumpang tindih di pair sama = satu posisi."""
    n = len(LL); T = {}; o = []
    for L in LL:
        for x in Q.ubah(L, nm, st): T.setdefault(x["p"], []).append(x)
    for p, L in T.items():
        L.sort(key=lambda x: x["t0"]); c = None
        for x in L:
            if c and x["t0"] < c["t1"]: c["r"] += x["r"] / n; c["rs"] += x["rs"] / n; c["t1"] = max(c["t1"], x["t1"])
            else:
                if c: o.append(c)
                c = dict(x, r=x["r"] / n, rs=x["rs"] / n)
        o.append(c)
    return sorted(o, key=lambda x: x["t0"])
def noise(kn):
    n = X.NO[kn]; run = 0; L = []
    for x in sorted(n, key=lambda x: x["t0"]):
        if run < 3: L.append(x)
        run = run + 1 if x["r"] + x["cr"] * .7 / 1.5 < 0 else 0
    return L
def kolam():
    P = {k: v for k, v in pickle.load(open(K.EXT + "/kolam4.pkl", "rb")).items() if k not in ("S", "SI")}; HB = Q.sus_mentah()
    P["SUS"] = G.cap(gab([H4.tp1(HB, ("SUS", "B3"), .10, t) for t in (.75, 1.0, 1.5)], "SUS", .05), 3); P["NO"] = gab([noise(k) for k in X.NO], "NO", .03); P["DIP"] = gab([[y for p in IDX for y in A.dip(p, q)] for q in (5, 10, 15)], "DIP", .03)
    P["BS"] = gab([[y for p in ("AUDNZD", "AUDCAD", "EURGBP", "EURCHF") for y in A.silang(p, z)] for z in (1.5, 2.0, 2.5)], "BS", .05); P["ML"] = gab([[y for p in IDX for y in A.malam(p, m)] for m in ("turun", "semua", "trend")], "ML", .03)
    for nm, f, L in (("K1", KK.K1, [(18,), (15, 55), (20,)]), ("K2", KK.K2, [(3, 0), (1, 20), (6, 0)]), ("K3", KK.K3, [(20, 30), (19, 0), (20, 55)]), ("K4", KK.K4, [(8,), (7,), (9,)]), ("K5", KK.K5, [(0,), (1,)]), ("K6", KK.K6, [(12,), (6,), (3,)]), ("K7", KK.K7, [(3,), (2,), (4,)]), ("K8", KK.K8, [(0,), (1,)])): P[nm] = gab([f(*a) for a in L], nm, .03 if nm == "K8" else .05)
    return P
if __name__ == "__main__":
    P = kolam(); pickle.dump(P, open(K.EXT + "/kolam5.pkl", "wb"))
    for nm in ("SUS", "NO", "DIP", "K1", "K2", "K5", "K6"): print(f"{nm:<4} 2001-10: {Q.ring(P[nm], 2001, 2011)} | 2011-18: {Q.ring(P[nm], 2011, 2019)}")
    V.lapor(P); V.dataran(P)
