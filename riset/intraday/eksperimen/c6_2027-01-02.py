"""01-C6 (2 Jan 2027): modul B koin 1-25, B-short 0,5x, keluar non-SL dengan limit. Lihat c6_2027-01-02_pradaftar.md.
Pemakaian: python c6_2027-01-02.py <repo> <data_dir>"""
import collections, os, sys, time
REPO, DATA = sys.argv[1:3]
sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "riset"))
import numpy as np
import backtest_intraday as bi, signal_bot as sb

_sim = bi.sim
def sim_rec(D, i0, d, lim, r0, tp, vb, hb, rx, P):
    r, nxt = _sim(D, i0, d, lim, r0, tp, vb, hb, rx, P)
    if r.get("filled"):
        r["r0"] = float(r0)
        if r["why"] in ("WAKTU", "RSI"):           # R3: limit di close keluar, isi candle berikutnya
            T = D["T"]; j = int(np.searchsorted(T, r["t_exit"] - 900)); k = j + 1
            if k < len(T):
                px = r["exit"]; touched = (D["H"][k] >= px) if d == 1 else (D["L"][k] <= px)
                if touched: r["R_lim"] = r["R"] + (P["TAKER"] - P["MAKER"]) / 100 * r["entry"] / r0
                else:
                    px2 = float(D["C"][k]); r["R_lim"] = r["R"] + d * (px2 - px) / r0
            else: r["R_lim"] = r["R"]
    return r, nxt
bi.sim = sim_rec

def jalan(over, r1):
    P = dict(bi.PARAM, **over)
    H1, M15 = bi.load(DATA, sb.COINS)
    ords = bi.orders(H1, M15, P)
    rk = {c: i for i, c in enumerate(sb.COINS)}
    if r1: ords = [o for o in ords if not (o["m"] == "B" and rk.get(o["c"], 999) >= 25)]
    sent, taken = bi.portfolio(ords, sb.COINS, P["CAP"], P["PEND"])
    return sent, sorted(taken, key=lambda o: o["t_exit"])

def berat(tr, r2, r3):
    out = []
    for o in tr:
        R = o.get("R_lim", o["R"]) if r3 else o["R"]
        w = 0.5 if (r2 and o["m"] == "B" and o["d"] == -1) else 1.0
        out.append(dict(o, R=R * w))
    return out

def ring(nama, tr, sent):
    s = bi.stats(tr, sent); a = bi.stats(tr, sent, b=bi.IS_END); b = bi.stats(tr, sent, a=bi.IS_END)
    yr = collections.defaultdict(float)
    for o in tr: yr[time.gmtime(o["t"]).tm_year] += o["R"]
    minus = [y for y, v in yr.items() if v < 0]
    print(f"{nama:10s} n {s['n']:4d} PF {s['pf']:.2f} WR {s['win']:.1f} R/thn {s['totR_thn']:+.1f} DD {s['maxDD']:.1f} runtun {s['kalah_beruntun']} "
          f"| 20-23 PF {a['pf']:.2f} R/thn {a['totR_thn']:+.1f} | 24-skrg PF {b['pf']:.2f} R/thn {b['totR_thn']:+.1f} | minus {minus}")
    return s, a, b

for lab, fee in (("BIASA", {}), ("STRES", dict(TAKER=0.10, MAKER=0.04))):
    print("==", lab)
    S0, T0 = jalan(fee, False); S1, T1 = jalan(fee, True)
    ring("juara", berat(T0, False, False), S0)
    ring("R1", berat(T1, False, False), S1)
    ring("R2", berat(T0, True, False), S0)
    ring("R3", berat(T0, False, True), S0)
    ring("C6", berat(T1, True, True), S1)
    if lab == "BIASA":
        nx = [o for o in T0 if o["why"] in ("WAKTU", "RSI")]
        print(f"   keluar non-SL: {len(nx)} dari {len(T0)} trade; rata-rata R3 - asli = {np.mean([o['R_lim'] - o['R'] for o in nx]):+.4f}R")
        bs = [o for o in T0 if o["m"] == "B" and o["d"] == -1]; b25 = [o for o in T0 if o["m"] == "B" and sb.COINS.index(o["c"]) >= 25]
        for nm, g in (("B-short", bs), ("B koin >25", b25)):
            R = np.array([o["R"] for o in g]); print(f"   {nm}: n {len(R)} R/tr {R.mean():+.3f} PF {R[R>0].sum()/-R[R<=0].sum():.2f}")
