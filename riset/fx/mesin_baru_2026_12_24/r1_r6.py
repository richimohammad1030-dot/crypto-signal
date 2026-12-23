import sys; from alat import *
def r1(N=36, Z=2.5):
    T = []
    for p in ("EURGBP","EURCHF","GBPCHF","EURCAD","GBPCAD","CADCHF","USDCHF","USDCAD","EURUSD","GBPUSD"):
        if p not in CENT: continue
        x = P(p); c = pd.Series(x.c); m = c.rolling(N).mean().values; s = c.rolling(N).std().values; z = (x.c - m) / s; h = x.t // 3600 % 24; B = spread(p)[h]; dist = np.abs(x.c - m)
        k = np.flatnonzero((np.abs(z) >= Z) & (dist >= 3 * B) & ((h >= 22) | (h < 5)) & np.isfinite(z)); bebas = 0
        for i in k:
            if i + 1 >= len(x.t) or x.t[i] < bebas or x.t[i + 1] - x.t[i] > 600: continue
            d = -int(np.sign(z[i])); e = x.o[i + 1]; tp = m[i]
            if d * (tp - e) <= 0: continue
            ts = x.t[i + 1]; tutup = (ts + 2 * 3600) // HARI * HARI + 7 * 3600; y = trade(x, ts, d, 2 * abs(tp - e), tutup, tp=tp, i0=i + 1)
            if y: T.append(y); bebas = y["t1"] + 1
    return T
def r2(mode, sz, tpx=None):
    T = []
    for p in MAYOR:
        x = P(p); G = .5 if p.endswith("JPY") else .01; at = x.D.atr0; terakhir = {}
        L0 = np.floor(x.l / G).astype(int); H0 = np.floor(x.h / G).astype(int); h = x.t // 3600 % 24; bebas = 0; n = len(x.t); A = at.reindex(x.d).values; kel = np.flatnonzero(H0 > L0 - (np.abs(x.l / G - np.round(x.l / G)) < 1e-9))
        sentuh = {}
        for i in range(1, n):
            a, b = L0[i], H0[i]; dek = set(range(a, b + 2)); jam = 7 <= h[i] < 17 and np.isfinite(A[i]) and (x.d[i] + 3) % 7 < 5
            if jam and x.t[i] >= bebas:
                for q in dek:
                    lv = q * G
                    if x.t[i] - sentuh.get(q, 0) < HARI: continue
                    if mode == "tembus":
                        for d in (1, -1):
                            e = lv + d * .03 * A[i]
                            if d * (x.o[i] - lv) < 0 and ((d > 0 and x.h[i] >= e) or (d < 0 and x.l[i] <= e)):
                                y = trade(x, x.t[i], d, sz * A[i], x.t[i] + 4 * 3600, tp=e + d * sz * A[i], e=e, i0=i)
                                if y: T.append(y); bebas = y["t1"] + 1
                                break
                    else:
                        for d in (1, -1):                                                   # d=1: harga di atas level, turun mendekat -> beli
                            e = lv + d * .02 * A[i]
                            if d * (x.o[i] - e) > 0 and ((d > 0 and x.l[i] <= e) or (d < 0 and x.h[i] >= e)):
                                y = trade(x, x.t[i], d, .15 * A[i], x.t[i] + 4 * 3600, tp=e + d * sz * A[i], e=e, i0=i)
                                if y: T.append(y); bebas = y["t1"] + 1
                                break
                    if x.t[i] < bebas: break
            for q in range(a, b + 1):
                if x.l[i] <= q * G <= x.h[i]: sentuh[q] = x.t[i]
            if x.l[i] <= (b + 1) * G <= x.h[i]: sentuh[b + 1] = x.t[i]
    return T
def kuat():
    C = pd.DataFrame({p: P(p).D.c.where(P(p).D.n >= 200) for p in SEMUA}).ffill(limit=5); return np.log(C)
