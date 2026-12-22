import os, sys, itertools, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_h10 as X, fx_h4 as H, fx_h2 as G, fx_h1 as A, inti
def noise_tp(q, sl=-1.0):
    out = {}
    for x in X.JL:
        r = None; t1 = x["t1"]
        for j in range(len(x["o"])):
            if (j > 0 and x["o"][j] <= sl) or x["a"][j] <= sl: r = min(sl, x["o"][j]) if j > 0 else sl; t1 = int(x["tt"][j]) + 300; break
            if j > 0 and x["f"][j] >= q: r = q; t1 = int(x["tt"][j]) + 300; break
        out[("NO", x["pair"], float(x["t0"]))] = (float((x["x"] if r is None else r) - x["bi"]), float(t1))
    return out
def alt(q): D = {("SUS", x["pair"], float(x["t0"])): (float(x["r"]), float(x["t1"])) for x in H.tp1(H.B, ("SUS", "B3"), .10, q)}; D.update(noise_tp(q)); return D
def mesin(k, q, tp=1.0, kn=(.6, .2), cap=3, st=None):
    """urut waktu isi; status runtun dari trade yang sudah tutup (t1 <= t0)."""
    T = X.mesin(tp, kn, 99); D = ALT[q]; buka, out = [], []; run = 0
    for x in sorted(T, key=lambda x: (x["t0"], x["p"])):
        for y in sorted((y for y in buka if y["t1"] <= x["t0"]), key=lambda y: y["t1"]): run = run + 1 if y["r"] < 0 else 0
        buka = [y for y in buka if y["t1"] > x["t0"]]
        if x["u"] and sum(y["u"] == x["u"] for y in buka) >= cap: continue
        if run >= k and x["s"] != "DIP": b = x["r"] - x["rs"]; r, t1 = D[(x["s"], x["p"], x["t0"])]; x = dict(x, r=r, rs=r - b, t1=t1, kunci=1)
        buka.append(x); out.append(x)
    return out
ALT = {q: alt(q) for q in (.4, .5, .6)}
if __name__ == "__main__":
    P = {}; lol = 0
    for k, q in itertools.product((4, 5, 6), (.4, .5, .6)):
        t = mesin(k, q); rk = G.risiko(t); o = G.lapor(t, rk, 2011, 2019, cetak=False); P[(k, q)] = (t, rk); lol += o[0]["n_lolos"] == 7
        print("IS", k, q, f"risiko {rk:.2f}% | normal {o[0]['n_lolos']}/7", [a for a, v in o[0]["lolos"].items() if not v], f"{o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} mgg {o[0]['mgg']:.1f} WR {o[0]['wr']:.2f} minus {o[0]['minus']} | stres {o[1]['n_lolos']}/7", [a for a, v in o[1]["lolos"].items() if not v])
    t, rk = P[(5, .5)]; u = G.lapor(t, rk, 2011, 2019); ok = u[0]["n_lolos"] == 7 and lol >= 6; print("kisi lolos", lol, "/9 -> OOS", "BOLEH dibuka" if ok else "TIDAK dibuka")
    if ok and "BUKA" in sys.argv:
        pickle.dump((t, rk), open("/home/claude/ext/h11.pkl", "wb"))
        for a in (2019, 2015): G.lapor(t, rk, a, 2027)
        for s in ("SUS", "DIP", "NO"): z = [dict(x, pair=x["p"]) for x in t if x["s"] == s]; print("OOS", s, {a: round(v, 2) for a, v in A.ringkas(z, .03, 2019, 2027).items()}, {y: round(sum(x["r"] for x in z if inti.tahun(x["t1"]) == y), 1) for y in range(2019, 2027)})
        for k, (t, rk) in P.items(): o = G.lapor(t, rk, 2019, 2027, cetak=False); print("OOS info", k, f"risiko {rk:.2f} normal {o[0]['n_lolos']}/7 {[q for q, v in o[0]['lolos'].items() if not v]} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus {o[0]['minus']}")
