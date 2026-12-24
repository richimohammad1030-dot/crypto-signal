"""TRIO = tiga edge FX yang aturannya sudah lolos di tiga masa terpisah: SUSULAN TP 1R (+LANJUT), gotobi beli, gotobi balik. Aturan persis push 22 Des (fx_h4.tp1, fx_k1.K1/K2); tidak ada setelan baru.
Tahap: python trio.py bahan | python trio.py nilai"""
import os, sys, glob, pickle, shutil; H0 = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H0 + "/../../.."); FXD = os.environ.setdefault("FXD", os.path.expanduser("~/fxd"))
sys.path[:0] = [H0, R, R + "/riset", R + "/riset/massal", R + "/forex_major", R + "/riset/fx/eksperimen"]; from alat import *
def tambal():
    """HistData Feb-Jul 2023 cacat -> candle dari tick akun Cent (bekal/tick_*.npz), yang juga menyambung data sesudah HistData berakhir."""
    A, B = TS("2023-02-01"), TS("2023-08-01"); os.makedirs(f"{FXD}/m5_asli", exist_ok=True)
    for p in MAYOR:
        f, g = f"{FXD}/m5/{p}.npz", f"{FXD}/m5_asli/{p}.npz"
        if not os.path.exists(g): shutil.copy(f, g)
        z, x = np.load(g), np.load(f"{H0}/bekal/tick_{p}.npz"); T0, T1 = z["t"].astype(np.int64), x["t"].astype(np.int64); m = (T0 < A) | (T0 >= B); k = ((T1 >= A) & (T1 < B)) | (T1 > T0[-1]); O = {q: np.concatenate([z[q][m].astype(float), x[q][k].astype(float)]) for q in "ohlc"}; O["t"] = np.concatenate([T0[m], T1[k]])
        o = np.argsort(O["t"], kind="stable"); np.savez_compressed(f, **{q: v[o] for q, v in O.items()})
def bahan():
    tambal(); import t7_keluar_fx as T, backtest as B, fx_live as FL; L = []
    for p in FL.PAIRS:
        z = np.load(f"{FXD}/m5/{p}.npz"); x = B.Pair(p, np.column_stack([z[k] for k in "tohlc"])); L += T.mentah([x]); print(p, len(L), flush=True)
    pickle.dump(L, open(f"{FXD}/sus_mentah.pkl", "wb"))
def susulan(mb=.10, tp=1.0, jam=14, cap=3):
    out = []
    for x in pickle.load(open(f"{FXD}/sus_mentah.pkl", "rb")):
        if x["strat"] not in ("SUS", "B3") or (x["strat"] != "B3" and x["t0"] % HARI >= jam * 3600) or x["sp"] > mb: continue
        q = P(x["pair"]); t, h, l = q.t, q.h, q.l; i, j = np.searchsorted(t, x["t0"]) + 1, np.searchsorted(t, x["t1"]); d, e = x["d"], float(x["e"]); g = e + d * tp * float(x["r0"]); r, u = float(x["r"]), x["t1"]
        if j > i:
            b = (h[i:j - 1] >= g) if d > 0 else (l[i:j - 1] <= g)
            if b.any(): r, u = tp - float(x["sp"]), int(t[i + b.argmax()]) + 300
        out.append(dict(t0=float(x["t0"]), t1=float(u), r=r, rs=r - .05, b=float(x["sp"]), s="SUS", p=x["pair"], u=d * (1 if x["pair"].startswith("USD") else -1)))
    out.sort(key=lambda x: x["t0"]); buka, ok = [], []
    for x in out:
        buka = [y for y in buka if y["t1"] > x["t0"]]
        if sum(y["u"] == x["u"] for y in buka) >= cap: continue
        buka.append(x); ok.append(x)
    return ok
