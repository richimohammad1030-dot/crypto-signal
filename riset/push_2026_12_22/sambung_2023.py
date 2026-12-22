"""Ganti Feb-Jul 2023 (HistData cacat) dengan M5 dari tick Exness. Backup asli di m5_asli/."""
import os, glob, json, gzip, shutil, numpy as np, pandas as pd
E = "/home/claude/ext"; A, B = 1675209600, 1690848000; os.makedirs(f"{E}/m5_asli", exist_ok=True)
S = {p: p + "c" for p in "EURUSD GBPUSD USDJPY AUDUSD USDCAD USDCHF NZDUSD EURJPY GBPJPY AUDJPY EURGBP EURCHF AUDNZD AUDCAD NZDJPY".split()}; S.update(SPXUSD="US500m", NSXUSD="USTECm", UKXGBP="UK100m", JPXJPY="JP225m", AUXAUD="AUS200m", WTIUSD="USOILm", BCOUSD="UKOILm")
for p, s in S.items():
    f = f"{E}/m5/{p}.npz"; g = f"{E}/m5_asli/{p}.npz"
    if not os.path.exists(g): shutil.copy(f, g)
    z = np.load(g); H = {k: z[k] for k in "tohlcn"}; X = [np.load(q) for q in sorted(glob.glob(f"{E}/x23/{s}_2023_*.npz"))]; assert len(X) == 6, p; N = {k: np.concatenate([x[k] for x in X]) for k in "tohlcn"}; k = (N["t"] >= A) & (N["t"] < B); N = {q: v[k] for q, v in N.items()}
    _, i, j = np.intersect1d(H["t"], N["t"], return_indices=True); r = H["c"][i] / N["c"][j]; rasio = np.median(r) if p not in list(S)[:15] else 1.0; dl = np.diff(np.log(H["c"][i])), np.diff(np.log(N["c"][j])); ok = np.diff(H["t"][i]) == 300
    print(p, "sama", len(i), "rasio", round(float(np.median(r)), 5), "korelasi 5mnt", round(float(np.corrcoef(dl[0][ok], dl[1][ok])[0, 1]), 4), "beda bp p50", round(float(np.median(np.abs(r / np.median(r) - 1))) * 1e4, 2), "candle", int(((H["t"] >= A) & (H["t"] < B)).sum()), "->", len(N["t"]))
    m = (H["t"] < A) | (H["t"] >= B); O = {}
    for q in "tohlcn": O[q] = np.concatenate([H[q][m], N[q] * (rasio if q in "ohlc" else 1)])
    o = np.argsort(O["t"], kind="stable"); np.savez_compressed(f, **{q: v[o] for q, v in O.items()})
    if p in list(S)[:7]:
        for folder in ("m5json10", "m5json"):
            jf = f"{E}/{folder}/{p}.json.gz"
            if not os.path.exists(jf): continue
            if not os.path.exists(jf + ".asli"): shutil.copy(jf, jf + ".asli")
            D = json.load(gzip.open(jf + ".asli")); D = [x for x in D if not (A <= x[0] < B)] + [[int(a)] + [round(float(v), 6) for v in b] for a, *b in zip(*(N[q] for q in "tohlc"))]; D.sort(key=lambda x: x[0]); json.dump(D, gzip.open(jf, "wt", compresslevel=3))