def r3(mode, par, H, K=2):
    LC = kuat(); T = []; idx = LC.index.values; R = lambda L: pd.DataFrame({m: pd.concat([(LC[p] - LC[p].shift(L)) * (1 if p[:3] == m else -1) for p in SEMUA if m in (p[:3], p[3:])], axis=1).mean(axis=1) for m in MU})
    S = sum(R(L).rank(axis=1) for L in par) if mode == "mom" else -R(par[0])
    k = [j for j in range(1, len(idx)) if (idx[j] + 3) % 7 == 0] if mode == "mom" else list(range(1, len(idx), H))
    if mode == "mom" and H > 5: k = k[::H // 5]
    for j in k:
        s = S.iloc[j - 1]                                                                    # hanya tutup hari sebelumnya
        if s.isna().any(): continue
        u = s.sort_values().index; ts = int(idx[j]) * HARI; akhir = int(idx[min(j + H, len(idx) - 1)]) * HARI
        for a in u[-K:]:
            for b in u[:K]:
                p, d = (a + b, 1) if a + b in SEMUA else (b + a, -1)
                if p not in CENT: continue
                x = P(p); at = x.D.atr0.get(idx[j], np.nan); y = trade(x, ts, d, 3 * at, akhir)
                if y: T.append(y)
    return T
def r4(th):
    T = []
    for p in CENT:
        x = P(p); g = np.flatnonzero(np.diff(x.t) > 36 * 3600)
        for i in g:
            c0 = x.c[i]; j = i + 1; dn = x.d[j]; a = x.D.atr0.get(dn, np.nan); gp = x.o[j] - c0
            if not np.isfinite(a) or abs(gp) < th * a: continue
            ts = x.t[j] + 3600; m = x.i(ts)
            if m >= len(x.t): continue
            d = -int(np.sign(gp)); sisa = d * (c0 - x.o[m])
            if sisa <= .05 * a: continue
            y = trade(x, ts, d, 1.5 * sisa, (dn + 1) * HARI, tp=c0, k=2.0)
            if y: T.append(y)
    return T
def r5(Ls):
    T = []
    for p in CENT + ["XAGUSD", "WTIUSD"]:
        x = P(p); c = np.log(x.D.c); s = sum(np.sign(c - c.shift(L)) for L in Ls) / len(Ls); idx = x.D.index.values
        k = [j for j in range(1, len(idx)) if (idx[j] + 3) % 7 == 0]
        for a, j in enumerate(k[:-1]):
            v = s.iloc[j - 1]
            if not np.isfinite(v) or abs(v) < .3: continue
            y = trade(x, int(idx[j]) * HARI, int(np.sign(v)), 3 * x.D.atr0.iloc[j], int(idx[k[a + 1]]) * HARI)
            if y: y["r"] *= abs(v); y["rs"] *= abs(v); T.append(y)
    return T
def r6(th, H):
    T = []
    for p in CENT:
        x = P(p); idx = x.D.index.values; g = (x.D.c - x.D.c.shift()) / x.D.atr0; g = g.where(x.D.n >= 200)
        for j in np.flatnonzero(np.abs(g.values) >= th):
            if j + 1 >= len(idx): continue
            y = trade(x, int(idx[j + 1]) * HARI, -int(np.sign(g.iloc[j])), x.D.atr.iloc[j], int(idx[min(j + 1 + H, len(idx) - 1)]) * HARI)
            if y: T.append(y)
    return T
KEL = {"R1": [("R1 sepi N36 z2,5", lambda: r1()), ("  N36 z2", lambda: r1(36, 2.)), ("  N36 z3", lambda: r1(36, 3.)), ("  N24 z2,5", lambda: r1(24)), ("  N72 z2,5", lambda: r1(72))],
 "R2a": [("R2a tembus .25", lambda: r2("tembus", .25)), ("  .15", lambda: r2("tembus", .15)), ("  .35", lambda: r2("tembus", .35))],
 "R2b": [("R2b pantul .20", lambda: r2("pantul", .20)), ("  .15", lambda: r2("pantul", .15)), ("  .30", lambda: r2("pantul", .30))],
 "R3a": [("R3a momentum H5", lambda: r3("mom", (5, 10, 20), 5)), ("  H3", lambda: r3("mom", (5, 10, 20), 3)), ("  H10", lambda: r3("mom", (5, 10, 20), 10))],
 "R3b": [("R3b nilai 3 thn", lambda: r3("nilai", (780,), 20)), ("  2 thn", lambda: r3("nilai", (520,), 20)), ("  5 thn", lambda: r3("nilai", (1300,), 20))],
 "R4": [("R4 gap .15", lambda: r4(.15)), ("  .10", lambda: r4(.10)), ("  .25", lambda: r4(.25))],
 "R5": [("R5 tren 20/60/120", lambda: r5((20, 60, 120))), ("  10/30/60", lambda: r5((10, 30, 60))), ("  60/120/250", lambda: r5((60, 120, 250)))],
 "R6": [("R6 kejutan 2,0 24j", lambda: r6(2., 1)), ("  1,5", lambda: r6(1.5, 1)), ("  2,5", lambda: r6(2.5, 1)), ("  48j", lambda: r6(2., 2))]}
if __name__ == "__main__":
    import pickle; uji = "--uji" in sys.argv; pil = [a for a in sys.argv[1:] if a in KEL] or list(KEL)
    for k in pil:
        for nm, f in KEL[k]:
            T = f(); lapor(nm, T, uji)
            if nm.startswith("R"): pickle.dump(T, open(f"{FXD}/{k}.pkl", "wb"))
