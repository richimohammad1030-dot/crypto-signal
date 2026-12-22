import sys, os, itertools, pickle, numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path[:0] = [R, f"{R}/massal", os.path.dirname(os.path.abspath(__file__))]
import inti, cepat as Q, xau_t1t8 as T
KUNCI = list(itertools.product((.5, .75, 1.0), (2, 3, 4, 6), (0.0, .25, .5))); ST = T.STRES; TS = lambda y: float(inti.ts(f"{y}-01-01")); B = T.bahan(); AK = 1794441600
import pandas as pd
_O = pd.read_pickle(T.EXT + "/port_trade.pkl"); DIv = _O[(False, 0)][0]["DI"][0]; _sw = {(x["pair"], x["t0"]): x["r"] for x in _O[(False, 1)][0]["DI"][0]}
_b = []
for x in sorted(DIv, key=lambda x: x["t0"]):                      # maks 2 indeks bersamaan
    if sum(1 for y in _b if y["t1"] > x["t0"]) < 2: _b.append(x)
DIv = _b
DI = [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=x["r"] / x["r0"], sw=(x["r"] - _sw[(x["pair"], x["t0"])]) / x["r0"], strat="DI", pair=x["pair"]) for x in DIv]
def susun(b, tx, g, gd=0):
    X = sorted([dict(x, sw=0.0) for x in b] + ([dict(x, r=x["r"] * gd, sw=x["sw"] * gd, w=gd) for x in DI] if gd else []) + ([dict(x, r=x["r"] * g, sw=x["sw"] * g, w=g) for x in tx] if g else []), key=lambda x: x["t0"]); X = [x for x in X if x["t0"] < AK]
    A = {k: np.array([x[k] for x in X], float) for k in ("t0", "t1", "r", "w", "sw")}; A["y0"] = np.array([inti.tahun(t) for t in A["t0"]]); A["y1"] = np.array([inti.tahun(t) for t in A["t1"]]); A["sid"] = [x.get("strat") if x.get("strat") != "DI" else x["pair"] for x in X]; A["ot"] = np.argsort(A["t1"], kind="stable"); return A
def jalan(SW, TXG=(0, .5, 1, 1.5), DG=(0,), TDD=15, JD=(0, 6, 8), KN=KUNCI, N=8, lapor=True, THN=range(2015, 2027), MM=1.6, KE=5):
    """SW: 1 = stres termasuk swap long emas 6%/thn."""
    TXG = list(itertools.product(TXG, DG)); BH = {(s, k, g): susun(B[s][0][k], B[s][1], *g) for s in B for k in B[s][0] for g in TXG}; ks = list(B["duka"][0]); C = list(itertools.product(ks, TXG, JD, KN)); W = {}
    for c in C:
        k, g, j, (R0, L, wl) = c
        for s in B:
            A = BH[(s, k, g)]
            for st in (0, 1):
                r = A["r"] - st * (ST * A["w"] + SW * A["sw"]); w = Q.pipa(A["t0"], A["t1"], r, A["y0"], A["y1"], j, R0, float(L), wl, True, 10); W[(c, s, st)] = r * w
    pil = {}; out = {(s, st): [] for s in B for st in (0, 1)}
    for Y in THN:
        L = []
        for ic, c in enumerate(C):
            k, g = c[:2]; a, b = TS(Y - N), TS(Y); m = MM
            for s in B: A = BH[(s, k, g)]; m = min(m, TDD / max(Q.stat(A["t0"], A["t1"], W[(c, s, 1)], A["y1"], a, b, .5, A["ot"])[4], 1e-6))
            q = [Q.stat(BH[(s, k, g)]["t0"], BH[(s, k, g)]["t1"], W[(c, s, st)], BH[(s, k, g)]["y1"], a, b, .5 * m, BH[(s, k, g)]["ot"]) for s in B for st in (0, 1)]
            L.append((sum(sum(Q.lolos(z)) for z in q), -sum(z[7] for z in q), min(z[3] / max(z[4], 1e-6) for z in q), ic, m))
        L.sort(reverse=True); top = L[:KE]; pil[Y] = [(C[z[3]], round(.5 * z[4], 2), int(z[0])) for z in top[:2]]
        for s in B:
            for st in (0, 1):
                gb = {}
                for z in top:
                    c = C[z[3]]; A = BH[(s, *c[:2])]; w = W[(c, s, st)] * z[4] / KE
                    for i in np.flatnonzero((A["y0"] == Y) & (w != 0)):
                        key = (A["t0"][i], A["sid"][i]); v = gb.setdefault(key, [0.0, 0.0, 0.0]); v[0] += w[i]; v[1] = max(v[1], A["t1"][i])
                out[(s, st)] += [dict(t0=kk[0], t1=v[1], r=v[0]) for kk, v in gb.items()]
    if lapor:
        for Y, v in pil.items(): print("  ", Y, v)
        for (s, st), t in out.items():
            n = inti.nilai(t, .5, None, None, 3); print(f"{s} {'stres' if st else 'normal':<6} {n['n_lolos']}/7 {[k for k, v in n['lolos'].items() if not v]} PF {n['pf']:.2f} WR {n['wr']:.2f} {n['persen']:+.1f}%/thn DD {n['dd']:.1f} runtun {n['beruntun']} mgg {n['mgg']:.1f} minus {n['minus']} | {dict((k, float(v)) for k, v in n['thn'].items())}")
    return pil, out
if __name__ == "__main__" and os.path.basename(sys.argv[0]) == "xau_x1_wf.py":
    SWP = int(sys.argv[1]) if len(sys.argv) > 1 else 0; print("== X4 swap di stres:", SWP)
    pickle.dump(jalan(SWP, (0, .5, 1), (0, .25, .5), 16, (0, 8)), open(T.EXT + f"/x4_{SWP}.pkl", "wb"))
