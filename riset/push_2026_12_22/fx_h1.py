"""FX BABAK 3 (H1-H5): bahan komponen WR tinggi. Semua SL/TP dicek di M5, SL dulu; gap -> harga open. IS 2011-2018 saja yang dicetak."""
import os, sys, pickle, numpy as np, pandas as pd
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "riset/massal", "riset"]; import bongkar as K, port_trade as PT, inti
E = K.EXT + "/"; K.PIP.update(AUDNZD=2.5, AUDCAD=2.5); _z = {}
def M(p):
    if p not in _z: z = np.load(f"{E}m5/{p}.npz"); _z[p] = tuple(z[k] for k in "tohl") + (z["c"],)
    return _z[p]
def jalan(p, t0, d, r0, tp, tutup, e=None):
    """masuk open M5 pertama >= t0 (atau di e), SL r0, TP harga tp (None = tanpa), tutup paksa di open M5 pertama >= tutup."""
    t, o, h, l, c = M(p); i = int(np.searchsorted(t, t0)); j = int(np.searchsorted(t, tutup))
    if i >= len(t) or j <= i or t[i] > t0 + 7200: return None
    e = o[i] if e is None else e; sl = e - d * r0; H, L, O = h[i:j], l[i:j], o[i:j]
    a = (L <= sl) if d > 0 else (H >= sl); b = np.zeros(len(a), bool) if tp is None else ((H >= tp) if d > 0 else (L <= tp))
    ka = int(a.argmax()) if a.any() else 10 ** 9; kb = int(b.argmax()) if b.any() else 10 ** 9
    if ka <= kb and ka < 10 ** 9: q = min(sl, O[ka]) if d > 0 else max(sl, O[ka]); u = t[i + ka] + 300
    elif kb < 10 ** 9: q = tp; u = t[i + kb] + 300
    else: q, u = (o[j], t[j]) if j < len(t) else (c[-1], t[-1])
    return dict(t0=int(t[i]), t1=int(u), r=float(d * (q - e) / r0 - K.biaya(p, e) * e / r0), pair=p, cr=float(K.biaya(p, e) * e / r0))
def jam0(ix): return [int(x.timestamp()) for x in ix]
def silang(p, zc):
    d = K.d1(p); c = d.c; m = c.rolling(20).mean(); z = ((c - m) / c.rolling(20).std()).values; m = m.values; A = PT.atr(p, 14).shift(-1).values; T = jam0(d.index); out = []; bebas = 0
    for i in range(30, len(T) - 1):
        if T[i + 1] < bebas or not abs(z[i]) > zc: continue
        s = -int(np.sign(z[i])); x = jalan(p, T[i + 1], s, 3 * A[i], m[i], T[min(i + 11, len(T) - 1)])
        if x and s * (m[i] - d.o.values[i + 1]) > 0: out.append(dict(x, strat="BS")); bebas = x["t1"]
    return out
def dip(p, th):
    d = K.d1(p); c = d.c; m2, m5, r2, A = c.rolling(200).mean().values, c.rolling(5).mean().values, K.rsi(c, 2).values, PT.atr(p, 14).shift(-1).values; v = c.values; T = jam0(d.index); out = []; bebas = 0
    for i in range(200, len(T) - 1):
        if T[i + 1] < bebas or not (v[i] > m2[i] and r2[i] < th): continue
        n = next((j for j in range(i + 1, min(i + 11, len(T) - 1)) if v[j] > m5[j]), min(i + 10, len(T) - 2)); x = jalan(p, T[i + 1], 1, 3 * A[i], None, T[n + 1])
        if x: out.append(dict(x, strat="DIP")); bebas = x["t1"]
    return out
def malam(p, mode):
    t, o, h, l, c = M(p); ny = pd.to_datetime(t, unit="s", utc=True).tz_convert("America/New_York"); mn = (ny.hour * 60 + ny.minute).values; g = pd.DataFrame(dict(d=ny.tz_localize(None).normalize(), t=t, o=o, mn=mn)); B = g[g.mn == 570].set_index("d"); S = g[g.mn == 955].set_index("d"); X = g[g.mn == 575].set_index("d"); D = B.index.intersection(S.index)
    a = PT.atr(p, 14); m2 = K.d1(p).c.rolling(200).mean().shift(1); a, m2 = a.reindex(D, method="ffill").values, m2.reindex(D, method="ffill").values; out = []
    for i in range(len(D) - 1):
        op, cl = B.o[D[i]], S.o[D[i]]
        if not np.isfinite(a[i]) or (mode != "semua" and cl >= op) or (mode == "trend" and not cl > m2[i]) or D[i + 1] not in X.index or (D[i + 1] - D[i]).days > 5: continue
        x = jalan(p, int(S.t[D[i]]), 1, a[i], None, int(X.t[D[i + 1]]))
        if x: out.append(dict(x, strat="ML"))
    return out
