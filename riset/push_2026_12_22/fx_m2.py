"""M2: walk-forward otomatis atas SELURUH kolam gaya FX (termasuk yang gagal). Bobot tahun Y hanya dari trade yang tutup sebelum 1 Jan Y."""
import os, sys, re, glob, pickle, bisect, itertools, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_k1 as KK, fx_h4 as H4, fx_h12 as Z, fx_h2 as G, fx_h1 as A, fx_f1 as F, inti, bongkar as K
from pandas.tseries.holiday import AbstractHolidayCalendar, Holiday, nearest_workday, USMartinLutherKingJr, USPresidentsDay, GoodFriday, USMemorialDay, USLaborDay, USThanksgivingDay
K.PIP.update(NZDJPY=2.5)
class NYSE(AbstractHolidayCalendar): rules = [Holiday("NY", month=1, day=1, observance=lambda d: d + pd.Timedelta(days=1) if d.weekday() == 6 else d), USMartinLutherKingJr, USPresidentsDay, GoodFriday, USMemorialDay, Holiday("J", month=6, day=19, start_date="2022-01-01", observance=nearest_workday), Holiday("I", month=7, day=4, observance=nearest_workday), USLaborDay, USThanksgivingDay, Holiday("X", month=12, day=25, observance=nearest_workday)]
LB = NYSE().holidays("2010-01-01", "2026-12-31"); BD = pd.offsets.CustomBusinessDay(holidays=list(LB)); HN = pd.date_range("2010-06-01", "2026-11-10", freq=BD); U, tr, HB = KK.U, KK.tr, KK.H; NY = "America/New_York"; IX = ("SPXUSD", "NSXUSD")
def N1():
    fd = sorted({m for f in glob.glob(f"{K.EXT}/fomc_*.htm") for m in re.findall(r"monetary(2\d{7})a", open(f, errors="ignore").read())}); D = [pd.Timestamp(m) for m in fd]; D = [d for d in D if d.weekday() in (2, 3) and not (d.year == 2020 and d.month == 3) and d <= HN[-1]]
    return [x for d in D for p in IX for x in tr(p, U(d - BD, NY, 14), 1, 1.0, U(d, NY, 13, 55), "N1")]
def N2(): L = pd.Series(HN, HN).groupby(HN.to_period("M")).last().tolist()[:-1]; return [x for d in L for p in IX for x in tr(p, U(d, NY, 15, 55), 1, 2.0, U(d + 3 * BD, NY, 15, 55), "N2")]
def N3(): return [x for d in KK.GT for p in ("EURJPY", "GBPJPY", "AUDJPY") for x in tr(p, U(d - pd.offsets.BDay(1), "UTC", 18), 1, .5, U(d, "UTC", 0, 55), "N3")]
def N4(): S = set(KK.GT); return [x for d in HB if d not in S and d.weekday() > 0 and not KK.jpholiday.is_holiday(d.date()) for x in tr("USDJPY", U(d - pd.Timedelta(days=1), "UTC", 23), 1, .5, U(d, "UTC", 0, 55), "N4")]
def _px(p, days, tz, h, m): t, o = A.M(p)[:2]; n = np.array([U(d, tz, h, m) for d in days]); i = np.minimum(np.searchsorted(t, n), len(t) - 1); return np.where(np.abs(t[i] - n) <= 600, o[i], np.nan)
def N5():
    r = pd.Series(_px("SPXUSD", HN, NY, 15, 55) / _px("SPXUSD", HN, NY, 9, 30) - 1, HN); z = r / r.rolling(60, min_periods=40).std().shift(1); o = []
    for d, v in z.items():
        if abs(v) > 1 and d.weekday() < 4: o += [x for p in ("AUDJPY", "NZDJPY") for x in tr(p, U(d + pd.Timedelta(days=1), "UTC", 0), int(np.sign(v)), .5, U(d + pd.Timedelta(days=1), "UTC", 6), "N5")]
    return o
def N6():
    o = []; D = KK.akhir()
    for p in K.FX7:
        g = _px(p, D, "Europe/London", 16, 0) / _px(p, D, "Europe/London", 8, 0) - 1
        for d, v in zip(D, g):
            if np.isfinite(v) and v: o += tr(p, U(d, "Europe/London", 16), -int(np.sign(v)), .5, U(d, "UTC", 20, 30), "N6")
    return o
def N7():
    o = []
    for h in LB:
        a = pd.Timestamp(h) - BD
        if a <= HN[-1] and a > HN[3]: o += [x for p in IX for x in tr(p, U(a - BD, NY, 15, 55), 1, 1.0, U(a, NY, 15, 55), "N7")]
    return o
