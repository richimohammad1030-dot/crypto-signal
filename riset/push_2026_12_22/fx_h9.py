"""H9: mesin SUS di SEMUA pair FX akun Cent + minyak + DIP indeks AS. BUKA = buka OOS bila gerbang IS lolos."""
import os, sys, pickle, itertools, numpy as np
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H0, os.path.join(H0, "..", "fx", "eksperimen"), os.path.join(H0, "..", "massal")]
import t7_keluar_fx as T, backtest as B, bongkar as K, inti
BARU = dict(AUDCHF=2.5, CADJPY=2.5, NZDJPY=2.5, CHFJPY=3, EURAUD=3, EURCAD=3, GBPCHF=3, GBPAUD=4, GBPCAD=4, EURNZD=4, GBPNZD=6); K.PIP.update(BARU); F9 = K.EXT + "/h9_mentah.pkl"
if not os.path.exists(F9):
    L = []
    for p, q in BARU.items():
        s = q * (.01 if p.endswith("JPY") else 1e-4); z = np.load(f"{K.EXT}/m5/{p}.npz"); B.PIP[p] = 1.0; B.SPREAD[p] = s; P = B.Pair(p, np.column_stack([z[k] for k in "tohlc"])); P.spread = s; L += [x for x in T.mentah([P]) if x["t0"] < 1794441600]; print(p, len(L), flush=True)
    pickle.dump(L, open(F9, "wb"))
import fx_h4 as H, fx_h2 as G, fx_h1 as A, fx_f1 as F
L9 = pickle.load(open(F9, "rb")); DIP = H.HB[("DIP", 15)]
def kaki(x): p, d = x["pair"], x["d"]; return () if p in ("WTIUSD", "BCOUSD") else ((p[:3], d), (p[3:], -d))
def mesin(mb, tp, cap=3, sumber=None):
    S = sumber if sumber is not None else H.B + H.O["SX"] + H.O["OIL"] + L9; arah = {(x["pair"], x["t0"], x["strat"]): x for x in S}; t = []
    for x in H.tp1(S, ("SUS", "B3"), mb, tp): t.append(dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - .05, s="SUS", p=x["pair"], k=kaki(arah[(x["pair"], x["t0"], x["strat"])]), v=1.0))
    t += [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - .03, s="DIP", p=x["pair"], k=(), v=1.0) for x in DIP]
    buka, out = [], []
    for x in sorted(t, key=lambda x: (x["t0"], x["p"])):
        buka = [y for y in buka if y["t1"] > x["t0"]]
        if any(sum(k in y["k"] for y in buka) >= cap for k in x["k"]): continue
        buka.append(x); out.append(x)
    return out
if __name__ == "__main__":
    for nm, S in (("11 pair baru saja", L9), ("semua", H.B + H.O["SX"] + H.O["OIL"] + L9)): H.cetak("IS " + nm, H.tp1(S, ("SUS", "B3"), .10))
    P = {}; lol = 0
    for mb, tp in itertools.product((.08, .10, .12), (.75, 1.0, 1.25)):
        t = mesin(mb, tp); rk = G.risiko(t); o = G.lapor(t, rk, 2011, 2019, cetak=False); P[(mb, tp)] = (t, rk); lol += o[0]["n_lolos"] == 7
        print("IS", mb, tp, f"risiko {rk:.2f}% | normal {o[0]['n_lolos']}/7", [k for k, v in o[0]["lolos"].items() if not v], f"{o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} mgg {o[0]['mgg']:.1f} WR {o[0]['wr']:.2f} minus {o[0]['minus']} | stres {o[1]['n_lolos']}/7", [k for k, v in o[1]["lolos"].items() if not v])
    t, rk = P[(.10, 1.0)]; u = G.lapor(t, rk, 2011, 2019); ok = u[0]["n_lolos"] == 7 and lol >= 6; print("kisi lolos", lol, "/9 -> OOS", "BOLEH dibuka" if ok else "TIDAK dibuka")
    if ok and "BUKA" in sys.argv:
        for a in (2019, 2015): G.lapor(t, rk, a, 2027)
        for k, (t, rk) in P.items(): o = G.lapor(t, rk, 2019, 2027, cetak=False); print("OOS info", k, f"risiko {rk:.2f} normal {o[0]['n_lolos']}/7 {[q for q, v in o[0]['lolos'].items() if not v]} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus {o[0]['minus']}")
