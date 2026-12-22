import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_f3 as Z, itertools, pickle, numpy as np; F = Z.F
KN = [(1.0, 99, .5), (1.0, 6, .5), (1.0, 10, .5)]; BHN = {(b, wn): Z.bahan(b, wn, 1, 0, 0) for b in F.R if b[0] != "0" for wn in (0, .5, 1)}
C = [(k, j, q) for k in BHN for j in (0, 8) for q in KN]; print(len(C)); U = F.Uji(BHN, C, .75, range(2019, 2027)); f = lambda g: np.array([g(c) for c in C])
r, o, p = F.kisi(U, "F6", None, True); [F.kisi(U, l, f(lambda c: c[0][0][0] == l)) for l in ("k30", "k50", "k75")]
pickle.dump((r, o, p), open(F.EXT + "/f6.pkl", "wb"))
for l in ("k30", "k50", "k75", "0"):
    t = Z.bahan((l, 1, 3), 0, 1, 0, 0); n = F.inti.nilai([dict(t0=a, t1=b, r=c) for a, b, c in zip(t["t0"], t["t1"], t["r"])], .75, "2011-01-01", None, 3); print("tetap", l, "SUS+B3+minyak 2011-26", F.fmt(n))
