"""R24 jatuh tempo opsi 10:00 New York. Aturan: PRADAFTAR_R24.md. python r24.py [--uji VARIAN]"""
import sys; from alat import *; from r11 import pf
HK = [d for d in pd.bdate_range("2006-01-01", "2026-11-13")]
def ny(h): return pd.DatetimeIndex([d + pd.Timedelta(hours=h) for d in HK]).tz_localize("America/New_York").tz_convert("UTC").tz_localize(None).astype("datetime64[s]").astype(np.int64).values
J = {h: ny(h) for h in (8, 9, 10, 12, 13, 16)}; NH = np.array([int(d.timestamp()) // HARI for d in HK])
def dekat(x, g, ge): return (np.round(x / g - ge) + ge) * g                                             # angka terdekat; ge 0,5 = titik tengah (pembanding)
def dagang(kel, kisi, jam, a, b, ge=0.):
    T = []
    for p in MAYOR:
        X = P(p); g = kisi * pip(p); at = X.D.atr0.reindex(NH).values
        for k in range(len(NH)):
            A = at[k]; t10 = int(J[10][k])
            if not a <= t10 < b or not np.isfinite(A): continue
            if kel == "A":
                t0 = int(J[jam][k]); i = X.i(t0)
                if i >= len(X.t) or X.t[i] != t0 or X.t[i - 1] != t0 - 300: continue
                c = X.c[i - 1]; L = dekat(c, g, ge); j = abs(c - L)                                        # jarak diukur dari tutup candle sebelumnya
                if not .12 * A <= j <= .30 * A: continue
                d = 1 if L > c else -1; e = X.o[i]; r0 = abs(L - e)
                if (L - e) * d <= .05 * A: continue
                q = trade(X, t0, d, r0, t10, tp=L)
            else:
                i0, i1, i2 = X.i(int(J[8][k])), X.i(t10), X.i(int(J[12][k]))
                if i1 - i0 < 20 or i1 >= len(X.t): continue
                c = X.c[i0:i1]; L = dekat(np.median(c), g, ge)
                if np.abs(c - L).max() > .15 * A: continue
                hi, lo = X.h[i0:i1].max(), X.l[i0:i1].min(); w = X.c[i1:i2]; m = np.flatnonzero((w > hi) | (w < lo))
                if not len(m) or i1 + m[0] + 1 >= len(X.t): continue
                n = i1 + m[0] + 1; d = 1 if w[m[0]] > hi else -1; e = X.o[n]
                q = trade(X, int(X.t[n]), d, max((e - lo) if d > 0 else (hi - e), .10 * A), int(J[jam][k]))
            if q: T.append(dict(q, s="R24"))
    return T
VAR = {"A 100 08": ("A", 100, 8), "A 50 08": ("A", 50, 8), "A 100 09": ("A", 100, 9), "B 100 16": ("B", 100, 16), "B 50 16": ("B", 50, 16), "B 100 13": ("B", 100, 13)}
if __name__ == "__main__":
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH); lapor(nm, T); B = dagang(*v, *PILIH, ge=.5); s = ring(B, *PILIH); kotor = np.mean([y["r"] + y["b"] for y in T])
        print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / 11:.0f}/thn · sebelum biaya {kotor:+.3f}R · PEMBANDING titik tengah: n {s['n']} Sharpe {s['S']:+.2f} sebelum biaya {np.mean([y['r'] + y['b'] for y in B]):+.3f}R")
