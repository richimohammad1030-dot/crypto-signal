import json, sys, numpy as np
sys.path.insert(0, "/home/claude/agen-audit-out")
import audit_lib as A, collections
d = json.load(open("/home/claude/agen-audit-out/intraday_trades.json"))
cv = lambda L, src: [dict(t0=o["t_fill"], t1=o["t_exit"], r=o["R"], m=o.get("m"), src=src) for o in L]
base, rev = cv(d["base"], "J"), cv(d["rev"], "R")
gab = base + rev
def dd_harian(tr):
    day = collections.defaultdict(float)
    for x in tr: day[x["t1"] // 86400] += x["r"]
    eq = np.concatenate([[0], np.cumsum([day[k] for k in sorted(day)])]); return round(float(np.max(np.maximum.accumulate(eq) - eq)), 1)
def f(s): return f"n {s['n']} WR {s['wr']} PF {s['pf']} %/thn {s['pct']} DDR(per trade) {s['ddR']} DDkomp {s['dd_pct_komp']}% runtun {s['runtun']} minus {s['minus']} thn {s['thn']}"
for nm, tr in (("juara", base), ("revenge saja", rev), ("juara+I51", gab)):
    print(f"## {nm}"); print("  SEMUA ", f(A.stats(tr)), "| DD harian", dd_harian(tr))
    print("  2022-26", f(A.stats(tr, 1, 2022, 2026)), "| DD harian", dd_harian([x for x in tr if A.yr(x['t0']) >= 2022]))
    if nm != "revenge saja":
        for c in (0.03, 0.05): print(f"  stres -{c}", f(A.stats(A.stres(tr, c))), "| DD harian", dd_harian(A.stres(tr, c)))
        print("  tanpa 2% terbaik", f(A.stats(A.tanpa_top(tr))))
# revenge tumpang tindih dgn posisi juara koin sama
ov = sum(1 for r in d["rev"] for b in d["base"] if b["c"] == r["c"] and b["t_fill"] < r["t_exit"] and b["t_exit"] > r["t_fill"])
print("revenge yang tumpang tindih posisi juara koin sama:", ov, "/", len(d["rev"]))
print("revenge per arah:", collections.Counter(o["d"] for o in d["rev"]), "why:", collections.Counter(o["why"] for o in d["rev"]))
