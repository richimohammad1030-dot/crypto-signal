"""K4 dengan sumber funding syarat SELL C0/C1/C2 (pra-daftar k4_funding_hl_pradaftar.md). SALINAN m117_mesin_2026-12-15.py; hanya funding_fn diganti.
Env: DEF=C0|C1|C2 · HLD=<folder funding HL per koin>."""
"""#117 (15 Des 2026): SALINAN k4_mesin_2026-12-04.py, hanya menambah kolom e,r0,t_part,px_part,ex ke CSV (untuk DD mark-to-market).
K4 · versi milestone crypto swing yang LIVE-KONSISTEN (sesi 4 Des 2026; perbaikan wajib AUDIT_2026-12-03 #1-#3, #5).

Semua manajemen keluar T7 dijalankan DI DALAM mesin asli (signal_bot.Engine + revenge K2), bukan pasca-proses lapis():
  * KUNCI PROFIT: posisi yang sudah pernah bergerak >= +b R (candle SETELAH candle isi) -> SL dinaikkan ke entry + k R.
      lock_at='cek' : SL hanya digeser di candle cek 4 jam (03/07/11/15/19/23 WIB), sama dengan mekanisme trailing bot live
                      (paling konservatif & paling mudah dipasang: satu aturan tambahan di step_check).
      lock_at='h1'  : digeser setiap candle H1 (setara audit k3e; batas atas, bot live jalan tiap 2 jam).
    SL baru aktif mulai candle BERIKUTNYA; mesin asli memeriksa SL dulu, gap -> keluar di open (bisa < +k R).
    Posisi yang keluar di kunci MEMBEBASKAN slot/koin -> bot boleh masuk lagi (masuk ulang = perilaku live).
  * PARSIAL: TP sebagian di +1R memakai porsi `frac` (bot live 0,25) -> TP1_FRAC mesin; biaya maker dari add_costs.
  * REVENGE K2 (searah, STOP high/low 72 candle, W 3 hari, SL 8 ATR) hanya dari SL penuh NYATA (R <= -0,9);
    keluar kunci tidak pernah memicu revenge (tidak ada revenge yatim).
  * JEDA BERUNTUN di dalam mesin (bot-level):
      ('jam', N, H)  : setelah N kalah beruntun (R kotor < 0, trade nyata), tidak ada order baru selama H jam.
      ('bay', N, 0)  : setelah N kalah beruntun, order baru jadi BAYANGAN (tidak dihitung, tetap memakai slot = konservatif)
                       sampai satu posisi bayangan tutup menang -> kembali nyata (setara inti.jeda_beruntun, tetapi di mesin:
                       bisa dijalankan bot live dengan menyimpan posisi bayangan di state).
  * Biaya REAL dari tahap0_semua_tahun.add_costs (taker+slip masuk/keluar, maker TP, funding aktual).
Keluaran: satu CSV per konfigurasi di <outdir> (kolom t_fill, t_exit, coin, d, why, R, R_REAL, rev, virt, lock).
Argumen: <repo> <data> <bot|pit> <outdir> <spesifikasi grid: 'grid' | 'nama1;nama2' (format nama di bawah)>
Nama konfigurasi: b{b}_k{k}_f{frac}_{lock_at}_{jeda} mis. b0.2_k0.2_f0.625_cek_bay3 · b0_k0_f0.25_cek_none (= K2 saja)."""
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
DEF, HLD, HL_AWAL = os.environ["DEF"], os.environ["HLD"], 1683849600
_lama, _HL, _memo, HIT = rp.funding_fn, {}, {}, {"hl": 0, "tanpa_hl": 0, "beda_tanda": 0}
if DEF != "C0":
    for c in rp.DATA:
        p = f"{HLD}/{c}.json"
        if os.path.exists(p):
            x = json.load(open(p)); _HL[c] = ([a[0] for a in x], np.concatenate([[0.0], np.cumsum([a[1] for a in x])]))
    def _baru(coin, t):
        if t < HL_AWAL: return _lama(coin, t)
        k = (coin, t)
        if k in _memo: return _memo[k]
        ts, cs = _HL.get(coin, ([], [0.0])); a, b = bisect.bisect_right(ts, t - 72 * 3600), bisect.bisect_right(ts, t)
        if b - a >= 24:
            v = float(cs[b] - cs[a]) / (b - a); HIT["hl"] += 1; z = _lama(coin, t); HIT["beda_tanda"] += z is not None and (z > 0) != (v > 0)
        else: HIT["tanpa_hl"] += 1; v = _lama(coin, t) if DEF == "C1" else None
        _memo[k] = v; return v
    rp.funding_fn = _baru

RV.pasang(sb, dict(rev=dict(arah="searah", lvl="72", k=8, W=3)))
import k4 as K4
if os.environ.get("TANPA_REVENGE"): RV.lepas()      # juara v2 murni (pembanding P_rasio)


def jalankan(cfg):
    RV.REVSET.clear(); K4.lepas(); K4.pasang(sb, cfg)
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
    df = RV.tandai(t0.add_costs(pd.DataFrame(rows)))
    df = K4.tandai(df)
    return df[["coin", "d", "t_fill", "t_exit", "why", "R", "R_REAL", "rev", "lock", "virt", "e", "r0", "t_part", "px_part", "ex"]]


def nama(c):
    j = "none" if not c["jeda"] else f"{c['jeda'][0]}{c['jeda'][1]}" + (f"h{c['jeda'][2]}" if c["jeda"][0] == "jam" else "")
    return f"b{c['b']}_k{c['k']}_f{c['frac']}_{c['lock_at']}_{j}"


def urai(s):
    b, k, f, la, j = s.split("_")
    b = float(b[1:]); k = float(k[1:]); f = float(f[1:])
    if j == "none": jd = None
    elif j.startswith("bay"): jd = ("bay", int(j[3:]), 0)
    else: n, h = j[3:].split("h"); jd = ("jam", int(n), int(h))
    return dict(b=b, k=k, frac=f, lock_at=la, jeda=jd)


if SPEC == "grid":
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
    print(f"{nama(c):<32} n {len(n):5d} rev {int(n.rev.sum()):3d} lock {int(n.lock.sum()):5d} virt {int(df.virt.sum()):4d} "
          f"R {n.R_REAL.sum():+8.1f}  {time.time()-t1:4.0f}s", flush=True)
print(DEF, HIT)
