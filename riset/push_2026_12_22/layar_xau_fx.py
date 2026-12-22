"""Saringan IS (2010-2018) hipotesis G1-G7 & F1-F7 sesuai PRADAFTAR.md. OOS hanya dihitung dengan argumen 'BUKA nama'."""
import sys, os, io, glob, zipfile, re, json, numpy as np, pandas as pd
EXT = os.environ.get("EXT", "/home/claude/ext"); FX = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD"]
PIP = dict(EURUSD=1.0, GBPUSD=1.2, USDJPY=1.2, AUDUSD=1.1, NZDUSD=1.6, USDCAD=1.8, USDCHF=1.5)
USDB = {p: (1 if p.startswith("USD") else -1) for p in FX}      # +1 bila pair naik = USD menguat
bia = lambda p: 0.40 if p == "XAUUSD" else PIP[p] * (0.01 if p == "USDJPY" else 0.0001)
SL = 48                                                       # slot 30 menit per hari UTC


def muat(p):
    """matriks hari x 48: O[d,s] = open slot, juga high/low/close harian & ATR14 H-1."""
    z = np.load(f"{EXT}/m5/{p}.npz"); t = z["t"]; s = t // 1800; u, i = np.unique(s, return_index=True)
    c = np.append(z["c"][i[1:] - 1], z["c"][-1]); hi = np.maximum.reduceat(z["h"], i); lo = np.minimum.reduceat(z["l"], i)
    d0 = u[0] // 48; nd = u[-1] // 48 - d0 + 1
    M = {k: np.full((nd, 48), np.nan) for k in "ohlc"}
    for k, v in zip("ohlc", (z["o"][i], hi, lo, c)): M[k][u // 48 - d0, u % 48] = v
    days = pd.to_datetime((np.arange(nd) + d0) * 86400, unit="s")
    F = {k: pd.DataFrame(v, index=days) for k, v in M.items()}
    ok = (days.dayofweek < 5) & F["o"].iloc[:, :32].notna().sum(axis=1).ge(28).values & F["o"][0].notna().values
    F = {k: v[ok] for k, v in F.items()}
    H, L, C = F["h"].max(axis=1), F["l"].min(axis=1), F["c"].ffill(axis=1).iloc[:, -1]
    pc = C.shift(1); tr = pd.concat([H - L, (H - pc).abs(), (L - pc).abs()], axis=1).max(axis=1)
    F["atr"] = tr.rolling(14).mean().shift(1); F["O"] = F["o"].ffill(axis=1)
    F["p16"] = F["c"].iloc[:, :32].ffill(axis=1).iloc[:, -1]          # harga tutup 23:00 WIB
    return F


def fred(s):
    d = pd.read_csv(f"{EXT}/fred_{s}.csv", na_values="."); d.columns = ["d", "v"]; return pd.Series(d.v.values, pd.to_datetime(d.d)).dropna()
def vix(f="vix"):
    d = pd.read_csv(f"{EXT}/{f}.csv"); return pd.Series(d.iloc[:, -1].values, pd.to_datetime(d.iloc[:, 0], format="%m/%d/%Y")).dropna()
def terbit(s, idx, lag):
    """nilai terakhir bertanggal <= hari dagang idx - lag hari kerja."""
    return pd.Series(s.reindex(idx - pd.tseries.offsets.BDay(lag), method="ffill").values, idx)


COTN = dict(XAUUSD="GOLD - COMMODITY EXCHANGE", EURUSD="EURO FX - CHICAGO", GBPUSD="BRITISH POUND", USDJPY="JAPANESE YEN", AUDUSD="AUSTRALIAN DOLLAR",
            USDCAD="CANADIAN DOLLAR", USDCHF="SWISS FRANC", NZDUSD="NEW ZEALAND DOLLAR|NZ DOLLAR")
def cot():
    p = f"{EXT}/cot.pkl"
    if os.path.exists(p): return pd.read_pickle(p)
    L = []
    for f in sorted(glob.glob(f"{EXT}/cot20*.zip")):
        z = zipfile.ZipFile(f); d = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), low_memory=False); d.columns = [c.strip() for c in d.columns]
        nm = d.columns[0]; dt = [c for c in d.columns if "YYYY-MM-DD" in c][0]
        g = lambda k: [c for c in d.columns if k in c][0]
        L.append(pd.DataFrame(dict(n=d[nm].str.strip(), d=pd.to_datetime(d[dt]), oi=d[g("Open Interest (All)")],
                 net=d[g("Noncommercial Positions-Long (All)")] - d[g("Noncommercial Positions-Short (All)")])))
    D = pd.concat(L); out = {}
    for p_, k in COTN.items():
        x = D[D.n.str.contains(k) & ~D.n.str.contains("MICRO|MINI|XRATE|/", regex=True)]
        x = x.sort_values("oi").drop_duplicates("d", keep="last").set_index("d").sort_index(); out[p_] = x.net / x.oi
    pd.to_pickle(out, p); return out
