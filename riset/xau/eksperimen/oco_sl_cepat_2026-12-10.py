"""#118 (10 Des 2026) Analisis SL OCO cepat (ATURAN G a): 3 dari 4 SL OCO 3-9 Des kena dalam 1 jam pertama. Apakah ada ciri EX-ANTE
(di candle 07:00 WIB) yang membedakan OCO kalah-cepat dari pemenang, KONSISTEN di 2005-21 dan 2022-26 (OCO hanya aktif 2022+)?
Ciri: lebar range 3 candle / ATR, ATR rel (ATR / rata ATR 20 hari), arah vs EMA200 H1, hari (Senin vs lain).
Biaya 0,40/r0. Informasi untuk hipotesis mitigasi; bukan seleksi."""
import os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "massal")]
import mesin_v2 as V2, xau as MX, audit_mesin as m
D, A, F = MX.muat(None); D = tuple(D); T, O, H, L, C = D
oco = [dict(x, strat="OCO") for x in m.potong(m.replay(D, A=A))]
E200 = m.ema(C, 200); cA = np.cumsum(A)
def fitur(x):
    i = x["ip"]; hi = H[i - 2:i + 1].max(); lo = L[i - 2:i + 1].min()
    arel = A[i] / ((cA[i] - cA[i - 480]) / 480) if i >= 480 else np.nan
    tren = 1 if C[i] > E200[i] else -1
    return dict(lebar=(hi - lo) / A[i], arel=arel, searah=int(x["d"] == tren), senin=int(time.gmtime(T[i] + 3600).tm_wday == 0),
                cepat=int(x["why"] == "SL" and x["t1"] - x["t0"] <= 3600), R=x["R"] - 0.40 / x["r0"], y=time.gmtime(x["t0"]).tm_year)
X = [fitur(x) for x in oco if x["ip"] >= 480]
print("OCO trade", len(X), "SL dalam 1 jam:", sum(f["cepat"] for f in X), f"({np.mean([f['cepat'] for f in X]):.1%})")
for nama, per in (("2005-21", lambda f: 2005 <= f["y"] <= 2021), ("2022-26", lambda f: f["y"] >= 2022)):
    S = [f for f in X if per(f)]
    print(f"\n{nama}: n {len(S)} · R/trade {np.mean([f['R'] for f in S]):+.3f} · SL-cepat {np.mean([f['cepat'] for f in S]):.1%}")
    for k, bins in (("lebar", (0, 0.75, 1.0, 1.5, 2.0, 99)), ("arel", (0, 0.8, 1.0, 1.2, 1.5, 99)), ("searah", (-0.5, 0.5, 1.5)), ("senin", (-0.5, 0.5, 1.5))):
        row = []
        for a, b in zip(bins[:-1], bins[1:]):
            s = [f for f in S if a <= f[k] < b]
            if s: row.append(f"[{a},{b}) n{len(s)} R{np.mean([f['R'] for f in s]):+.3f} cepat{np.mean([f['cepat'] for f in s]):.0%}")
        print(f"  {k:<6}", " | ".join(row))
