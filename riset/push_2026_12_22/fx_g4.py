"""G4: cap posisi FX searah USD + jeda setelah k rugi beruntun. Pilih di IS 2011-18, OOS dibuka sekali (argumen BUKA)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, fx_g2 as g, inti, fx_f1 as F
RAW = [x for x in g.B if (x["strat"] == "B3" or (x["strat"] == "SUS" and x["t0"] % 86400 < 50400)) and x["t0"] < g.AK]
FXT = [dict(t0=float(x["t0"]), t1=float(x["t1"]), r=float(x["r"]), rs=float(x["r"]) - .05, sw=0.0, s="FX", p=x["pair"], u=int(x["d"]) * (1 if x["pair"].startswith("USD") else -1)) for x in RAW]
def susun(ks, cap, k):
    X = []
    for n in ks: X += [dict(x, r=x["r"] / g.V[n], rs=x["rs"] / g.V[n]) for x in (FXT if n == "FX" else g.KP[n])]
    X.sort(key=lambda x: x["t0"]); buka = []; out = []; run = 0; henti = 0.0
    for x in X:
        for y in sorted((y for y in buka if y["t1"] <= x["t0"]), key=lambda y: y["t1"]):
            run = run + 1 if y["r"] < 0 else 0
            if k and run >= k:
                d = int(y["t1"]) // 86400; henti = (d + (7 - (d + 3) % 7)) * 86400.0; run = 0
        buka = [y for y in buka if y["t1"] > x["t0"]]
        if x["t0"] < henti: continue
        if x["s"] == "FX" and sum(y["s"] == "FX" and y["u"] == x["u"] for y in buka) >= cap: continue
        buka.append(x); out.append(x)
    return out
def nilai(t, key, rk, a, b): return inti.nilai([dict(t0=x["t0"], t1=x["t1"], r=x[key]) for x in t], rk, f"{a}-01-01", f"{b}-01-01", 3)
if __name__ == "__main__":
    H = []
    for ks in (("FX", "NO"), ("FX", "NO", "DI")):
        for cap in (1, 2, 3):
            for k in (0, 4, 6):
                t = susun(ks, cap, k); rk = min(15 / g.dd(t, "rs", 2011, 2019), .75 * g.V["FX"]); a, s = (nilai(t, q, rk, 2011, 2019) for q in ("r", "rs")); H.append(((ks, cap, k), rk, a, s))
                print(ks, cap, k, f"FX/trade {rk / g.V['FX']:.2f}% | normal {a['n_lolos']}/7 gagal {[q for q, v in a['lolos'].items() if not v]} {a['persen']:+.1f}% DD {a['dd']:.1f} run {a['beruntun']} mgg {a['mgg']:.1f} | stres {s['n_lolos']}/7 {s['persen']:+.1f}% run {s['beruntun']} minus {s['minus']}")
    L = [h for h in H if h[2]["n_lolos"] == 7]; print("lolos normal IS:", len(L))
    if L:
        p = max(L, key=lambda h: (h[3]["n_lolos"], h[3]["persen"])); print("PILIH", p[0], f"risiko/unit {p[1]:.3f}")
        if "BUKA" in sys.argv:
            t = susun(*p[0]); [print("OOS 2019-26", q, F.fmt(nilai(t, q, p[1], 2019, 2027))) for q in ("r", "rs")]
