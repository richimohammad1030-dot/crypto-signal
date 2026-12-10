"""#116 MODE RUNTUN di mesin live-konsisten (sesi 11 Des 2026; pra-daftar m116_pradaftar_2026-12-11.md).
Salinan k4_mesin_2026-12-04.py (mesin asli signal_bot.Engine + revenge K2 + kunci K4 di dalam mesin) + lapisan #116:
  S = trade NYATA berturut-turut tutup R kotor < 0 (reset saat R > 0). Mode runtun: TP sebagian 67% @ +0,4R (#91).
  m116=('fill', S) : posisi yang TERISI saat S >= ambang memakai TP mode runtun seumur posisi.
  m116=('all', S)  : selama S >= ambang, SEMUA posisi terbuka yang belum ambil TP sebagian memakai TP mode runtun.
Biaya REAL dihitung per kelompok porsi TP sebagian (add_costs dipanggil dengan TP1_FRAC = porsi posisi itu).
Argumen: <repo> <data> <bot|pit> <outdir> <'nama1;nama2'>  nama = <nama K4>__m{fill|all}{S} atau <nama K4>__none"""
import bisect, itertools, json, os, sys, time
REPO, DATA, UNI, OUT, SPEC = sys.argv[1:6]
EX = os.path.join(REPO, "riset", "crypto", "eksperimen")
sys.path.insert(0, EX)
sys.argv = [sys.argv[0], REPO, DATA]
import numpy as np, pandas as pd
import tahap0_semua_tahun as t0
rp = t0.rp
sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "riset"))
import signal_bot as sb
import revenge as RV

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
import k4 as K4
import m116 as M116
if os.environ.get("TANPA_REVENGE"): RV.lepas()      # juara v2 murni (pembanding P_rasio)


def jalankan(cfg):
    RV.REVSET.clear(); M116.lepas(); K4.lepas(); K4.pasang(sb, cfg); M116.pasang(sb, cfg.get("m116"))
    cur, rows = {}, []

    def notify(kind, coin, **k):
        if kind == "fill":
            cur[coin] = dict(coin=coin, d=k["d"], t_fill=k["t"], e=k["entry"], r0=k["r0"], sl0=k["sl"], t_part=None, px_part=None)
        elif kind == "partial":
            cur[coin].update(t_part=k["t"], px_part=k["px"], frac=k["frac"])
        elif kind == "exit":
            x = cur.pop(coin); x.update(t_exit=k["t"], ex=k["exit"], why=k["why"], R=k["R"]); rows.append(x)
    state = {"coins": {}, "last_ts": 0, "replay": True}
    if UNI == "bot":
        eng = sb.Engine(state, rp.funding_fn, notify); eng.run(rp.DATA, 0)
    else:
        first = {c: int(d["T"][sb.K + 1300]) for c, d in rp.DATA.items()}
        uni = pit.universe_fn(DATA, lambda c, t: c in first and first[c] <= t)

        class PitEngine(sb.Engine):             # salinan riset/pit.py (sama dengan audit_crypto_replay)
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
    raw = pd.DataFrame(rows)
    if "frac" not in raw: raw["frac"] = np.nan
    raw["frac"] = raw["frac"].fillna(cfg["frac"])
    parts = []
    for fr, g in raw.groupby("frac"):
        sb.TP1_FRAC = float(fr); parts.append(t0.add_costs(g.drop(columns=["frac"]).reset_index(drop=True)).assign(frac=fr))
    sb.TP1_FRAC = cfg["frac"]
    df = RV.tandai(pd.concat(parts).sort_values("t_exit").reset_index(drop=True))
    df = K4.tandai(df)
    df = M116.tandai(df)
    return df[["coin", "d", "t_fill", "t_exit", "why", "R", "R_REAL", "rev", "lock", "virt", "frac", "m116"]]


def nama(c):
    m = c.get("m116"); sfx = "__none" if not m else f"__m{m[0]}{m[1]}"
    return nama0(c) + sfx


def nama0(c):
    j = "none" if not c["jeda"] else f"{c['jeda'][0]}{c['jeda'][1]}" + (f"h{c['jeda'][2]}" if c["jeda"][0] == "jam" else "")
    return f"b{c['b']}_k{c['k']}_f{c['frac']}_{c['lock_at']}_{j}"


def urai(s):
    s, m = s.split("__") if "__" in s else (s, "none")
    c = urai0(s)
    c["m116"] = None if m == "none" else (("fill" if m[1:].startswith("fill") else "all"), int(m.lstrip("mfilal")))
    return c


def urai0(s):
    b, k, f, la, j = s.split("_")
    b = float(b[1:]); k = float(k[1:]); f = float(f[1:])
    if j == "none": jd = None
    elif j.startswith("bay"): jd = ("bay", int(j[3:]), 0)
    else: n, h = j[3:].split("h"); jd = ("jam", int(n), int(h))
    return dict(b=b, k=k, frac=f, lock_at=la, jeda=jd)


if SPEC == "grid_TIDAK_DIPAKAI":
    G = [dict(b=0, k=0, frac=0.25, lock_at="cek", jeda=None)]
    for b, k, f, jd in itertools.product((0.15, 0.2, 0.3, 0.4, 0.5, 0.75), (0.05, 0.1, 0.2, 0.3), (0.25, 0.625),
                                         (None, ("bay", 3, 0), ("bay", 4, 0), ("jam", 3, 48))):
        if k > b: continue
        G.append(dict(b=b, k=k, frac=f, lock_at="cek", jeda=jd))
else:
    G = [urai(s) for s in SPEC.split(";")]
os.makedirs(OUT, exist_ok=True)
for c in G:
    fn = f"{OUT}/{nama(c)}.csv"
    if os.path.exists(fn): continue
    t1 = time.time(); df = jalankan(c); df.to_csv(fn, index=False)
    n = df[~df.virt]
    print(f"{nama(c):<40} m116 {int(n.m116.sum()):4d} n {len(n):5d} rev {int(n.rev.sum()):3d} lock {int(n.lock.sum()):5d} virt {int(df.virt.sum()):4d} "
          f"R {n.R_REAL.sum():+8.1f}  {time.time()-t1:4.0f}s", flush=True)
