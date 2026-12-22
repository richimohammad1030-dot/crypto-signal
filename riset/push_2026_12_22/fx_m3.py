import os, sys, itertools, pickle, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_m2 as M, fx_h1 as A, fx_h2 as G, fx_f1 as F, bongkar as K, port_trade as PT, inti
U, tr, NY, IX, HN, BD = M.U, M.tr, M.NY, M.IX, M.HN, M.BD
def Q1():
    out = []
    for p in IX:
        d = K.d1(p); c = d.c; v = c.values; m2, m5, lo, a = c.rolling(200).mean().values, c.rolling(5).mean().values, c.rolling(5).min().values, PT.atr(p, 14).shift(-1).values; T = A.jam0(d.index); bebas = 0
        for i in range(200, len(T) - 1):
            if T[i + 1] < bebas or not (v[i] > m2[i] and v[i] <= lo[i]): continue
            n = next((j for j in range(i + 1, min(i + 11, len(T) - 1)) if v[j] > m5[j]), min(i + 10, len(T) - 2)); x = A.jalan(p, T[i + 1], 1, 3 * a[i], None, T[n + 1])
            if x: out.append(x); bebas = x["t1"]
    return out
def Q2():
    o = []; S = [d for d in HN if d.weekday() == 0]
    for p in IX:
        a, b = M._px(p, S, NY, 9, 30), M._px(p, S, NY, 15, 55); m2 = K.d1(p).c.rolling(200).mean().shift(1).reindex(pd.DatetimeIndex(S), method="ffill").values
        for i, d in enumerate(S):
            if b[i] < a[i] and b[i] > m2[i]: o += tr(p, U(d, NY, 15, 55), 1, 1.0, U(d + BD, NY, 15, 55), "Q2")
    return o
def Q3(): return [x for d in M.KK.GT for p in ("EURJPY", "GBPJPY", "AUDJPY") for x in tr(p, U(d, "UTC", 0, 55), -1, .5, U(d, "UTC", 3), "Q3")]
def Q4(): F3 = pd.date_range("2010-07-01", "2026-11-01", freq="WOM-3FRI"); return [x for f in F3 for p in IX for x in tr(p, U(f - pd.Timedelta(days=4), NY, 9, 35), 1, 2.0, U(f - pd.Timedelta(days=1), NY, 15, 55), "Q4")]
def Q5():
    fd = sorted({m for f in M.glob.glob(f"{K.EXT}/fomc_*.htm") for m in M.re.findall(r"monetary(2\d{7})a", open(f, errors="ignore").read())}); D = [pd.Timestamp(m) for m in fd]; D = [d for d in D if d.weekday() in (2, 3) and not (d.year == 2020 and d.month == 3) and d <= HN[-1]]; o = []; D += [pd.Timestamp("2027-01-27")]
    for a, b in zip(D, D[1:]):
        for w in (0, 2, 4, 6):
            s = a + (10 * w // 2 - 1) * BD if w else a - BD; e = s + 4 * BD
            if s < b - BD and e <= HN[-1]: o += [x for p in IX for x in tr(p, U(s, NY, 9, 35), 1, 2.0, U(e, NY, 15, 55), "Q5")]
    return o
if __name__ == "__main__":
    P = pickle.load(open(A.E + "kolam.pkl", "rb")); M.ST.update(Q1=.03, Q2=.03, Q3=.05, Q4=.03, Q5=.03)
    for nm, g in (("Q1", Q1), ("Q2", Q2), ("Q3", Q3), ("Q4", Q4), ("Q5", Q5)):
        P[nm] = sorted([dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - M.ST[nm], s=nm, p=x["pair"], u=0) for x in g() if x["t0"] < 1794441600], key=lambda x: x["t0"]); s = A.ringkas([dict(x, pair=x["p"]) for x in P[nm]], M.ST[nm]); print(nm, f"IS n/thn {s['n']:.0f} WR {s['wr']:.2f} avgR {s['avg']:+.3f} Sharpe {s['sh']:.2f} (stres {s['shs']:.2f})")
    pickle.dump(P, open(A.E + "kolam3.pkl", "wb")); t, TB = M.wf(P, 15); print(2019, {k: round(float(v), 2) for k, v in sorted(TB[2019].items(), key=lambda q: -q[1])}); print(2026, {k: round(float(v), 2) for k, v in sorted(TB[2026].items(), key=lambda q: -q[1])})
    for a in (2019, 2015): o = M.nilai(t, a); print(a, "normal", F.fmt(o[0])); print(a, "stres ", F.fmt(o[1]))
    s = pd.Series([x["r"] for x in t if x["t0"] >= G.TS(2019)], [x["t1"] // 86400 for x in t if x["t0"] >= G.TS(2019)]).groupby(level=0).sum(); D = 7.86 * 365.25; print("Sharpe 2019-26", round(s.sum() / D / np.sqrt((s ** 2).sum() / D) * 365.25 ** .5, 2)); ok = 0
    for D, j, am in itertools.product((12, 15, 18), (None, 6), (0, .3)): t2, _ = M.wf(P, D, j, am); o, o9 = M.nilai(t2, 2015), M.nilai(t2, 2019); ok += o[0]["n_lolos"] == 7; print("dataran", D, j, am, f"2015-26 {o[0]['n_lolos']}/7 {[k for k, v in o[0]['lolos'].items() if not v]} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus {o[0]['minus']} | 2019-26 {o9[0]['n_lolos']}/7 {[k for k, v in o9[0]['lolos'].items() if not v]} {o9[0]['persen']:+.1f}% DD {o9[0]['dd']:.1f}")
    print("dataran lolos", ok, "/12")
