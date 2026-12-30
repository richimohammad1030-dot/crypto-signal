"""R42 tegangnya pendanaan dolar dari poin swap harian Click 365 (USD/JPY). Aturan: PRADAFTAR_R42.md. python r42.py hitung | (kosong = PILIH) | --uji VARIAN. Data: r38.py unduh [akhir], bekal(): FRED DFF & bunga antarbank Jepang"""
import sys, subprocess, jpholiday, datetime as dt; from pandas.tseries.holiday import USFederalHolidayCalendar; from alat import *; from r11 import pf; from r38 import D0, berikut
AWAL = TS("2009-01-01"); U6 = {"EURUSD": -1, "GBPUSD": -1, "AUDUSD": -1, "NZDUSD": -1, "USDCAD": 1, "USDCHF": 1}; E3 = {k: U6[k] for k in ("EURUSD", "GBPUSD", "USDCHF")}
def fred(x):
    f = f"{FXD}/cboe/{x}.csv"; os.makedirs(FXD + "/cboe", exist_ok=True)
    if not os.path.exists(f) or os.path.getsize(f) < 500: subprocess.run(["curl", "-sSL", "-m", "120", "--retry", "2", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=" + x, "-o", f])
    s = pd.read_csv(f, index_col=0, parse_dates=True).iloc[:, 0]; return pd.to_numeric(s, errors="coerce").dropna()
def nilai(D, lib):
    """tanggal valuta transaksi hari bursa D: 2 hari kerja kemudian (libur AS & Jepang dilewati)"""
    d, n = D, 0
    while n < 2:
        d += dt.timedelta(1)
        if d.weekday() < 5 and d not in lib and not jpholiday.is_holiday(d): n += 1
    return d
@functools.lru_cache(None)
def dasar():
    """indeks = hari bursa D. b = biaya pinjam dolar lewat swap 5 hari bursa (persen/tahun) - selisih bunga resmi yang SUDAH diketahui (DFF hari D-2, bunga Jepang bulan lalu)"""
    B = {}
    for f in sorted(glob.glob(D0 + "20*.csv")):
        for s in open(f, encoding="shift_jis", errors="replace"):
            k = s.strip().split(",")
            if k[0] == "D01" and k[3] == "USD/JPY":
                try: B[pd.Timestamp(k[1])] = (float(k[14]), float(k[16]))
                except ValueError: pass
    x = pd.DataFrame(B, index=["st", "sw"]).T.sort_index(); lib = set(x.date() for x in USFederalHolidayCalendar().holidays("2008-01-01", "2027-06-30"))
    v = [nilai(d.date(), lib) for d in x.index]; w = [nilai(d.date(), lib) for d in x.index[1:]] + [None]; x["hari"] = [(b - a).days if b else np.nan for a, b in zip(v, w)]
    x["imp"] = x.sw.rolling(5).sum() / 1e4 / x.st * 365 / x.hari.rolling(5).sum().where(lambda s: s >= 5) * 100      # hari valuta hari D memakai kalender, bukan berkas besok
    r = fred("DFF").resample("D").ffill(); r.index = r.index + pd.Timedelta(days=2); j = fred("IRSTCI01JPM156N"); j.index = j.index + pd.DateOffset(months=2)
    x["b"] = x.imp - r.reindex(x.index, method="ffill") + j.reindex(x.index, method="ffill"); x.index = [int(t.timestamp()) // HARI for t in x.index]; return x
def peringkat(c):
    """-1..+1: peringkat nilai hari ini terhadap 250 hari sebelumnya (tahan nilai ekstrem 2008)"""
    a = c.values; return pd.Series([np.nan if i < 80 or not np.isfinite(a[i]) or np.isfinite(a[max(0, i - 250):i]).sum() < 60 else 2 * float(np.mean((lambda q: q[np.isfinite(q)])(a[max(0, i - 250):i]) < a[i])) - 1 for i in range(len(a))], c.index)
@functools.lru_cache(None)
def sinyal():
    b = dasar().b; z = (b - b.shift(5).rolling(60, min_periods=40).mean()) / b.shift(5).rolling(60, min_periods=40).std(); return pd.DataFrame(dict(T=z, C=peringkat(b - b.shift(5))))
VAR = {f"{'TINGKAT' if s == 'T' else 'PERUBAHAN'} {u} {n}": (s, u, k) for s, U in (("T", (1., .5)), ("C", (.6, .8))) for u in U for n, k in (("U6", "U6"), ("E3", "E3"))}
KRJ = dict(U6=U6, E3=E3)
def pilih(s, u, k, a, b):
    x = sinyal()[s]; w = np.sign(x).where(x.abs() >= u, 0); return {berikut(int(D)): int(v) for D, v in w[w != 0].items() if a // HARI <= berikut(int(D)) < b // HARI}
def gabung(h, L, sl=1.):
    y = [trade(P(p), h * HARI, d, sl * P(p).D.atr0.get(h, np.nan), h * HARI + 16 * 3600) for p, d in L]; y = [z for z in y if z]
    return dict(p="+".join(z["p"] for z in y), t0=min(z["t0"] for z in y), t1=max(z["t1"] for z in y), d=0, **{k: float(np.mean([z[k] for z in y])) for k in ("r", "rs", "b")}) if y else None
def dagang(s, u, k, a, b): return [z for h, v in sorted(pilih(s, u, k, a, b).items()) if (z := gabung(h, [(p, v * d) for p, d in KRJ[k].items()]))]
def tampil(nm, T, a, b, uji=False):
    lapor(nm, T, uji); g = pd.Series([y["r"] for y in T], [pd.to_datetime(y["t0"], unit="s").year for y in T]).groupby(level=0).sum(); th = (b - a) / 31557600
    print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / th:.0f}/thn · thn+ {int((g > 0).sum())}/{round(th)} · sebelum biaya {np.mean([y['r'] + y['b'] for y in T]):+.3f}R")
if __name__ == "__main__":
    a, b = AWAL, PILIH[1]
    if "hitung" in sys.argv:
        x = dasar(); y = pd.to_datetime(x.index, unit="D").year; print("hari valuta", x.hari.value_counts().to_dict(), "median b/tahun", x.b.groupby(y).median().round(2).to_dict()); print("sd b dalam tahun", x.b.groupby(y).std().round(2).to_dict())
        for nm, k in VAR.items():
            if k[2] == "U6": h = pilih(*k, a, b); print(f"{nm:<22} {len(h) / 8:.0f}/thn, beli USD {np.mean([v > 0 for v in h.values()]):.0%}", pd.Series([pd.to_datetime(i, unit='D').year for i in h]).value_counts().sort_index().to_dict())
        sys.exit()
    u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None
    if u: a, b = UJI
    for nm, k in VAR.items():
        if not u or nm == u: tampil(nm, dagang(*k, a, b), a, b, bool(u))
    if not u:                                                                       # pembanding, bukan varian: beli USD tiap hari
        for k in KRJ: tampil(f"PEMBANDING beli USD tiap hari {k}", [z for h in range(a // HARI, b // HARI) if (h + 3) % 7 < 5 and (z := gabung(h, list(KRJ[k].items())))], a, b)
