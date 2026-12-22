"""Saringan IS (2020-2023) C1-C4 sesuai PRADAFTAR.md. OOS (2024-26) hanya dengan 'BUKA nama'. Argumen 1: folder data."""
import sys, json, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings("ignore")
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); sys.path[:0] = [REPO, f"{REPO}/riset"]
DATA = sys.argv[1]
import pit
pit._load(DATA)
BIAYA = 0.0020                                    # 0,10% komisi + 0,05% slip per sisi, bolak-balik
def d1():
    P = {k: {} for k in "ohlc"}; F = {}
    for f in sorted(os.listdir(f"{DATA}/klines")):
        c = f[:-5]; r = json.load(open(f"{DATA}/klines/{f}"))
        if len(r) < 24 * 45: continue
        a = np.array([x[:5] for x in r], float); ix = pd.to_datetime(a[:, 0], unit="s"); d = pd.DataFrame(a[:, 1:], ix, list("ohlc")).resample("1D").agg(dict(o="first", h="max", l="min", c="last"))
        for k in "ohlc": P[k][c] = d[k]
        p = f"{DATA}/funding/{c}.json"
        if os.path.exists(p):
            q = json.load(open(p))
            if q: q = np.array([x[:2] for x in q], float); F[c] = pd.Series(q[:, 1], pd.to_datetime(q[:, 0], unit="s")).resample("1D").sum()
    P = {k: pd.DataFrame(v) for k, v in P.items()}; P["f"] = pd.DataFrame(F).reindex(P["c"].index).reindex(columns=P["c"].columns)
    return P
P = d1(); O, H, L, C, FU = (P[k] for k in "ohlcf"); pc = C.shift(1)
tr = np.maximum(H - L, np.maximum((H - pc).abs(), (L - pc).abs())); ATR = tr.rolling(14).mean()
m0 = C.apply(lambda s: s.first_valid_index()); umur = pd.DataFrame({c: (C.index - m0[c]).days for c in C}, C.index)
U = pd.DataFrame(False, C.index, C.columns)
for m in sorted({d.strftime("%Y-%m") for d in C.index}):
    if m not in pit._SNAP: continue
    k = [c for c in pit.ranked(DATA, m)[:50] if c in C]; U.loc[U.index.strftime("%Y-%m") == m, k] = True
U &= FU.notna()                                   # punya futures
def buku(W, tahan):
    """W: bobot arah (+1/-1/0) ditentukan dari candle s.d. kemarin; masuk open H, keluar open H+tahan. r = R per posisi (3xATR)."""
    e = O; x = O.shift(-tahan); u = 3 * ATR.shift(1); fu = FU.fillna(0).rolling(tahan).sum().shift(-tahan + 1)
    r = W * (x - e) / u - (BIAYA * e / u) * W.abs() - W * fu * e / u
    r = r.where(W != 0); return r
def pilih(q, k, u): 
    q = q.where(u); a = q.rank(axis=1); n = q.notna().sum(axis=1); W = pd.DataFrame(0.0, q.index, q.columns)
    W[a <= k] = -1.0; W[a.gt(n - k, axis=0)] = 1.0; W[n < 3 * k] = 0; return W
u1 = U & (umur > 60); Hs = {}
hr = np.arange(len(C)) 
def tiap(W, n): return W.where(pd.Series(hr % n == 0, C.index), 0.0)
for n in (28, 14, 56): Hs[f"C1 momentum {n}"] = buku(tiap(pilih((C / C.shift(n)).shift(1), 5, u1), 7), 7)
for k in (5, 1, 3): Hs[f"C2 reversal k{k}"] = buku(-pilih((C / C.shift(1)).shift(1), k, u1), 1)
for n in (7, 3, 14): Hs[f"C3 funding {n}"] = buku(tiap(-pilih(FU.rolling(n).mean().shift(1), 5, u1), 7), 7)
for a in (365, 180, 540):
    y = U & (umur >= 30) & (umur <= a); y = y & (y.cumsum(axis=1) <= 10); W = tiap(-y.astype(float), 7); W["BTC"] = 0.0; r = buku(W, 7)
    # BTC long senilai sama (nosional) -> dikonversi ke R koin itu
    b = (O["BTC"].shift(-7) / O["BTC"] - 1 - BIAYA); hd = (W.abs() * (O / (3 * ATR.shift(1)))).mul(b, axis=0); r = r + hd.where(W != 0); Hs[f"C4 koin muda {a}"] = r
Hs["C1E ensembel 7-28"] = sum(buku(tiap(pilih((C / C.shift(n)).shift(1), 5, u1), 7), 7).fillna(0) for n in (7, 14, 21, 28)) / 4
Hs["C5 MAX 28"] = buku(tiap(-pilih((C / C.shift(1)).rolling(28).max().shift(1), 5, u1), 7), 7)
def stat(r, a, b):
    d = r.sum(axis=1)[(r.index >= a) & (r.index < b)]; w = d.resample("W").sum(); x = r[(r.index >= a) & (r.index < b)].stack(); x = x[x != 0].dropna()
    return dict(sh=w.mean() / w.std() * 52 ** .5, Rthn=d.sum() / (len(d) / 365.25), n=len(x), avg=x.mean(), wr=(x > 0).mean(), thn={int(y): round(float(v), 1) for y, v in d.groupby(d.index.year).sum().items()})
pd.to_pickle(Hs, f"{DATA}/hip_crypto.pkl"); buka = sys.argv[3:] if sys.argv[2:3] == ["BUKA"] else []
for k, r in Hs.items():
    s = stat(r, "2020-01-01", "2024-01-01"); lol = s["sh"] >= .8 and all(s["thn"].get(y, -1) > 0 for y in (2021, 2022, 2023))
    print(f"{k:<18} Sharpe IS {s['sh']:+.2f} R/thn {s['Rthn']:+7.1f} n {s['n']:5d} avg {s['avg']:+.3f} WR {s['wr']:.0%} {s['thn']} {'<== LOLOS' if lol else ''}")
    if k in buka: print("    OOS", stat(r, "2024-01-01", "2027-01-01"))
