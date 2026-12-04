"""CAPEX 4 Des 2026 (sore b) · BEDAH penurunan R/thn K4 (2020-23 vs 2024-26). TANPA pemilihan parameter.
Masukan: CSV mesin k4_mesin_2026-12-04.py (K4 b0.15_k0.1_f0.25_cek_none + K2). Argumen: <k4_bot.csv> <k4_pit.csv> <data_dir>
Dekomposisi: dR/thn komponen = (n/thn_baru - n/thn_lama) * R/trade_lama  [frekuensi]  +  n/thn_baru * (R/trade_baru - R/trade_lama)  [mutu].
Lama periode = rentang t0..t1 seluruh trade periode itu (sama dengan inti.nilai) -> jumlah komponen = total."""
import json, sys, time, os
import numpy as np, pandas as pd
R0 = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(R0, "..", "..", "massal"), os.path.join(R0, "..", "..")]
import pit

BOT, PIT, DATA = sys.argv[1:4]


def muat(fn):
    d = pd.read_csv(fn)
    d = d[~d.virt].copy()
    d["y"] = pd.to_datetime(d.t_exit, unit="s").dt.year
    d["sisi"] = np.where(d.d > 0, "long", "short")
    d["modul"] = np.where(d.rev, "revenge K2", "utama")
    st = d.why.str.contains("stagnan")
    d["keluar"] = np.select([st, d.R_REAL <= -0.5, d.R_REAL >= 0.5, d.lock],
                            ["stagnan", "SL penuh", "TP/trail >=0,5R", "kunci (<0,5R)"], "SL lain (-0,5..0,5R)")
    return d


def rank_pit(d):
    cache = {}
    def rk(row):
        m = time.strftime("%Y-%m", time.gmtime(row.t_fill))
        if m not in cache: cache[m] = {c: i for i, c in enumerate(pit.ranked(DATA, m))}
        i = cache[m].get(row.coin, 999)
        return "1-10" if i < 10 else "11-25" if i < 25 else "26-50" if i < 50 else ">50"
    d["peringkat"] = [rk(r) for r in d.itertuples()]
    return d


def lama(x): return (x.t_exit.max() - x.t_fill.min()) / (365.25 * 86400)


def bedah(d, kol, a=(2020, 2023), b=(2024, 2026)):
    A, B = d[d.y.between(*a)], d[d.y.between(*b)]
    LA, LB = lama(A), lama(B)
    tot = B.R_REAL.sum() / LB - A.R_REAL.sum() / LA
    print(f"\n  per {kol}: R/thn {A.R_REAL.sum()/LA:.1f} -> {B.R_REAL.sum()/LB:.1f} (d {tot:+.1f}); lama {LA:.2f} / {LB:.2f} thn")
    print(f"  {'grup':<22}{'n/thn A':>8}{'n/thn B':>8}{'R/tr A':>8}{'R/tr B':>8}{'R/thn A':>8}{'R/thn B':>8}{'dFrek':>7}{'dMutu':>7}{'d tot':>7}")
    for g in sorted(set(A[kol]) | set(B[kol])):
        a_, b_ = A[A[kol] == g], B[B[kol] == g]
        na, nb = len(a_) / LA, len(b_) / LB
        ra = a_.R_REAL.mean() if len(a_) else 0.0; rb = b_.R_REAL.mean() if len(b_) else 0.0
        fq, mt = (nb - na) * ra, nb * (rb - ra)
        print(f"  {str(g):<22}{na:8.0f}{nb:8.0f}{ra:+8.3f}{rb:+8.3f}{na*ra:+8.1f}{nb*rb:+8.1f}{fq:+7.1f}{mt:+7.1f}{fq+mt:+7.1f}")


def btc_tahun():
    k = json.load(open(f"{DATA}/klines/BTC.json"))
    df = pd.DataFrame([(int(r[0]) // 1000 if int(r[0]) > 1e11 else int(r[0]), float(r[4])) for r in k], columns=["t", "c"])
    df["y"] = pd.to_datetime(df.t, unit="s").dt.year
    g = df.groupby("y").c.agg(["first", "last"])
    return ((g["last"] / g["first"] - 1) * 100).round(0).to_dict()


for nm, fn in (("DAFTAR BOT", BOT), ("PIT", PIT)):
    d = muat(fn)
    if nm == "PIT": d = rank_pit(d)
    print(f"\n######## {nm} · n {len(d)} · R total {d.R_REAL.sum():+.1f}")
    for kol in ("modul", "sisi", "keluar") + (("peringkat",) if nm == "PIT" else ()):
        bedah(d, kol)
    d["sisi_keluar"] = d.sisi + "/" + d.keluar
    bedah(d, "sisi_keluar")
    print("\n  per tahun: n, R/trade, R, WR, rata menang, rata kalah, % R dari 2% trade terbaik")
    for y, x in d.groupby("y"):
        k = max(1, int(round(len(x) * 0.02))); top = x.R_REAL.nlargest(k).sum()
        print(f"  {y}: n {len(x):4d} R/tr {x.R_REAL.mean():+.3f} R {x.R_REAL.sum():+7.1f} WR {(x.R_REAL>0).mean()*100:4.1f}% "
              f"menang {x.R_REAL[x.R_REAL>0].mean():+.3f} kalah {x.R_REAL[x.R_REAL<0].mean():+.3f} top2% {top:+6.1f}R "
              f"long {(x.d>0).mean()*100:3.0f}%  TP>=0,5R {(x.R_REAL>=0.5).mean()*100:4.1f}%")
    print("\n  rezim (info T9, definisi TIDAK diubah): R/thn per tahun kalender")
    for y, x in d.groupby("y"): print(f"   {y}: {x.R_REAL.sum()/lama(x):+6.1f} R/thn")
    for a, b in ((2020, 2023), (2021, 2023), (2022, 2023), (2020, 2021), (2024, 2026)):
        x = d[d.y.between(a, b)]; print(f"   {a}-{b}: {x.R_REAL.sum()/lama(x):+6.1f} R/thn  (n/thn {len(x)/lama(x):.0f}, R/tr {x.R_REAL.mean():+.3f})")
try:
    print("\n  BTC % per tahun (rezim):", btc_tahun())
except Exception as e:
    print("  BTC tahunan gagal:", e)
