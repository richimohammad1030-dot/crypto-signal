"""Replay kesetaraan OFFLINE (9 Des 2026): file repo forex_major/data + fx_cache.json (sumber yang sama dengan bot live),
tanpa unduhan. Tujuan: memastikan BEDA di riset/harian/fx.md = palsu (blocker fx-harian-cache) atau nyata.
Jalankan: python riset/fx/eksperimen/replay_cache_fx_2026-12-09.py"""
import json, os, sys, time
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [REPO, os.path.join(REPO, "forex_major")]
import fx_live as F, backtest as B, fx_bot
cache = json.load(open(os.path.join(REPO, "fx_cache.json")))
st = json.load(open(os.path.join(REPO, "fx_state.json"))); hist = st.get("hist", []); start = st["live_start"]
def rows(p):
    base = {r[0]: r for r in fx_bot._repo_rows(p, int(time.time() - 400 * 86400))}
    for r in cache.get(p, []): base[r[0]] = r
    return [base[k] for k in sorted(base)]
data = [B.Pair(p, rows(p)) for p in F.PAIRS]
last = min(int(P.t[-1]) for P in data)
d0, d1 = int(start) // 86400, last // 86400
done = [d for d in range(d0, d1 + 1) if last >= d * 86400 + 16 * 3600 and (d + 3) % 7 < 5]
rep = []
for d in done:
    for bot, tr in F.day(data, d)["trades"].items(): rep += [dict(t, bot=bot) for t in tr]
L = {(h[0], h[7], h[1], h[2]): h[6] for h in hist if h[3] // 86400 in done}
Rr = {(t["pair"], t["bot"], t["side"], t["t"]): float(t["R"]) for t in rep}
beda = sorted(set(L) ^ set(Rr)) + [k for k in set(L) & set(Rr) if abs(L[k] - Rr[k]) > 0.05]
print(f"data s/d {time.strftime('%d %b %H:%M', time.gmtime(last))} UTC · {len(done)} hari · live {len(L)} · replay {len(Rr)} -> {'IDENTIK' if not beda else 'BEDA'}")
for k in sorted(set(L) | set(Rr), key=lambda k: k[3]):
    print(" ", time.strftime('%d %b %H:%M', time.gmtime(k[3])), k[0], k[1], k[2], "live", L.get(k), "replay", None if k not in Rr else round(Rr[k], 3), "BEDA" if k in beda else "")
