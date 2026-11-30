"""Ide #38c (30 Nov 2026): 24 varian revenge di atas trade NYATA mesin v2 (rev=False). Pemakaian: python revenge_v2_uji.py <xau_sambung.json>"""
import sys, os, pickle, itertools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_mesin as m, strat_mesin as sm, multi_mesin as mm
D = m.muat(sys.argv[1]); T, O, H, L, C = D
A = np.array(m.atr(list(H), list(L), list(C), 14))
import mesin_v2 as v2; F = m.fitur(D, A); out = v2.trades(D, A, F, rev=False)
HR = ((T // 3600) % 24).astype(int); R2 = mm.rsi(C, 2); KEP = set(m.gb.SUS_JAM_UTC)
idx = {int(t): i for i, t in enumerate(T)}
B = 0.40
net = lambda x: (x["R"] - B / x["r0"]) * x["w"]
sl_list = []
for x in out:
    if x.get("why") != "SL": continue
    j = idx[int(x["t1"])]
    if HR[j] == sm.CLOSE: continue
    q = j
    while q < len(T) and HR[q] not in KEP and HR[q] != sm.CLOSE: q += 1
    if q >= len(T) - 1 or HR[q] not in KEP: continue
    sl_list.append((x, q))
print("trade v2", len(out), "SL", sum(x.get("why") == "SL" for x in out), "bisa revenge", len(sl_list))

def jalan(arah, syarat, sl, tp):
    r = []
    for x, q in sl_list:
        d = x["d"] if arah == "sama" else -x["d"]
        if syarat == "rsi" and not ((d == 1 and R2[q] <= m.gb.SUS_BUY) or (d == -1 and R2[q] >= m.gb.SUS_SELL)): continue
        dist = sl * A[q]
        if dist <= 0.5: continue
        j = q + 1; e = O[j]
        ex, t1, why = sm._kelola(D, j, d, e, e - d * dist, e + d * tp * dist if tp else None)
        r.append(dict(d=d, e=e, ex=ex, r0=dist, t0=T[j], t1=t1, why=why, w=x["w"], R=(ex - e) * d / dist, strat="REV", asal=x["strat"]))
    return r

def stat(tr, a, b):
    xs = sorted([x for x in tr if a <= m.wib(x["t0"]).year <= b], key=lambda x: x["t0"])
    r = np.array([net(x) for x in xs]);
    if not len(r): return dict(n=0, R=0, pf=0, dd=0, ls=0, wr=0)
    eq = np.cumsum(r); dd = float(np.max(np.maximum.accumulate(np.append(0, eq))[1:] - eq))
    ls = c = 0
    for v in r: c = c + 1 if v < 0 else 0; ls = max(ls, c)
    return dict(n=len(r), R=round(float(r.sum()), 1), pf=round(r[r > 0].sum() / -r[r < 0].sum(), 2), dd=round(dd, 1), ls=ls, wr=round(float((r > 0).mean() * 100)))

def tahun_rugi(tr):
    y = {}
    for x in tr: y[m.wib(x["t0"]).year] = y.get(m.wib(x["t0"]).year, 0) + net(x)
    return [k for k, v in sorted(y.items()) if v < 0]

PER = [("2015-21", 2015, 2021), ("2022-26", 2022, 2026), ("2025-26", 2025, 2026), ("2026", 2026, 2026)]
def baris(nama, tr):
    s = " | ".join(f"{p}: {stat(tr,a,b)['R']:+6.1f}R PF {stat(tr,a,b)['pf']:.2f}" for p, a, b in PER)
    f = stat(tr, 2015, 2026)
    print(f"{nama:28s} {s} || 12th n={f['n']} R={f['R']:+.1f} PF={f['pf']} DD={f['dd']} LS={f['ls']} WR={f['wr']}% rugi={tahun_rugi(tr)}")

baris("BASELINE v2 (live)", out)
hasil = []
for arah, sy, sl, tp in itertools.product(("sama", "balik"), ("bebas", "rsi"), (1.5, 3.0), (1, 2, None)):
    rv = jalan(arah, sy, sl, tp)
    hasil.append(((arah, sy, sl, tp), rv))
for k, rv in hasil:
    print(f"\nREV {k}: revenge saja ->", {p: stat(rv, a, b)["R"] for p, a, b in PER}, "PF12", stat(rv, 2015, 2026)["pf"], "n", len(rv))
    baris("  gabung", out + rv)