ST = {**{k: .05 for k in ("SUS", "BS", "SX", "OIL", "K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8", "N3", "N4", "N5", "N6")}, **{k: .03 for k in ("DIP", "NO", "ML", "N1", "N2", "N7")}}
def kolam():
    P = {}; HB_ = H4.HB
    for x in Z.mesin(3, 1.0): P.setdefault(x["s"], []).append(x)
    f = lambda nm, L: P.__setitem__(nm, [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - ST[nm], s=nm, p=x["pair"], u=0) for x in L if x["t0"] < 1794441600])
    f("BS", HB_[("BS", 2.0)]); f("ML", HB_[("ML", "turun")]); f("SX", H4.tp1(H4.O["SX"], ("SUS", "B3"), .10)); f("OIL", H4.tp1(H4.O["OIL"], ("SUS", "B3"), .10)); KB = pickle.load(open(A.E + "k_bahan.pkl", "rb"))
    for nm, a in (("K1", (18,)), ("K2", (3, 0)), ("K3", (20, 30)), ("K4", (8,)), ("K5", (0,)), ("K6", (12,)), ("K7", (3,)), ("K8", (0,))): f(nm, KB[(nm, a)])
    for nm, g in (("N1", N1), ("N2", N2), ("N3", N3), ("N4", N4), ("N5", N5), ("N6", N6), ("N7", N7)): f(nm, g())
    return {k: sorted(v, key=lambda x: x["t0"]) for k, v in P.items()}
def stat(L, a, b, q="rs"):
    y = [x for x in L if x["t0"] >= a and x["t1"] < b]
    if len(y) < 20: return None
    r = np.array([x[q] for x in y]); s = pd.Series(r, [x["t1"] // 86400 for x in y]).groupby(level=0).sum(); D = (b - max(a, y[0]["t0"])) / 86400; m = s.sum() / D; return m / np.sqrt((s ** 2).sum() / D - m * m) * 365.25 ** .5, r.mean(), r.var()
def wf(P, TDD=10, jend=None, amb=.3, mon=True, mx=.75, cetak=False, mulai=2015, dasar=2011, kunci="rs", nmaks=None, akhir=2027):
    out = []; TB = {}
    for Y in range(mulai, akhir):
        b, a = G.TS(Y), G.TS(max(dasar, Y - jend) if jend else dasar); W = {}
        for s, L in P.items():
            q = stat(L, a, b, kunci)
            if q and nmaks:
                y = [x for x in L if x['t0'] >= a and x['t1'] < b]
                if len(y) / ((b - y[0]['t0']) / 86400 / 365.25) > nmaks: q = None
            if q and q[0] > amb and q[1] > 0: W[s] = q[1] / q[2]
        if not W: continue
        H = sorted([(x["t1"], x["s"], x["rs"]) for s in W for x in P[s] if x["t0"] >= a and x["t1"] < b]); r = np.array([h[2] for h in H]); wv = np.array([W[h[1]] for h in H]); best = None
        for lam in np.geomspace(.01, 50, 160):
            e = np.cumsum(np.minimum(lam * wv, mx) * r); dd = (np.maximum.accumulate(np.r_[0, e])[1:] - e).max()
            if dd <= TDD: best = lam
            else: break
        w = {s: min(best * v, mx) for s, v in W.items()}; TB[Y] = w
        for s, v in w.items():
            if v < .02: continue
            L = P[s]; T1 = sorted((x["t1"], x["r"]) for x in L); tk = [q[0] for q in T1]
            for x in L:
                if not (b <= x["t0"] < G.TS(Y + 1)): continue
                k = v
                if mon:
                    z = [q[1] for q in T1[bisect.bisect_left(tk, x["t0"] - 365 * 86400):bisect.bisect_right(tk, x["t0"])]]
                    if len(z) >= 20 and sum(q for q in z if q > 0) < -sum(q for q in z if q < 0): k *= .5
                out.append(dict(x, r=x["r"] * k, rs=x["rs"] * k, w=k))
    return (out, TB)
def nilai(t, a, b=2027):
    y = [x for x in t if G.TS(a) <= x["t0"] < G.TS(b)]; return [inti.nilai([dict(t0=x["t0"], t1=x["t1"], r=x[q]) for x in y], 1.0, f"{a}-01-01", f"{b}-01-01", 3) for q in ("r", "rs")]
if __name__ == "__main__":
    P = kolam(); pickle.dump(P, open(A.E + "kolam.pkl", "wb"))
    for nm in ("N1", "N2", "N3", "N4", "N5", "N6", "N7"): s = A.ringkas([dict(x, pair=x["p"]) for x in P[nm]], ST[nm]); print(nm, f"IS n/thn {s['n']:.0f} WR {s['wr']:.2f} PF {s['pf']:.2f} avgR {s['avg']:+.3f} Sharpe {s['sh']:.2f} (stres {s['shs']:.2f}) | 11-14 {s['p1']:+.1f} 15-18 {s['p2']:+.1f}")
    t, TB = wf(P); [print(Y, {k: round(v, 2) for k, v in sorted(w.items(), key=lambda q: -q[1])}) for Y, w in TB.items()]
    for a in (2019, 2015): o = nilai(t, a); print(a, "normal", F.fmt(o[0])); print(a, "stres ", F.fmt(o[1]))
    ok = 0
    for D, j, am in itertools.product((8, 10, 12), (None, 6), (0, .3)): t2, _ = wf(P, D, j, am); o, o9 = nilai(t2, 2015), nilai(t2, 2019); ok += o[0]["n_lolos"] == 7; print("dataran", D, j, am, f"2015-26 {o[0]['n_lolos']}/7 {[k for k, v in o[0]['lolos'].items() if not v]} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus {o[0]['minus']} | 2019-26 {o9[0]['n_lolos']}/7 {o9[0]['persen']:+.1f}% DD {o9[0]['dd']:.1f}")
    print("dataran lolos", ok, "/12")
