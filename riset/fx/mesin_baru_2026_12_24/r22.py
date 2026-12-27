"""R22 selisih kinerja saham antarnegara -> mata uang (periksa K6 di 2006-2010 & pasangan baru). Aturan: PRADAFTAR_R22.md. python r22.py [cek | --uji VARIAN]"""
import sys, subprocess; from alat import *; from r11 import pf
IX = dict(USD="GSPC", EUR="GDAXI", GBP="FTSE", JPY="N225", AUD="AXJO", CAD="GSPTSE", CHF="SSMI", NZD="NZ50"); S = f"{FXD}/saham"; os.makedirs(S, exist_ok=True)
def muat(c):
    f = f"{S}/{IX[c]}.json"
    if not os.path.exists(f): subprocess.run(["curl", "-sL", "-m", "60", "-A", "Mozilla/5.0", f"https://query1.finance.yahoo.com/v8/finance/chart/%5E{IX[c]}?period1=1041379200&period2=1798243200&interval=1d", "-o", f], check=True)
    r = json.load(open(f))["chart"]["result"][0]; tz = r["meta"]["exchangeTimezoneName"]; t = pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert(tz).tz_localize(None).normalize()
    s = pd.Series(r["indicators"]["quote"][0]["close"], t, dtype=float).dropna(); return s[~s.index.duplicated(keep="last")].sort_index()
C = {c: muat(c) for c in IX}; SEN = pd.date_range("2005-01-03", "2026-11-09", freq="W-MON")
def kembali(c, n):
    s = C[c]; o = []
    for d in SEN:
        i, j = s.index.searchsorted(d - pd.DateOffset(months=n), side="right") - 1, s.index.searchsorted(d - pd.Timedelta(days=1), side="right") - 1
        o.append(np.nan if i < 0 or (d - s.index[j]).days > 10 or (d - pd.DateOffset(months=n) - s.index[i]).days > 10 else s.iloc[j] / s.iloc[i] - 1)
    return np.array(o)
def arah(b, s):                                                                                          # beli b jual s -> (pasangan, arah)
    return (b + s, 1) if b + s in SEMUA else (s + b, -1)
def dagang(kel, n, a, b):
    M = {c: kembali(c, n) for c in MU}; T = []
    for k, w in enumerate(SEN):
        t0 = int(w.timestamp()) + 3600
        if not a <= t0 < b: continue
        if kel == "C":
            x = sorted((c for c in MU if np.isfinite(M[c][k])), key=lambda c: -M[c][k])
            if len(x) < 8: continue
            L = [arah(x[0], x[7]), arah(x[1], x[6]), arah(x[0], x[6]), arah(x[1], x[7])]
        else: L = [arah(*((c, "USD") if M[c][k] > M["USD"][k] else ("USD", c))) for c in (("EUR", "GBP", "JPY", "AUD") if kel == "A" else [c for c in MU if c != "USD"]) if np.isfinite(M[c][k] - M["USD"][k])]
        for p, d in L:
            q = trade(P(p), t0, d, 3 * P(p).D.atr0.get(t0 // HARI, np.nan), t0 + 7 * HARI)
            if q: T.append(dict(q, s="R22"))
    return T
VAR = {f"{k} {n}bln": (k, n) for k in "ABC" for n in (12, 6, 3)}
if __name__ == "__main__":
    if "cek" in sys.argv: print({c: (str(s.index[0].date()), str(s.index[-1].date()), len(s), int(s.index.to_series().diff().dt.days.max())) for c, s in C.items()}); print({c: round(float(s.pct_change().abs().max()), 3) for c, s in C.items()}); sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH); lapor(nm, T); f = lambda x, y: ring(T, TS(x), TS(y))["S"]
        print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} · {len(T) / 11:.0f}/thn · 2006-10 {f('2006-01-01', '2011-01-01'):+.2f} · 2011-16 {f('2011-01-01', '2017-01-01'):+.2f} · tanpa 2008 {ring([y for y in T if not TS('2008-01-01') <= y['t0'] < TS('2009-01-01')], *PILIH)['S']:+.2f}")
