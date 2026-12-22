"""M4: mesin M3 + biaya indeks nyata + pelatihan FX sejak 2003 + penambang musiman (S, SI). EXT=/home/claude/extx."""
import os, sys, pickle, itertools, numpy as np, pandas as pd
os.environ.setdefault("EXT", "/home/claude/extx"); H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H0, os.path.join(H0, "..", "fx", "eksperimen"), os.path.join(H0, "..", "massal")]
import bongkar as K, fx_h1 as A, fx_k1 as KK, fx_h4 as H4, fx_h10 as X, fx_m2 as M, fx_m3 as M3, fx_h2 as G, fx_f1 as F, inti, t7_keluar_fx as T, backtest as B, fx_live as FL
AK = 1794441600; IDX = ("SPXUSD", "NSXUSD"); KK.H = pd.bdate_range("2001-02-01", "2026-11-12"); M.HB = KK.H
def _gt():
    S = set(); tt = lambda d: d.weekday() > 4 or KK.jpholiday.is_holiday(d) or (d.month, d.day) in ((12, 31), (1, 2), (1, 3))
    for y in range(2001, 2027):
        for m in range(1, 13):
            for g in (5, 10, 15, 20, 25, 30):
                try: d = KK.dt.date(y, m, g)
                except ValueError: continue
                while tt(d): d -= KK.dt.timedelta(1)
                S.add(d)
    return sorted(pd.Timestamp(d) for d in S if pd.Timestamp("2001-02-01") <= pd.Timestamp(d) <= KK.H[-1])
KK.GT = _gt()
def ubah(L, nm, st):
    o = []
    for x in L:
        if x["t0"] >= AK: continue
        r0 = float(x["r"]); r = r0 + (x.get("cr", 0) * (1.5 - .8) / 1.5 if x["pair"] in IDX else 0); o.append(dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(r), rs=r0 - st, s=nm, p=x["pair"], u=x.get("u", 0)))
    return sorted(o, key=lambda x: x["t0"])
def sus_mentah():
    f = K.EXT + "/sus_mentah_x.pkl"
    if os.path.exists(f): return pickle.load(open(f, "rb"))
    L = []
    for p in FL.PAIRS: z = np.load(f"{K.EXT}/m5/{p}.npz"); P = B.Pair(p, np.column_stack([z[k] for k in "tohlc"])); y = [x for x in T.mentah([P]) if x["t0"] < AK]; L += y; print("mentah", p, len(y), flush=True)
    pickle.dump(L, open(f, "wb")); return L
def musiman(P, mulai, tmin=3.5, nmin=100, maks=10):
    """WF: pilihan tahun Y hanya dari hari < 1 Jan Y. Kembalikan trade tahun Y dst."""
    D = KK.H; HH = list(range(0, 22, 2)); GTs = set(KK.GT); per = D.to_period("M"); r1 = pd.Series(1, D).groupby(per).cumsum().values; r2 = pd.Series(1, D[::-1]).groupby(per[::-1]).cumsum().values[::-1]; r2 = r2.copy(); r2[per == per[-1]] = 99
    HR = dict(semua=np.ones(len(D), bool), **{f"d{i}": D.dayofweek == i for i in range(5)}, gotobi=np.array([d in GTs for d in D]), akhir=r2 == 1, awal=r1 <= 3); R = {}
    for p in P:
        O = {h: M._px(p, D, "UTC", h, 0) for h in HH}; a = np.array([KK.atr(p, int(d.timestamp())) for d in D]); c = np.array([K.biaya(p, x) if np.isfinite(x) else np.nan for x in O[8]])
        for h in range(0, 20, 2):
            for L in (2, 4, 6, 8):
                if h + L <= 20: g = O[h + L] / O[h] - 1; af = a / O[h]; R[(p, h, L)] = (g / af, c / af)
    out, PL = [], {}
    for Y in range(mulai, 2027):
        m = np.asarray(D < pd.Timestamp(Y, 1, 1)); C = []
        for (p, h, L), (g, c) in R.items():
            for nm, hh in HR.items():
                k = m & hh & np.isfinite(g) & np.isfinite(c); n = k.sum()
                if n < nmin: continue
                v = g[k]; mu, sd, cc = v.mean(), v.std(), c[k].mean(); s = np.sign(mu); t = (abs(mu) - cc) / sd * n ** .5
                if t >= tmin: C.append((t, p, h, L, nm, int(s)))
        pk = []
        for q in sorted(C, reverse=True):
            if len(pk) >= maks: break
            if any(q[1] == z[1] and q[2] < z[2] + z[3] and z[2] < q[2] + q[3] for z in pk): continue
            pk.append(q)
        PL[Y] = [(round(q[0], 1),) + q[1:] for q in pk]
        for t, p, h, L, nm, s in pk:
            for i in np.flatnonzero(HR[nm] & (D.year == Y)): out += KK.tr(p, KK.U(D[i], "UTC", h), s, 1.0, KK.U(D[i], "UTC", h + L), "S")
    return out, PL
