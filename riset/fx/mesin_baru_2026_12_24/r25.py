"""R25 harga komoditas -> mata uang pengekspor, mingguan. Aturan: PRADAFTAR_R25.md. python r25.py [cek | --uji VARIAN]"""
import sys, subprocess; from alat import *; from r11 import pf
S = f"{FXD}/komoditas"; os.makedirs(S, exist_ok=True); SEN = pd.date_range("2005-01-03", "2026-11-09", freq="W-MON")
KER = dict(AUD=("HG", "GC"), NZD=("ZW", "ZC", "ZS"), CAD=("DCOILWTICO", "DHHNGSP"))
def yahoo(k):
    f = f"{S}/{k}=F.json"
    if not os.path.exists(f): subprocess.run(["curl", "-sL", "-m", "60", "-A", "Mozilla/5.0", f"https://query1.finance.yahoo.com/v8/finance/chart/{k}=F?period1=1041379200&period2=1798243200&interval=1d", "-o", f], check=True)
    r = json.load(open(f))["chart"]["result"][0]; t = pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York").tz_localize(None).normalize()
    return pd.Series(r["indicators"]["quote"][0]["close"], t, dtype=float)
def fred(k):
    f = f"{S}/{k}.csv"
    if not os.path.exists(f): subprocess.run(["curl", "-sL", "-m", "60", "--retry", "3", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={k}", "-o", f], check=True)
    x = pd.read_csv(f, na_values="."); s = pd.Series(pd.to_numeric(x.iloc[:, 1], errors="coerce").values, pd.to_datetime(x.iloc[:, 0])); return s[s.index >= "2003-01-01"]
def gerak(k):
    """return log harian, sambungan kontrak hasil bumi dibuang"""
    s = (yahoo if len(k) == 2 else fred)(k).dropna(); s = s[~s.index.duplicated(keep="last")].sort_index(); s = s.clip(lower=10) if k == "DCOILWTICO" else s; g = np.log(s).diff().dropna()
    if k[0] == "Z": m = g.index.to_period("M"); q = g.index.day >= 15; g[q & ~pd.Series(m.where(q)).duplicated().values] = 0.; g = g.clip(-.07, .07)
    return g
G = {k: gerak(k) for v in KER.values() for k in v}
def m(k, n, telat=0):
    g = G[k]; cs = g.cumsum(); sd = g.rolling(250, min_periods=200).std(); o = []
    for d in SEN - pd.Timedelta(days=telat):
        j, i = g.index.searchsorted(d) - 1, g.index.searchsorted(d - pd.Timedelta(weeks=n)) - 1                        # tutup terakhir sebelum Senin d
        o.append(np.nan if i < 0 or (d - g.index[j]).days > 10 else (cs.iloc[j] - cs.iloc[i]) / (sd.iloc[j] * (5 * n) ** .5))
    return np.array(o)
def dagang(kel, n, a, b, telat=0):
    K = {c: np.mean([m(k, n, telat) for k in v], 0) for c, v in KER.items()}; K["DUNIA"] = np.mean([K[c] for c in KER], 0); T = []
    if kel == "A": L = [(p, K[c], 1 if p[:3] == c else -1) for p, c in (("AUDUSD", "AUD"), ("NZDUSD", "NZD"), ("USDCAD", "CAD"), ("AUDJPY", "AUD"), ("NZDJPY", "NZD"), ("CADJPY", "CAD"))]
    elif kel == "B": L = [(p, K["DUNIA"], 1 if p[:3] in KER else -1) for p in ("AUDJPY", "NZDJPY", "CADJPY", "EURAUD", "EURNZD", "EURCAD", "AUDCHF")]
    else: L = [(p, K[p[:3]] - K[p[3:]], 1) for p in ("AUDNZD", "AUDCAD")]
    for i, w in enumerate(SEN):
        t0 = int(w.timestamp()) + 3600
        if not a <= t0 < b: continue
        for p, x, s in L:
            if not np.isfinite(x[i]) or x[i] == 0: continue
            q = trade(P(p), t0, int(np.sign(x[i])) * s, 3 * P(p).D.atr0.get(t0 // HARI, np.nan), t0 + 7 * HARI)
            if q: T.append(dict(q, s="R25"))
    return T
VAR = {f"{k} {n}mgg": (k, n) for k in "ABC" for n in (13, 4, 26)}
if __name__ == "__main__":
    if "cek" in sys.argv:
        for k, g in G.items(): print(k, g.index[0].date(), g.index[-1].date(), len(g), "maks |g|", round(g.abs().max(), 3), "nol", int((g == 0).sum()), "| m13 terisi", int(np.isfinite(m(k, 13)).sum()), "/", len(SEN), "m13>0", round(float(np.nanmean(m(k, 13) > 0)), 2))
        sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH); lapor(nm, T); f = lambda x, y: ring(T, TS(x), TS(y))["S"]
        print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / 11:.0f}/thn · telat 7 hari {ring(dagang(*v, *PILIH, telat=7), *PILIH)['S']:+.2f} · tanpa 2008 {ring([y for y in T if not TS('2008-01-01') <= y['t0'] < TS('2009-01-01')], *PILIH)['S']:+.2f}")
