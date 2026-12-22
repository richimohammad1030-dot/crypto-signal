import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_f1 as F, itertools, pickle, numpy as np
O = pickle.load(open(F.EXT + "/f2_bahan.pkl", "rb")); F.STF.update(OIL=.05, LOG=.05)
def bahan(b, wn, wo, wl, gd):
    X = [dict(x) for x in F.R[b]] + [dict(x, r=x["r"] * w, w=w, strat=k) for k, w in (("OIL", wo), ("LOG", wl)) if w for x in O[b[0]] if x["kl"] == k and x["strat"] == "SUS"]; return F.susun(X, wn, 0, gd, 0)
if __name__ == "__main__":
    KN = [(1.0, 99, .5)] + list(itertools.product((1.0,), (4, 8, 12), (.25, .5))); BHN = {(b, wn, wo, 0, gd): bahan(b, wn, wo, 0, gd) for b in F.R for wn in (0, .5, 1) for wo in (.5, 1) for gd in (0, .25)}
    C = [(k, j, q) for k in BHN for j in (0, 8) for q in KN]; print(len(C)); U = F.Uji(BHN, C, .75, range(2019, 2027)); f = lambda g: np.array([g(c) for c in C])
    F.kisi(U, "F4 semua", None, True); [F.kisi(U, f"batas {q}", f(lambda c: c[0][0][2] == q)) for q in (2, 3, 99)]; F.kisi(U, "tanpa DI", f(lambda c: c[0][4] == 0)); F.kisi(U, "tanpa kunci-ytd", f(lambda c: c[2][1] == 99))
