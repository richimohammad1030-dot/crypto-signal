"""R21 pendanaan dolar jangka pendek (commercial paper keuangan, FRED FINCPN) -> USD. Aturan: PRADAFTAR_R21.md. python r21.py [cek | --uji VARIAN]"""
import sys, subprocess; from alat import *; from r11 import pf
F = f"{FXD}/sumber/us_FINCPN.csv"
if not os.path.exists(F): subprocess.run(["curl", "-sL", "-m", "120", "--retry", "3", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=FINCPN", "-o", F], check=True)
C = pd.read_csv(F); CP = np.log(pd.to_numeric(C.iloc[:, 1]).values); RB = np.array([TS(x) for x in C.iloc[:, 0]]) // HARI          # hari Rabu
assert (np.diff(RB) == 7).all() and ((RB + 3) % 7 == 2).all()
def skor(kel, K):
    g = pd.Series(CP).diff(K); g = g - g.shift(52) if kel == "B" else g; q = g.shift(1).rolling(52, min_periods=52); return ((g - q.mean()) / q.std()).values
def dagang(kel, K, u, H, a, b):
    T, z = [], skor(kel, K)
    for p in MAYOR:
        X = P(p); atr = X.D.atr0; bebas = 0
        for i in range(len(RB)):
            h = int(RB[i]) + 5; t0 = h * HARI + 25200                                                                                                      # Rabu -> Senin
            if not a <= t0 < b or t0 < bebas or not np.isfinite(z[i]) or abs(z[i]) < u: continue
            t1 = t0 + 7 * H * HARI; d = int(np.sign(z[i])) * (1 if p.startswith("USD") else -1); q = trade(X, t0, d, 2 * atr.get(h, np.nan), t1)
            if q: T.append(dict(q, s="R21")); bebas = t1
    return T
VAR = {f"{k} {n}": (k, *v) for k in "AB" for n, v in {"utama": (4, 1., 1), "H2": (4, 1., 2), "K13": (13, 1., 1), "ambang0,5": (4, .5, 1)}.items()}
if __name__ == "__main__":
    if "cek" in sys.argv: print({k: (round(float(np.nanstd(skor(*k))), 2), round(float(np.nanmean(np.abs(skor(*k)) >= 1)), 2)) for k in (("A", 4), ("A", 13), ("B", 4), ("B", 13))}, "terakhir", C.iloc[-1, 0]); sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH); lapor(nm, T); w = len({y["t0"] // HARI for y in T}); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} · {len(T) / 11:.0f}/thn · {w / 11:.0f} minggu/thn · beli USD {np.mean([y['r'] for y in T if (y['d'] > 0) == y['p'].startswith('USD')]):+.3f} jual USD {np.mean([y['r'] for y in T if (y['d'] > 0) != y['p'].startswith('USD')]):+.3f}")
