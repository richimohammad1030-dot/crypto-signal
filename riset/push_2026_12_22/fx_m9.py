import os, sys, pickle, itertools, collections, numpy as np
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H0); import fx_m8 as M8, fx_m2 as M, fx_h2 as G, cepat as Q, inti
import re; KUNCI = eval(re.search(r"KUNCI\s*=\s*(.+)", open(H0 + "/xau_x1_wf.py").read()).group(1).split(";")[0], dict(itertools=itertools, list=list)); print("KUNCI", KUNCI)
SRC = {"hist": pickle.load(open("/home/claude/extx/kolam4.pkl", "rb")), "exn": pickle.load(open("/home/claude/extz/kolam_ex.pkl", "rb"))}; BS = list(itertools.product((12, 15), (0, .3), (0, 1))); B = {}
for s, P in SRC.items():
    P = {k: v for k, v in P.items() if k not in ("S", "SI")}
    for D, am, lp in BS:
        t, _ = M.wf(M8.siap(P) if lp else P, D, None, am, dasar=2003, mulai=2006); t = M8.lapis(t) if lp else t; t = sorted([x for x in t if abs(x["r"]) > 0], key=lambda x: (x["t0"], x["s"], x["p"])); a, b, r, rs = (np.array([x[k] for x in t], float) for k in ("t0", "t1", "r", "rs"))
        B[(s, (D, am, lp))] = dict(t0=a, t1=b, r=r / .75, rs=rs / .75, y0=np.array([inti.tahun(v) for v in a]), y1=np.array([inti.tahun(v) for v in b]), ot=np.argsort(b), id=[(x["t0"], x["s"], x["p"]) for x in t])
C = list(itertools.product(BS, (0, 8), KUNCI)); SS = [(s, st) for s in ("hist", "exn") for st in (0, 1)]; YY = range(2015, 2027); ST = np.zeros((len(C), 4, 12, 2, 9)); W = {}
for ic, (b, j, (R0, L, wl)) in enumerate(C):
    for a, (s, st) in enumerate(SS):
        A = B[(s, b)]; r = A["rs"] if st else A["r"]; w = r * Q.pipa(A["t0"], A["t1"], r, A["y0"], A["y1"], j, R0, float(L), wl, True, 10); W[(ic, a)] = w
        for y, Y in enumerate(YY):
            for n, N in enumerate((8, 10)): ST[ic, a, y, n] = Q.stat(A["t0"], A["t1"], w, A["y1"], G.TS(Y - N), G.TS(Y), .5, A["ot"])
MX = np.array([.75 / c[2][0] for c in C]); print("konfigurasi", len(C), flush=True)
def aturan(n, KE, TDD):
    out = {q: [] for q in SS}; pil = {}
    for y, Y in enumerate(YY):
        S = ST[:, :2, y, n]; m = np.minimum(MX, TDD / np.maximum(S[:, 1, 4], 1e-6)); mm = m[:, None]; q = S
        lol = ((q[:, :, 7] == 0).astype(int) + (q[:, :, 1] > 1.1) + (q[:, :, 2] >= .4) + (q[:, :, 3] * mm >= 10) + (q[:, :, 4] * mm <= 20) + (q[:, :, 5] <= 10) + (q[:, :, 6] >= 3)).sum(1)
        top = np.lexsort((-(q[:, :, 3] / np.maximum(q[:, :, 4], 1e-6)).min(1), q[:, :, 7].sum(1), -lol))[:KE]; pil[Y] = [(C[i], round(float(m[i]), 2)) for i in top]
        for a, sq in enumerate(SS):
            gb = {}
            for i in top:
                A = B[(sq[0], C[i][0])]; w = W[(i, a)] * m[i] / len(top)
                for z in np.flatnonzero((A["y0"] == Y) & (w != 0)): v = gb.setdefault(A["id"][z], [0.0, 0.0]); v[0] += w[z]; v[1] = max(v[1], A["t1"][z])
            out[sq] += [dict(t0=k[0], t1=v[1], r=float(v[0])) for k, v in gb.items()]
    return {(q, a): inti.nilai(t, .5, f"{a}-01-01", "2027-01-01", 3) for q, t in out.items() for a in (2015, 2019)}, pil
if __name__ == "__main__":
    import fx_f1 as F
    r, pil = aturan(0, 5, 16); [print("pilihan", Y, pil[Y][:2]) for Y in (2015, 2023, 2026)]
    for q in SS:
        for a in (2015, 2019): print(q[0], "stres" if q[1] else "normal", a, F.fmt(r[(q, a)]))
    n = dict.fromkeys(("hist", "exn", "dua"), 0); g = collections.Counter()
    for p in itertools.product((0, 1), (1, 3, 5, 10), (14, 16, 18)): r, _ = aturan(*p); h, e = (all(r[((s, 0), a)]["n_lolos"] == 7 for a in (2015, 2019)) for s in ("hist", "exn")); n["hist"] += h; n["exn"] += e; n["dua"] += h and e; v = r[(("hist", 0), 2015)]; g.update(k for k, z in v["lolos"].items() if not z); print("aturan", p, v["n_lolos"], [k for k, z in v["lolos"].items() if not z], f"{v['persen']:+.1f}% DD {v['dd']:.1f} run {v['beruntun']}", {y: float(v["thn"][y]) for y in v["minus"]}, "| exn", r[(("exn", 0), 2015)]["n_lolos"], {y: float(r[(("exn", 0), 2015)]["thn"][y]) for y in r[(("exn", 0), 2015)]["minus"]})
    print("lolos dari 24:", n, dict(g))
