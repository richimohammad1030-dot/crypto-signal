import sys, os, itertools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_h4 as H, fx_h2 as G, fx_f1 as F
DIP = H.HB[("DIP", 15)]
def mesin(mb, tp, cap=3):
    t = [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - .05, s="SUS", p=x["pair"], u=x["u"], v=1.0) for x in H.tp1(H.B + H.O["SX"] + H.O["OIL"], ("SUS", "B3"), mb, tp)]
    t += [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - .03, s="DIP", p=x["pair"], u=0, v=1.0) for x in DIP]
    return G.cap(t, cap)
if __name__ == "__main__":
    P = {}; lol = 0
    for mb, tp in itertools.product((.08, .10, .12), (.75, 1.0, 1.25)):
        t = mesin(mb, tp); rk = G.risiko(t); o = G.lapor(t, rk, 2011, 2019, cetak=False); P[(mb, tp)] = (t, rk); lol += o[0]["n_lolos"] == 7
        print("IS", mb, tp, f"risiko {rk:.2f}% | normal {o[0]['n_lolos']}/7", [k for k, v in o[0]["lolos"].items() if not v], f"{o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} mgg {o[0]['mgg']:.1f} WR {o[0]['wr']:.2f} minus {o[0]['minus']} | stres {o[1]['n_lolos']}/7", [k for k, v in o[1]["lolos"].items() if not v])
    t, rk = P[(.10, 1.0)]; u = G.lapor(t, rk, 2011, 2019); ok = u[0]["n_lolos"] == 7 and lol >= 6; print("kisi lolos", lol, "/9 -> OOS", "BOLEH dibuka" if ok else "TIDAK dibuka")
    if ok and "BUKA" in sys.argv:
        for a in (2019, 2015): G.lapor(t, rk, a, 2027)
        for k, (t, rk) in P.items(): o = G.lapor(t, rk, 2019, 2027, cetak=False); print("OOS info", k, f"risiko {rk:.2f} normal {o[0]['n_lolos']}/7 {[q for q, v in o[0]['lolos'].items() if not v]} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus {o[0]['minus']}")
