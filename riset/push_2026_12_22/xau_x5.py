import sys, os, itertools, pickle, numpy as np
sys.argv = ["x"]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xau_x1_wf as X, cepat as Q, inti
import xau_t1t8 as T
B = {s: ({k[4:]: v for k, v in b.items() if k.startswith("th0")}, t) for s, (b, t) in X.B.items()}
TXG = list(itertools.product((0, .5, 1), (0, .25, .5))); ks = list(B["duka"][0]); C = list(itertools.product(ks, TXG, (0, 8), X.KUNCI)); SS = [(s, st) for s in B for st in (0, 1)]
BH = {(s, k, g): X.susun(B[s][0][k], B[s][1], *g) for s in B for k in ks for g in TXG}; YY = range(2015, 2027); ST = np.zeros((len(C), 4, 12, 2, 9)); W = {}
for ic, c in enumerate(C):
    k, g, j, (R0, L, wl) = c
    for a, (s, st) in enumerate(SS):
        A = BH[(s, k, g)]; r = A["r"] - st * T.STRES * A["w"]; w = r * Q.pipa(A["t0"], A["t1"], r, A["y0"], A["y1"], j, R0, float(L), wl, True, 10); W[(ic, a)] = w.astype(np.float32)
        for y, Y in enumerate(YY):
            for n, N in enumerate((8, 10)): ST[ic, a, y, n] = Q.stat(A["t0"], A["t1"], w, A["y1"], X.TS(Y - N), X.TS(Y), .5, A["ot"])
print("bahan siap", len(C), flush=True)
BATAS = float(os.environ.get('BATAS', '0.8')); MX = np.array([BATAS / c[3][0] for c in C])      # risiko nyata per trade = R0 x m <= BATAS
def aturan(n, KE, TDD, sk, rs, ok):
    out = {q: [] for q in SS}; sa = [0, 1, 2, 3] if sk == "gab" else [0, 1]
    for y, Y in enumerate(YY):
        S = ST[:, :, y, n]; dd = S[:, 1, 4] if rs == "duka" else np.maximum(S[:, 1, 4], S[:, 3, 4]); m = np.minimum(MX, TDD / np.maximum(dd, 1e-6)); q = S[:, sa]; mm = m[:, None]
        lol = ((q[:, :, 7] == 0).astype(int) + (q[:, :, 1] > 1.1) + (q[:, :, 2] >= .4) + (q[:, :, 3] * mm >= 10) + (q[:, :, 4] * mm <= 20) + (q[:, :, 5] <= 10) + (q[:, :, 6] >= 3)).sum(1)
        ord_ = np.lexsort((-(q[:, :, 3] / np.maximum(q[:, :, 4], 1e-6)).min(1), q[:, :, 7].sum(1), -lol)); top = [i for i in ord_ if ok[i]][:KE]
        for a, sq in enumerate(SS):
            gb = {}
            for i in top:
                A = BH[(sq[0], *C[i][:2])]; w = W[(i, a)] * m[i] / len(top)
                for z in np.flatnonzero((A["y0"] == Y) & (w != 0)): v = gb.setdefault((A["t0"][z], A["sid"][z]), [0.0, 0.0]); v[0] += w[z]; v[1] = max(v[1], A["t1"][z])
            out[sq] += [dict(t0=k_[0], t1=v[1], r=float(v[0])) for k_, v in gb.items()]
    return {q: inti.nilai(t, .5, None, None, 3) for q, t in out.items()}, out
KOMP = {"semua": lambda c: True, "tanpa TX": lambda c: c[1][0] == 0, "tanpa DI": lambda c: c[1][1] == 0, "emas mesin saja": lambda c: c[1] == (0, 0)}
if __name__ == "__main__":
    H = []; import collections
    for kn, f in KOMP.items():
        ok = np.array([f(c) for c in C])
        for n, KE, TDD, sk, rs in itertools.product((0, 1), (1, 3, 5, 10), (14, 16, 18), ("gab", "duka"), ("gab", "duka")):
            r, o = aturan(n, KE, TDD, sk, rs, ok); H.append((kn, n, KE, TDD, sk, rs, {q: (v["n_lolos"], [k for k, z in v["lolos"].items() if not z], round(v["persen"], 1), round(v["dd"], 1), v["beruntun"], v["minus"]) for q, v in r.items()}))
        Z = [h for h in H if h[0] == kn]; print(kn, len(Z), {f"{q[0]}{'-stres' if q[1] else ''}": f"{np.mean([h[6][q][0] == 7 for h in Z]):.0%}" for q in SS}, "duka normal+stres", f"{np.mean([h[6][SS[0]][0] == 7 and h[6][SS[1]][0] == 7 for h in Z]):.0%}", "gagal:", {f"{q[0]}{q[1]}": dict(collections.Counter(x for h in Z for x in h[6][q][1])) for q in SS}, flush=True)
    pickle.dump(H, open(T.EXT + "/x5b.pkl", "wb"))
    for h in H:
        if h[1:4] == (0, 5, 16): print(h[0], h[4], h[5], {f"{q[0]}{q[1]}": v for q, v in h[6].items()})
