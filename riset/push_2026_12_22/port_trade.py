"""P5: PORT level trade. trade = dict(t0,t1,r,strat,pair, h=[(tgl, r harian)]) ; r dalam satuan vol sleeve (dinormalkan nanti)."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bongkar as K
def ts(d): return int(pd.Timestamp(d).timestamp())
def atr(p, n=20): d = K.d1(p); pc = d.c.shift(1); return pd.concat([d.h - d.l, (d.h - pc).abs(), (d.l - pc).abs()], axis=1).max(axis=1).rolling(n).mean().shift(1)
def jalan(p, s, strat, sl=3.0, mode=0):
    """s[t] arah (sudah digeser: dari data s.d. t-1). Masuk open t, keluar open saat arah berubah / SL intraday (SL dulu, gap -> open)."""
    d = K.d1(p); s = s.reindex(d.index).fillna(0).values; A = atr(p).values; V = K.vt(p).values; o, h, l, c = d.o.values, d.h.values, d.l.values, d.c.values; ix = d.index; out = []; k = 0; mati = 0
    sw = lambda i, k: float(K.swap(p, ix[i:i + 1], pd.Series([float(k)], ix[i:i + 1]), mode).iloc[0]) * (min((ix[i + 1] - ix[i]).days, 4) if i + 1 < len(ix) else 1)
    for i in range(len(ix)):
        if k and s[i] != k:
            x["h"].append((ix[i], k * (o[i] - last) / e * w)); tutup(x, o[i], ix[i], e, k, w, p, out); k = 0
        if mati and s[i] != mati: mati = 0
        if not k and s[i] and s[i] != mati and np.isfinite(A[i]) and np.isfinite(V[i]):
            k, e, w = int(s[i]), o[i], V[i]; sp = e - k * sl * A[i]; last = e; x = dict(pair=p, strat=strat, t0=ts(ix[i]), d=k, e=e, sw=0.0, h=[(ix[i], -K.biaya(p, e) * w)], r0=sl * A[i] / e * w)
        if k:
            if (l[i] <= sp if k > 0 else h[i] >= sp):
                q = sp if (o[i] - sp) * k > 0 else o[i]; x["h"].append((ix[i], k * (q - last) / e * w)); tutup(x, q, ix[i] + pd.Timedelta(hours=12), e, k, w, p, out); mati = k; k = 0; continue
            g = k * (c[i] - last) / e * w - sw(i, k) * w; x["sw"] += sw(i, k) * w; x["h"].append((ix[i], g)); last = c[i]
    if k: tutup(x, last, ix[-1], e, k, w, p, out)
    return out
def tutup(x, q, t, e, k, w, p, out): x["t1"] = ts(t); x["r"] = sum(v for _, v in x["h"]); out.append(x)
def tren(p, L=(20, 60, 120), mode=0): c = K.d1(p).c; return jalan(p, np.sign(sum(np.sign(c / c.shift(n) - 1) for n in L)).shift(1), "TREN", mode=mode)
def dip(p, th=10, mode=0):
    c = K.d1(p).c; m2, m5, r2 = c.rolling(200).mean().values, c.rolling(5).mean().values, K.rsi(c, 2).values; v = c.values; s = np.zeros(len(c)); k = n = 0
    for i in range(200, len(v)):
        if k and (v[i] > m5[i] or n >= 10): k = 0
        if not k and v[i] > m2[i] and r2[i] < th: k, n = 1, 0
        n += 1; s[i] = k
    return jalan(p, pd.Series(s, c.index).shift(1), "DIP", mode=mode)
def noise(p, lebar=1.0):
    z = np.load(f"{K.EXT}/m5/{p}.npz"); ny = pd.to_datetime(z["t"], unit="s", utc=True).tz_convert("America/New_York"); mn = ny.hour * 60 + ny.minute; k = (mn >= 570) & (mn < 960) & (ny.dayofweek < 5)
    f = pd.DataFrame(dict(d=ny.tz_localize(None).normalize()[k], s=((mn - 570) // 30)[k], o=z["o"][k], c=z["c"][k], t=z["t"][k])); g = f.groupby(["d", "s"]); O, C, TT = g.o.first().unstack(), g.c.last().unstack(), g.t.first().unstack()
    O = O[O.notna().sum(axis=1) == 13]; C, TT = C.reindex(O.index), TT.reindex(O.index); X = O.copy(); X[13] = C[12]; pc = C[12].shift(1); sg = (X.div(O[0], axis=0) - 1).abs().rolling(14).mean().shift(1) * lebar
    U = sg.add(1).mul(np.maximum(O[0], pc), axis=0).values; D = (1 - sg).mul(np.minimum(O[0], pc), axis=0).values; X = X.values; W = (0.10 / (np.log(C[12]).diff().rolling(60).std().shift(1) * 252 ** .5)).clip(upper=5).values; T = TT.values; b = K.BP[p] / 1e4; out = []
    for i in range(61, len(X)):
        k = 0
        for s in range(1, 14):
            x = X[i, s]
            if k and (s == 13 or (k > 0 and x < U[i, s]) or (k < 0 and x > D[i, s])):
                r = (k * (x / e - 1) - b) * W[i]; t1 = int(T[i, 12]) + 1800 if s == 13 else int(T[i, s]); out.append(dict(pair=p, strat="NOISE", d=k, t0=t0, t1=t1, r=r, h=[(O.index[i], r)], r0=.01 * W[i])); k = 0
            if not k and s < 13 and np.isfinite(U[i, s]): k = 1 if x > U[i, s] else -1 if x < D[i, s] else 0; e = x; t0 = int(T[i, s])
    return out
def harian(tr, w=1.0): 
    a = [(t, v * w) for x in tr for t, v in x["h"]]; return pd.Series([v for _, v in a], pd.DatetimeIndex([t for t, _ in a])).groupby(level=0).sum()
SL = dict(TX=["XAUUSD"], TI=K.IDX, TC=K.KOM, DI=K.IDX, NO=["SPXUSD", "NSXUSD"])
def sleeve(mode=0, ens=False):
    LL = [(10, 40, 100), (20, 60, 120), (40, 90, 200)] if ens else [(20, 60, 120)]; TH = [5, 10, 15] if ens else [10]; WW = [.75, 1.0, 1.25] if ens else [1.0]; H = {}
    for nm in ("TX", "TI", "TC"): H[nm] = [[y for p in SL[nm] for y in tren(p, L, mode)] for L in LL]
    H["DI"] = [[y for p in SL["DI"] for y in dip(p, th, mode)] for th in TH]; H["NO"] = [[y for p in SL["NO"] for y in noise(p, w)] for w in WW]; return H
def st(x, a, b): x = x[(x.index >= a) & (x.index < b)]; return x.mean() / x.std() * 252 ** .5
if __name__ == "__main__":
    B = pd.bdate_range("2011-01-03", "2026-11-12"); out = {}
    for ens in (False, True):
        for mode in (0, 1):
            H = sleeve(mode, ens); Z = {}
            for nm, V in H.items(): Z[nm] = sum(harian(v).reindex(B).fillna(0) for v in V) / len(V)
            key = (ens, mode); vol = {nm: (out[(ens, 0)][1][nm] if mode else z[z.index < "2019"].std()) for nm, z in Z.items()}; P = sum(z / vol[nm] for nm, z in Z.items()) / 5; out[key] = (H, vol, P)
            print("ENS" if ens else "dasar", "swap" if mode else "tanpa", "IS", round(st(P, "2011", "2019"), 2), {nm: round(st(z, "2011", "2019"), 2) for nm, z in Z.items()})
            for nm, V in H.items():
                v = [x for x in V[len(V) // 2] if x["t0"] < 1546300800]; print("    ", nm, "n/thn", round(len(v) / 8, 1), "WR", round(np.mean([x["r"] > 0 for x in v]), 2), end="")
            print()
    pd.to_pickle(out, K.EXT + "/port_trade.pkl")
