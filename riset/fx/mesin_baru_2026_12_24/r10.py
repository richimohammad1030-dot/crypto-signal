"""R10 selisih yield 2 tahun. Aturan: PRADAFTAR_R10.md. python r10.py [--uji VARIAN]  (UJI hanya sesudah gerbang & catatan BUKA_UJI.md)"""
import sys; from alat import *; from yield2 import muat
Y = muat(); PAS = [p for p in CENT if p[:3] in Y and p[3:] in Y]; HK = Y.index; HD = (HK.asi8 // 10**9 // HARI) if HK.unit == "ns" else HK.values.astype("datetime64[D]").astype(int)
@functools.lru_cache(None)
def dasar(p):
    ds = (Y[p[:3]] - Y[p[3:]]).values; D = P(p).D; c = np.log(D.c.reindex(HD).ffill(limit=2)).values; return ds, c, D.atr.shift().reindex(HD).values   # atr s.d. H-1 (atr0) utk hari masuk
Z = lambda x, w=250: x / pd.Series(x).rolling(w, min_periods=200).std().values
def lag(x, n): y = np.full(len(x), np.nan); y[n:] = x[:-n]; return y
def sinyal(p, kel, N, bocor=0):
    """arah & kekuatan pada akhir hari D (indeks HK)"""
    ds, c, _ = dasar(p); ds = np.r_[ds[bocor:], np.full(bocor, np.nan)] if bocor else ds
    if kel in "AB":
        zs = Z(ds - lag(ds, N)); d = np.sign(zs); ok = np.abs(zs) >= 1; k = np.abs(zs)
        if kel == "B": zr = Z(c - lag(c, N)); ok &= d * zr <= .25; k = np.abs(zs - zr)
    else:
        a, b = pd.Series(ds), pd.Series(c); r = lambda s: s.rolling(N, min_periods=int(N * .9)); sl = r(a).cov(b) / r(a).var(); e = b - r(b).mean() - sl * (a - r(a).mean()); sd = (r(b).var() - sl**2 * r(a).var()).clip(lower=0) ** .5; z = (e / sd).values; ok = (np.abs(z) >= 2) & (sl.values > 0); d = -np.sign(z); k = np.abs(z)
    return np.where(ok & np.isfinite(k), d, 0), np.nan_to_num(k)
def dagang(kel, N, H, bocor=0, a=PILIH[0], b=PILIH[1]):
    G = {p: sinyal(p, kel, N, bocor) for p in PAS}; bebas = dict.fromkeys(PAS, 0); T = []
    for i in range(len(HK) - H - 2):
        if not a <= HD[i + 1] * HARI < b: continue
        ts0, ts1 = HD[i + 1] * HARI + 25200, HD[i + 1 + H] * HARI + 25200
        for k, p in sorted(((G[p][1][i], p) for p in PAS if G[p][0][i] and bebas[p] <= ts0), reverse=True)[:4]:
            y = trade(P(p), ts0, int(G[p][0][i]), 2 * dasar(p)[2][i + 1], ts1)
            if y: T.append(y); bebas[p] = y["t1"] if y["t1"] < ts1 else ts1
    return T
VAR = {"A10/5": ("A", 10, 5), "A5/5": ("A", 5, 5), "A20/5": ("A", 20, 5), "A10/2": ("A", 10, 2), "A10/10": ("A", 10, 10), "B10/5": ("B", 10, 5), "B5/5": ("B", 5, 5), "B20/5": ("B", 20, 5), "B10/2": ("B", 10, 2), "B10/10": ("B", 10, 10), "C60": ("C", 60, 5), "C120": ("C", 120, 5)}
def pf(T, kol="r"): r = np.array([z[kol] for z in T]); return r[r > 0].sum() / -r[r < 0].sum()
if __name__ == "__main__":
    print("pasangan", len(PAS), PAS)
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], 0, *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items(): T = dagang(*v); lapor(nm, T); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / 11:.0f}/thn")
    for nm in ("A10/5", "A10/2"): lapor("CEK bocor+1 " + nm, dagang(*VAR[nm], 1))
