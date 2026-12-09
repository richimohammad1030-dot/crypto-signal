"""#117b (10 Des 2026) Runtun kalah OCO historis (2004-Nov 2026, Dukascopy, biaya 0,40/r0): seberapa sering runtun >= 8
dan apa yang terjadi 20 trade OCO sesudahnya (apakah runtun panjang = tanda edge OCO habis?). Informasi audit ATURAN H."""
import os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "massal")]
import mesin_v2 as V2, xau as MX
D, A, F = MX.muat(None); D = tuple(D)
out, base, oco, ak = V2.trades(D, A, F, rinci=True)
oc = sorted(oco, key=lambda x: x["t1"]); r = np.array([x["R"] - 0.40 / x["r0"] for x in oc])
T = D[0]; akt = np.array([ak.get(int(T[x["ip"]] // 86400), False) for x in oc])
print("OCO bayangan", len(r), "WR", round((r > 0).mean(), 3), "| hari OCO aktif:", akt.sum(), "WR saat aktif", round((r[akt] > 0).mean(), 3),
      "R/trade aktif", round(r[akt].mean(), 3))
for N in (6, 8, 10):
    ev = []; run = 0
    for i, v in enumerate(r):
        run = run + 1 if v < 0 else 0
        if run == N: ev.append(i)
    sesudah = [r[i + 1:i + 21].mean() for i in ev if i + 21 <= len(r)]
    sa = [r[i + 1:i + 21].mean() for i in ev if i + 21 <= len(r) and akt[i]]
    print(f"runtun >= {N}: {len(ev)} episode ({sum(akt[i] for i in ev)} saat OCO aktif) · rata R/trade 20 trade sesudah {np.mean(sesudah):+.3f}"
          + (f" · saat aktif {np.mean(sa):+.3f} (n {len(sa)})" if sa else "") + f" · rata semua {r.mean():+.3f}")
    for i in ev:
        if akt[i]: print("   ", time.strftime("%Y-%m-%d", time.gmtime(oc[i]["t1"])), "sesudah 20:", round(r[i + 1:i + 21].sum(), 1) if i + 21 <= len(r) else "-")