def cot_sig(p, idx, w):
    s = np.sign(cot()[p].diff(w)); s.index = s.index + pd.Timedelta(days=6)     # Selasa -> Senin berikutnya
    s = pd.Series(s.reindex(idx, method="ffill").values, idx); return s if p == "XAUUSD" or not p.startswith("USD") else -s


def arah(F, p, sig, a=0, k=1.0):
    """sig +1/-1/0 per hari; masuk open slot a, keluar 16:00 UTC; tanpa SL. r dalam kxATR."""
    s = sig.reindex(F["atr"].index).fillna(0); e = F["O"][a]; u = k * F["atr"]
    r = (s * (F["p16"] - e) - bia(p) * s.abs()) / u; return r.where(s != 0, 0.0).fillna(0.0)


def noise(F, p, w, k=0.5):
    """G1/F2: cek tiap 30 menit slot 2..30; posisi sampai harga kembali ke dalam batas / 16:00. Bisa masuk ulang."""
    O = F["O"].iloc[:, :33].copy(); O[32] = F["p16"]; o0 = O[0]; mv = (O.div(o0, axis=0) - 1).abs(); sg = mv.rolling(14).mean().shift(1) * w
    P = O.values; U = (sg.add(1)).mul(o0, axis=0).values; D = (1 - sg).mul(o0, axis=0).values; A = F["atr"].values * k; b = bia(p)
    r = np.zeros(len(P)); n = 0; R = []
    for d in range(len(P)):
        if not np.isfinite(A[d]) or not np.isfinite(U[d, 2:31]).all(): continue
        pos = 0; e = 0.0
        for s in range(2, 33):
            x = P[d, s]
            if pos and (s == 32 or (pos > 0 and x < U[d, s]) or (pos < 0 and x > D[d, s])):
                q = (pos * (x - e) - b) / A[d]; r[d] += q; R.append(q); pos = 0
            if not pos and s < 31: 
                pos = 1 if x > U[d, s] else -1 if x < D[d, s] else 0; e = x
    return pd.Series(r, F["atr"].index)


def stat(r, a, b):
    x = r[(r.index >= a) & (r.index < b)]
    if len(x) < 50 or x.std() == 0: return dict(sh=np.nan, sum=0, n=0, pf=np.nan)
    return dict(sh=x.mean() / x.std() * np.sqrt(252), sum=x.sum(), n=int((x != 0).sum()), pf=x[x > 0].sum() / max(-x[x < 0].sum(), 1e-9))


