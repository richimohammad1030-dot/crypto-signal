"""P5.5: WF gabungan mesin dasar (FX: P3-M5; XAU: live v2) + sleeve multi-aset level trade. Argumen: fx | xau"""
import sys, os, pickle, itertools, bisect, numpy as np, pandas as pd
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path[:0] = [R, f"{R}/massal", os.path.dirname(os.path.abspath(__file__))]
import inti, signifikansi as S
E = "/home/claude/ext/"; BOT = sys.argv[1]; NM = ("TX", "TI", "TC", "DI", "NO"); AKH = 1794441600
O = pd.read_pickle(E + "port_trade.pkl"); SV = {s: {n: O[(False, int(s))][0][n][0] for n in NM} for s in (False, True)}
ts = lambda y: int(inti.ts(f"{y}-01-01")); H = pd.bdate_range("2011-01-03", "2026-11-12"); hd = H.values.astype("datetime64[s]").astype(int) // 86400
for s in (True,):
    for x in SV[s]["NO"]: x["r"] -= .01 * x["r0"]; x["h"] = [(x["h"][0][0], x["r"])]
def hr(tr):
    a = {}
    for x in tr:
        if "h" in x:
            for t, v in x["h"]: k = t.value // 10 ** 9 // 86400 if t.unit == "ns" else int(t.timestamp()) // 86400; a[k] = a.get(k, 0) + v
        else: k = int(x["t1"]) // 86400; a[k] = a.get(k, 0) + x["r"]
    return np.array([a.get(int(k), 0.0) for k in hd])
