import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_f1 as F, itertools, pickle, numpy as np
O = pickle.load(open(F.EXT + "/f2_bahan.pkl", "rb")); F.STF.update(OIL=.05, LOG=.05)
def bahan(b, wn, wo, wl, gd):
    X = [dict(x) for x in F.R[b]] + [dict(x, r=x["r"] * w, w=w, strat=k) for k, w in (("OIL", wo), ("LOG", wl)) if w for x in O[b[0]] if x["kl"] == k and x["strat"] == "SUS"]; return F.susun(X, wn, 0, gd, 0)
if __name__ == "__main__":
    KN = list(itertools.product((1.0,), (2, 3, 4, 6), (.25, .5))); BHN = {(b, wn, wo, wl, gd): bahan(b, wn, wo, wl, gd) for b in F.R for wn in (0, .5, 1) for wo in (0, .5, 1) for wl in (0, .5) for gd in (0, .25)}
    C = [(k, j, q) for k in BHN for j in (0, 8) for q in KN]; print(len(C)); U = F.Uji(BHN, C, .75, range(2019, 2027)); f = lambda g: np.array([g(c[0]) for c in C])
    F.kisi(U, "F3 semua", None, True); F.kisi(U, "FX + minyak", f(lambda k: k[3] == 0 and k[4] == 0)); F.kisi(U, "FX + minyak (wajib 1)", f(lambda k: k[2] == 1 and k[3] == 0 and k[4] == 0)); F.kisi(U, "FX + minyak + DI", f(lambda k: k[3] == 0))
