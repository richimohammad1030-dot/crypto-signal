"""FX BABAK 4 (K1-K8): edge arus dana dari literatur. Cetak IS 2011-18 saja."""
import os, sys, pickle, datetime as dt, numpy as np, pandas as pd, jpholiday
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_h1 as A, bongkar as K, port_trade as PT
US = lambda p: 1 if p.startswith("USD") else -1; _a = {}
def atr(p, ts):
    if p not in _a: s = PT.atr(p, 14); _a[p] = (s.index.values.astype("datetime64[s]").astype(np.int64), s.values)
    i, v = _a[p]; j = np.searchsorted(i, ts // 86400 * 86400, side="right") - 1; return v[j] if j >= 0 else np.nan
H = pd.bdate_range("2010-06-01", "2026-11-12"); U = lambda d, z, h, m=0: int(pd.Timestamp(d.year, d.month, d.day, h, m, tz=z).timestamp())
def tr(p, t0, d, k, t1, nm):
    a = atr(p, t0)
    if not np.isfinite(a) or a <= 0: return []
    x = A.jalan(p, t0, d, k * a, None, t1); return [dict(x, strat=nm, d=d)] if x else []
def gotobi():
    S = set(); tutup = lambda d: d.weekday() > 4 or jpholiday.is_holiday(d) or (d.month, d.day) in ((12, 31), (1, 2), (1, 3))
    for y in range(2010, 2027):
        for m in range(1, 13):
            for g in (5, 10, 15, 20, 25, 30):
                try: d = dt.date(y, m, g)
                except ValueError: continue
                while tutup(d): d -= dt.timedelta(1)
                S.add(d)
    return sorted(pd.Timestamp(d) for d in S if pd.Timestamp(d) <= H[-1])
GT = gotobi()
def K1(h, m=0):
    o = []
    for d in GT:
        e = d - pd.offsets.BDay(1); o += tr("USDJPY", U(e, "UTC", h, m), 1, .5, U(d, "UTC", 0, 55), "K1")
    return o
def K2(h, m): return [x for d in GT for x in tr("USDJPY", U(d, "UTC", 0, 55), -1, .5, U(d, "UTC", h, m), "K2")]
def K3(h, m): return [x for d in H for p in ("EURUSD", "GBPUSD", "AUDUSD", "NZDUSD", "USDCAD", "USDCHF") for x in tr(p, U(d, "Europe/London", 16), -US(p), .5, U(d, "UTC", h, m), "K3")]
def K4(h): return [x for d in H for p in ("EURUSD", "GBPUSD", "USDCHF") for x in tr(p, U(d, "Europe/London", h), US(p), .5, U(d, "Europe/Berlin", 14, 15), "K4")]
C = {p: K.d1(p).c for p in ("SPXUSD", "GRXEUR", "UKXGBP", "JPXJPY", "AUXAUD")}; LOK = dict(EURUSD="GRXEUR", GBPUSD="UKXGBP", USDJPY="JPXJPY", AUDUSD="AUXAUD")
def ret(ix, a, b):                                                          # tutup terakhir <= a, <= b
    c = C[ix]; i, j = c.index.searchsorted(a, side="right") - 1, c.index.searchsorted(b, side="right") - 1; return np.nan if i < 0 or (b - c.index[j]).days > 6 else c.iloc[j] / c.iloc[i] - 1
def akhir(): g = pd.Series(H, H).groupby(H.to_period("M")).last(); return [d - pd.offsets.BDay(1) if (d.month, d.day) == (12, 25) else d for d in g if d < H[-1] - pd.Timedelta(days=3) or d.month != H[-1].month]
def K5(var):
    o = []
    for d in akhir():
        a, b = d.replace(day=1) - pd.Timedelta(days=1), d - pd.Timedelta(days=1); us = ret("SPXUSD", a, b)
        for p in (LOK if not var else K.FX7):
            s = -np.sign(ret(LOK[p], a, b) - us) * -US(p) if not var else -np.sign(us) * US(p)
            if np.isfinite(s) and s: o += tr(p, U(d, "Europe/London", 8), int(s), .75, U(d, "Europe/London", 16), "K5")
    return o
def K6(n):
    o = []; W = [d for d in H if d.weekday() == 0]
    for p, ix in LOK.items():
        k = 0; bebas = 0
        sg = [np.sign(ret(ix, d - pd.DateOffset(months=n), d - pd.Timedelta(days=1)) - ret("SPXUSD", d - pd.DateOffset(months=n), d - pd.Timedelta(days=1))) for d in W]; i = 0
        while i < len(W) - 1:
            if not np.isfinite(sg[i]) or not sg[i]: i += 1; continue
            j = i + 1
            while j < len(W) - 1 and sg[j] == sg[i]: j += 1
            x = tr(p, U(W[i], "UTC", 1), int(-US(p) * sg[i]), 3, U(W[j], "UTC", 1), "K6"); o += x; i = j
    return o
def K7(q):
    o = []
    for p in K.FX7:
        t, op, h, l, c = A.M(p); n0 = np.array([U(d, "America/New_York", 8, 30) for d in H]); i = np.searchsorted(t, n0); j = np.searchsorted(t, n0 + 900); ok = (i < len(t)) & (j < len(t)); i, j = np.minimum(i, len(t) - 1), np.minimum(j, len(t) - 1); g = np.where(ok & (t[i] == n0) & (t[j] == n0 + 900), op[j] / op[i] - 1, np.nan)
        md = pd.Series(np.abs(g)).rolling(60, min_periods=40).median().shift(1).values
        for a in np.flatnonzero(np.abs(g) > q * md): o += tr(p, int(n0[a] + 900), int(np.sign(g[a])), .75, U(H[a], "America/New_York", 12), "K7")
    return o
def K8(var):
    o = []
    for p in ("SPXUSD", "NSXUSD"):
        t, op, h, l, c = A.M(p); f = lambda hh, mm: np.array([U(d, "America/New_York", hh, mm) for d in H]); T = {k: f(*k) for k in ((10, 0), (15, 30), (15, 55), (16, 0))}; px = {}
        for k, n in T.items(): i = np.minimum(np.searchsorted(t, n), len(t) - 1); px[k] = np.where(t[i] == n, op[i], np.nan)
        i = np.minimum(np.searchsorted(t, T[(15, 55)]), len(t) - 1); tp = np.where(t[i] == T[(15, 55)], c[i], np.nan); pc = pd.Series(tp).shift(1).values; s = np.sign(px[(10, 0) if var else (15, 30)] / pc - 1)
        for a in np.flatnonzero(np.isfinite(s) & (s != 0)): o += tr(p, int(T[(15, 30)][a]), int(s[a]), .5, int(T[(15, 55)][a]), "K8")
    return o
if __name__ == "__main__":
    V = [("K1", K1, [(18,), (15, 55), (20,)]), ("K2", K2, [(3, 0), (1, 20), (6, 0)]), ("K3", K3, [(20, 30), (19, 0), (20, 55)]), ("K4", K4, [(8,), (7,), (9,)]), ("K5", K5, [(0,), (1,)]), ("K6", K6, [(12,), (6,), (3,)]), ("K7", K7, [(3,), (2,), (4,)]), ("K8", K8, [(0,), (1,)])]; O = {}
    for nm, f, L in V:
        for a in L: O[(nm, a)] = f(*a); s = A.ringkas(O[(nm, a)], .05); print(nm, a, "UTAMA" if a == L[0] else "     ", f"n/thn {s['n']:.0f} WR {s['wr']:.2f} PF {s['pf']:.2f} avgR {s['avg']:+.3f} Sharpe {s['sh']:.2f} (stres {s['shs']:.2f}) | 11-14 {s['p1']:+.1f}R 15-18 {s['p2']:+.1f}R", flush=True)
    pickle.dump(O, open(A.E + "k_bahan.pkl", "wb"))
