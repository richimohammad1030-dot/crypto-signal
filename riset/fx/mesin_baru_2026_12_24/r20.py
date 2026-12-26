"""R20 ikut sisa gerak tanpa sebab umum di 10 pasangan tanpa AUD/NZD/CAD. Aturan: PRADAFTAR_R20.md. python r20.py [cek | --uji]"""
import sys; from r19 import *; from yield2 import eur
PAS = ("EURUSD", "GBPUSD", "USDJPY", "USDCHF", "EURJPY", "GBPJPY", "CHFJPY", "EURGBP", "EURCHF", "GBPCHF"); PAS_UJI = PAS + ("AUDNZD", "AUDCAD")
@functools.lru_cache(None)
def sebab(): return np.c_[gerak(fred("DCOILWTICO")), gerak(fred("VIXCLS")), gerak(fred("DGS2"), 0), gerak(eur().reindex(HK), 0), np.nan_to_num((rp("EURUSD") + rp("GBPUSD") - rp("USDCHF") - rp("USDJPY")) / 4)]
@functools.lru_cache(None)
def zsisa(p, N):
    y, X = rp(p), sebab(); X1 = np.c_[np.ones(len(y)), X]; z = np.full(len(y), np.nan)
    for i in range(W + N, len(y)):
        a, b = i - N - W + 1, i - N + 1; ok = np.isfinite(y[a:b])
        if ok.sum() < 100 or not np.isfinite(y[b:i + 1]).all(): continue
        k = np.linalg.lstsq(X1[a:b][ok], y[a:b][ok], rcond=None)[0]; sd = (y[a:b][ok] - X1[a:b][ok] @ k).std(ddof=6); z[i] = (y[b:i + 1] - X[b:i + 1] @ k[1:]).sum() / (sd * N ** .5)
    return z
def dagang(N, u, H, a, b, pas=PAS):
    T = []
    for p in pas:
        z, X = zsisa(p, N), P(p); atr = X.D.atr0; bebas = 0
        for i in range(len(HD) - H - 1):
            t0 = int(HD[i + 1]) * HARI + 25200
            if not a <= t0 < b or t0 < bebas or not np.isfinite(z[i]) or abs(z[i]) < u: continue
            t1 = int(HD[i + 1 + H]) * HARI + 25200; q = trade(X, t0, int(np.sign(z[i])), 2 * atr.get(HD[i + 1], np.nan), t1)
            if q: T.append(dict(q, s="R20")); bebas = t1
    return T
VAR = {"utama": (10, 1., 5), "H10": (10, 1., 10), "N20": (20, 1., 5), "ambang1,5": (10, 1.5, 5)}
if __name__ == "__main__":
    if "cek" in sys.argv:
        X = sebab(); m = (HD >= PILIH[0] // HARI) & (HD < PILIH[1] // HARI); print("hari nol per sebab", (X[m] == 0).sum(0), "dari", m.sum()); print({p: (int(np.isnan(rp(p)[m]).sum()), round(float(np.nanstd(zsisa(p, 10)[m])), 2), round(float(np.nanmax(np.abs(rp(p)[m]))), 3)) for p in PAS}); sys.exit()
    if "--uji" in sys.argv: T = dagang(*VAR["utama"], *UJI, PAS_UJI); lapor("utama UJI", T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH); lapor(nm, T); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} · {len(T) / 11:.0f}/thn")
        if nm == "utama": print("   ", ring(T, *PILIH)["th"], "\n   ", {p: round(float(np.mean([y["r"] for y in T if y["p"] == p])), 3) for p in PAS})
