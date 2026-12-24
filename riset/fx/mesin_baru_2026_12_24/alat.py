"""Alat bersama mesin baru FX (24 Des 2026). Data: $FXD/m5/*.npz (HistData bid UTC), bekal/spread.json (rata spread per jam dari tick akun Cent). Lihat PRADAFTAR.md."""
import os, glob, json, functools, numpy as np, pandas as pd
from numba import njit
FXD = os.environ.get("FXD", os.path.expanduser("~/fxd")); HARI = 86400
MU = ("EUR", "GBP", "AUD", "NZD", "USD", "CAD", "CHF", "JPY")
CENT = ["AUDCAD","AUDCHF","AUDJPY","AUDNZD","AUDUSD","CADJPY","CHFJPY","EURAUD","EURCAD","EURCHF","EURGBP","EURJPY","EURNZD","EURUSD","GBPAUD","GBPCAD","GBPCHF","GBPJPY","GBPNZD","GBPUSD","NZDJPY","NZDUSD","USDCAD","USDCHF","USDJPY"]
SEMUA = CENT + ["CADCHF", "NZDCAD", "NZDCHF"]; MAYOR = ["EURUSD","GBPUSD","USDJPY","AUDUSD","USDCAD","USDCHF","NZDUSD"]
TS = lambda s: int(pd.Timestamp(s).timestamp()); PILIH = (TS("2006-01-01"), TS("2017-01-01")); UJI = (TS("2017-01-01"), TS("2026-11-14"))
pip = lambda p: .01 if p.endswith("JPY") else (.0001 if p not in ("XAGUSD", "WTIUSD") else .01)

@functools.lru_cache(None)
def spread(p):
    """spread rata per jam UTC (harga) + 0,2 pip; rata 3 bulan sampel 2024-26"""
    b = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bekal", "spread.json")))
    if p not in b: return np.full(24, 3.2 * pip(p))                                          # tidak ada di akun Cent
    slip = .2 * pip(p) if len(p) == 6 and p[:3] in MU and p[3:] in MU else .1 * float(np.median(b[p])); return np.array(b[p]) + slip

class Pair:
    def __init__(s, p):
        z = np.load(f"{FXD}/m5/{p}.npz"); s.p = p; s.t, s.o, s.h, s.l, s.c = (z[k] for k in "tohlc"); s.t = s.t.astype(np.int64)
        m = pd.Series(s.c).rolling(25, center=True, min_periods=1).median().values; k = (np.maximum(s.h, s.o) < 1.6 * m) & (np.minimum(s.l, s.o) > .6 * m) & (s.c < 1.6 * m) & (s.c > .6 * m)   # buang candle mustahil (GBPCHF 121,2 pada 6 Agu 2007; ditemukan di R10)
        k |= not (p[:3] in MU and p[3:] in MU)                                                       # hanya pasangan FX; WTI 2020 memang bergerak ekstrem
        s.buang = [(int(q), float(w)) for q, w in zip(s.t[~k], s.h[~k])]; s.t, s.o, s.h, s.l, s.c = (v[k] for v in (s.t, s.o, s.h, s.l, s.c))
        d = s.t // HARI; wd = (d + 3) % 7; d = np.where(wd == 6, d + 1, d)                       # Minggu malam digabung ke Senin
        s.d = d; ok = ((d + 3) % 7) < 5; u, a = np.unique(d, return_index=True); b = np.r_[a[1:], len(d)]
        s.D = pd.DataFrame(dict(o=s.o[a], h=np.maximum.reduceat(s.h, a), l=np.minimum.reduceat(s.l, a), c=s.c[b - 1], n=b - a, a=a), index=u); s.D = s.D[(s.D.index + 3) % 7 < 5]
        s.D.loc[s.D.n < 200, "rusak"] = 1; pc = s.D.c.shift(); tr = np.maximum(s.D.h, pc) - np.minimum(s.D.l, pc); s.D["atr"] = tr.where(s.D.n >= 200).rolling(14, min_periods=8).mean(); s.D["atr0"] = s.D.atr.shift()   # atr0 = diketahui di awal hari
    def i(s, ts): return np.searchsorted(s.t, ts)
    def biaya(s, ts): return spread(s.p)[int(ts // 3600 % 24)]

@functools.lru_cache(None)
def P(p): return Pair(p)

@njit(cache=True)
def jalan(o, h, l, i0, i1, d, e, sl, tp):
    """dari candle i0 (posisi sudah terbuka di e) s.d. i1 (keluar di open i1). SL dulu. sl/tp harga; tp=0 -> tanpa. Kembali (harga keluar, indeks)."""
    n = len(o)
    for i in range(i0, min(i1, n)):
        if d > 0:
            if o[i] <= sl and i > i0: return o[i], i
            if l[i] <= sl: return sl, i
            if tp and h[i] >= tp: return tp, i
        else:
            if o[i] >= sl and i > i0: return o[i], i
            if h[i] >= sl: return sl, i
            if tp and l[i] <= tp: return tp, i
    j = min(i1, n - 1); return o[j], j

def trade(x, ts0, d, r0, ts1, tp=0., e=None, k=1.0, i0=None):
    """masuk open candle pertama >= ts0 (maks telat 30 menit); r bersih dan rs (stres 1,5x biaya) dalam R"""
    i = x.i(ts0) if i0 is None else i0
    if i >= len(x.t) or x.t[i] - ts0 > 1800 or not np.isfinite(r0) or r0 <= 0: return None
    e = x.o[i] if e is None else e; j = x.i(ts1); q, m = jalan(x.o, x.h, x.l, i, j, d, e, e - d * r0, tp); c = x.biaya(x.t[i]) * k; g = d * (q - e)
    return dict(p=x.p, t0=int(x.t[i]), t1=int(x.t[m]), d=d, r=(g - c) / r0, rs=(g - 1.5 * c) / r0, b=c / r0)

def ring(T, a, b, kol="r"):
    y = [z for z in T if z["t0"] >= a and z["t1"] < b]
    if len(y) < 30: return dict(n=len(y), S=np.nan, th={}, wr=np.nan, avg=np.nan)
    r = np.array([z[kol] for z in y]); g = pd.Series(r, pd.to_datetime([z["t1"] // HARI * HARI for z in y], unit="s")).groupby(level=0).sum()
    idx = pd.bdate_range(pd.to_datetime(max(a, min(z["t0"] for z in y)), unit="s").normalize(), pd.to_datetime(b, unit="s") - pd.Timedelta(days=1)); g = g.reindex(idx.union(g.index), fill_value=0)
    return dict(n=len(y), S=float(g.mean() / g.std() * 260 ** .5), wr=float((r > 0).mean()), avg=float(r.mean()), b=float(np.mean([z["b"] for z in y])), th=g.groupby(g.index.year).sum().round(1).to_dict())

def lapor(nm, T, uji=False):
    a, b = UJI if uji else PILIH; m = (a + b) // 2; s = ring(T, a, b); q = ring(T, a, b, "rs"); s1 = ring(T, a, m); s2 = ring(T, m, b)
    print(f"{nm:<26} n {s['n']:>6} WR {s['wr']:.2f} avg {s['avg']:+.3f}R biaya {s.get('b', 0):.3f}R | Sharpe {s['S']:+.2f} (stres {q['S']:+.2f}) paruh {s1['S']:+.2f}/{s2['S']:+.2f} | thn+ {sum(v > 0 for v in s['th'].values())}/{len(s['th'])}" + (f" {s['th']}" if uji else ""), flush=True); return s
