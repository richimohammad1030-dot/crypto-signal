import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_f3 as Z, itertools, pickle, numpy as np; F = Z.F; Q = F.Q
def mk(b, wn, wo, gt, gd, gn): X = [dict(x) for x in F.R[b]] + [dict(x, r=x["r"] * wo, w=wo, strat="OIL") for x in Z.O[b[0]] if x["kl"] == "OIL" and x["strat"] == "SUS" and wo]; return F.susun(X, wn, gt, gd, gn)
H = []
for l, cap, wn, wo, gt, gd, gn, jd, L in itertools.product(("0", "k50", "k75"), (2, 3), (0, .5), (1, 1.5), (0, .25, .5), (0, .25, .5), (0, .5, 1), (0, 8), (99, 10)):
    A = mk((l, 0, cap), wn, wo, gt, gd, gn) if (jd, L) == (0, 99) else A
    z = []
    for st in (0, 1):
        r = A["rs"] if st else A["r"]; w = r * Q.pipa(A["t0"], A["t1"], r, A["y0"], A["y1"], jd, 1.0, float(L), .5, True, 10); z.append((w, Q.stat(A["t0"], A["t1"], w, A["y1"], F.TS(2011), 2e9, .5, A["ot"])))
    m = min(1.5, 17 / z[0][1][4]); s = [Q.stat(A["t0"], A["t1"], q[0], A["y1"], F.TS(2011), 2e9, .5 * m, A["ot"]) for q in z]; H.append((sum(Q.lolos(s[0])), sum(Q.lolos(s[1])), -s[0][7], s[0][8], (l, cap, wn, wo, gt, gd, gn, jd, L), round(.5 * m, 2), [np.round(q, 2).tolist() for q in s]))
H.sort(key=lambda h: h[:4], reverse=True); import collections; print(len(H), "sebaran lolos normal", collections.Counter(h[0] for h in H), "minus", collections.Counter(int(-h[2]) for h in H))
for h in H[:12]: print(h[0], h[1], "minus", int(-h[2]), "terburuk", round(h[3], 1), h[4], "risk", h[5], "| normal pf wr %/thn dd runtun mgg", h[6][0][1:7], "| stres", h[6][1][1:9])
