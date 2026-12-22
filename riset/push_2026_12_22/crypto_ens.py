"""P6: ensembel jendela K4. T9 = aturan 4 Des (OOS 2024-26 PIT >= 0,7 x R/thn 2020-23 DAFTAR BOT, PF > 1,1)."""
import sys, os; import pandas as pd, numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path[:0] = [R, f"{R}/massal"]; import inti, signifikansi as S
D = "/home/claude/data/"; F = "/b0.15_k0.1_f0.25_cek_none.csv"
def mu(p): d = pd.read_csv(p); d = d[~d.virt.astype(bool)]; return [dict(t0=int(a), t1=int(b), r=float(c), coin=q) for a, b, c, q in zip(d.t_fill, d.t_exit, d.R_REAL, d.coin)]
V = {"K480 (K4)": {u: mu(f"{D}k4_{u}{F}") for u in ("bot", "pit")}}
for n in ("K240", "K960", "T48", "T96", "S6", "S10"):
    if os.path.exists(f"{D}ens/pit_{n}{F}"): V[n] = {u: mu(f"{D}ens/{u}_{n}{F}") for u in ("bot", "pit")}
sk = lambda t, k: [dict(x, r=x["r"] * k) for x in t]
V["ENS3"] = {u: sorted(sk(V["K480 (K4)"][u], 1 / 3) + sk(V["K240"][u], 1 / 3) + sk(V["K960"][u], 1 / 3), key=lambda x: x["t1"]) for u in ("bot", "pit")}
def th(t, a, b): return sum(x["r"] for x in t if a <= inti.tahun(x["t1"]) <= b)
fr = 2 + 355 / 365.25
for n, v in V.items():
    a, b, c = th(v["bot"], 2020, 2023) / 4, th(v["pit"], 2024, 2026) / fr, th(v["bot"], 2024, 2026) / fr
    s = inti.nilai([dict(x, r=x["r"] - .03 * (1 / 3 if n == "ENS3" else 1)) for x in v["pit"]], .54, "2022-01-01", None); q = inti.nilai(v["pit"], .54, "2022-01-01", None)
    print(f"{n:<10} IS bot {a:5.1f} -> ambang {.7 * a:5.1f} | OOS PIT {b:5.1f} bot {c:5.1f} | rasio PIT {b / a:.2f} bot {c / a:.2f} {'T9 OK' if b >= .7 * a and c >= .7 * a else 'T9 X'} | PIT 22-26 WR {q['wr']:.2f} PF {q['pf']:.2f} {q['persen']:+.1f}%/thn DD {q['dd']:.1f} runtun {q['beruntun']} minus {q['minus']} | stres PF {s['pf']:.2f} runtun {s['beruntun']} minus {s['minus']}")
print("\n== P6.2 WF"); T6 = ("T1", "T3", "T4", "T5", "T6", "T7"); RK = .54; X = {n: v for n, v in V.items() if n != "ENS3"}; U = {"bot": [], "pit": []}; pl = []
nl = lambda t, a, b, s=0: inti.nilai([dict(x, r=x["r"] - s) for x in t], RK, f"{a}-01-01", f"{b + 1}-01-01")
for a1, b0, b1 in ((2021, 2022, 2023), (2023, 2024, 2025), (2025, 2026, 2026)):
    L = []
    for n, v in X.items():
        q = [nl(v[u], 2020, a1, s) for u in ("bot", "pit") for s in (0, .03)]; L.append((sum(z["lolos"][k] for z in q for k in T6), -max(q[1]["beruntun"], q[3]["beruntun"]), -max(q[1]["dd"], q[3]["dd"]), q[2]["rthn"], n))
    L.sort(reverse=True); p = L[0][-1]; pl.append(p); print("latih s.d.", a1, [(z[-1], z[0], -z[1], round(-z[2], 1)) for z in L])
    for u in U: U[u] += [x for x in X[p][u] if b0 <= inti.tahun(x["t1"]) <= b1]
for u in U:
    for s in (0, .03): z = nl(U[u], 2022, 2026, s); print(u, "stres" if s else "normal", {k: bool(z["lolos"][k]) for k in T6}, f"PF {z['pf']:.2f} {z['persen']:+.1f}% DD {z['dd']:.1f} runtun {z['beruntun']} minus {z['minus']}")
a = th(X[pl[1]]["bot"], 2020, 2023) / 4; print("T9: ambang", round(.7 * a, 1), "PIT", round(th(U["pit"], 2024, 2026) / fr, 1), "bot", round(th(U["bot"], 2024, 2026) / fr, 1))
