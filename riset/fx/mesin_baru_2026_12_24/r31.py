"""R31 ikut reaksi rilis data AS 08:30 New York. Aturan: PRADAFTAR_R31.md. python r31.py [cek | --uji <varian>]
Data: $FXD/sumber/rilis_<rid>.txt = https://alfred.stlouisfed.org/release/downloaddates?rid=<rid>&ff=txt (tanpa User-Agent palsu)"""
import sys, re; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; from alat import *; from r11 import pf
BESAR = (50, 10, 9, 53); LUAS = BESAR + (46, 54, 51, 27); USD1 = {p: 1 if p.startswith("USD") else -1 for p in MAYOR}
def tgl(R): return sorted({d for r in R for d in re.findall(r"^(\d{4}-\d\d-\d\d)", open(f"{FXD}/sumber/rilis_{r}.txt").read(), re.M)})
def ny(d, hm): return int(pd.Timestamp(f"{d} {hm}", tz="America/New_York").timestamp())
def buka(x, ts):
    i = x.i(ts); return x.o[i] if i < len(x.t) and x.t[i] - ts <= 600 else np.nan
VAR = {f"{h} {m}m {a}": (h, m, a) for h, L in (("A", (.1, .2)), ("B", (.1, .2)), ("C", (.15, .3))) for m in (15, 30) for a in L}
def dagang(h, m, amb, a, b):
    T = []
    for d in tgl(BESAR if h == "A" else LUAS):
        t0, ts = ny(d, "08:25"), ny(d, "08:45" if m == 15 else "09:00"); g = ts // HARI
        if not a <= ts < b or (g + 3) % 7 > 4: continue
        X = {p: ((buka(P(p), ts) - buka(P(p), t0)) / P(p).D.atr0.get(g, np.nan)) for p in MAYOR}; X = {p: v for p, v in X.items() if np.isfinite(v)}
        if len(X) < 5: continue
        if h == "C": A = {p: int(np.sign(v)) for p, v in X.items() if abs(v) >= amb}
        else:
            u = np.mean([v * USD1[p] for p, v in X.items()]); A = {p: int(np.sign(u)) * USD1[p] for p in X} if abs(u) >= amb else {}
        L = []
        for p, s in A.items():
            r0 = .5 * P(p).D.atr0[g]; y = trade(P(p), ts, s, r0, g * HARI + 16 * 3600)
            if y: e = .5 * pip(p) / r0; y["r"] -= e; y["rs"] -= 1.5 * e; y["b"] += e; L.append(y)
        if L: T.append(dict(p="KRJ", t0=L[0]["t0"], t1=max(y["t1"] for y in L), d=0, n=len(L), s="R31", **{k: float(np.mean([y[k] for y in L])) for k in ("r", "rs", "b")}))
    return T
def cek():
    """jam rilis benar? rata-rata |gerak 5 menit| keranjang sekitar 08:30 NY per daftar rilis (kelipatan gerak 08:20)"""
    for r in LUAS:
        V = {h: [] for h in ("08:20", "08:25", "08:30", "08:35", "08:55", "09:25")}
        for d in tgl((r,)):
            if "2006" <= d < "2017":
                for h in V:
                    t = ny(d, h); V[h].append(np.mean([abs(buka(P(p), t + 300) / buka(P(p), t) - 1) for p in MAYOR]))
        k = np.nanmean(V["08:20"]); print(r, len(tgl((r,))), {h: round(float(np.nanmean(v) / k), 1) for h, v in V.items()})
if __name__ == "__main__":
    if "cek" in ARG: cek(); sys.exit()
    u = "--uji" in ARG; a, b = UJI if u else PILIH
    for nm, v in VAR.items():
        if u and nm != ARG[-1]: continue
        T = dagang(*v, a, b); lapor(nm, T, u); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} kotor {np.mean([y['r'] + y['b'] for y in T]):+.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn")