def gotobi2():
    from r7 import gotobi; x = P("USDJPY"); A, B = [], []
    for g in sorted(gotobi()):
        a = x.D.atr0.get(g, np.nan)
        for L, ts0, d, ts1, s in ((A, (g - (3 if (g + 3) % 7 == 0 else 1)) * HARI + 18 * 3600, 1, g * HARI + 3300, "GB"), (B, g * HARI + 3300, -1, g * HARI + 3 * 3600, "GR")):
            y = trade(x, ts0, d, .5 * a, ts1)
            if y: y["rs"] = y["r"] - .05; y["s"] = s; L.append(y)
    return A, B
def t1t8(T, a, b, risk, kol="r"):
    y = sorted([z for z in T if z["t0"] >= TS(f"{a}-01-01") and z["t1"] < TS(f"{b}-01-01")], key=lambda z: z["t1"]); r = np.array([z[kol] for z in y]) * risk; t = pd.to_datetime([z["t1"] for z in y], unit="s"); d = pd.Series(r, t.floor("D")).groupby(level=0).sum()
    e = np.cumprod(1 + d.values / 100); dd = (1 - e / np.maximum.accumulate(np.maximum(e, 1))).max() * 100; th = d.groupby(d.index.year).sum(); run = mx = 0
    for v in r: run = run + 1 if v < 0 else 0; mx = max(mx, run)
    n = (min(TS(f"{b}-01-01"), UJI[1]) - TS(f"{a}-01-01")) / (7 * HARI); pf = r[r > 0].sum() / -r[r < 0].sum(); wr = (r > 0).mean(); pt = r.sum() / (n / 52.18); full = d.reindex(pd.bdate_range(f"{a}-01-01", min(pd.Timestamp(f"{b - 1}-12-31"), pd.Timestamp("2026-11-13"))).union(d.index), fill_value=0)
    ok = dict(T1=bool((th > 0).all()), T3=pf > 1.1, T4=wr >= .4, T5=pt >= 10, T6=dd <= 20, T7=mx <= 10, T8=len(y) / n >= 3)
    print(f"  {a}-{b - 1} {kol:<2} risiko {risk:.2f}% {pt:+5.1f}%/thn DD {dd:4.1f} PF {pf:.2f} WR {wr:.2f} runtun {mx} {len(y) / n:.1f}/mgg Sharpe {full.mean() / full.std() * 260 ** .5:.2f} | {sum(ok.values())}/7 gagal {[k for k, v in ok.items() if not v]} | minus {({int(k): round(v, 1) for k, v in th.items() if v <= 0})}"); return ok
def monitor(T):
    """Monitor edge baku proyek (T2; aturan M2 22 Des, tidak disetel): PF 365 hari per gaya < 1 dari trade yang sudah tutup (min 20) -> 0,5x."""
    out = []
    for z in sorted(T, key=lambda z: z["t0"]):
        h = [y["r"] for y in T if y["s"] == z["s"] and z["t0"] - 365 * HARI <= y["t1"] <= z["t0"]]; rugi = -sum(v for v in h if v < 0); w = .5 if len(h) >= 20 and sum(v for v in h if v > 0) < rugi else 1.0
        out.append(dict(z, r=z["r"] * w, rs=z["rs"] * w))
    return out
def mesin_akhir(pelengkap):
    """Penilaian mesin FX baru: TRIO + pelengkap SAH (daftar trade dict t0,t1,r,rs,s), risiko rata, monitor baku. Dipanggil SEKALI per susunan; catat di BUKA_UJI.md."""
    T = monitor(susulan() + sum(gotobi2(), []) + list(pelengkap)); print("TRIO + pelengkap")
    for r in (.75, .6): ok = t1t8(T, 2015, 2027, r); t1t8(T, 2015, 2027, r, "rs")
    t1t8(T, 2006, 2015, .75); return ok
if __name__ == "__main__":
    if sys.argv[1] == "bahan": bahan()
    else:
        S = susulan(); A, B = gotobi2()
        for nm, T in (("SUS TP1", S), ("gotobi beli", A), ("gotobi balik", B), ("TRIO", S + A + B), ("TRIO + monitor", monitor(S + A + B))):
            print(nm); [t1t8(T, a, b, .75) for a, b in ((2006, 2011), (2011, 2015), (2015, 2027))]; t1t8(T, 2015, 2027, .75, "rs")
