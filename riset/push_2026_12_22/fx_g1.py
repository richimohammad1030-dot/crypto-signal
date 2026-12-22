import os, sys, pickle, numpy as np
os.environ["FX_DATA"] = "../../ext/m5json10/{pair}.json.gz"; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "fx", "eksperimen")]
import t7_keluar_fx as T, backtest as B, fx_live as FL, inti
P7 = {p: B.load(p) for p in FL.PAIRS}; base = [x for x in T.mentah(list(P7.values())) if x["t0"] < 1794441600]; pickle.dump(base, open("/home/claude/ext/fx_base10.pkl", "wb"))
US = lambda p: 1 if p.startswith("USD") else -1; D = {}
for p, P in P7.items():
    d = P.d1; A = B.atr(d); A1 = B.atr(d, 100); D[p] = dict(day=(d["t"] // 86400).astype(int), c=d["c"], h=d["h"], l=d["l"], A=A, A1=A1, ix={int(x): i for i, x in enumerate(d["t"] // 86400)})
def usdmom(j_day, n):
    z = []
    for p, q in D.items():
        i = np.searchsorted(q["day"], j_day) - 1
        if i > n + 60: z.append(US(p) * (q["c"][i] - q["c"][i - n]) / q["A"][i] / n ** .5)
    return np.mean(z) if z else np.nan
F = []
for x in base:
    if x["strat"] != "SUS": continue
    p, q, d = x["pair"], D[x["pair"]], x["d"]; day = x["t0"] // 86400; j = np.searchsorted(q["day"], day) - 1
    if j < 130: continue
    c, A = q["c"], q["A"][j]; P = P7[p]; a, b = np.searchsorted(P.t, day * 86400), np.searchsorted(P.t, day * 86400 + 8 * 3600); op = P.o[a]; now = P.c[b - 1]; wk = (q["day"] + 3) // 7; m = np.flatnonzero(wk == (day + 3) // 7 - 1)
    lv = q["h"][m] if d > 0 else -q["l"][m]; um = day - q["day"][m[np.argmax(lv)]] if len(m) else np.nan
    F.append(dict(r=x["r"], t0=x["t0"], pair=p, tren=d * np.mean([np.sign(c[j] - c[j - n]) for n in (20, 60, 120)]), mom20=d * (c[j] - c[j - 20]) / A, usd5=d * US(p) * usdmom(day, 5), usd20=d * US(p) * usdmom(day, 20), vol=q["A"][j] / q["A1"][j],
        rng5=(q["h"][j - 4:j + 1].max() - q["l"][j - 4:j + 1].min()) / A, jarak=abs(x["e"] - now) / A, hari_ini=d * (now - op) / A, biaya=x["sp"], dow=(day + 3) % 7, umur=um, sma50=d * (c[j] - c[j - 49:j + 1].mean()) / A, rngpagi=(P.h[a:b].max() - P.l[a:b].min()) / A, jam=x["t0"] % 86400 // 3600))
pickle.dump(F, open("/home/claude/ext/fx_g1.pkl", "wb")); yr = np.array([inti.tahun(x["t0"]) for x in F]); r = np.array([x["r"] for x in F]); print("n", len(F))
for k in F[0]:
    if k in ("r", "t0", "pair"): continue
    v = np.array([float(x[k]) for x in F]); I = (yr <= 2018) & np.isfinite(v); q1, q2 = np.quantile(v[I], [1 / 3, 2 / 3]); o = []
    for w in ((2010, 2014), (2015, 2018), (2010, 2018)):
        s = (yr >= w[0]) & (yr <= w[1]) & np.isfinite(v); lo, hi = r[s & (v <= q1)], r[s & (v > q2)]; mi = r[s & (v > q1) & (v <= q2)]; o.append((lo.mean(), mi.mean() if len(mi) else np.nan, hi.mean(), (hi.mean() - lo.mean()) / np.sqrt(lo.var() / len(lo) + hi.var() / len(hi))))
    ok = np.sign(o[0][2] - o[0][0]) == np.sign(o[1][2] - o[1][0]) and abs(o[2][3]) >= 2
    print(f"{k:<9} tertil q {q1:+.2f} {q2:+.2f} | " + " | ".join(f"{a:+.2f} {b:+.2f} {c_:+.2f} t{t:+.1f}" for a, b, c_, t in o), "<== PAKAI" if ok else "")
