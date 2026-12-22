import os, sys, pickle, numpy as np, pandas as pd
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "riset/massal"]; import bongkar as K, port_trade as PT, inti
AK = 1794441600
def keIBS(p, lo, hi, kel, maks, sl, dua, ma):
    d = K.d1(p); ib = ((d.c - d.l) / (d.h - d.l)).values; m = d.c.rolling(200).mean().values; A = PT.atr(p).values; o, h, l, c, ix = d.o.values, d.h.values, d.l.values, d.c.values, d.index; out = []; k = 0
    for i in range(201, len(ix)):
        b = ib[i - 1]
        if k and ((k > 0 and b > kel) or (k < 0 and b < 1 - kel) or i - i0 >= maks): out.append(dict(t0=PT.ts(ix[i0]), t1=PT.ts(ix[i]), r=(k * (o[i] - e) - bi) / r0, w=1.0, pair=p, d=k, sw=float((.06 if k > 0 else .01) * (ix[i] - ix[i0]).days / 365 * e / r0))); k = 0
        if not k and np.isfinite(A[i]):
            s = 1 if b < lo and (not ma or c[i - 1] > m[i - 1]) else -1 if dua and b > hi else 0
            if s: k, i0, e, r0 = s, i, o[i], sl * A[i]; bi = K.biaya(p, e) * e
        if k and (l[i] <= e - r0 if k > 0 else h[i] >= e + r0):
            q = e - k * r0 if (o[i] - (e - k * r0)) * k > 0 else o[i]; out.append(dict(t0=PT.ts(ix[i0]), t1=PT.ts(ix[i]) + 43200, r=(k * (q - e) - bi) / r0, w=1.0, pair=p, d=k, sw=float((.06 if k > 0 else .01) * (ix[i] - ix[i0]).days / 365 * e / r0))); k = 0
    return out
def gagal(p):
    z = np.load(f"{K.EXT}/m5/{p}.npz"); t, o, h, l, c = (z[k] for k in "tohlc"); d = K.d1(p); A = PT.atr(p, 14); wk = (d.index.values.astype("datetime64[D]").astype(int) + 3) // 7; g = pd.DataFrame(dict(h=d.h.values, l=d.l.values)).groupby(wk).agg(dict(h="max", l="min")); out = []
    H = t // 3600; u, s = np.unique(H, return_index=True); e_ = np.append(s[1:], len(t)); hh = np.maximum.reduceat(h, s); ll = np.minimum.reduceat(l, s); hc = c[e_ - 1]; pos = {int(x): i for i, x in enumerate(u)}
    for q, day in enumerate(d.index):
        D = PT.ts(day) // 3600; w = wk[q] - 1
        if w not in g.index or not np.isfinite(A.iloc[q]): continue
        ph, pl, a = g.h[w], g.l[w], A.iloc[q]; mx, mn = -1e9, 1e9; op = d.o.iloc[q]
        for j in range(0, 12):
            i = pos.get(D + j)
            if i is None: continue
            mx, mn = max(mx, hh[i]), min(mn, ll[i]); k = -1 if op < ph and mx > ph and hc[i] < ph else 1 if op > pl and mn < pl and hc[i] > pl else 0
            if not k: continue
            f = np.searchsorted(t, (D + j + 1) * 3600); en = np.searchsorted(t, (D + 16) * 3600)
            if f >= en: break
            e = o[f]; r0 = max(abs((mx if k < 0 else mn) - e), .15 * a); sl, tp = e - k * r0, e + k * r0; x = c[en - 1]; t1 = t[en - 1]
            for v in range(f, en):
                if v > f and (o[v] - sl) * k <= 0: x, t1 = o[v], t[v]; break
                if (l[v] <= sl if k > 0 else h[v] >= sl): x, t1 = sl, t[v]; break
                if v > f and (h[v] >= tp if k > 0 else l[v] <= tp): x, t1 = tp, t[v]; break
            out.append(dict(t0=int(t[f]), t1=int(t1), r=float((k * (x - e) - K.biaya(p, e) * e) / r0), w=1.0, pair=p, d=k, sw=0.0)); break
    return out
S = {"I1": [y for p in K.IDX for y in keIBS(p, .2, 9, .7, 5, 3, 0, 1)], "I2": [y for p in K.IDX for y in keIBS(p, .2, 9, .7, 5, 3, 0, 0)], "V1": [y for p in K.FX7 for y in keIBS(p, .1, .9, .5, 3, 2, 1, 0)], "V2": [y for p in K.CR for y in keIBS(p, .1, .9, .5, 3, 2, 1, 0)],
     "V3": [y for p in K.FX7 for y in gagal(p)], "V4": [y for p in ("XAUUSD", "XAGUSD", "WTIUSD", "BCOUSD") for y in gagal(p)]}
for n, t in S.items():
    a = inti.nilai(t, 1.0, "2011-01-01", "2019-01-01"); b = inti.nilai(t, 1.0, "2011-01-01", "2015-01-01"); c = inti.nilai(t, 1.0, "2015-01-01", "2019-01-01"); print(n, f"n/thn {a['n'] / 8:.0f} WR {a['wr']:.2f} PF {a['pf']:.2f} R/thn {a['rthn']:+.1f} DD {a['ddR']:.1f}R | {b['rthn']:+.1f} | {c['rthn']:+.1f}", "<== LOLOS" if a["pf"] > 1.15 and b["rthn"] > 0 and c["rthn"] > 0 and a["wr"] > .5 else "")
pickle.dump(S, open(K.EXT + "/f5_bahan.pkl", "wb"))
