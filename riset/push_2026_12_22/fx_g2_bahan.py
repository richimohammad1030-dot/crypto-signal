import os, sys, pickle, itertools, numpy as np, pandas as pd
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "riset/massal"]; import bongkar as K, port_trade as PT, inti
def noise1(p, lebar=1.0):
    """sekali sehari; kembalikan jalur M5 per trade (untuk kunci). r0 = 0,5% harga; SL keras -1R? tidak: keluar saat kembali ke batas/16:00 NY (cek 30 mnt)."""
    z = np.load(f"{K.EXT}/m5/{p}.npz"); ny = pd.to_datetime(z["t"], unit="s", utc=True).tz_convert("America/New_York"); mn = (ny.hour * 60 + ny.minute).values; dy = ny.tz_localize(None).normalize().values; k = (mn >= 570) & (mn < 960) & (ny.dayofweek.values < 5)
    f = pd.DataFrame(dict(d=dy[k], s=(mn[k] - 570) // 30, o=z["o"][k], h=z["h"][k], l=z["l"][k], c=z["c"][k], t=z["t"][k])); g = f.groupby(["d", "s"]); O, C = g.o.first().unstack(), g.c.last().unstack(); O = O[O.notna().sum(axis=1) == 13]; C = C.reindex(O.index)
    X = O.copy(); X[13] = C[12]; pc = C[12].shift(1); sg = (X.div(O[0], axis=0) - 1).abs().rolling(14).mean().shift(1) * lebar; U = sg.add(1).mul(np.maximum(O[0], pc), axis=0).values; D = (1 - sg).mul(np.minimum(O[0], pc), axis=0).values; X = X.values; G = {d: q for d, q in f.groupby("d")}; b = K.BP[p] / 1e4; out = []
    for i, d in enumerate(O.index):
        if i < 15: continue
        for s in range(1, 12):
            x = X[i, s]; k = 1 if x > U[i, s] else -1 if x < D[i, s] else 0
            if not k: continue
            q = G[d]; a = q[q.s >= s]; v = next((u for u in range(s + 1, 14) if u == 13 or (k > 0 and X[i, u] < U[i, u]) or (k < 0 and X[i, u] > D[i, u])), 13); a = a[a.s < v]; e = x; r0 = .005 * e
            out.append(dict(t0=int(a.t.iloc[0]), t1=int(a.t.iloc[-1]) + 300, k=k, e=e, o=(a.o.values - e) * k / r0, f=((a.h.values if k > 0 else a.l.values) - e) * k / r0, a=((a.l.values if k > 0 else a.h.values) - e) * k / r0, x=(X[i, v] - e) * k / r0, bi=b * e / r0, tt=a.t.values, pair=p)); break
    return out
def terap(T, kn, pt):
    """kunci (b, k): setelah +b, SL ke +k mulai candle M5 berikutnya; pt: separuh diambil di +pt (limit). Urutan pesimis: kunci dicek sebelum target di candle yang sama."""
    R = []
    for x in T:
        r, sisa, L, t1 = 0.0, 1.0, None, x["t1"]; n = len(x["o"]); done = False
        for j in range(n):
            if L is not None and (x["o"][j] <= L or x["a"][j] <= L): r += sisa * min(L, x["o"][j]); sisa = 0; t1 = int(x["tt"][j]) + 300; break
            if pt and sisa == 1 and j > 0 and x["f"][j] >= pt: r += .5 * pt; sisa = .5
            if kn and L is None and x["f"][j] >= kn[0]: L = kn[1]
        R.append(dict(t0=x["t0"], t1=t1, r=float(r + sisa * x["x"] - x["bi"] * 1.0), w=1.0, strat="NO", pair=x["pair"], sw=0.0))
    return R
def tren(p, pt=None, be=False):
    d = K.d1(p); c = d.c; s = np.sign(sum(np.sign(c / c.shift(n) - 1) for n in (20, 60, 120))).shift(1).fillna(0).values; A = PT.atr(p).values; o, h, l, cl, ix = d.o.values, d.h.values, d.l.values, d.c.values, d.index; out = []; k = mati = 0
    def sel(q, i, jam): x["r"] += sisa * ((q - e) * k / r0) - bi; x["t1"] = PT.ts(ix[i]) + jam; x["sw"] = float((.06 if k > 0 else .01) * (ix[i] - ix[i0]).days / 365 * e / r0 * (.5 + sisa / 2)); out.append(x)
    for i in range(125, len(ix)):
        if k and s[i] != k: sel(o[i], i, 0); k = 0
        if mati and s[i] != mati: mati = 0
        if not k and s[i] and s[i] != mati and A[i] > 0: k, e, r0, i0, sisa = int(s[i]), o[i], 3 * A[i], i, 1.0; sp = e - k * r0; bi = K.biaya(p, e) * e / r0; x = dict(t0=PT.ts(ix[i]), r=0.0, w=1.0, strat="TR", pair=p)
        if k:
            if (l[i] <= sp if k > 0 else h[i] >= sp): sel(sp if (o[i] - sp) * k > 0 else o[i], i, 43200); mati = k; k = 0; continue
            if pt and sisa == 1 and (h[i] >= e + pt * r0 if k > 0 else l[i] <= e - pt * r0):
                x["r"] += .5 * pt; sisa = .5
                if be: sp = e
    return out
if __name__ == "__main__":
    N = noise1("NSXUSD"); AT = ["XAUUSD"] + K.IDX + K.KOM; O = {"NO": {}, "TR": {}}; s = lambda t: inti.nilai([dict(x, r=x["r"]) for x in t], 1.0, "2011-01-01", "2019-01-01"); print("IS 2011-18")
    for kn in (None, (.6, .2), (1.0, .3), (1.0, .5)):
        for pt in (None, 1.0, 2.0): O["NO"][(kn, pt)] = terap(N, kn, pt); n = s(O["NO"][(kn, pt)]); print("NO1", kn, pt, f"n/thn {n['n'] / 8:.0f} WR {n['wr']:.2f} PF {n['pf']:.2f} R/thn {n['rthn']:+.1f} DD {n['ddR']:.1f}")
    for pt, be in ((None, 0), (.5, 0), (.5, 1), (1, 0), (1, 1), (1.5, 0), (1.5, 1)): O["TR"][(pt, be)] = [y for p in AT for y in tren(p, pt, be)]; n = s(O["TR"][(pt, be)]); print("TR", pt, be, f"n/thn {n['n'] / 8:.0f} WR {n['wr']:.2f} PF {n['pf']:.2f} R/thn {n['rthn']:+.1f} DD {n['ddR']:.1f}")
    pickle.dump(O, open(K.EXT + "/g2_bahan.pkl", "wb"))
