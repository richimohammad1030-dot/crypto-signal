"""R14 indeks saham AS, efek jam bursa. Aturan: PRADAFTAR_R14.md. python r14.py [--uji VARIAN]"""
import sys; from alat import *; from r11 import pf
import datetime as dt; from zoneinfo import ZoneInfo; NY = ZoneInfo("America/New_York"); IDX = ("SPXUSD", "NSXUSD")
def buka_ny(d): e = dt.date(1970, 1, 1) + dt.timedelta(days=int(d)); return int(dt.datetime(e.year, e.month, e.day, 9, 30, tzinfo=NY).timestamp())
@functools.lru_cache(None)
def sesi(p):
    """hari bursa sah: hari -> ts 09:30 NY"""
    x = P(p); O = {}
    for d in range(int(x.t[0] // HARI) + 1, int(x.t[-1] // HARI)):
        if (d + 3) % 7 > 4: continue
        b = buka_ny(d); i, j = x.i(b), x.i(b + 23400); k = x.i(b + 23100)
        if j - i >= 70 and x.t[i] == b and x.t[k] == b + 23100: O[d] = b
    return O
def rata(x, i, j): return x.o[i], x.h[i:j].max(), x.l[i:j].min(), x.c[j - 1]
def A(mnt, keluar, a, b):
    T = []
    for p in IDX:
        x = P(p)
        for d, s in sesi(p).items():
            if not a <= s < b: continue
            i, j = x.i(s), x.i(s + mnt * 60); o, h, l, c = rata(x, i, j); g = int(np.sign(c - o))
            if not g or j >= len(x.t): continue
            e = x.o[j]; r0 = (e - l) if g > 0 else (h - e)
            if r0 < 3 * x.biaya(x.t[j]): continue
            z = trade(x, s + mnt * 60, g, r0, s + keluar * 60)
            if z: T.append(dict(z, s="R14"))
    return T
def B(amb, masuk, keluar, a, b):
    T = []
    for p in IDX:
        x = P(p); S = sesi(p); H = sorted(S)
        for k, d in zip(H, H[1:]):
            s = S[d]
            if not a <= s < b or d - k > 5: continue
            at = x.D.atr0.get(d, np.nan); gap = x.o[x.i(s)] - x.o[x.i(S[k] + 23100)]
            if not np.isfinite(at) or abs(gap) < amb * at: continue
            z = trade(x, s + masuk * 60, -int(np.sign(gap)), .5 * at, s + keluar * 60)
            if z: T.append(dict(z, s="R14"))
    return T
def C(zz, tahan, a, b):
    x, y = P("NSXUSD"), P("SPXUSD"); S1, S2 = sesi("NSXUSD"), sesi("SPXUSD"); H = [d for d in sorted(S1) if d in S2]; K = range(60, 301, 30); jam = list(K) + [385]
    hg = lambda q, ts: q.c[q.i(ts) - 1]; R1 = np.array([[np.log(hg(x, S1[d] + m * 60) / x.o[x.i(S1[d])]) for m in jam] for d in H]); R2 = np.array([[np.log(hg(y, S1[d] + m * 60) / y.o[y.i(S1[d])]) for m in jam] for d in H]); T = []
    for n in range(60, len(H)):
        s = S1[H[n]]
        if not a <= s < b: continue
        u, v = R1[n - 60:n], R2[n - 60:n]; be = np.cov(u[:, -1], v[:, -1])[0, 1] / v[:, -1].var(ddof=1); sd = (u - be * v).std(axis=0, ddof=1); R = sd[-1]
        for q, m in enumerate(K):
            dev = R1[n, q] - be * R2[n, q]
            if abs(dev) < zz * sd[q]: continue
            g = -int(np.sign(dev)); t0 = s + m * 60; t1 = min(s + 23100, t0 + tahan * 60); i, k = x.i(t0), y.i(t0)
            if x.t[i] != t0 or y.t[k] != t0: break
            e1, e2 = x.o[i], y.o[k]; cost = x.biaya(t0) / e1 + abs(be) * y.biaya(t0) / e2; ts = t0 + 300
            while ts < t1 and g * ((hg(x, ts) / e1 - 1) - be * (hg(y, ts) / e2 - 1)) > -R: ts += 300
            gr = g * ((x.o[x.i(ts)] / e1 - 1) - be * (y.o[y.i(ts)] / e2 - 1)); T.append(dict(p="NSX-SPX", t0=t0, t1=ts, d=g, r=(gr - cost) / R, rs=(gr - 1.5 * cost) / R, b=cost / R, s="R14")); break
    return T
VAR = {"A 5mnt utama": (A, 5, 385), "A 15mnt": (A, 15, 385), "A 30mnt": (A, 30, 385), "A 5mnt s.d.12:00": (A, 5, 150), "B utama": (B, .3, 5, 120), "B 0,50": (B, .5, 5, 120), "B s.d.15:55": (B, .3, 5, 385), "B masuk 10:00": (B, .3, 30, 120),
       "C utama": (C, 1.5, 999), "C z1,0": (C, 1., 999), "C z2,0": (C, 2., 999), "C 2 jam": (C, 1.5, 120)}
if __name__ == "__main__":
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; f, *w = VAR[v]; T = f(*w, *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for p in IDX: S = sesi(p); print(p, "hari sah", pd.Series(1, pd.to_datetime([d * HARI for d in S], unit="s").year).groupby(level=0).sum().to_dict())
    for nm, (f, *w) in VAR.items():
        T = f(*w, *PILIH); s = lapor(nm, T); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([z['rs'] for z in T]):+.3f} · {len(T) / 6:.0f}/thn · {s['th']}")
