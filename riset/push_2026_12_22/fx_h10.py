import os, sys, itertools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_h4 as H, fx_h2 as G, fx_h1 as A, fx_g2_bahan as N, fx_f1 as F
DIP = H.HB[("DIP", 15)]; JL = N.noise1("NSXUSD")
def noise(kn, sl=-1.0):
    out = []
    for x in JL:
        r = None; L = sl; t1 = x["t1"]
        for j in range(len(x["o"])):
            if (j > 0 and x["o"][j] <= L) or x["a"][j] <= L: r = min(L, x["o"][j]) if j > 0 else L; t1 = int(x["tt"][j]) + 300; break
            if L == sl and x["f"][j] >= kn[0]: L = kn[1]
        out.append(dict(t0=x["t0"], t1=t1, r=float((x["x"] if r is None else r) - x["bi"]), pair=x["pair"], cr=float(x["bi"])))
    return out
NO = {k: noise(k) for k in ((.6, .2), (1.0, .3), (1.0, .5))}
def mesin(tp, kn, cap=3):
    f = lambda t, s, st: [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - st, s=s, p=x["pair"], u=x.get("u", 0) if s == "SUS" else 0, v=1.0) for x in t]
    return G.cap(f(H.tp1(H.B, ("SUS", "B3"), .10, tp), "SUS", .05) + f(DIP, "DIP", .03) + f(NO[kn], "NO", .03), cap)
if __name__ == "__main__":
    for k, t in NO.items(): H.cetak(f"IS noise SL keras {k}", t, .03); print("    R terburuk", round(min(x["r"] for x in t), 2))
    P = {}; lol = 0
    for tp, kn in itertools.product((.75, 1.0, 1.25), NO):
        t = mesin(tp, kn); rk = G.risiko(t); o = G.lapor(t, rk, 2011, 2019, cetak=False); P[(tp, kn)] = (t, rk); lol += o[0]["n_lolos"] == 7
        print("IS", tp, kn, f"risiko {rk:.2f}% | normal {o[0]['n_lolos']}/7", [k for k, v in o[0]["lolos"].items() if not v], f"{o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} mgg {o[0]['mgg']:.1f} WR {o[0]['wr']:.2f} minus {o[0]['minus']} | stres {o[1]['n_lolos']}/7", [k for k, v in o[1]["lolos"].items() if not v])
    t, rk = P[(1.0, (.6, .2))]; u = G.lapor(t, rk, 2011, 2019); ok = u[0]["n_lolos"] == 7 and lol >= 6; print("kisi lolos", lol, "/9 -> OOS", "BOLEH dibuka" if ok else "TIDAK dibuka")
    if ok and "BUKA" in sys.argv:
        for a in (2019, 2015): G.lapor(t, rk, a, 2027)
        for s in ("SUS", "DIP", "NO"): H.cetak("OOS " + s, [], 0) if False else print("OOS", s, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in A.ringkas([dict(x, pair=x["p"]) for x in t if x["s"] == s], .03, 2019, 2027).items()})
        for k, (t, rk) in P.items(): o = G.lapor(t, rk, 2019, 2027, cetak=False); print("OOS info", k, f"risiko {rk:.2f} normal {o[0]['n_lolos']}/7 {[q for q, v in o[0]['lolos'].items() if not v]} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus {o[0]['minus']}")
