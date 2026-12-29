"""R37 berita koran (GPR, EPU) -> mata uang komoditas. Aturan: PRADAFTAR_R37.md. python r37.py unduh | hitung | (kosong = PILIH) | --uji VARIAN"""
import sys, subprocess; from alat import *; from r11 import pf
S = FXD + "/sumber/"; KRJ = {"J": {"AUDJPY": -1, "NZDJPY": -1, "CADJPY": -1, "AUDCHF": -1}, "U": {"AUDUSD": -1, "NZDUSD": -1, "USDCAD": 1}}
def unduh():
    for u, f in (("https://www.matteoiacoviello.com/gpr_files/data_gpr_daily_recent.xls", "gpr.xls"), ("https://fred.stlouisfed.org/graph/fredgraph.csv?id=USEPUINDXD", "epu.csv")):
        subprocess.run(["curl", "-sL", "-m", "120", "--retry", "3", u, "-o", S + f], check=True)
@functools.lru_cache(None)
def persentil(nm):
    """indeks = hari perdagangan h (UTC); nilai = peringkat kejutan 0..1 terhadap 250 hari sebelumnya, hanya memakai koran s.d. h-1"""
    if nm == "GPR": f = pd.read_excel(S + "gpr.xls"); s = pd.Series(f["GPRD"].values, pd.to_datetime(f["date"]))
    else: f = pd.read_csv(S + "epu.csv", na_values="."); s = pd.Series(f.iloc[:, 1].values, pd.to_datetime(f.iloc[:, 0]))
    s = s.dropna().astype(float); s = s[s.index >= "2004-01-01"]; s = s.reindex(pd.date_range(s.index[0], s.index[-1])); h = pd.bdate_range(s.index[2], s.index[-1] + pd.Timedelta(days=1))
    v = pd.Series([s.get(d - pd.Timedelta(days=1), np.nan) if d.weekday() else np.nanmean([s.get(d - pd.Timedelta(days=1), np.nan), s.get(d - pd.Timedelta(days=2), np.nan)]) for d in h], h)
    v = np.log1p(v); K = v - v.groupby(v.index.weekday).transform(lambda x: x.shift().rolling(10, min_periods=8).median()); K = K.dropna(); a = K.values
    r = [np.nan if i < 250 else float(np.mean(a[i - 250:i] < a[i])) for i in range(len(a))]; return pd.Series(r, [int(d.timestamp()) // HARI for d in K.index])
def hari(h, q, krj):
    """q = +1 jual mata uang komoditas, -1 beli"""
    L = [trade(P(p), h * HARI, q * s, P(p).D.atr0.get(h, np.nan), h * HARI + 16 * 3600) for p, s in KRJ[krj].items()]; L = [y for y in L if y]
    if len(L) < 3: return None
    return dict(p=krj, t0=L[0]["t0"], t1=max(y["t1"] for y in L), d=q, **{k: float(np.mean([y[k] for y in L])) for k in ("r", "rs", "b")})
VAR = {f"A {n} {int(q * 100)}% {k}": ("A", n, q, k) for n in ("GPR", "EPU") for q in (.2, .35) for k in "JU"} | {f"B {n} {k}": ("B", n, .35, k) for n in ("GPR", "EPU") for k in "JU"}
def pilih(hrf, n, q, a, b):
    R = persentil(n); R = R[(R.index >= a // HARI) & (R.index < b // HARI)]; return [(int(h), 1) for h in R.index[R >= 1 - q]] + ([(int(h), -1) for h in R.index[R < q]] if hrf == "B" else [])
if __name__ == "__main__":
    if "unduh" in sys.argv: unduh(); sys.exit()
    if "hitung" in sys.argv: print({n: (len(persentil(n)), {k: round(len(pilih(k[0], n, k[1], *PILIH)) / 11) for k in (("A", .2), ("A", .35), ("B", .35))}) for n in ("GPR", "EPU")}); sys.exit()
    u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None; a, b = UJI if u else PILIH
    if not u:
        for k in "JU": T = [y for y in (hari(h, 1, k) for h in range(a // HARI, b // HARI) if (h + 3) % 7 < 5) if y]; lapor(f"PEMBANDING tiap hari {k}", T); print(f"    sebelum biaya {np.mean([y['r'] + y['b'] for y in T]):+.3f}R")
    for nm, (hrf, n, q, k) in VAR.items():
        if u and nm != u: continue
        T = sorted((y for y in (hari(h, s, k) for h, s in pilih(hrf, n, q, a, b)) if y), key=lambda y: y["t0"]); lapor(nm, T, bool(u)); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn · sebelum biaya {np.mean([y['r'] + y['b'] for y in T]):+.3f}R")
