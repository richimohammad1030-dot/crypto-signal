"""PUSH 18 Des 2026 — diagnosis LINTAS F012 0,5 + F026 0,5 di WF: (1) letak runtun kalah terpanjang, (2) 2023 per pair × modul.
Memakai cache push_2026_12_18_cache.py (/tmp/fxpush/lintas*.pkl)."""
import os, sys, pickle, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
P = sys.argv[1] if len(sys.argv) > 1 else "/tmp/fxpush/lintas_v1.pkl"
d = pickle.load(open(P, "rb"))

def uji_lintas(fn=None, wa=0.5):
    uji = []
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        tr = L.campur(d["pil"][w][0], d["pil"][w][1], wa)
        if fn: tr = fn(tr, w)
        uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]
    return sorted(uji, key=lambda z: z["t1"])

if __name__ == "__main__":
    uji = uji_lintas(); l, s = W.ring("LINTAS 0,5 (ulang)", uji); print(l)
    cur, best, st, bst = 0, 0, None, None
    for i, x in enumerate(uji):
        if x["r"] < 0:
            cur += 1; st = i if cur == 1 else st
            if cur > best: best, bst = cur, (st, i)
        else: cur = 0
    print("runtun", best)
    for x in uji[bst[0]:bst[1] + 2]:
        print("  ", dt.datetime.utcfromtimestamp(x["t0"]).strftime("%Y-%m-%d %H:%M"), x["pair"], x["strat"], round(float(x["r"]), 2))
    # semua runtun >= 9
    cur = 0; ds = []
    for x in uji:
        cur = cur + 1 if x["r"] < 0 else 0
        if cur == 9: ds.append(dt.datetime.utcfromtimestamp(x["t1"]).strftime("%Y-%m"))
    print("runtun>=9 berakhir/lewat 9 di:", ds)
    # 2023 per pair x modul
    g = {}
    for x in uji:
        if inti.tahun(x["t1"]) != 2023: continue
        for k in (("pair", x["pair"]), ("strat", x["strat"]), ("pm", x["pair"] + x["strat"])):
            a = g.setdefault(k, [0, 0.0]); a[0] += 1; a[1] += float(x["r"])
    for k, v in sorted(g.items(), key=lambda z: z[1][1]): print("2023", k, v[0], round(v[1], 2))
    # pembanding: modul di tahun lain (uji WF) R/trade
    for y in range(2019, 2027):
        z = {}
        for x in uji:
            if inti.tahun(x["t1"]) == y: a = z.setdefault(x["strat"], [0, 0.0]); a[0] += 1; a[1] += float(x["r"])
        print(y, {k: (v[0], round(v[1], 1)) for k, v in z.items()})
