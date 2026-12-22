"""Putaran 3 (PRADAFTAR_3_BONGKAR.md): sleeve multi-hari & indeks. IS 2010-2018; OOS hanya dengan argumen BUKA."""
import sys, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings("ignore"); EXT = os.environ.get("EXT", "/home/claude/ext")
FX7 = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD"]; CR = ["EURJPY", "GBPJPY", "EURGBP", "AUDJPY", "EURCHF"]
IDX = ["SPXUSD", "NSXUSD", "GRXEUR", "UKXGBP", "FRXEUR", "JPXJPY", "HKXHKD", "AUXAUD"]; KOM = ["WTIUSD", "BCOUSD", "XAGUSD"]
PIP = dict(EURUSD=1.0, GBPUSD=1.2, USDJPY=1.2, AUDUSD=1.1, NZDUSD=1.6, USDCAD=1.8, USDCHF=1.5, **{c: 2.5 for c in CR})
BP = dict(SPXUSD=1.5, NSXUSD=1.5, GRXEUR=2.5, UKXGBP=2.5, FRXEUR=2.5, JPXJPY=5, HKXHKD=5, AUXAUD=5, WTIUSD=6, BCOUSD=6, XAGUSD=12)
CCY = dict(EUR="EZ", GBP="GB", JPY="JP", AUD="AU", CAD="CA", CHF="CH", NZD="NZ", USD="US")
def biaya(p, px): return 0.40 / px if p == "XAUUSD" else BP[p] / 1e4 if p in BP else PIP[p] * (0.01 if p.endswith("JPY") else 1e-4) / px
_c = {}
def d1(p):
    """D1 UTC: o = open 00:00 (07:00 WIB), c = harga terakhir hari itu. Minggu malam digabung ke Senin."""
    if p in _c: return _c[p]
    z = np.load(f"{EXT}/m5/{p}.npz"); t = z["t"]; d = t // 86400; wd = (d + 3) % 7; d = np.where(wd == 6, d + 1, d); d = np.where(wd == 5, -1, d); k = d >= 0
    f = pd.DataFrame(dict(d=d[k], t=t[k], o=z["o"][k], h=z["h"][k], l=z["l"][k], c=z["c"][k])); g = f.groupby("d")
    r = pd.DataFrame(dict(o0=g.o.first(), h=g.h.max(), l=g.l.min(), c=g.c.last(), n=g.o.size())); m = f[f.t % 86400 // 3600 < 20]; m = m[m.t // 86400 == m.d]
    r["o"] = m.groupby("d").o.first(); r["o"] = r.o.fillna(r.o0); r = r[r.n >= 24]; r.index = pd.to_datetime(r.index * 86400, unit="s"); _c[p] = r; return r
_r = {}
def bunga(ccy):
    if ccy not in _r:
        s = pd.read_csv(f"{EXT}/fred_IR3TIB01{CCY[ccy]}M156N.csv", na_values="."); _r[ccy] = pd.Series(s.iloc[:, 1].values, pd.to_datetime(s.iloc[:, 0])).dropna()
    return _r[ccy]
def swap(p, idx, pos, mode):
    """biaya menginap per hari kalender (fraksi), positif = biaya."""
    if p == "XAUUSD" or p in IDX: return pd.Series(np.where(pos > 0, .06, .01) / 365 if mode else 0.0, idx) * pos.abs()
    if p in KOM: return pos.abs() * .04 / 365
    b, q = p[:3], p[3:]; di = (bunga(b).shift(2).reindex(idx, method="ffill") - bunga(q).shift(2).reindex(idx, method="ffill")) / 100
    return -(pos * di - pos.abs() * .015) / 365
def buku(p, pos, mode=0):
    """pos[t] ditentukan dari data s.d. tutup t-1, dipegang open t -> open t+1. Return harian bersih (fraksi, sebelum vol-target)."""
    d = d1(p); pos = pos.reindex(d.index).fillna(0.0); nx = d.o.shift(-1); r = pos * (nx / d.o - 1); r = r - pos.diff().abs().fillna(pos.abs()) * biaya(p, d.o) / 2
    hari = pd.Series(d.index, d.index).diff().shift(-1).dt.days.clip(upper=4).fillna(1); return (r - swap(p, d.index, pos, mode) * hari).fillna(0.0)
def vt(p):                                                              # skala vol 10%/thn, vol 60 hari, dari kemarin
    d = d1(p); v = np.log(d.c).diff().rolling(60).std() * 252 ** .5; return (0.10 / v).shift(1).clip(upper=5)
def tren(p):
    c = d1(p).c; return ((np.sign(c / c.shift(20) - 1) + np.sign(c / c.shift(60) - 1) + np.sign(c / c.shift(120) - 1)) / 3).shift(1) * vt(p)
def rsi(c, n):
    x = c.diff(); u = x.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean(); w = (-x.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean(); return 100 - 100 / (1 + u / w)
def dip(p, cermin):
    c = d1(p).c; m2, m5, r2 = c.rolling(200).mean(), c.rolling(5).mean(), rsi(c, 2); s = np.zeros(len(c)); k = 0; n = 0
    for i in range(200, len(c)):
        if k and ((k > 0 and c.iloc[i] > m5.iloc[i]) or (k < 0 and c.iloc[i] < m5.iloc[i]) or n >= 10): k = 0
        if not k:
            if c.iloc[i] > m2.iloc[i] and r2.iloc[i] < 10: k, n = 1, 0
            elif cermin and c.iloc[i] < m2.iloc[i] and r2.iloc[i] > 90: k, n = -1, 0
        n += 1; s[i] = k
    return pd.Series(s, c.index).shift(1) * vt(p)
def rata(L): x = pd.concat(L, axis=1, sort=True); return x.fillna(0).sum(axis=1) / x.notna().sum(axis=1).clip(lower=1)
def ab(p):
    ix = d1(p).index; m = ix.to_period("M"); g = pd.Series(np.arange(len(ix)), ix); s = pd.Series(0.0, ix); r1 = g.groupby(m).rank(); r2 = g.groupby(m).rank(ascending=False); s[(r1 <= 3)] = 1
    # hari dagang terakhir ditentukan dari kalender (Senin-Jumat), bukan dari data masa depan
    be = pd.Series(ix + pd.offsets.BDay(1), ix).dt.month != pd.Series(ix.month, ix); s[be.values] = 1; return s * vt(p)
def noise_idx(p):
    z = np.load(f"{EXT}/m5/{p}.npz"); ny = pd.to_datetime(z["t"], unit="s", utc=True).tz_convert("America/New_York"); mn = ny.hour * 60 + ny.minute; k = (mn >= 570) & (mn < 960) & (ny.dayofweek < 5)
    f = pd.DataFrame(dict(d=ny.tz_localize(None).normalize()[k], s=((mn - 570) // 30)[k], o=z["o"][k], c=z["c"][k])); O = f.groupby(["d", "s"]).o.first().unstack(); C = f.groupby(["d", "s"]).c.last().unstack()
    O = O[O.notna().sum(axis=1) == 13]; C = C.reindex(O.index); P = O.copy(); P[13] = C[12]; pc = C[12].shift(1); sg = (P.div(O[0], axis=0) - 1).abs().rolling(14).mean().shift(1)
    hi = np.maximum(O[0], pc); lo = np.minimum(O[0], pc); U = sg.add(1).mul(hi, axis=0).values; D = (1 - sg).mul(lo, axis=0).values; X = P.values; r = np.zeros(len(P)); b = BP[p] / 1e4
    for i in range(15, len(P)):
        k = 0; e = 0
        for s in range(1, 14):
            x = X[i, s]
            if k and (s == 13 or (k > 0 and x < U[i, s]) or (k < 0 and x > D[i, s])): r[i] += k * (x / e - 1) - b; k = 0
            if not k and s < 13: k = 1 if x > U[i, s] else -1 if x < D[i, s] else 0; e = x
    r = pd.Series(r, O.index); v = np.log(C[12]).diff().rolling(60).std().shift(1) * 252 ** .5; return r * (0.10 / v).clip(upper=5)
def carry():
    ix = d1("EURUSD").index; T = pd.DataFrame({c: bunga(c).shift(2).reindex(ix, method="ffill") for c in CCY}); T = T[T.index.is_month_start | True]; rk = T.drop(columns="USD").rank(axis=1)
    m = pd.Series(ix.to_period("M"), ix); aw = m != m.shift(1); rk = rk.where(aw).ffill(); L = []
    for p in FX7:
        c = p[:3] if p[:3] != "USD" else p[3:]; s = np.sign((rk[c] >= 5).astype(float) - (rk[c] <= 3).astype(float)) * (1 if p[3:] == "USD" else -1); L.append(buku(p, s * vt(p)))
    return rata(L)
def semua(mode=0):
    ada = lambda L: [p for p in L if os.path.exists(f"{EXT}/m5/{p}.npz")]; H = {}
    H["B1x tren XAU"] = buku("XAUUSD", tren("XAUUSD"), mode); H["B1i tren indeks"] = rata([buku(p, tren(p), mode) for p in ada(IDX)])
    H["B1f tren FX"] = rata([buku(p, tren(p)) for p in ada(FX7 + CR)]); H["B1c tren minyak+perak"] = rata([buku(p, tren(p)) for p in ada(KOM)])
    H["B2x dip XAU"] = buku("XAUUSD", dip("XAUUSD", 1), mode); H["B2i dip indeks"] = rata([buku(p, dip(p, 0), mode) for p in ada(IDX)])
    H["B3 carry FX"] = carry(); H["B4 noise indeks AS"] = rata([noise_idx(p) for p in ("SPXUSD", "NSXUSD")]); H["B5 akhir bulan indeks"] = rata([buku(p, ab(p), mode) for p in ada(IDX)])
    return H
def st(r, a, b): x = r[(r.index >= a) & (r.index < b)]; return x.mean() / x.std() * 252 ** .5 if x.std() > 0 else np.nan
if __name__ == "__main__":
    A, S = semua(0), semua(1); L = []; print(f"{'sleeve':<24} IS | 2010-14 | 2015-18 | IS dgn swap")
    for k in A:
        a = [st(A[k], *w) for w in (("2010", "2019"), ("2010", "2015"), ("2015", "2019"))]; ok = bool(a[0] >= .6 and a[1] > 0 and a[2] > 0); L += [k] * ok
        print(f"{k:<24} {a[0]:+.2f} | {a[1]:+.2f} | {a[2]:+.2f} | {st(S[k], '2010', '2019'):+.2f} {'<== LOLOS' if ok else ''}")
    pd.to_pickle((A, S, L), f"{EXT}/bongkar.pkl")
    if "BUKA" in sys.argv:
        for k in L: th = A[k][A[k].index >= "2019"]; print("OOS", k, f"{st(A[k], '2019', '2027'):+.2f} | swap {st(S[k], '2019', '2027'):+.2f}", {y: round(v * 100, 1) for y, v in th.groupby(th.index.year).sum().items()})
