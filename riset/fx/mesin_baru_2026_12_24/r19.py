"""R19 nilai relatif AUD/NZD/CAD sesudah sebab umum dibuang. Aturan: PRADAFTAR_R19.md. python r19.py [cek | --uji VARIAN]"""
import sys; from alat import *; from r11 import pf
S = f"{FXD}/sumber"; PAS = ("AUDNZD", "AUDCAD", "NZDCAD"); W = 120
HK = pd.bdate_range("2005-01-03", "2026-12-24"); HD = (HK.asi8 // 10**9 if HK.unit == "ns" else HK.as_unit("s").asi8) // HARI
def fred(k): x = pd.read_csv(f"{S}/us_{k}.csv"); s = pd.Series(pd.to_numeric(x.iloc[:, 1], errors="coerce").values, pd.to_datetime(x.iloc[:, 0])).dropna(); return s.reindex(HK)
def ca2():
    L = open(f"{S}/ca_2y.csv", encoding="utf-8-sig").read().splitlines(); L = [r.replace('"', "").split(",") for r in L]; L = [(r[0], float(r[1])) for r in L if len(r) == 2 and r[0][:2] == "20" and r[1].replace(".", "").replace("-", "").isdigit()]
    s = pd.Series(dict(L)); s.index = pd.to_datetime(s.index); return s.reindex(HK)
def gerak(s, log=True): s = s.ffill(limit=5); s = np.log(s.where(s > 0)) if log else s; return s.diff().fillna(0).values
@functools.lru_cache(None)
def rp(p):
    r = np.log(P(p).D.c.reindex(HD).ffill(limit=2)).diff().values.copy()
    if p == "AUDCAD": r[(HD >= TS("2008-06-02") // HARI) & (HD <= TS("2008-06-11") // HARI)] = np.nan   # HistData salah pasangan: jangan masuk regresi
    return r
@functools.lru_cache(None)
def sebab(): return np.c_[gerak(fred("DCOILWTICO")), gerak(fred("VIXCLS")), gerak(fred("DGS2"), 0), gerak(ca2(), 0), np.nan_to_num((rp("AUDUSD") + rp("NZDUSD") - rp("USDCAD")) / 3)]
@functools.lru_cache(None)
def zsisa(p, N):
    y, X = rp(p), sebab(); X1 = np.c_[np.ones(len(y)), X]; z = np.full(len(y), np.nan)
    for i in range(W + N, len(y)):
        a, b = i - N - W + 1, i - N + 1; ok = np.isfinite(y[a:b])
        if ok.sum() < 100 or not np.isfinite(y[b:i + 1]).all(): continue
        k = np.linalg.lstsq(X1[a:b][ok], y[a:b][ok], rcond=None)[0]; sd = (y[a:b][ok] - X1[a:b][ok] @ k).std(ddof=6); z[i] = (y[b:i + 1] - X[b:i + 1] @ k[1:]).sum() / (sd * N ** .5)
    return z
R0, R1 = TS("2008-05-26") // HARI, TS("2008-06-20") // HARI
def dagang(kel, N, u, H, a, b):
    T = []
    for p in PAS:
        z, y, X = zsisa(p, N), rp(p), P(p); atr = X.D.atr0; bebas = 0
        for i in range(len(HD) - H - 1):
            t0 = int(HD[i + 1]) * HARI + 25200
            if not a <= t0 < b or t0 < bebas or not np.isfinite(z[i]) or abs(z[i]) < u or (p == "AUDCAD" and (R0 <= HD[i] <= R1 or R0 <= HD[i + 1] <= R1)): continue
            if kel == "B" and not y[i] * z[i] < 0: continue
            t1 = int(HD[i + 1 + H]) * HARI + 25200; q = trade(X, t0, -int(np.sign(z[i])), 2 * atr.get(HD[i + 1], np.nan), t1)
            if q: T.append(dict(q, s="R19")); bebas = t1
    return T
VAR = {f"{k} {n}": (k, *v) for k in "AB" for n, v in {"utama": (10, 1., 5), "H10": (10, 1., 10), "N20": (20, 1., 5), "ambang1,5": (10, 1.5, 5)}.items()}
if __name__ == "__main__":
    if "cek" in sys.argv:
        X = sebab(); m = (HD >= PILIH[0] // HARI) & (HD < PILIH[1] // HARI); print("hari nol per sebab (PILIH)", (X[m] == 0).sum(0), "dari", m.sum(), "NaN gerak", {p: int(np.isnan(rp(p)[m]).sum()) for p in PAS})
        print({p: (round(float(np.nanstd(zsisa(p, 10)[m])), 2), int(np.isfinite(zsisa(p, 10)[m]).sum())) for p in PAS}, "maks |gerak|", {p: round(float(np.nanmax(np.abs(rp(p)[m]))), 3) for p in PAS}); sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items(): T = dagang(*v, *PILIH); lapor(nm, T); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} · {len(T) / 9:.0f}/thn")
