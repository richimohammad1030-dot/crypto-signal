"""R12 posisi COT ekstrem. Aturan: PRADAFTAR_R12.md. python r12.py [cek | --uji VARIAN]"""
import sys, os, zipfile, subprocess; from alat import *; from r11 import pf
S = f"{FXD}/sumber"; KODE = dict(EUR="099741", JPY="097741", GBP="096742", CAD="090741", CHF="092741", AUD="232741", NZD="112741"); PAS = dict(EUR="EURUSD", GBP="GBPUSD", AUD="AUDUSD", NZD="NZDUSD", JPY="USDJPY", CAD="USDCAD", CHF="USDCHF")
def cot():
    L = []
    for y in range(2003, 2027):
        f = f"{S}/cot_{y}.zip"
        if not os.path.exists(f): subprocess.run(["curl", "-sL", "-m", "180", "-A", "Mozilla/5.0", f"https://www.cftc.gov/files/dea/history/deacot{y}.zip", "-o", f])
        z = zipfile.ZipFile(f); x = pd.read_csv(z.open(z.namelist()[0]), dtype=str, low_memory=False); x.columns = [c.strip() for c in x.columns]; k = lambda a: next(c for c in x.columns if c.lower().startswith(a.lower()))
        g = lambda a: pd.to_numeric(x[k(a)].str.replace(",", ""), errors="coerce")
        L.append(pd.DataFrame(dict(d=pd.to_datetime(x[k("As of Date in Form YYYY-MM-DD")].str.strip()), kode=x[k("CFTC Contract Market Code")].str.strip(), oi=g("Open Interest (All)"), nl=g("Noncommercial Positions-Long (All)"), ns=g("Noncommercial Positions-Short (All)"), kl=g("Nonreportable Positions-Long (All)"), ks=g("Nonreportable Positions-Short (All)"))))
    x = pd.concat(L); O = {}
    for m, c in KODE.items(): q = x[x.kode == c].drop_duplicates("d").set_index("d").sort_index(); O[m] = pd.DataFrame(dict(non=(q.nl - q.ns) / q.oi, kecil=(q.kl - q.ks) / q.oi, oi=q.oi)).dropna()
    return O
def dagang(kel, W, H, u, jd, a, b, C):
    T = []
    for m, q in C.items():
        s = (q["kecil"] if kel == "C" else q["non"]); pr = s.rolling(W, min_periods=100).rank(pct=True) * 100; x = P(PAS[m]); k = 1 if PAS[m][:3] == m else -1; bebas = 0
        hi, lo = pr.shift().rolling(jd, min_periods=1).max(), pr.shift().rolling(jd, min_periods=1).min()
        for d in pr.index:
            v = pr[d]
            if not np.isfinite(v) or pd.Timestamp("2013-10-01") <= d <= pd.Timestamp("2013-10-29"): continue
            sel = d + pd.Timedelta(days=(1 - d.weekday()) % 7 if d.weekday() <= 1 else -(d.weekday() - 1)); t0 = int(sel.timestamp()) + 7 * HARI + 25200                        # Selasa minggu berikutnya 07:00 UTC
            if not a <= t0 < b or t0 < bebas: continue
            if kel == "B": g = -1 if hi[d] >= 90 and v < 80 else 1 if lo[d] <= 10 and v > 20 else 0
            else: g = -1 if v >= u else 1 if v <= 100 - u else 0
            if not g: continue
            t1 = t0 + 7 * H * HARI; z = trade(x, t0, g * k, 2 * x.D.atr0.get(t0 // HARI, np.nan), t1)
            if z: T.append(dict(z, m=m, s="R12")); bebas = t1
    return T
VAR = {"A utama": ("A", 156, 1, 90, 4), "A H2": ("A", 156, 2, 90, 4), "A 80/20": ("A", 156, 1, 80, 4), "A W104": ("A", 104, 1, 90, 4), "B utama": ("B", 156, 1, 90, 4), "B H2": ("B", 156, 2, 90, 4), "B 8 lap": ("B", 156, 1, 90, 8), "B W104": ("B", 104, 1, 90, 4),
       "C utama": ("C", 156, 1, 90, 4), "C H2": ("C", 156, 2, 90, 4), "C 80/20": ("C", 156, 1, 80, 4), "C W104": ("C", 104, 1, 90, 4)}
if __name__ == "__main__":
    C = cot()
    if "cek" in sys.argv:
        for m, q in C.items(): print(m, len(q), q.index[0].date(), q.index[-1].date(), "hari", q.index.day_name().value_counts().to_dict(), "lubang>9hr", int((q.index.to_series().diff().dt.days > 9).sum()))
        sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI, C); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items(): T = dagang(*v, *PILIH, C); lapor(nm, T); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([z['rs'] for z in T]):+.3f} · {len(T) / 11:.0f}/thn")
