"""Putaran 2 · ringkasan bukti uji maju K4 vs juara (trade isi ≥ 4 Des 2026 WIB, sudah tutup, mesin 18 Des).
Interval: bootstrap 20.000× rata-rata R/trade (persentil 5-95 & 2,5-97,5), plus P(R/trade > 0) dan P(R/trade ≥ 0,042).
Argumen: <csv K4> <csv juara> [tanggal awal, default 2026-12-04]"""
import sys, numpy as np, pandas as pd
A = int(pd.Timestamp(sys.argv[3] if len(sys.argv) > 3 else "2026-12-04", tz="Asia/Jakarta").timestamp())
rng = np.random.default_rng(18122026)
def muat(f):
    d = pd.read_csv(f); d = d[~d.virt.astype(bool)]; return d[d.t_fill >= A].sort_values("t_exit")
K, J = muat(sys.argv[1]), muat(sys.argv[2])
for lab, d in (("K4", K), ("juara", J)):
    r = d.R_REAL.values; n = len(r)
    print(f"{lab:6s} n {n:3d} win {np.mean(r > 0)*100 if n else 0:5.1f}% R {r.sum():+6.2f} (stres {r.sum()-0.03*n:+6.2f}) R/trade {r.mean() if n else 0:+.3f}")
    if n >= 3:
        bs = rng.choice(r, (20000, n)).mean(1)
        print(f"        bootstrap R/trade 90% [{np.percentile(bs,5):+.3f}, {np.percentile(bs,95):+.3f}] 95% [{np.percentile(bs,2.5):+.3f}, {np.percentile(bs,97.5):+.3f}]"
              f" · P(>0) {np.mean(bs>0):.2f} · P(≥0,042) {np.mean(bs>=0.042):.2f}")
    for x in d.itertuples():
        print(f"          {pd.Timestamp(x.t_fill, unit='s', tz='Asia/Jakarta'):%d %b %H:%M} → {pd.Timestamp(x.t_exit, unit='s', tz='Asia/Jakarta'):%d %b %H:%M} "
              f"{x.coin:6s} {'L' if x.d == 1 else 'S'} {x.why[:22]:22s} {x.R_REAL:+.2f}R")
# selisih K4 − juara (bootstrap jumlah R, independen)
if len(K) and len(J):
    bk = rng.choice(K.R_REAL.values, (20000, len(K))).sum(1); bj = rng.choice(J.R_REAL.values, (20000, len(J))).sum(1)
    df = bk - bj
    print(f"K4 − juara jumlah R {K.R_REAL.sum()-J.R_REAL.sum():+.2f} · bootstrap 90% [{np.percentile(df,5):+.2f}, {np.percentile(df,95):+.2f}]"
          f" · P(K4 ≥ juara − 2R) {np.mean(df >= -2):.2f}")
# historis: seberapa sering 11-12 trade acak K4 2024-26 punya R/trade ≥ nilai sekarang (kalibrasi keberuntungan)
H = pd.read_csv(sys.argv[1]); H = H[~H.virt.astype(bool)]; H = H[(H.t_fill >= pd.Timestamp("2024-01-01", tz="Asia/Jakarta").timestamp()) & (H.t_fill < A)]
w = len(K); r = H.sort_values("t_fill").R_REAL.values
roll = np.convolve(r, np.ones(w), "valid") / w
print(f"kalibrasi: blok {w} trade berurutan K4 2024-26 (n blok {len(roll)}): median R/trade {np.median(roll):+.3f}, "
      f"P(blok ≥ {K.R_REAL.mean():+.3f}) {np.mean(roll >= K.R_REAL.mean()):.2f}, P(blok < 0) {np.mean(roll < 0):.2f}; R/trade 2024-26 {r.mean():+.3f}")
