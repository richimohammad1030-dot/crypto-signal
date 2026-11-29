"""REVIEW BULANAN XAU Nov 2026 (sesi 30 Nov): statistik LIVE v2 (mesin_v2.trades) per periode, per strategi, per kuartal 2025-26,
alasan keluar, bersih biaya 0,40 USD, R x bobot. Data: bibit Dukascopy 2004 - Okt 2026 (Setra Nov berlubang, tidak dipakai).
Pemakaian: python review_1130.py <data_dir kosong>"""
import sys, os, collections
import numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.dirname(os.path.abspath(__file__))]
import xau as B, inti, audit_mesin as m, mesin_v2 as V2
D, A, F = B.muat(sys.argv[1]); TR = V2.trades(D, A, F)
r = lambda x: (x["R"] - 0.4 / x["r0"]) * x["w"]
def baris(nm, xs):
    if not xs: return print(f"{nm:<22} -")
    v = np.array([r(x) for x in xs]); w = v[v > 0].sum(); l = -v[v < 0].sum()
    th = (max(x["t1"] for x in xs) - min(x["t0"] for x in xs)) / 86400 / 365.25
    print(f"{nm:<22} n {len(v):>5} · {len(v) / max(th, 0.01) / 52.18:4.1f}/mg · win {np.mean(v > 0) * 100:3.0f}% · PF {w / max(l, 1e-9):4.2f} · "
          f"R/trade {v.mean():+.3f} · R/thn {v.sum() / max(th, 0.01):+5.1f}")
P = [("2005-2014", "2005-01-01", "2015-01-01"), ("2015-2021", "2015-01-01", "2022-01-01"), ("2022-Jan 2025", "2022-01-01", "2025-02-01"),
     ("Feb 2025-Okt 2026", "2025-02-01", "2027-01-01"), ("2005-2026", "2005-01-01", "2027-01-01")]
print("== per periode =="); [baris(n, [x for x in TR if inti.ts(a) <= x["t0"] < inti.ts(b)]) for n, a, b in P]
print("== per strategi 2005-2026 / 2025+ ==")
for st in ("KOMBO", "MR", "K6", "SUS", "OCO"):
    baris(f"{st} 2005-26", [x for x in TR if x["strat"] == st and x["t0"] >= inti.ts("2005-01-01")])
    baris(f"{st} 2025+", [x for x in TR if x["strat"] == st and x["t0"] >= inti.ts("2025-02-01")])
print("== per kuartal 2025-2026 ==")
q = collections.defaultdict(list)
for x in TR:
    t = m.wib(x["t0"])
    if t.year >= 2025: q[f"{t.year} K{(t.month - 1) // 3 + 1}"].append(x)
for k in sorted(q): baris(k, q[k])
print("== alasan keluar 2005-2026 ==")
c = collections.Counter(x.get("why", "?") for x in TR if x["t0"] >= inti.ts("2005-01-01")); print(dict(c))
print("== bobot (w) 2025+ ==", dict(collections.Counter(round(x["w"], 2) for x in TR if x["t0"] >= inti.ts("2025-02-01"))))
s = inti.nilai(B.ke_inti(TR), 0.5, "2005-01-01", None)
print(f"2005-2026 @0,5%: minus {s['minus']} · DD {s['dd']:.1f}% · beruntun {s['beruntun']} · WR {s['wr'] * 100:.0f}% · PF {s['pf']:.2f} · %/thn {s['persen']:+.1f}")
