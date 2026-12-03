"""AUDIT 3 Des 2026: replay mesin asli crypto swing dengan K2 revenge, opsional lapis keluar T7 DI DALAM mesin (live-konsisten).
mode k2  : v2 + K2 revenge (searah 72 W3)            -> trade dasar (sama dengan bukti K3)
mode k3e : k2 + KUNCI (setelah candle non-isi dengan high >= +b R, SL = e + k R mulai candle berikutnya)
           + PARSIAL total 62,5% di +1R (= lapis f0,5 di atas TP1 25% asli: 0,5 + 0,5*0,25), biaya REAL dari add_costs.
           Revenge hanya terpicu oleh SL penuh yang BENAR-BENAR terjadi (kunci yang menutup posisi bukan pemicu).
Argumen: <repo> <data> <mode> <bot|pit> <out_csv>"""
import json, os, sys, time
REPO, DATA, MODE, UNI, OUT = sys.argv[1:6]
EX = os.path.join(REPO, "riset", "crypto", "eksperimen")
sys.path.insert(0, EX)
sys.argv = [sys.argv[0], REPO, DATA]
import numpy as np, pandas as pd
import tahap0_semua_tahun as t0
rp = t0.rp
sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "riset"))
import signal_bot as sb
import revenge as RV
B_, K_ = 0.2, 0.2
LOCKX = set()

if UNI == "bot":
    rp.load(REPO, DATA)
else:
    import pit
    rp.sb = sb
    pit._load(DATA)
    allc = sorted({c for m in pit._SNAP for c in pit.ranked(DATA, m)[:70]} | set(sb.COINS))
    now = time.time() * 1000
    for c in allc:
        p = f"{DATA}/klines/{c}.json"
        if not os.path.exists(p): continue
        rows = [r[:5] for r in json.load(open(p)) if r[5] < now]
        if len(rows) < sb.K + 1350: continue
        rp.DATA[c] = sb.prep(rows)
        f = json.load(open(f"{DATA}/funding/{c}.json")) if os.path.exists(f"{DATA}/funding/{c}.json") else []
        h = json.load(open(f"{DATA}/funding_hl/{c}.json")) if os.path.exists(f"{DATA}/funding_hl/{c}.json") else []
        rp.FUND[c] = ([x[0] for x in f], [x[1] for x in f]); rp.FUND_HL[c] = ([x[0] for x in h], [x[1] for x in h])
sb = rp.sb
print("koin", len(rp.DATA), flush=True)

RV.pasang(sb, dict(rev=dict(arah="searah", lvl="72", k=8, W=3)))
if MODE == "k3e":
    sb.TP1_FRAC = 0.625
    fe_rv, close_rv = sb.Engine.step_fill_exit, sb.Engine.close

    def fe(self, coin, i, D):
        fe_rv(self, coin, i, D)
        cs = self.s["coins"].get(coin) or {}
        p = cs.get("pos")
        T = D["T"][i]
        if p is not None and p[3] < T:                       # candle isi tidak dipakai
            d, e = p[0], p[1]; r0 = sb.pos_r0(p)
            fav = (D["H"][i] - e) / r0 if d == 1 else (e - D["L"][i]) / r0
            if fav >= B_:
                lk = e + d * K_ * r0
                if (d == 1 and lk > p[2]) or (d == -1 and lk < p[2]):
                    p[2] = lk                                    # aktif mulai candle berikutnya (SL dicek di awal fe)
                while len(p) < 5: p.append(r0)
                if len(p) == 5: p.append({})
                p[5]["lock"] = lk

    def close(self, coin, ex, T, why):
        p = self.s["coins"][coin]["pos"]
        lk = sb.pos_ext(p).get("lock")
        if lk is not None and why == "kena SL" and abs(p[2] - lk) < 1e-12:
            LOCKX.add((coin, int(p[3])))
        close_rv(self, coin, ex, T, why)
    sb.Engine.step_fill_exit, sb.Engine.close = fe, close

cur, rows = {}, []
def notify(kind, coin, **k):
    if kind == "fill":
        cur[coin] = dict(coin=coin, d=k["d"], t_fill=k["t"], e=k["entry"], r0=k["r0"], sl0=k["sl"], t_part=None, px_part=None)
    elif kind == "partial":
        cur[coin].update(t_part=k["t"], px_part=k["px"])
    elif kind == "exit":
        x = cur.pop(coin); x.update(t_exit=k["t"], ex=k["exit"], why=k["why"], R=k["R"]); rows.append(x)

state = {"coins": {}, "last_ts": 0, "replay": True}
if UNI == "bot":
    eng = sb.Engine(state, rp.funding_fn, notify); eng.run(rp.DATA, 0)
else:
    first = {c: int(d["T"][sb.K + 1300]) for c, d in rp.DATA.items()}
    uni = pit.universe_fn(DATA, lambda c, t: c in first and first[c] <= t)

    class PitEngine(sb.Engine):             # salinan riset/pit.py (sama dengan k3_pit_replay)
        def run(self, data_, since_ts, univ=None):
            times = sorted({t for d in data_.values() for t in d["T"] if t > since_ts})
            idx = {c: {t: i for i, t in enumerate(d["T"])} for c, d in data_.items()}
            for t in times:
                U = univ(t)
                order = U + [c for c in data_ if c not in U]
                for coin in order:
                    if t in idx[coin]:
                        i = idx[coin][t]
                        if i >= max(sb.K, 1300): self.step_fill_exit(coin, i, data_[coin])
                if (t // 3600) % 24 in sb.CHECK_HOURS_UTC:
                    for coin in order:
                        if t not in idx[coin]: continue
                        i = idx[coin][t]
                        if i < max(sb.K, 1300): continue
                        cs = self.s["coins"].setdefault(coin, {"pend": None, "pos": None})
                        if coin not in U and not cs.get("pos"):
                            if cs.get("pend"): cs["pend"] = None
                            continue
                        allow = lambda c, old: self.slots_used() - (1 if self.s["coins"][c].get("pend") else 0) < sb.MAX_SLOTS
                        self.step_check(coin, i, data_[coin], allow)
    eng = PitEngine(state, rp.funding_fn, notify); eng.run(rp.DATA, 0, uni)
df = RV.tandai(t0.add_costs(pd.DataFrame(rows)))
df["lockx"] = [(c, int(t)) in LOCKX for c, t in zip(df.coin, df.t_fill)]
df.to_csv(OUT, index=False)
print("trade", len(df), "rev", int(df.rev.sum()), "lockx", int(df.lockx.sum()), "->", OUT)
