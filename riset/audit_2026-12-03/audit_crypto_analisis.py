"""Analisis audit K3* crypto. Argumen: <repo> <data> <k2_csv> <k3e_csv|-> <label>"""
import json, os, sys, calendar
REPO, DATA, K2, K3E, LAB = sys.argv[1:6]
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset"), REPO, os.path.dirname(os.path.abspath(__file__))]
import numpy as np, pandas as pd
import audit_lib as A
import inti, t7_overlay as T7          # HANYA untuk mereproduksi klaim (pembanding)

KL = {}
def kl(c):
    if c not in KL:
        a = np.array(json.load(open(f"{DATA}/klines/{c}.json")), float)
        KL[c] = (a[:, 0].astype(np.int64), a[:, 1], a[:, 2], a[:, 3])
    return KL[c]
def jalur(x):                      # identik dengan skrip klaim
    T, O, H, L = kl(x["koin"]); a = np.array(json.load(open(f"{DATA}/klines/{x['koin']}.json")), float) if False else None
    i0 = np.searchsorted(T, x["t0"]); i1 = np.searchsorted(T, x["t1"]); s = slice(i0, max(i1, i0 + 1))
    return T[s], O[s], H[s], L[s], O[s]
SK = dict(taker=0.0005, slip=0.0003, maker=0.0002)
def biaya(x, px, maker=False):
    return (SK["taker"] + SK["slip"]) * x["e"] / x["r0"] + ((SK["maker"]) if maker else (SK["taker"] + SK["slip"])) * px / x["r0"]

def load(fn):
    df = pd.read_csv(fn)
    out = []
    for r in df.itertuples():
        out.append(dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL), w=1.0, strat="BUY" if r.d == 1 else "SELL", koin=r.coin,
                        e=float(r.e), d=int(r.d), r0=float(r.r0), rx_asli=float((r.ex - r.e) * r.d / r.r0), rev=bool(r.rev),
                        lockx=bool(getattr(r, "lockx", False)), why=r.why, Rg=float(r.R)))
    return sorted(out, key=lambda x: x["t1"])

def fmt(s):
    if not s: return "-"
    return (f"n {s['n']} WR {s['wr']}% PF {s['pf']} R/thn {s['Rthn']} (%/thn @1% {s['pct']}) DDR {s['ddR']} (DD% nonkomp {s['dd_pct_nonkomp']}, "
            f"komp {s['dd_pct_komp']}) runtun {s['runtun']} minus {s['minus']} thn {s['thn']}")

def blok(nm, tr):
    print(f"\n## {nm}")
    for a, b, lab in ((None, None, "SEMUA"), (2022, 2026, "2022-26"), (2024, 2026, "OOS 2024+")):
        print(f"  {lab:<10} {fmt(A.stats(tr, 1.0, a, b))}")
    for c in (0.03, 0.05):
        print(f"  stres -{c}R   {fmt(A.stats(A.stres(tr, c), 1.0, 2022, 2026))} (2022-26)")
        print(f"  stres -{c}R   {fmt(A.stats(A.stres(tr, c)))} (SEMUA)")
    print(f"  tanpa 2% terbaik {fmt(A.stats(A.tanpa_top(tr)))}")
    print(f"  tanpa 2% terbaik 2022-26 {fmt(A.stats(A.tanpa_top([x for x in tr if A.yr(x['t0']) >= 2022])))}")

base = load(K2)
print(f"[{LAB}] K2 dasar: {len(base)} trade, revenge {sum(x['rev'] for x in base)}")
blok("K2 saja", base)

# 1) reproduksi klaim dengan kode mereka
kl3 = inti.jeda_beruntun(T7.lapis(base, jalur, 0.2, 0.2, 1.0, 0.5), 3)
blok("KLAIM: T7.lapis(0.2,0.2,1,0.5)+inti.jeda(3) (kode repo)", kl3)
s = inti.nilai(kl3, 1.0, None, None, 0)
print("  inti.nilai SEMUA:", {k: s[k] for k in ("n", "wr", "pf", "persen", "dd", "ddR", "beruntun", "minus")})
# 2) implementasi ulang saya, asumsi sama (biaya 0,02, candle keluar tidak dicek)
my0 = A.jeda(A.lapis_audit(base, kl, incl_exit_candle=False), 3)
blok("AUDIT ulang (asumsi sama: 0,02R, candle keluar tidak dicek)", my0)
# 3) biaya REAL per trade + candle keluar dicek
my1 = A.jeda(A.lapis_audit(base, kl, biaya_keluar=biaya, incl_exit_candle=True), 3)
blok("AUDIT: biaya REAL per trade + candle keluar dicek", my1)
# 4) slip kunci 0,1R
my2 = A.jeda(A.lapis_audit(base, kl, biaya_keluar=biaya, incl_exit_candle=True, slip_kunci=0.1), 3)
blok("AUDIT: + kunci terisi 0,1R lebih buruk", my2)
kl3s = inti.jeda_beruntun([dict(x, r=x["r"] - (0.1 if x["t1"] != y["t1"] else 0)) for x, y in zip(*[sorted(T7.lapis(base, jalur, 0.2, 0.2, 1.0, 0.5), key=lambda z: (z['koin'], z['t0'])), sorted(base, key=lambda z: (z['koin'], z['t0']))])], 3)
blok("KLAIM + kunci 0,1R lebih buruk (kode repo, keluar kunci = t1 berubah)", kl3s)

# 5) konsistensi revenge: revenge yang induknya (SL penuh) berubah jadi keluar kunci di lapis
lp = {(x["koin"], x["t0"]): x for x in T7.lapis(base, jalur, 0.2, 0.2, 1.0, 0.5)}
per_koin = {}
for x in base: per_koin.setdefault(x["koin"], []).append(x)
yatim = []
for x in base:
    if not x["rev"]: continue
    cand = [y for y in per_koin[x["koin"]] if not y["rev"] and y["t1"] <= x["t0"] and x["t0"] - y["t1"] <= 3 * 86400 + 3600 and y["Rg"] <= -0.9]
    if not cand: continue
    par = max(cand, key=lambda y: y["t1"])
    if lp[(par["koin"], par["t0"])]["t1"] != par["t1"]: yatim.append(x)
print(f"\n## Revenge yatim (induk SL penuh berubah jadi keluar kunci): {len(yatim)}/{sum(x['rev'] for x in base)} · R {sum(x['r'] for x in yatim):+.1f}")
ids = set(id(x) for x in yatim)
kl3k = inti.jeda_beruntun(T7.lapis([x for x in base if id(x) not in ids], jalur, 0.2, 0.2, 1.0, 0.5), 3)
blok("KLAIM tanpa revenge yatim", kl3k)

# 6) live-konsisten: lapis di dalam mesin (slot, revenge, biaya REAL) + jeda audit
if K3E != "-":
    k3e = load(K3E)
    blok("MESIN: kunci+parsial di dalam mesin, TANPA jeda", k3e)
    k3ej = A.jeda(k3e, 3)
    blok("MESIN: kunci+parsial di dalam mesin + jeda3 (live-konsisten)", k3ej)
    k3ejs = A.jeda([dict(x, r=x["r"] - (0.1 if x["lockx"] else 0)) for x in k3e], 3)
    blok("MESIN + jeda3 + kunci terisi 0,1R lebih buruk", k3ejs)
    print(f"  porsi keluar kunci {np.mean([x['lockx'] for x in k3e]):.2f} · trade/thn mesin vs lapis: {len(k3e)} vs {len(base)}")
