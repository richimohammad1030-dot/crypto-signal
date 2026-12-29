"""R35 ikut gerak besar bervolume tinggi di pasangan silang. Aturan: PRADAFTAR_R35.md. python r32.py unduh, lalu python r35.py [--uji]"""
import sys; from alat import *; from r11 import pf; import r32
KODE = {"EUR": "EURUSD", "GBP": "GBPUSD", "JPY": "USDJPY", "AUD": "AUDUSD", "CAD": "USDCAD", "CHF": "USDCHF", "NZD": "NZDUSD"}; SILANG = [p for p in CENT if "USD" not in p]
def dagang(u, w, a, b, mode="rata", balik=False):
    """T + tanda 'bersih' = kedua kaki tidak memberi sinyal R32 C (V >= 0,25 & |G| >= 1) di hari itu"""
    O = r32.sinyal(); T = []
    for p in SILANG:
        A, B = O[KODE[p[:3]]], O[KODE[p[3:]]]; I = A.index.intersection(B.index); A, B = A.loc[I], B.loc[I]; D = P(p).D
        V = pd.concat([A.V, B.V], axis=1); V = V.mean(axis=1, skipna=False) if mode == "rata" else V.min(axis=1, skipna=False)
        G = ((D.c - D.o) / D.atr0).where(D.n >= 200).reindex(I); m = lambda f: (f.V >= .25) & (f.G.abs() >= 1); kotor = m(A) | m(B)
        for d in I[((V <= -u) if balik else (V >= u)) & (G.abs() >= w)]:
            if not a // HARI <= d < b // HARI: continue
            h = d + (3 if (d + 3) % 7 == 4 else 1); y = trade(P(p), h * HARI, int(np.sign(G[d])), D.atr0.get(h, np.nan), h * HARI + 16 * 3600)
            if y: y["bersih"] = not kotor[d]; T.append(y)
    return T
VAR = {"utama V.25 g1": (.25, 1., "rata"), "T1 V.50 g1": (.5, 1., "rata"), "T2 V.25 g.5": (.25, .5, "rata"), "T3 dua kaki V.25 g1": (.25, 1., "min")}
def cetak(nm, T, a, b, uji):
    lapor(nm, T, uji); k = np.mean([y["r"] + y["b"] for y in T]); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn, hari {len({y['t0'] // HARI for y in T})} · sebelum biaya {k:+.3f}R")
if __name__ == "__main__":
    u = "--uji" in sys.argv; a, b = UJI if u else PILIH
    for nm, (x, w, m) in VAR.items():
        if u and not nm.startswith("utama"): continue
        T = dagang(x, w, a, b, m); cetak(nm, T, a, b, u)
        if nm.startswith("utama"): cetak("  bersih", [y for y in T if y["bersih"]], a, b, False); cetak("  tidak bersih", [y for y in T if not y["bersih"]], a, b, False)
    cetak("PEMBANDING V<=-.25 g1", dagang(.25, 1., a, b, balik=True), a, b, False)