HS = {s: {n: hr(SV[s][n]) for n in NM} for s in SV}
def potong(tr, k=5):
    """kunci saat runtun: sesudah k rugi beruntun, separuh posisi multi-hari dgn untung berjalan terbesar (>= 0,5R) ditutup 07:00 berikutnya."""
    tr = [dict(x, sisa=1.0, amb=0.0) for x in tr]; M = sorted([x for x in tr if x["strat"] in ("TREN", "DIP")], key=lambda x: x["t0"]); Q = sorted((x["t1"], i) for i, x in enumerate(tr)); out = []; n = 0; hari = -1; t0s = [x["t0"] for x in M]
    for t1, i in Q:
        while n >= k:
            h = (out[-1]["t1"] // 86400 + 1) * 86400
            if h >= t1 or h == hari: break
            hari = h; best = None
            for x in M[max(0, bisect.bisect_left(t0s, h) - 60):bisect.bisect_left(t0s, h)]:
                if x["t1"] <= h or x["sisa"] < 1: continue
                f = sum(v for t, v in x["h"] if t.timestamp() < h)
                if f >= .5 * x["r0"] and (best is None or f / x["r0"] > best[0]): best = (f / x["r0"], x, f)
            if best is None: break
            x, f = best[1], best[2]; x["sisa"], x["amb"] = .5, f * .5; out.append(dict(t0=x["t0"], t1=h, r=f * .5, strat="KUNCI", pair=x["pair"])); n = 0
        x = tr[i]; r = x["r"] if x["sisa"] == 1 else x["r"] - x["amb"] * 1.0 - .0; y = {k_: x[k_] for k_ in ("t0", "t1", "strat", "pair")}; y["r"] = r; out.append(y); n = n + 1 if r < 0 else 0
    return out
def rakit(dasar, s, sub, w, k, a, b):
    """dasar: {False,True} trade; skala sleeve dari vol masa latih [a,b)."""
    m = (hd >= ts(a) // 86400) & (hd < ts(b) // 86400); vb = HB[False][m].std(); T = [dict(x, pair=x.get("pair", "XAU")) for x in dasar[s]]; hh = HB[s].copy()
    for n in sub:
        c = w * vb / HS[False][n][m].std(); hh = hh + c * HS[s][n]; T += [dict(x, r=x["r"] * c, r0=x["r0"] * c, h=[(t, v * c) for t, v in x["h"]] if k else None) for x in SV[s][n]]
    if k: T = potong(T, 5)
    return [dict(t0=x["t0"], t1=x["t1"], r=float(x["r"]), strat=x["strat"]) for x in T if x["t0"] < AKH], hh
dd = lambda v: float((np.maximum.accumulate(np.r_[0, np.cumsum(v)])[1:] - np.cumsum(v)).max())
if BOT == "fx":
    d = pickle.load(open(E + "p3m5.pkl", "rb")); JD = [(2015, a1 + 1, b0, b1 + 1) for a1, b0, b1 in d["jendela"]]; LAT = d["lat"]; J = [x for x in d["base"] if x["t0"] < AKH]; ST = .05; MG = 3.0; U0 = 2019
else:
    d = pickle.load(open(E + "x133c.pkl", "rb")); JD = [(2011, y, y, y + 1) for y in range(2015, 2027)]; v2 = [x for x in d["j2"] if ts(2011) <= x["t0"] < AKH]; LAT = [v2] * 12; J = v2; ST = .03; MG = 3.0; U0 = 2015
TETAP = sys.argv[2:3] == ["tetap"]      # P4.2/P5.1: SEMUA sleeve, w=1, kunci k=5, tanpa pilihan
SUB = [NM] if TETAP else [c for n in range(6) for c in itertools.combinations(NM, n)]; uji = {False: [], True: []}; hu = {False: [], True: []}; pil = []; cache = {}
for w_, (a, b, u0, u1) in enumerate(JD):
    das = {False: LAT[w_], True: [dict(x, r=x["r"] - ST * x.get("w", 1.0)) for x in LAT[w_]]}; HB = {s: hr(das[s]) for s in das}; best = None
    for sub in SUB:
        for w in ((5 ** -.5,) if TETAP else (1.0,) if not sub else (.5, 1.0)):   # TETAP: vol PORT total = vol mesin dasar (P4.2)
            for k in ((5,) if TETAP else (0, 5) if set(sub) - {"NO"} else (0,)):
                G = {s: rakit(das, s, sub, w, k, a, b) for s in das}; m = (hd >= ts(a) // 86400) & (hd < ts(b) // 86400); risk = min(1.0, 14 / dd(G[True][1][m])); q = [inti.nilai(G[s][0], risk, f"{a}-06-01" if a == 2015 else f"{a}-01-01", f"{b}-01-01", MG) for s in (False, True)]
                sc = (q[0]["n_lolos"] + q[1]["n_lolos"], -len(q[0]["minus"]) - len(q[1]["minus"]), q[1]["rasio"])
                if best is None or sc > best[0]: best = (sc, sub, w, k, risk, G)
    _, sub, w, k, risk, G = best; pil.append((u0, "+".join(sub), w, k, round(risk, 2), best[0][0])); m = (hd >= ts(u0) // 86400) & (hd < ts(u1) // 86400)
    for s in G: uji[s] += [dict(x, r=x["r"] * risk) for x in G[s][0] if ts(u0) <= x["t0"] < ts(u1)]; hu[s].append(pd.Series(G[s][1][m] * risk, H[m]))
    print(pil[-1], flush=True)
pickle.dump((uji, hu, pil), open(E + f"wfg_{BOT}.pkl", "wb"))
for s in (False, True):
    n = inti.nilai(uji[s], 1.0, None, None, MG); h = pd.concat(hu[s]); g = h.groupby(h.index.year).sum()
    print("\n" + ("STRES " if s else "NORMAL"), f"PF {n['pf']:.2f} WR {n['wr']:.2f} {n['persen']:+.1f}%/thn DD tutup {n['dd']:.1f}% DD harian {dd(h.values):.1f}% runtun {n['beruntun']} mgg {n['mgg']:.1f} minus {n['minus']} | Sharpe {h.mean() / h.std() * 261 ** .5:.2f}"); print("   per thn (tutup)", {y: float(v) for y, v in n["thn"].items()})
    jj = [(int(x["t1"]), x["r"] - (ST * x.get("w", 1.0) if s else 0)) for x in J if x["t0"] >= ts(U0)]; uu = [(int(i.timestamp()), float(v)) for i, v in h.items()]; ut = [(int(x["t1"]), x["r"]) for x in uji[s]]
    for t in ((2019, 2023) if BOT == "fx" else (2015, 2019)): f = lambda u: S.banding(jj, [(a_, v / .5) for a_, v in u], ts(t), sims=4000)["P_rasio_lebih_baik"]; print(f"   P_rasio {t}+ harian {f(uu)} tutup {f(ut)}")
