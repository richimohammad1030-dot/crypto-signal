import sys, os, itertools, pickle, collections, numpy as np
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]; R_ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path[:0] = [R_, f"{R_}/massal"]
import inti, cepat as Q, pandas as pd
EXT = "/home/claude/ext"; R, TR, NO = pickle.load(open(EXT + "/f1_bahan.pkl", "rb")); AK = 1794441600; TS = lambda y: float(inti.ts(f"{y}-01-01"))
_O = pd.read_pickle(EXT + "/port_trade.pkl"); _s = {(x["pair"], x["t0"]): x["r"] for x in _O[(False, 1)][0]["DI"][0]}; DI = []
for x in sorted(_O[(False, 0)][0]["DI"][0], key=lambda x: x["t0"]):
    if sum(1 for y in DI if y["t1"] > x["t0"]) < 2 and x["t0"] < AK: DI.append(dict(t0=x["t0"], t1=x["t1"], r=x["r"] / x["r0"], sw=(x["r"] - _s[(x["pair"], x["t0"])]) / x["r0"], strat="DI", pair=x["pair"], w=1.0))
STF = dict(N3=.05, SUS=.05, B3=.05, TR=.03, DI=.03, NO=.03)
def susun(b, wn, gt, gd, gn, SW=0):
    X = [dict(x, r=x["r"] * wn, w=wn) if x["strat"] == "N3" else x for x in b if x["strat"] != "N3" or wn] + [dict(x, r=x["r"] * g, w=g, sw=x["sw"] * g) for t, g in ((TR, gt), (DI, gd), (NO, gn)) if g for x in t]; X.sort(key=lambda x: x["t0"])
    A = {k: np.array([x.get(k, 0.0) for x in X], float) for k in ("t0", "t1", "r", "w", "sw")}; A["rs"] = A["r"] - np.array([STF[x["strat"]] * x["w"] for x in X]) - SW * A["sw"]
    A["y0"] = np.array([inti.tahun(t) for t in A["t0"]]); A["y1"] = np.array([inti.tahun(t) for t in A["t1"]]); A["sid"] = [x["strat"] + x["pair"] for x in X]; A["ot"] = np.argsort(A["t1"], kind="stable"); return A
class Uji:
    def __init__(s, BHN, C, mmax, YY, mgg=3.0, NN=(8, 10)):
        """BHN: {kunci bahan: A}; C: list (kunci bahan, jeda, (R0, L, wlo)). risiko dasar 0,5% x m <= mmax."""
        s.B, s.C, s.mx, s.YY, s.mg, s.NN = BHN, C, mmax, list(YY), mgg, NN; s.S = np.zeros((len(C), 2, len(s.YY), len(NN), 9)); s.W = {}
        for ic, (kb, j, (R0, L, wl)) in enumerate(C):
            A = BHN[kb]
            for st in (0, 1):
                r = A["rs"] if st else A["r"]; w = r * Q.pipa(A["t0"], A["t1"], r, A["y0"], A["y1"], j, R0, float(L), wl, True, 10); s.W[(ic, st)] = w.astype(np.float32)
                for y, Y in enumerate(s.YY):
                    for n, N in enumerate(NN): s.S[ic, st, y, n] = Q.stat(A["t0"], A["t1"], w, A["y1"], TS(Y - N), TS(Y), .5, A["ot"])
    def aturan(s, n, KE, TDD, ok=None):
        out = {0: [], 1: []}; pil = {}
        for y, Y in enumerate(s.YY):
            q = s.S[:, :, y, n]; m = np.minimum(s.mx / .5, TDD / np.maximum(q[:, 1, 4], 1e-6)); mm = m[:, None]
            lol = ((q[:, :, 7] == 0).astype(int) + (q[:, :, 1] > 1.1) + (q[:, :, 2] >= .4) + (q[:, :, 3] * mm >= 10) + (q[:, :, 4] * mm <= 20) + (q[:, :, 5] <= 10) + (q[:, :, 6] >= s.mg)).sum(1)
            od = np.lexsort((-(q[:, :, 3] / np.maximum(q[:, :, 4], 1e-6)).min(1), q[:, :, 7].sum(1), -lol)); top = [i for i in od if ok is None or ok[i]][:KE]; pil[Y] = (s.C[top[0]], round(.5 * m[top[0]], 2), int(lol[top[0]]))
            for st in (0, 1):
                gb = {}
                for i in top:
                    A = s.B[s.C[i][0]]; w = s.W[(i, st)] * m[i] / len(top)
                    for z in np.flatnonzero((A["y0"] == Y) & (w != 0)): v = gb.setdefault((A["t0"][z], A["sid"][z]), [0.0, 0.0]); v[0] += w[z]; v[1] = max(v[1], A["t1"][z])
                out[st] += [dict(t0=k[0], t1=v[1], r=float(v[0]), sid=k[1]) for k, v in gb.items()]
        return {q: inti.nilai(t, .5, None, None, s.mg) for q, t in out.items()}, out, pil
def fmt(n): return f"{n['n_lolos']}/7 gagal {[k for k, v in n['lolos'].items() if not v]} PF {n['pf']:.2f} WR {n['wr']:.2f} {n['persen']:+.1f}%/thn DD {n['dd']:.1f} runtun {n['beruntun']} mgg {n['mgg']:.1f} minus {n['minus']} {dict((k, float(v)) for k, v in n['thn'].items())}"
def kisi(U, nama, ok=None, detail=False):
    H = [(a, U.aturan(*a, ok)[0]) for a in itertools.product((0, 1), (1, 3, 5, 10), (14, 16, 18))]; c = [collections.Counter(k for _, r in H for k, v in r[s]["lolos"].items() if not v) for s in (0, 1)]
    print(f"{nama}: normal 7/7 {np.mean([r[0]['n_lolos'] == 7 for _, r in H]):.0%} (rata {np.mean([r[0]['n_lolos'] for _, r in H]):.1f}) stres {np.mean([r[1]['n_lolos'] == 7 for _, r in H]):.0%} | gagal normal {dict(c[0])} stres {dict(c[1])}", flush=True)
    r, o, p = U.aturan(0, 5, 16, ok); print("   tengah normal", fmt(r[0])); print("   tengah stres ", fmt(r[1]))
    if detail: [print("   ", Y, v) for Y, v in p.items()]
    return r, o, p
if __name__ == "__main__":
    KN = list(itertools.product((1.0,), (2, 3, 4, 6), (.25, .5))); BHN = {(b, wn, gt, gd, gn): susun(R[b], wn, gt, gd, gn) for b in R for wn in (0, .5, 1) for gt in (0, .5, 1) for gd in (0, .25, .5) for gn in (0, .5)}
    C = [(k, j, q) for k in BHN for j in (0, 8) for q in KN]; print(len(C)); U = Uji(BHN, C, .75, range(2019, 2027))
    kisi(U, "FX semua", None, True); kisi(U, "FX saja", np.array([c[0][2:] == (0, 0, 0) for c in C])); kisi(U, "FX+DI+NO", np.array([c[0][2] == 0 for c in C]))
