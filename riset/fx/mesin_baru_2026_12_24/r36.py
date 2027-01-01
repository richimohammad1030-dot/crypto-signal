"""R36 pertumbuhan open interest berjangka mata uang (COT). Aturan: PRADAFTAR_R36.md. python r36.py hitung | (kosong = PILIH) | --uji VARIAN"""
import sys; from alat import *; from r12 import cot, PAS; from r42 import gabung, tampil
MT = ("EUR", "GBP", "AUD", "JPY", "CAD", "CHF"); K = {m: 1 if PAS[m][:3] == m else -1 for m in MT}                     # NZD tidak dipakai: datanya berlubang. K = arah pasangan bila mata uang asing dibeli
TUTUP = [("2013-10-01", "2013-10-29"), ("2018-12-18", "2019-03-12"), ("2023-01-24", "2023-03-14"), ("2025-09-30", "2026-01-06")]     # laporan yang terbit terlambat: tidak dipakai
@functools.lru_cache(None)
def bahan():
    """indeks = hari Selasa 00:00 UTC mulai dipakai (minggu sesudah posisi Selasa). g[n] = pertumbuhan OI rata 4 minggu; pr = peringkat 156 minggu; h[n] = arah harga n minggu"""
    oi = pd.DataFrame({m: q.oi for m, q in cot().items() if m in MT}); oi = np.log(oi.dropna().rolling(4).mean()); G, H = {}, {}
    for n in (13, 52):
        g = oi - oi.shift(n); G[n] = g.assign(SEMUA=g.mean(axis=1)).rolling(156, min_periods=100).rank(pct=True)
        c = {}
        for m in MT:
            D = P(PAS[m]).D; w = D.c.reindex([int(t.timestamp()) // HARI for t in oi.index], method="ffill"); c[m] = K[m] * np.sign(np.log(w).diff(n).values)          # penutupan hari posisi dicatat
        H[n] = pd.DataFrame(c, oi.index)
    ok = [not any(a <= str(t.date()) <= b for a, b in TUTUP) for t in oi.index]
    sel = [int((t + pd.Timedelta(days=(1 - t.weekday()) % 7 if t.weekday() <= 1 else -(t.weekday() - 1))).timestamp()) // HARI + 7 for t in oi.index]
    f = lambda x: (lambda y: y[~y.index.duplicated(keep="last")])(x[ok].set_axis(np.array(sel)[ok])); return {n: f(G[n]) for n in G}, {n: f(H[n]) for n in H}
def arah(kel, n):
    """{Selasa: [(pasangan, arah)]}"""
    G, H = bahan(); O = {}
    for t in G[n].index:
        g, h = G[n].loc[t], H[n].loc[t]
        if kel in "AZ":
            if np.isfinite(g.SEMUA): v = 1 if g.SEMUA > .5 or kel == "Z" else -1; O[t] = [(PAS[m], v * K[m]) for m in MT]
        else: O[t] = [(PAS[m], int(h[m]) * K[m]) for m in MT if np.isfinite(h[m]) and h[m] and (g[m] >= .6 if kel == "B" else g[m] <= .4)]
    return {t: L for t, L in O.items() if L}
def mingguan(t, L):
    y = [z for p, d in L if (z := trade(P(p), t * HARI + 25200, d, 2 * P(p).D.atr0.get(t, np.nan), (t + 7) * HARI + 25200))]
    return dict(p="+".join(z["p"] for z in y), t0=min(z["t0"] for z in y), t1=max(z["t1"] for z in y), d=0, **{k: float(np.mean([z[k] for z in y])) for k in ("r", "rs", "b")}) if y else None
def jalankan(O, tahan, a, b):
    """H = trade harian 07:00-23:00 WIB Selasa s.d. Senin; M = tahan seminggu (menginap)"""
    T = [mingguan(t, L) for t, L in O.items() if a <= t * HARI < b] if tahan == "M" else [gabung(h, L) for t, L in O.items() for h in (t, t + 1, t + 2, t + 3, t + 6) if a <= h * HARI < b]
    return sorted((z for z in T if z), key=lambda z: z["t0"])
VAR = {f"{k} {n} {h}": (k, n, h) for k in "AB" for n in (52, 13) for h in "HM"}; BANDING = {"PEMBANDING B, OI turun 52 H": ("C", 52, "H"), "PEMBANDING B, OI turun 13 H": ("C", 13, "H"), "PEMBANDING jual USD terus H": ("Z", 52, "H")}
if __name__ == "__main__":
    a, b = PILIH
    if "hitung" in sys.argv:
        for k in "AB":
            for n in (52, 13):
                O = arah(k, n); g = lambda A, B: pd.Series({t: len(L) for t, L in O.items() if A <= t * HARI < B}); s, u = g(*PILIH), g(*UJI); y = lambda q: pd.to_datetime(q.index, unit="D").year
                print(k, n, "minggu/thn PILIH", s.groupby(y(s)).size().to_dict(), "UJI", u.groupby(y(u)).size().to_dict(), "pasangan rata", round(s.mean(), 1), "jual USD" if k == "A" else "", round(np.mean([L[0][1] > 0 for t, L in O.items() if a <= t * HARI < b]), 2) if k == "A" else "")
        sys.exit()
    u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None
    if u: a, b = UJI
    for nm, (k, n, h) in ({u: VAR[u]} if u else {**VAR, **BANDING}).items(): tampil(nm, jalankan(arah(k, n), h, a, b), a, b, bool(u))
