import os, sys, pickle, itertools, numpy as np, pandas as pd
os.environ["FX_DATA"] = "../../ext/m5json10/{pair}.json.gz"; H = os.path.dirname(os.path.abspath(__file__)); EX = os.path.join(H, "..", "fx", "eksperimen"); sys.path[:0] = [H, EX]
import t7_keluar_fx as T, backtest as B, fx_live as FL, inti, fx as BANK, keluarga_usulan as KU, port_trade as PT, bongkar as K
AK = 1794441600; data = [B.load(p) for p in FL.PAIRS]; base = [x for x in T.mentah(data) if x["t0"] < AK]; jl = T.pembuat_jalur(data); FE = KU._fitur(BANK.Mesin(data))
yr = lambda x: inti.tahun(x["t0"]); rg = lambda x: (FE.get((x["pair"], x["t0"] // 86400)) or {}).get("rng5")
th = {Y: np.quantile([rg(x) for x in base if x["strat"] == "SUS" and yr(x) < Y and rg(x) is not None] or [9], .8) if Y > 2011 else 9 for Y in range(2010, 2027)}
print("n", len(base), {s: {Y: round(sum(x["r"] for x in base if x["strat"] == s and yr(x) == Y), 1) for Y in range(2010, 2027)} for s in ("N3", "SUS", "B3")})
LP = {"0": None, "k75": (.75, .4, 1.5, .5), "k50": (.5, .2, None, 0), "k30": (.3, .15, None, 0)}; R = {}
def batas(tr, cap):
    n = {}; out = []
    for x in sorted(tr, key=lambda x: x["t0"]):
        u = x["d"] * (1 if x["pair"].startswith("USD") else -1); k = (x["t0"] // 86400, u); n[k] = n.get(k, 0) + 1
        if n[k] <= cap: out.append(x)
    return out
for cap, (ln, l) in itertools.product((2, 3, 99), LP.items()):
    tr = base if l is None else T.lapis(base, jl, *l)
    for rf in (0, 1): R[(ln, rf, cap)] = [dict(t0=int(x["t0"]), t1=int(x["t1"]), r=float(x["r"]), w=1.0, strat=x["strat"], pair=x["pair"]) for x in batas([q for q in tr if not (rf and q["strat"] == "SUS" and rg(q) is not None and rg(q) > th[yr(q)])], cap) if not (rf and x["strat"] == "SUS" and rg(x) is not None and rg(x) > th[yr(x)])]
def tingkat(p, mode):
    """1 trade = satu periode arah (tanda jumlah 3 horizon); ukuran 1/3 atau 1 mengikuti |jumlah|, disesuaikan di 07:00. SL 3 ATR dari entry rata awal."""
    d = K.d1(p); c = d.c; s = sum(np.sign(c / c.shift(n) - 1) for n in (20, 60, 120)).shift(1).fillna(0).values / 3; A = PT.atr(p).values; o, h, l, cl, ix = d.o.values, d.h.values, d.l.values, d.c.values, d.index; out = []; k = 0; mati = 0
    for i in range(125, len(ix)):
        g = np.sign(s[i])
        if k and g != k: x["r"] += k * u * (o[i] - last) / r0 - bi * u; x["t1"] = PT.ts(ix[i]); out.append(x); k = 0
        if mati and g != mati: mati = 0
        if k and abs(s[i]) != u: x["r"] += k * u * (o[i] - last) / r0 - bi * abs(abs(s[i]) - u); last = o[i]; u = abs(s[i])
        if not k and g and g != mati and A[i] > 0: k = g; u = abs(s[i]); r0 = 3 * A[i]; sp = o[i] - k * r0; last = o[i]; bi = K.biaya(p, o[i]) * o[i] / r0 / 2; x = dict(t0=PT.ts(ix[i]), r=-bi * u, w=1.0, strat="TR", pair=p, sw=0.0)
        if k:
            if (l[i] <= sp if k > 0 else h[i] >= sp): q = sp if (o[i] - sp) * k > 0 else o[i]; x["r"] += k * u * (q - last) / r0 - bi * u; x["t1"] = PT.ts(ix[i]) + 43200; out.append(x); mati = k; k = 0; continue
            x["r"] += k * u * (cl[i] - last) / r0; last = cl[i]; x["sw"] += float(K.swap(p, ix[i:i + 1], pd.Series([k * u], ix[i:i + 1]), 1).iloc[0]) * (min((ix[i + 1] - ix[i]).days, 4) if i + 1 < len(ix) else 1) * o[i] / r0
    return out
TR = [y for p in ["XAUUSD"] + K.IDX + K.KOM for y in tingkat(p, 0) if y["t0"] < AK]
def no1(p):
    out = []; hari = set()
    for x in sorted(PT.noise(p), key=lambda x: x["t0"]):
        h = x["t0"] // 86400
        if h in hari: continue
        hari.add(h); out.append(dict(t0=x["t0"], t1=x["t1"], r=x["r"] / x["r0"], w=1.0, strat="NO", pair=p, sw=.01))       # r0 = 1% harga
    return out
NO = no1("NSXUSD"); st = lambda t, a, b: inti.nilai(t, 1.0, f"{a}-01-01", f"{b}-01-01")
for nm, t in (("TR", TR), ("NO1", NO)):
    n = st(t, 2011, 2019); print(nm, "IS 2011-18:", f"n/thn {n['n'] / 8:.0f} WR {n['wr']:.2f} PF {n['pf']:.2f} R/thn {n['rthn']:+.1f} DD {n['ddR']:.1f}R")
pickle.dump((R, TR, NO), open("/home/claude/ext/f4_bahan.pkl", "wb"))
