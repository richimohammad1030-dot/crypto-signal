"""Nilai K4 @0,54% per definisi funding (pra-daftar k4_funding_hl_pradaftar.md). Argumen: <data> <label=csv_bot,csv_pit> ..."""
import sys, os, contextlib, io, runpy, collections
import numpy as np, pandas as pd
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); sys.path[:0] = [R, f"{R}/massal"]
import inti
DATA = sys.argv[1]; RK = .54; X = {}
for a in sys.argv[2:]:
    n, v = a.split("="); X[n] = v.split(",")
src = open(os.path.join(os.path.dirname(__file__), "push_2026_12_18_risiko_wf.py")).read().split('U = {"bot": siapkan')[0]
M = {}; sys.argv = ["x", "a", "b", DATA]; exec(src, M)
mu = lambda p: [dict(t0=int(a), t1=int(b), r=float(c), coin=q, d=int(d)) for a, b, c, q, d in (lambda D: zip(D.t_fill, D.t_exit, D.R_REAL, D.coin, D.d))((lambda D: D[~D.virt.astype(bool)])(pd.read_csv(p)))]
fr = 2 + 355 / 365.25
th = lambda t, a, b: sum(x["r"] for x in t if a <= inti.tahun(x["t1"]) <= b)
for n, (pb, pp) in X.items():
    t = {"bot": mu(pb), "pit": mu(pp)}
    for u, p in (("pit", pp), ("bot", pb)):
        U = M["siapkan"](p); a, b = M["yts"](2022), M["yts"](2027)
        for s in (0, .03):
            z = inti.nilai([dict(x, r=x["r"] - s) for x in t[u]], RK, "2022-01-01", None)
            mtm = M["ekuitas"](U, lambda y: RK, s, a, b)[0]
            y = collections.defaultdict(float); nw = collections.Counter()
            for x in t[u]:
                if inti.tahun(x["t1"]) >= 2022: y[inti.tahun(x["t1"])] += (x["r"] - s) * RK; nw[inti.tahun(x["t1"])] += 1
            L = {k: bool(z["lolos"][k]) for k in ("T1", "T3", "T4", "T5", "T6", "T7")}; L["T6"] = L["T6"] and mtm <= 20
            L["T8"] = min(v / (52.18 if k < 2026 else 355 / 7) for k, v in nw.items()) >= 3
            print(f"{n} {u} {'stres ' if s else 'normal'} WR {z['wr']:.3f} PF {z['pf']:.2f} {z['persen']:+.1f}%/thn DD {z['dd']:.1f} MTM {mtm:.1f} runtun {z['beruntun']} minus {z['minus']} "
                  f"| gagal {[k for k, v in L.items() if not v]} | % per thn {({k: round(v, 1) for k, v in sorted(y.items())})}")
    i = th(t["bot"], 2020, 2023) / 4; q = {u: th(t[u], 2024, 2026) / fr for u in t}
    d = [x for x in t["pit"] if x["d"] == -1 and x["t0"] >= 1683849600]
    print(f"{n} T9: ambang {.7*i:.1f} | PIT {q['pit']:.1f} bot {q['bot']:.1f} | SELL PIT sejak Mei 2023: {len(d)} trade {sum(x['r'] for x in d):+.1f}R\n")