def hipotesis():
    G = muat("XAUUSD"); X = {p: muat(p) for p in FX}; ix = G["atr"].index; H = {}
    for w in (1.0, .75, 1.25): H[f"G1 noise {w}"] = noise(G, "XAUUSD", w)
    if os.path.exists(f"{EXT}/m5/XAGUSD.npz"):
        S = muat("XAGUSD"); f = lambda F: F["O"][14] / F["O"][0] - 1
        z = lambda s: s / s.rolling(60).std().shift(1); d = (z(f(S)).reindex(ix) - z(f(G)))
        for th in (1.0, .5, 1.5): H[f"G2 perak lead {th}"] = arah(G, "XAUUSD", np.sign(d).where(d.abs() > th, 0), 14, .5)
    for n in (5, 3, 10): H[f"G3 real-yield {n}"] = arah(G, "XAUUSD", -np.sign(terbit(fred("DFII10").diff(n), ix, 2)))
    v = vix(); dv = v.diff(); zz = dv / dv.rolling(60).std().shift(1)
    for th in (1.0, .5, 1.5): H[f"G4 vix {th}"] = arah(G, "XAUUSD", (terbit(zz, ix, 1) > th).astype(float))
    for w in (4, 1, 13): H[f"G5 cot {w}"] = arah(G, "XAUUSD", cot_sig("XAUUSD", ix, w))
    usd = pd.concat([USDB[p] * (F["O"][14] / F["O"][0] - 1) / (F["O"][14] / F["O"][0] - 1).rolling(60).std().shift(1) for p, F in X.items()], axis=1).mean(axis=1).reindex(ix)
    g7 = G["O"][14] / G["O"][0] - 1; g7 = g7 / g7.rolling(60).std().shift(1); beta = -(g7 * usd).rolling(120).mean().shift(1) / (usd ** 2).rolling(120).mean().shift(1)
    res = g7 + beta * usd; res = res / res.rolling(60).std().shift(1)
    for th in (1.0, .5, 1.5): H[f"G6 usd residu {th}"] = arah(G, "XAUUSD", -np.sign(res).where(res.abs() > th, 0), 14, .5)
    fd = sorted({m for f in glob.glob(f"{EXT}/fomc_*.htm") for m in re.findall(r"monetary(2\d{7})a", open(f, errors="ignore").read())})
    fs = pd.Series(0.0, ix); 
    for m in fd:
        t = pd.Timestamp(m)
        for q in (t, t - pd.tseries.offsets.BDay(1)):
            if q in fs.index: fs[q] = 1
    H["G7 fomc (2015+)"] = arah(G, "XAUUSD", fs)
    jx = X["EURUSD"]["atr"].index; rata = lambda D: pd.concat(D, axis=1).reindex(jx).fillna(0).mean(axis=1)
    for n in (5, 3, 10):
        s = np.sign(terbit(fred("DGS2").diff(n), jx, 2)); H[f"F1 yield {n}"] = rata([arah(X[p], p, s * USDB[p]) for p in FX])
    for w in (1.0, .75, 1.25): H[f"F2 noise {w}"] = rata([noise(X[p], p, w) for p in FX])
    C = pd.concat({p: np.log(X[p]["p16"]) * -USDB[p] for p in FX}, axis=1).reindex(jx); vol = C.diff().rolling(60).std().shift(1)
    def lintas(n, k, tanda):
        q = (C.diff(n) / vol).shift(1); rk = q.rank(axis=1); s = pd.DataFrame(0.0, q.index, FX); s[rk <= k] = -tanda; s[rk > 7 - k] = tanda
        return rata([arah(X[p], p, s[p] * -USDB[p]) * 7 / (2 * k) for p in FX])
    for k in (2, 1, 3): H[f"F3 balik lintas 1h k{k}"] = lintas(1, k, -1)
    for n in (20, 10, 60): H[f"F4 mom lintas {n}"] = lintas(n, 2, 1)
    for w in (4, 1, 13): H[f"F5 cot {w}"] = rata([arah(X[p], p, cot_sig(p, X[p]["atr"].index, w)) for p in FX])
    RO = dict(AUDUSD=-1, NZDUSD=-1, USDCAD=1, USDJPY=-1, USDCHF=-1)
    for th in (1.0, .5, 1.5): s = (terbit(zz, jx, 1) > th).astype(float); H[f"F6 vix {th}"] = rata([arah(X[p], p, s * RO[p]) for p in RO])
    for th in (1.0, .5, 1.5):
        L = []
        for p in FX:
            g = X[p]["O"][14] / X[p]["O"][0] - 1; g = g / g.rolling(60).std().shift(1); L.append(arah(X[p], p, -np.sign(g).where(g.abs() > th, 0), 14, .5))
        H[f"F7 balik asia {th}"] = rata(L)
    return H


if __name__ == "__main__":
    H = hipotesis(); pd.to_pickle(H, f"{EXT}/hipotesis.pkl"); buka = sys.argv[2:] if sys.argv[1:2] == ["BUKA"] else []
    print(f"{'hipotesis':<24} IS Sharpe | 2010-14 | 2015-18 | PF IS | n IS | biaya-0 Sharpe tidak dicetak")
    for k, r in H.items():
        a, b, c = stat(r, "2010-01-01", "2019-01-01"), stat(r, "2010-01-01", "2015-01-01"), stat(r, "2015-01-01", "2019-01-01")
        lol = a["sh"] >= .7 and b["sum"] > 0 and c["sum"] > 0
        print(f"{k:<24} {a['sh']:+6.2f} | {b['sh']:+6.2f} | {c['sh']:+6.2f} | {a['pf']:.2f} | {a['n']} {'<== LOLOS' if lol else ''}")
        if k in buka: o = stat(r, "2019-01-01", "2027-01-01"); print("     OOS", {x: round(float(y), 2) for x, y in o.items()})
