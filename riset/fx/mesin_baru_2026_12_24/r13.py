"""R13 aset lain menuntun FX dalam hari. Aturan: PRADAFTAR_R13.md. python r13.py [cek | --uji VARIAN]"""
import sys; from alat import *; from r11 import pf
JPAUD = [("AUDJPY", 1), ("USDJPY", 1), ("AUDUSD", 1)]; CAD = [("USDCAD", -1), ("CADJPY", 1)]; LOGAM = [("AUDUSD", 1), ("NZDUSD", 1)]; KEL = dict(A=("SPXUSD", JPAUD), B=("WTIUSD", CAD), C=("XAGUSD", LOGAM))
def harga(x, ts, basi=900):
    """tutup candle terakhir yang SELESAI sebelum/pada ts; nan bila lebih tua dari 15 menit"""
    j = np.searchsorted(x.t, ts - 300, side="right") - 1; ok = (j >= 0) & (ts - 300 - x.t[np.maximum(j, 0)] <= basi); return np.where(ok, x.c[np.maximum(j, 0)], np.nan)
def ret(x, a, b): return np.log(harga(x, b) / harga(x, a))
def stat60(p, f, hari):
    """sd p, beta, korelasi dari 60 hari kerja SEBELUM hari itu (jumlah kumulatif per hari)"""
    ok = np.isfinite(p) & np.isfinite(f); g = pd.DataFrame(dict(h=hari, n=ok * 1., p=np.where(ok, p, 0), f=np.where(ok, f, 0), pp=np.where(ok, p * p, 0), ff=np.where(ok, f * f, 0), pf=np.where(ok, p * f, 0))).groupby("h").sum()
    s = g.rolling(60, min_periods=60).sum().shift(); n = s.n.where(s.n >= 750); vp = s.pp / n - (s.p / n) ** 2; vf = s.ff / n - (s.f / n) ** 2; k = s.pf / n - s.p * s.f / n ** 2
    q = pd.DataFrame(dict(sd=vp ** .5, beta=k / vp, kor=k / (vp * vf) ** .5)).reindex(hari); return q.sd.values, q.beta.values, q.kor.values
def hari_kerja(x, a, b): u = x.D.index.values; return u[(u >= a // HARI - 120) & (u < b // HARI)]
def dagang(kel, W, zz, H, a, b):
    lead = P(KEL[kel][0]); T = []
    for nm, tanda in KEL[kel][1]:
        x = P(nm); D = hari_kerja(x, a, b)
        jam = np.arange(7 * 3600, 19 * 3600 + 1, 1800); ts = (D[:, None] * HARI + jam).ravel(); hari = np.repeat(D, len(jam)); p, f = ret(lead, ts - W * 60, ts), ret(x, ts - W * 60, ts); susul = f
        sd, be, ko = stat60(p, f, hari); arah = np.sign(p) * tanda
        with np.errstate(invalid="ignore"): m = (np.abs(p) >= zz * sd) & (ko * tanda >= .30) & (susul * arah < .5 * np.abs(be * p)) & (ts >= a) & (ts < b) & (arah != 0)
        bebas = 0
        for i in np.flatnonzero(m):
            if ts[i] < bebas: continue
            z = trade(x, int(ts[i]), int(arah[i]), .5 * x.D.atr0.get(ts[i] // HARI, np.nan), int(ts[i] + H * 3600))
            if z: T.append(dict(z, s="R13")); bebas = z["t1"]
    return T
VAR = {"A utama": ("A", 60, 2., 4), "A W120": ("A", 120, 2., 4), "A z2,5": ("A", 60, 2.5, 4), "A H2": ("A", 60, 2., 2), "B utama": ("B", 60, 2., 4), "B W120": ("B", 120, 2., 4), "B z2,5": ("B", 60, 2.5, 4), "B H2": ("B", 60, 2., 2),
       "C utama": ("C", 60, 2., 4), "C W120": ("C", 120, 2., 4), "C z2,5": ("C", 60, 2.5, 4), "C H2": ("C", 60, 2., 2)}
def cek():
    for L, F in (("SPXUSD", "AUDJPY"), ("WTIUSD", "USDCAD"), ("XAGUSD", "AUDUSD")):
        A = [pd.Series(np.log(P(q).c), P(q).t) for q in (L, F)]; A = [v.diff().where(v.index.to_series().diff() == 300) for v in A]; o = []
        for y in range(2009, 2027):
            for nm, a, b in (("dingin", f"{y}-01-05", f"{y}-03-05"), ("celah", f"{y}-03-15", f"{y}-03-27"), ("panas", f"{y}-04-05", f"{y}-10-20")):
                u, v = (q[(q.index >= TS(a)) & (q.index < TS(b))] for q in A)
                if len(u) < 500: continue
                k = {s: u.corr(v.set_axis(v.index + s * 300)) for s in range(-24, 25)}; s = max(k, key=lambda q: abs(k[q]) if np.isfinite(k[q]) else 0)
                if s or abs(k[s]) < .1: o.append((y, nm, s * 5, round(k[s], 2), round(k[0], 2)))
        print(L, F, "awal", pd.to_datetime(P(L).t[0], unit="s"), "| geser bukan 0 atau lemah:", o)
if __name__ == "__main__":
    if "cek" in sys.argv: cek(); sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH)
        if len(T) < 30: print(nm, "n", len(T)); continue
        s = lapor(nm, T); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([z['rs'] for z in T]):+.3f} · {len(T) / len(s['th']):.0f}/thn · {s['th']}")
