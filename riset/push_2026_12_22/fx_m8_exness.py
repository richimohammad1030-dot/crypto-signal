"""Penguji kedua: 7 mayor 2019-01..2026-11 dari tick akun Cent Exness; biaya = spread rata2 5 menit saat masuk & keluar + 0,2 pip."""
import os, sys, glob, pickle, numpy as np, pandas as pd
os.environ["EXT"] = "/home/claude/extz"; H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H0)
MJ = "EURUSD GBPUSD USDJPY AUDUSD USDCAD USDCHF NZDUSD".split(); A0, A1 = 1546300800, 1795996800; S = {}
for p in MJ:
    X = [np.load(q) for q in sorted(glob.glob(f"/home/claude/ext/exm/{p}c_*.npz"))]; N = {k: np.concatenate([x[k] for x in X]) for k in "tohlcns"}; o = np.argsort(N["t"]); N = {k: v[o] for k, v in N.items()}; k = (N["t"] >= A0) & (N["t"] < A1); N = {q: v[k] for q, v in N.items()}
    z = np.load(f"/home/claude/extx/m5/{p}.npz"); m = z["t"] < A0; f = f"/home/claude/extz/m5/{p}.npz"
    if os.path.islink(f): os.remove(f); np.savez_compressed(f, **{q: np.concatenate([z[q][m], N[q]]) for q in "tohlcn"})
    S[p] = (N["t"], N["s"]); _, i, j = np.intersect1d(z["t"], N["t"], return_indices=True); r = np.abs(z["c"][i] / N["c"][j] - 1); ix = pd.to_datetime(N["t"][j], unit="s"); print(p, "beda bp p50", round(float(np.median(r)) * 1e4, 2), "p99", round(float(np.quantile(r, .99)) * 1e4, 1), "candle HistData/Exness", int((z["t"] >= A0).sum()), len(N["t"]), flush=True)
import fx_m4 as Q, bongkar as K, fx_h2 as G, fx_m8 as M8
def nyata(P):
    for nm, L in P.items():
        for x in L:
            p = x["p"]
            if p not in S or x["t0"] < A0 or nm not in ("SUS", "K1", "K2", "K3", "K4", "K5", "K6", "K7", "N4", "N6"): continue
            t, s = S[p]; i, j = min(np.searchsorted(t, x["t0"]), len(t) - 1), min(np.searchsorted(t, x["t1"] - 1, side="right") - 1, len(t) - 1); pip = .01 if p.endswith("JPY") else 1e-4; lama = K.PIP[p] * pip; d = x["cr"] * (1 - ((s[i] + s[j]) / 2 + .2 * pip) / lama); x["r"] += d; x["rs"] += d
    return P
if __name__ == "__main__":
    u0 = Q.ubah
    def ubah(L, nm, st):
        o = u0(L, nm, st); L2 = sorted([x for x in L if x["t0"] < Q.AK], key=lambda x: x["t0"])
        for a, b in zip(o, L2): a["cr"] = float(b.get("cr", b.get("sp", 0)))
        return o
    Q.ubah = ubah; t1 = Q.H4.tp1
    def tp1(L, *a, **k):
        o = t1(L, *a, **k); D = {(x["pair"], x["t0"], x["strat"]): float(x["sp"]) for x in L}
        for x in o: x["cr"] = D[(x["pair"], x["t0"], x["strat"])]
        return o
    Q.H4.tp1 = tp1; Q.musiman = lambda *a, **k: ([], {y: [] for y in range(2006, 2027)}); P = nyata(Q.kolam()); P = {k: v for k, v in P.items() if k not in ("S", "SI")}; pickle.dump(P, open(K.EXT + "/kolam_ex.pkl", "wb"))
    H = pickle.load(open("/home/claude/extx/kolam4.pkl", "rb")); th = lambda L: {y: round(sum(x["r"] for x in L if G.inti.tahun(x["t1"]) == y), 1) for y in range(2019, 2027)}
    for nm in ("SUS", "K1", "K2", "K5", "K6"): print(nm, "HistData", th(H[nm])); print(nm, "Exness  ", th(P[nm]))
    print("== M4 Exness"); t, _ = M8.M.wf(P, 15, dasar=2003); M8.cetak(t, "Exness"); print("== M8 Exness"); t, _ = M8.satu(M8.siap(P)); M8.cetak(t, "Exness"); M8.dataran(M8.siap(P))
