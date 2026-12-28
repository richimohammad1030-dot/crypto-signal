"""R33 hari libur satu pusat keuangan. Aturan: PRADAFTAR_R33.md. python r33.py cek | (kosong = PILIH) | --uji VARIAN"""
import sys; from alat import *; from r11 import pf
import holidays as H
AS = {"EUR": "EURUSD", "GBP": "GBPUSD", "JPY": "USDJPY", "AUD": "AUDUSD", "CAD": "USDCAD", "CHF": "USDCHF", "NZD": "NZDUSD"}; Y = range(2006, 2027)
@functools.lru_cache(None)
def libur():
    """{hari UTC: himpunan mata uang yang pusatnya libur}"""
    S = dict(USD=H.US(years=Y), GBP=H.UK(subdiv="ENG", years=Y), JPY=H.Japan(years=Y), AUD=H.Australia(subdiv="NSW", years=Y), NZD=H.NewZealand(years=Y), CAD=H.Canada(subdiv="ON", years=Y), CHF=H.Switzerland(subdiv="ZH", years=Y), EUR=H.financial_holidays("ECB", years=Y)); O = {}
    for m, h in S.items():
        for d in h:
            if d.weekday() < 5 and not (d.month == 12 and d.day >= 24 or d.month == 1 and d.day <= 2): O.setdefault(int(pd.Timestamp(d).timestamp()) // HARI, set()).add(m)
    return {d: s for d, s in O.items() if len(s) < 5}
def masuk(p, h, jam, gerak, g, D0):
    """melawan gerak (harga pasangan) bila |gerak| >= g ATR; masuk hari h jam UTC, keluar 16:00"""
    A = P(p).D.atr0.get(h, np.nan); A0 = P(p).D.atr0.get(D0, np.nan)
    if not np.isfinite(gerak) or not np.isfinite(A0) or abs(gerak) < g * A0: return None
    return trade(P(p), h * HARI + jam * 3600, -int(np.sign(gerak)), A, h * HARI + 16 * 3600)
def dagang(kel, M, g, a, b, biasa=False):
    L = libur(); T = []
    if biasa: L = {d: set(AS) for d in range(a // HARI, b // HARI) if (d + 3) % 7 < 5 and d not in L}
    for d, s in sorted(L.items()):
        if not a <= d * HARI < b: continue
        if kel == "C": s = {"USD"} if s & {"USD", "GBP", "JPY"} else set()
        W = []
        for p in (AS.values() if "USD" in s else [AS[m] for m in s]):
            X = P(p)
            if d not in X.D.index or X.D.n[d] < 200: continue
            if kel == "A":
                i, j = X.i(d * HARI), X.i(d * HARI + M * 3600); q = masuk(p, d, M, X.o[j] - X.o[i], g, d) if j < len(X.t) and X.t[i] - d * HARI < 1800 else None
            else: q = masuk(p, d + (3 if (d + 3) % 7 == 4 else 1), 0, X.D.c[d] - X.D.o[d], g, d)
            if q: W.append(q)
        if W: T.append(dict(p="+".join(z["p"] for z in W), t0=W[0]["t0"], t1=max(z["t1"] for z in W), d=0, r=float(np.mean([z["r"] for z in W])), rs=float(np.mean([z["rs"] for z in W])), b=float(np.mean([z["b"] for z in W]))))
    return T
VAR = {f"A {M:02d}:00 g{g}": ("A", M, g) for M in (7, 12) for g in (.2, .4)} | {"B g0.2 utama": ("B", 0, .2), "B g0.5": ("B", 0, .5), "C g0.2": ("C", 0, .2), "C g0.5": ("C", 0, .5)}
if __name__ == "__main__":
    if "cek" in sys.argv:
        L = libur(); d = [x for x in L if PILIH[0] <= x * HARI < PILIH[1]]; print("tanggal/thn", len(d) / 11, {m: round(sum(m in L[x] for x in d) / 11, 1) for m in MU})
        for m, p in AS.items():
            D = P(p).D; r = (D.h - D.l) / D.atr0; print(p, "rentang/ATR hari libur asal", round(r[[x for x in d if m in L[x] and x in r.index]].median(), 2), "libur AS", round(r[[x for x in d if "USD" in L[x] and x in r.index]].median(), 2), "biasa", round(r[r.index < PILIH[1] // HARI].median(), 2))
        sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH); lapor(nm, T); k = lambda T: np.mean([y["r"] + y["b"] for y in T]); B = dagang("B" if v[0] == "C" else v[0], *v[1:], *PILIH, biasa=True)
        print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / 11:.0f}/thn · sebelum biaya {k(T):+.3f}R · PEMBANDING hari biasa: n {len(B)} sebelum biaya {k(B):+.3f}R")