def kolam():
    P = {}; HB = sus_mentah(); g = lambda nm, L, st: P.__setitem__(nm, ubah(L, nm, st))
    s = H4.tp1(HB, ("SUS", "B3"), .10, 1.0); P["SUS"] = G.cap(ubah(s, "SUS", .05), 3)
    n = ubah(X.NO[(.6, .2)], "NO", .03); run = 0; L = []
    for x in n:
        if run < 3: L.append(x)
        run = run + 1 if x["r"] < 0 else 0
    P["NO"] = L; g("DIP", [y for p in IDX for y in A.dip(p, 15)], .03); g("BS", [y for p in ("AUDNZD", "AUDCAD", "EURGBP", "EURCHF") for y in A.silang(p, 2.0)], .05); g("ML", [y for p in IDX for y in A.malam(p, "turun")], .03)
    O = pickle.load(open("/home/claude/ext/h6_mentah.pkl", "rb")); g("SX", H4.tp1(O["SX"], ("SUS", "B3"), .10), .05); g("OIL", H4.tp1(O["OIL"], ("SUS", "B3"), .10), .05)
    for nm, f, a in (("K1", KK.K1, (18,)), ("K2", KK.K2, (3, 0)), ("K3", KK.K3, (20, 30)), ("K4", KK.K4, (8,)), ("K5", KK.K5, (0,)), ("K6", KK.K6, (12,)), ("K7", KK.K7, (3,)), ("K8", KK.K8, (0,))): g(nm, f(*a), .03 if nm == "K8" else .05)
    for nm, f in (("N1", M.N1), ("N2", M.N2), ("N3", M.N3), ("N4", M.N4), ("N5", M.N5), ("N6", M.N6), ("N7", M.N7), ("Q1", M3.Q1), ("Q2", M3.Q2), ("Q3", M3.Q3), ("Q4", M3.Q4), ("Q5", M3.Q5)): g(nm, f(), M.ST.get(nm, {"Q1": .03, "Q2": .03, "Q3": .05, "Q4": .03, "Q5": .03}.get(nm)))
    a, PA = musiman(FL.PAIRS + ["EURJPY", "GBPJPY", "AUDJPY", "EURGBP", "EURCHF"], 2006); b, PB = musiman(list(IDX), 2014); g("S", a, .05); g("SI", b, .03)
    for y in (2006, 2011, 2015, 2019, 2023, 2026): print("pilihan S", y, PA[y]); 
    for y in (2015, 2019, 2023, 2026): print("pilihan SI", y, PB[y])
    return P
def ring(t, a, b):
    y = [x for x in t if G.TS(a) <= x["t0"] < G.TS(b)]
    if len(y) < 10: return "-"
    r = np.array([x["r"] for x in y]); s = pd.Series(r, [x["t1"] // 86400 for x in y]).groupby(level=0).sum(); D = (b - a) * 365.25; return f"n/thn {len(r) / (b - a):.0f} WR {(r > 0).mean():.2f} avgR {r.mean():+.3f} Sharpe {s.sum() / D / np.sqrt((s ** 2).sum() / D) * 365.25 ** .5:.2f}"
def awal(TH):                                                                 # pelatihan mulai TH utk semua gaya (gaya indeks memang baru ada 2010+)
    src = open(os.path.join(H0, "fx_m2.py")).read(); return src
if __name__ == "__main__":
    P = kolam(); pickle.dump(P, open(K.EXT + "/kolam4.pkl", "wb"))
    for nm in P: print(f"{nm:<4} 2001-10: {ring(P[nm], 2001, 2011)} | 2011-18: {ring(P[nm], 2011, 2019)}")
