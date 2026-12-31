"""R46 laporan persediaan minyak AS -> CAD. Aturan: PRADAFTAR_R46.md. python r46.py cek | nilai | --uji <varian>"""
import sys; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; from alat import *; from r11 import pf
from pandas.tseries.holiday import USFederalHolidayCalendar
LIBUR = set(USFederalHolidayCalendar().holidays("2005-01-01", "2026-12-31").strftime("%Y-%m-%d"))
MULAI = TS("2011-01-01"); VAR = {f"{h} {i}": (h, i) for h in "ABC" for i in ("UC", "CC")}
def ny(d, hm): return int(pd.Timestamp(f"{d:%Y-%m-%d} {hm}", tz="America/New_York").timestamp())
def buka(x, ts):
    i = x.i(ts); return x.o[i] if i < len(x.t) and x.t[i] - ts <= 600 else np.nan
def akhir(x, ts):
    i = x.i(ts) - 1; return x.c[i] if i >= 0 and ts - x.t[i] <= 900 else np.nan               # candle mulai <= 15 menit sebelum ts, sudah tutup
def hari(a, b, wd=2, bebas=2):
    """hari ber-weekday wd; buang bila ada libur federal pada Senin..Senin+bebas di minggu itu"""
    for d in pd.date_range(pd.to_datetime(a, unit="s"), pd.to_datetime(b, unit="s"), inclusive="left"):
        if d.weekday() != wd: continue
        s = d - pd.Timedelta(days=wd)
        if any(f"{s + pd.Timedelta(days=k):%Y-%m-%d}" in LIBUR for k in range(bebas + 1)): continue
        yield d
def dagang(h, isi, a, b, wd=2):
    W = P("WTIUSD"); T = []; H1 = pd.Timedelta(days=1)
    for d in hari(a, b, wd, 3 if h == "B" else 2):
        u = int(d.timestamp())
        if h == "A": m0, m1, ts, te, k = akhir(W, ny(d - H1, "16:25")), buka(W, u), u, u + 16 * 3600, 1.0
        elif h == "B": m0, m1, ts, te, k = buka(W, ny(d, "10:25")), buka(W, ny(d, "11:00")), u + HARI, u + HARI + 16 * 3600, 1.0
        else: m0, m1, ts, te, k = buka(W, ny(d, "10:25")), buka(W, ny(d, "10:45")), ny(d, "10:45"), u + 21 * 3600, .5
        s = np.sign(m1 - m0)
        if not np.isfinite(s) or s == 0 or ts >= b: continue
        L = [trade(P(p), ts, int(s) * q, k * P(p).D.atr0.get(ts // HARI, np.nan), te) for p, q in ((("USDCAD", -1), ("CADJPY", 1))[:1 if isi == "UC" else 2])]; L = [y for y in L if y]
        if L: T.append(dict(p="KRJ", t0=L[0]["t0"], t1=max(y["t1"] for y in L), d=0, s="R46", **{q: float(np.mean([y[q] for y in L])) for q in ("r", "rs", "b")}))
    return T
def cek():
    W = P("WTIUSD"); print("candle WTI/tahun", {int(k): int(v) for k, v in pd.Series(1, pd.to_datetime(W.t, unit="s").year).groupby(level=0).sum().items()})
    for y in range(2011, 2017):
        o = {}
        for nm, wd, hm in (("Rab 10:30", 2, "10:30"), ("Rab 10:20", 2, "10:20"), ("Sel 10:30", 1, "10:30"), ("Kam 10:30", 3, "10:30"), ("Rab 09:30", 2, "09:30"), ("Rab 11:30", 2, "11:30")):
            v = [abs(buka(W, ny(d, hm) + 300) / buka(W, ny(d, hm)) - 1) * 1e4 for d in hari(TS(f"{y}-01-01"), TS(f"{y + 1}-01-01"), wd)]; o[nm] = round(float(np.nanmean(v)), 1)
        print(y, "|gerak 5 mnt| bp", o, "kejadian", {h: sum(1 for _ in dagang(h, "UC", TS(f"{y}-01-01"), TS(f"{y + 1}-01-01"))) for h in "ABC"})
if __name__ == "__main__":
    if "cek" in ARG: cek(); sys.exit()
    u = "--uji" in ARG; a, b = UJI if u else (MULAI, PILIH[1])
    for nm, v in VAR.items():
        if u and nm != " ".join(ARG[1:]): continue
        T = dagang(*v, a, b); s = lapor(nm, T, u); th = s["th"]; print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} kotor {np.mean([y['r'] + y['b'] for y in T]):+.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn {th}")
    if not u:
        for i in ("UC", "CC"): T = sum((dagang("A", i, a, b, w) for w in (0, 1, 3, 4)), []); lapor(f"pembanding A {i}", T); print(f"    kotor {np.mean([y['r'] + y['b'] for y in T]):+.3f}")
