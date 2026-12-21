"""Uji kesetaraan: mesin bot live (intraday_bot.Engine) diputar ulang di data historis lalu dibandingkan dengan
backtest_intraday.py trade per trade (juara A/B) dan dengan revenge I-51 riset (definisi riset/intraday/bayangan.py rev_i51). Wajib dijalankan setiap kali mesin bot atau juara diubah.
Pemakaian: python riset/replay_intraday.py <repo_dir> <data_dir> [mulai_YYYY-MM-DD]"""
import calendar, collections, sys, time
REPO, DATA = sys.argv[1:3]
sys.path.insert(0, REPO); sys.path.insert(0, REPO + "/riset")
import numpy as np
import backtest_intraday as bi, intraday_bot as ib, signal_bot as sb

start = calendar.timegm(time.strptime(sys.argv[3], "%Y-%m-%d")) if len(sys.argv) > 3 else bi.PARAM["START"]
P = dict(bi.PARAM, START=start)
H1, M15 = bi.load(DATA, sb.COINS)
_, sent, ref = bi.run(REPO, DATA, {"START": start})

data = {}
for c, D in M15.items():
    D["ix"] = {int(t): k for k, t in enumerate(D["T"])}
    D["h1"] = ib.h1_info_fn(H1[c], H1["BTC"], lambda t1, D=D: float(D["O"][D["ix"][t1]]) if t1 in D["ix"] else None)
    data[c] = D
import bisect
def atr_h1(c, t):
    G = H1[c]; k = bisect.bisect_right(G["T"], t - 3600) - 1
    return float(G["A"][k]) if k >= 0 else None
W = {}
def note(kind, o, t, why=""):
    if kind == "fill": W[(o["c"], o["t_fill"])] = o.get("w", 1.0)
eng = ib.Engine({}, P, sb.COINS, note, atr_h1_fn=atr_h1,
                funding_fn=lambda c, t: bi.funding_avg72(H1[c], t),
                cost_fn=lambda c, t0, t1, d: bi.funding_cost(M15[c], t0, t1, d), btc_fn=bi.btc_regime_fn(H1))
# candle sebelum START tidak menghasilkan order (backtest: T[i] >= START untuk sinyal)
times = sorted({int(t) for D in data.values() for t in D["T"] if t >= start})
t0 = time.time()
for k, t in enumerate(times):
    eng.step(t, data)
print(f"replay {len(times)} candle dalam {time.time() - t0:.0f} detik")
allh = [dict(c=h[0], m=h[1], d=h[2], t_fill=h[3], t_exit=h[4], R=h[7], why=h[8]) for h in eng.s["hist"]]
live = [o for o in allh if o["m"] != "R"]; rbot = [o for o in allh if o["m"] == "R"]
key = lambda o: (o["c"], o["t_fill"])
A = {key(o): o for o in ref}; B = {key(o): o for o in live}
both = A.keys() & B.keys()
diffR = [abs(A[k]["R"] - B[k]["R"]) for k in both]
print(f"backtest {len(A)} trade · bot {len(B)} trade · sama {len(both)} · hanya backtest {len(A.keys() - B.keys())} · hanya bot {len(B.keys() - A.keys())}")
print(f"selisih R maks {max(diffR) if diffR else 0:.6f} · total R backtest {sum(o['R'] for o in ref):.2f} · bot {sum(o['R'] for o in live):.2f}")
for k in sorted(A.keys() ^ B.keys())[:10]:
    print("  beda:", k, "backtest" if k in A else "bot", (A.get(k) or B.get(k)).get("why"))

# ---- revenge I-51: riset (salinan rev_i51 bayangan.py) vs bot
def rev_i51(trades, slm=ib.REV_SLM, tpm=ib.REV_TPM, hold_jam=ib.REV_HOLD_JAM):
    out, bebas = [], 0
    for o in sorted(trades, key=lambda x: x["t_exit"]):
        if o.get("m") != "A" or o.get("why") != "SL" or o["t_exit"] < bebas: continue
        D = M15[o["c"]]; i = int(np.searchsorted(D["T"], o["t_exit"]))
        if i >= len(D["T"]) or D["T"][i] != o["t_exit"]: continue
        G = H1[o["c"]]; k = bisect.bisect_right(G["T"], o["t"] - 3600) - 1
        r0 = slm * float(G["A"][k]); T, O, H, L, C = D["T"], D["O"], D["H"], D["L"], D["C"]; n = len(T)
        fill = float(O[i]); sl, tp = fill - r0, fill + tpm * r0
        for j in range(i, min(i + hold_jam * 4, n)):
            if L[j] <= sl: px, cx = (sl if j == i else min(sl, O[j])), P["TAKER"]; break
            if H[j] >= tp:
                if j == i and C[j] < tp: continue
                px, cx = tp, P["MAKER"]; break
        else:
            j = min(i + hold_jam * 4, n) - 1; px, cx = C[j], P["TAKER"]
            if j == n - 1: continue
        pnl = (px - fill) - (P["TAKER"] + cx) / 100 * fill - bi.funding_cost(D, int(T[i]), int(T[j]), 1) * fill
        out.append(dict(c=o["c"], t_fill=int(T[i]), t_exit=int(T[j]) + 900, R=float(pnl / r0)))
        bebas = int(T[j]) + 900
    return out
rref = rev_i51(ref)
A = {key(o): o for o in rref}; B = {key(o): o for o in rbot}; both = A.keys() & B.keys()
dR = [abs(A[k]["R"] - B[k]["R"]) for k in both]
print(f"REVENGE I-51: riset {len(A)} · bot {len(B)} · sama {len(both)} · hanya riset {len(A.keys() - B.keys())} · hanya bot {len(B.keys() - A.keys())}"
      f" · selisih R maks {max(dR) if dR else 0:.6f} · total R riset {sum(o['R'] for o in rref):.2f} · bot {sum(o['R'] for o in rbot):.2f}")
for k in sorted(A.keys() ^ B.keys())[:10]: print("  beda revenge:", k, "riset" if k in A else "bot")
# ---- SZ1.5: bagian trade ukuran 0,5x (riset 18 Des: 42% trade milestone)
w = list(W.values()); print(f"SZ1.5: {sum(x < 1 for x in w)}/{len(w)} trade bot pada 0,5x ({sum(x < 1 for x in w) / max(len(w), 1) * 100:.1f}%)")
