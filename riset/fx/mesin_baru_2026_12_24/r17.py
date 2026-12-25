"""R17 kejutan kurs tengah yuan -> AUD/NZD. Aturan & gerbang: PRADAFTAR_R17.md. python r17.py [unduh | cek]  (data: $FXD/sumber/cny_fix.json, tanggal -> USD/CNY)"""
import sys; from alat import *; from r11 import geser, pf
from r13 import harga
PP = ["AUDUSD", "NZDUSD", "AUDJPY"]; USD = [("USDJPY", 1), ("EURUSD", -1), ("GBPUSD", -1), ("AUDUSD", -1)]
def unduh(y0=2006, y1=2016):
    """chinamoney menolak permintaan setahun sekaligus (403); ambil per bulan, pageSize 50, jeda 3 detik"""
    import subprocess, time, calendar; R = {}
    for y in range(y0, y1 + 1):
        for m in range(1, 13):
            u = f"https://www.chinamoney.com.cn/ags/ms/cm-u-bk-ccpr/CcprHisNew?startDate={y}-{m:02d}-01&endDate={y}-{m:02d}-{calendar.monthrange(y, m)[1]}&currency=USD/CNY&pageNum=1&pageSize=50"
            for r in json.loads(subprocess.run(["curl", "-s", "-m", "60", "-A", "Mozilla/5.0", u], capture_output=True, text=True).stdout)["records"]: R[r["date"]] = r["values"][0]
            time.sleep(3)
    json.dump(R, open(f"{FXD}/sumber/cny_fix.json", "w"))
def gabung(L): return dict(p="X", t0=min(z["t0"] for z in L), t1=max(z["t1"] for z in L), d=0, **{k: float(np.mean([z[k] for z in L])) for k in ("r", "rs", "b")}) if len(L) >= 2 else None
def tabel():
    F = json.load(open(f"{FXD}/sumber/cny_fix.json")); d = sorted(F); T = np.array([TS(k) + 4500 for k in d]); x = np.log([float(F[k]) for k in d])
    U = np.mean([s * np.log(harga(P(p), T, 86400 * 4)) for p, s in USD], axis=0)
    q = pd.DataFrame(dict(T=T, f=np.r_[np.nan, np.diff(x)], D=np.r_[np.nan, np.diff(U)])); q["dt"] = q["T"].diff()
    k = lambda a, b: (a * b).rolling(60).mean() - a.rolling(60).mean() * b.rolling(60).mean()
    beta = (k(q.f, q.D) / k(q.D, q.D)).shift(); q["e"] = q.f - beta * q.D; q["sd"] = q.e.rolling(60, min_periods=60).std().shift(); q["e5"] = q.e.rolling(5).sum(); return q
def dagang(kel, u, jam, a, b, q=None):
    q = tabel() if q is None else q; T = []
    for r in q.itertuples():
        if not a <= r.T < b or not np.isfinite(r.sd) or r.sd <= 0: continue
        e, z, m = (r.e, r.e / r.sd, 5e-4) if kel == "A" else (r.e5, r.e5 / r.sd / 5 ** .5, 1e-3)
        if not (abs(z) >= u and abs(e) >= m): continue
        t = int(r.T) + 300; t1 = t // HARI * HARI + 8 * 3600 if not jam else geser(t, jam)
        g = gabung([w for w in (trade(P(p), t, -int(np.sign(e)), .5 * P(p).D.atr0.get(t // HARI, np.nan), t1) for p in PP) if w])
        if g: T.append(g)
    return T
VAR = {"A utama": ("A", 1., 0), "A z1,5": ("A", 1.5, 0), "A z0,5": ("A", .5, 0), "A 24 jam": ("A", 1., 24), "B utama": ("B", 1., 24), "B z1,5": ("B", 1.5, 24), "B z0,5": ("B", .5, 24), "B 08:00": ("B", 1., 0)}
if __name__ == "__main__":
    if "unduh" in sys.argv: unduh(); sys.exit()
    q = tabel()
    if "cek" in sys.argv: y = pd.to_datetime(q["T"], unit="s").dt.year; print(q.groupby(y).agg(n=("f", "size"), sd_f=("f", lambda v: round(v.std() * 1e4, 1)), sd_e=("e", lambda v: round(v.std() * 1e4, 1)), maks_jeda=("dt", lambda v: round(v.max() / HARI)))); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH, q); s = lapor(nm, T)
        if len(T) >= 30: print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} kotor {np.mean([z['r'] + z['b'] for z in T]):+.3f}R avg stres {np.mean([z['rs'] for z in T]):+.3f} · {len(T) / 11:.0f}/thn")
