import os, sys, itertools, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_h10 as X, fx_h2 as G, fx_h1 as A, inti
def mesin(m, tp, kn=(.6, .2)):
    T = X.mesin(tp, kn); V = sorted([x for x in T if x["s"] == "NO"], key=lambda x: x["t0"]); run = 0; buang = set()     # noise 1x/hari, selalu tutup sebelum sinyal berikutnya
    for x in V:
        if run >= m: buang.add(x["t0"])
        run = run + 1 if x["r"] < 0 else 0
    return [x for x in T if not (x["s"] == "NO" and x["t0"] in buang)]
if __name__ == "__main__":
    P = {}; lol = 0
    for m, tp in itertools.product((2, 3, 4), (.75, 1.0, 1.25)):
        t = mesin(m, tp); rk = G.risiko(t); o = G.lapor(t, rk, 2011, 2019, cetak=False); P[(m, tp)] = (t, rk); lol += o[0]["n_lolos"] == 7
        print("IS", m, tp, f"risiko {rk:.2f}% | normal {o[0]['n_lolos']}/7", [a for a, v in o[0]["lolos"].items() if not v], f"{o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} mgg {o[0]['mgg']:.1f} WR {o[0]['wr']:.2f} minus {o[0]['minus']} | stres {o[1]['n_lolos']}/7", [a for a, v in o[1]["lolos"].items() if not v], f"{o[1]['persen']:+.1f}%")
    t, rk = P[(3, 1.0)]; u = G.lapor(t, rk, 2011, 2019); ok = u[0]["n_lolos"] == 7 and lol >= 6; print("kisi lolos", lol, "/9 -> OOS", "BOLEH dibuka" if ok else "TIDAK dibuka")
    if ok and "BUKA" in sys.argv:
        pickle.dump((t, rk), open("/home/claude/ext/h12.pkl", "wb"))
        for a in (2019, 2015): G.lapor(t, rk, a, 2027)
        for s in ("SUS", "DIP", "NO"): z = [dict(x, pair=x["p"]) for x in t if x["s"] == s]; print("OOS", s, {a: round(v, 2) for a, v in A.ringkas(z, .03, 2019, 2027).items()}, {y: round(sum(x["r"] for x in z if inti.tahun(x["t1"]) == y), 1) for y in range(2019, 2027)})
        for k, (t, rk) in P.items(): o = G.lapor(t, rk, 2019, 2027, cetak=False); print("OOS info", k, f"risiko {rk:.2f} normal {o[0]['n_lolos']}/7 {[q for q, v in o[0]['lolos'].items() if not v]} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus {o[0]['minus']}")
