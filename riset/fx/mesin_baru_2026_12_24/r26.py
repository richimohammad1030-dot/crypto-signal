"""R26 kemiringan kurva suku bunga (10 thn - 3 bln, OECD bulanan) -> mata uang. Aturan: PRADAFTAR_R26.md. python r26.py [cek | --uji VARIAN]"""
import sys, subprocess; from alat import *; from r11 import pf
S = f"{FXD}/sumber/oecd"; os.makedirs(S, exist_ok=True); SEN = pd.date_range("2005-01-03", "2026-11-09", freq="W-MON"); NEG = dict(USD="US", EUR="DE", GBP="GB", JPY="JP", CAD="CA", CHF="CH", AUD="AU", NZD="NZ")
def fred(k):
    f = f"{S}/{k}.csv"; id_ = k.replace("_", "") + "M156N"
    if not os.path.exists(f): subprocess.run(["curl", "-sL", "-m", "60", "--retry", "3", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={id_}", "-o", f], check=True)
    x = pd.read_csv(f, na_values="."); return pd.Series(pd.to_numeric(x.iloc[:, 1], errors="coerce").values, pd.to_datetime(x.iloc[:, 0]).dt.to_period("M"))
M = pd.DataFrame({c: fred(f"IRLTLT01_{n}") - fred(f"IR3TIB01_{n}") for c, n in NEG.items()}).loc["2002-04":"2026-11"]           # kemiringan per bulan
BLN = [(w - pd.Timedelta(days=19)).to_period("M") - 1 for w in SEN]                                                              # Senin >= tgl 20 bulan M+1 -> bulan M
def skor(kel, n):
    if kel == "A": X = -(M if n == 0 else M - M.rolling(n).mean())
    else: X = -(M - M.shift(n))
    if kel == "C": X = X.sub(X["USD"], axis=0)
    return X.reindex(BLN).values
def arah(b, s): return (b + s, 1) if b + s in SEMUA else (s + b, -1)
def dagang(kel, n, a, b):
    X = skor(kel, n); C = list(M.columns); T = []
    for i, w in enumerate(SEN):
        t0 = int(w.timestamp()) + 3600
        if not a <= t0 < b: continue
        x = dict(zip(C, X[i]))
        if kel == "C": L = [arah(*((c, "USD") if x[c] > 0 else ("USD", c))) for c in C if c != "USD" and np.isfinite(x[c]) and abs(x[c]) > 1e-9]
        else:
            u = sorted((c for c in C if np.isfinite(x[c])), key=lambda c: -x[c])
            if len(u) < 8: continue
            L = [arah(u[0], u[7]), arah(u[1], u[6]), arah(u[0], u[6]), arah(u[1], u[7])]
        for p, d in L:
            q = trade(P(p), t0, d, 3 * P(p).D.atr0.get(t0 // HARI, np.nan), t0 + 7 * HARI)
            if q: T.append(dict(q, s="R26"))
    return T
VAR = {"A tingkat": ("A", 0), "A -rata12": ("A", 12), "A -rata24": ("A", 24), **{f"{k} {n}bln": (k, n) for k in "BC" for n in (3, 1, 6)}}
if __name__ == "__main__":
    if "cek" in sys.argv: print(M.loc[["2004-01", "2007-06", "2012-06", "2016-12"]].round(2).to_string()); print("bolong 2004-26", M.loc["2004":].isna().sum().to_dict()); print([(str(w.date()), str(b)) for w, b in list(zip(SEN, BLN))[:6]]); sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH); lapor(nm, T); f = lambda x, y: ring(T, TS(x), TS(y))["S"]
        print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / 11:.0f}/thn · tanpa 2008 {ring([y for y in T if not TS('2008-01-01') <= y['t0'] < TS('2009-01-01')], *PILIH)['S']:+.2f}")