def susul(tp):
    B = pickle.load(open(E + "fx_base10.pkl", "rb")); out = []
    for x in B:
        if not (x["strat"] == "B3" or (x["strat"] == "SUS" and x["t0"] % 86400 < 50400)) or x["t0"] >= 1794441600: continue
        t, o, h, l, c = M(x["pair"]); i, j = np.searchsorted(t, x["t0"]) + 1, np.searchsorted(t, x["t1"]); d, e, g = x["d"], float(x["e"]), None; q = e + d * tp * float(x["r0"]); r, u = float(x["r"]), x["t1"]
        if j > i:                                                  # candle keluar asli tidak ikut (pesimis bila SL)
            b = (h[i:j - 1] >= q) if d > 0 else (l[i:j - 1] <= q)
            if b.any(): r, u = tp - float(x["sp"]), int(t[i + b.argmax()]) + 300
        out.append(dict(t0=x["t0"], t1=u, r=r, pair=x["pair"], strat=x["strat"], u=d * (1 if x["pair"].startswith("USD") else -1)))
    return out
def ringkas(tr, st, a=2011, b=2019):
    y = [x for x in tr if inti.ts(f"{a}-01-01") <= x["t0"] < inti.ts(f"{b}-01-01")]; r = np.array([x["r"] for x in y]); s = pd.Series(r, [x["t1"] // 86400 for x in y]).groupby(level=0).sum(); N = (b - a) * 365.25
    sh = lambda q: float(q.sum() / N / np.sqrt((q ** 2).sum() / N - (q.sum() / N) ** 2) * 365.25 ** .5); th = np.array([inti.tahun(x["t1"]) for x in y]); q = np.sort(r)
    return dict(n=len(r) / (b - a), wr=float((r > 0).mean()), pf=float(r[r > 0].sum() / -r[r < 0].sum()), sh=sh(s), shs=sh(pd.Series(r - st, [x["t1"] // 86400 for x in y]).groupby(level=0).sum()), p1=float(r[th < (a + b) // 2].sum()), p2=float(r[th >= (a + b) // 2].sum()), avg=float(r.mean()))
if __name__ == "__main__":
    ID = ["SPXUSD", "NSXUSD"]; CR = ["AUDNZD", "AUDCAD", "EURGBP", "EURCHF"]; G = pickle.load(open(E + "g2_bahan.pkl", "rb"))["NO"][((.6, .2), None)]
    H = {("BS", z): [y for p in CR for y in silang(p, z)] for z in (2.0, 1.5, 2.5)}; H.update({("DIP", q): [y for p in ID for y in dip(p, q)] for q in (10, 5, 15)}); H.update({("ML", m): [y for p in ID for y in malam(p, m)] for m in ("turun", "semua", "trend")}); H.update({("SUS", t): susul(t) for t in (1.0, .75, 1.5)}); H[("NO", 0)] = G
    pickle.dump(H, open(E + "h_bahan.pkl", "wb"))
    for k, t in H.items(): s = ringkas(t, .05 if k[0] in ("BS", "SUS") else .03); print(k, f"n/thn {s['n']:.0f} WR {s['wr']:.2f} PF {s['pf']:.2f} avgR {s['avg']:+.3f} Sharpe {s['sh']:.2f} (stres {s['shs']:.2f}) 2011-14 {s['p1']:+.1f}R 2015-18 {s['p2']:+.1f}R")
    for p in CR: s = ringkas([x for x in H[("BS", 2.0)] if x["pair"] == p], .05); print("  BS", p, f"n/thn {s['n']:.0f} WR {s['wr']:.2f} avgR {s['avg']:+.3f} Sharpe {s['sh']:.2f}")
