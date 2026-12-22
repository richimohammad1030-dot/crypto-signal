"""V2: tiap trade mesin LIVE v2 (H1) diputar ulang di M5 HistData: isi di candle M5 pertama yang menyentuh entry pada jam isi,
SL dulu bila ambigu, gap -> open. TP hanya diketahui untuk trade yang H1-nya TP (trade H1=SL yang di M5 kena TP dulu dihitung 0 -> konservatif)."""
import sys, os, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen"]
import xau as B, inti, mesin_v2 as V2
z = np.load(os.environ.get("EXT", "/home/claude/ext") + "/m5/XAUUSD.npz"); T, O, H, L, C = (z[k] for k in "tohlc")
M = B.Mesin(*B.muat(None)); tr = V2.trades(M.D, M.A, M.F); a, b, beda = [], [], {}
for x in tr:
    if x["w"] <= 0 or x["t0"] < inti.ts("2015-01-01") or x["t0"] > T[-1] - 86400: continue
    d, e, r0 = x["d"], x["e"], x["r0"]; i = np.searchsorted(T, x["t0"]); k = np.searchsorted(T, (x["t0"] // 86400) * 86400 + 16 * 3600)
    if x["t0"] % 86400 >= 16 * 3600: k = np.searchsorted(T, (x["t0"] // 86400 + 1) * 86400 + 16 * 3600)
    if k - i < 1: continue
    hit = np.flatnonzero((L[i:min(i + 12, k)] <= e + .3) & (H[i:min(i + 12, k)] >= e - .3)); 
    if not len(hit): beda["tak tersentuh"] = beda.get("tak tersentuh", 0) + 1; continue
    i += hit[0]; sl = e - d * r0; tp = x["ex"] if x["why"] == "TP" else None; ex, why = C[k - 1], "TUTUP"
    for q in range(i, k):
        if q > i and (O[q] - sl) * d <= 0: ex, why = O[q], "SL"; break
        if (d == 1 and L[q] <= sl) or (d == -1 and H[q] >= sl): ex, why = sl, "SL"; break
        if tp is not None and q > i and ((d == 1 and H[q] >= tp) or (d == -1 and L[q] <= tp)): ex, why = tp, "TP"; break
    bi = 0.40 / r0; a.append(dict(t0=x["t0"], t1=x["t1"], r=(x["R"] - bi) * x["w"])); b.append(dict(a[-1], r=((ex - e) * d / r0 - bi) * x["w"]))
    if why != x["why"]: beda[f"{x['why']}->{why}"] = beda.get(f"{x['why']}->{why}", 0) + 1
for n, t in (("H1", a), ("M5", b)):
    s = inti.nilai(t, .5, "2015-01-01", None, 3, 2015); print(n, "n", s["n"], "PF", round(s["pf"], 3), "WR", round(s["wr"], 3), "%/thn", round(s["persen"], 1), "DD", round(s["dd"], 1), "minus", s["minus"], {k: float(v) for k, v in s["thn"].items()})
print("beda alasan keluar", beda)
