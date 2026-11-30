"""Sesi 1 Des 2026 · SARINGAN (maks 10 varian, ATURAN_BERSAMA E.2) — daftar koin TETAP, replay mesin asli, biaya REAL.
Tema: (1) SKILL SNR tahap 2 putaran 3 = DEFINISI BARU: level PERIODE (PDL/PWL) sebagai pemicu REVENGE setelah SL (ATURAN J:
revenge/susulan crypto swing belum ada) — pembanding non-SNR = low/high 72 candle; (2) T7 struktural: batas posisi searah,
jeda per koin setelah SL (jalan lain selain TP cepat #91, keputusan pemilik B2).
Periode pilih saringan = 2020-2021 (daftar tetap mulai Okt 2019); IS 2020-23 / OOS 2024+ ditampilkan untuk info.
Pemakaian: python sesi_2026_12_01.py <repo> <data_dir>"""
import os, pickle, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO, DATA = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], REPO, DATA]
import tahap0_semua_tahun as t0
import revenge as rv
sys.path.insert(0, os.path.join(REPO, "riset", "massal"))
import inti
t0.rp.load(REPO, DATA)
sb = t0.rp.sb

VAR = {
    "juara": {},
    "R1 balik PD k8 W3": dict(rev=dict(arah="balik", lvl="PD", k=8, W=3)),
    "R2 balik PW k8 W3": dict(rev=dict(arah="balik", lvl="PW", k=8, W=3)),
    "R3 balik 72 k8 W3 (non-SNR)": dict(rev=dict(arah="balik", lvl="72", k=8, W=3)),
    "R4 balik PD k4 W3": dict(rev=dict(arah="balik", lvl="PD", k=4, W=3)),
    "R5 balik PD k8 W3 tanpa funding": dict(rev=dict(arah="balik", lvl="PD", k=8, W=3, fund=False)),
    "R6 searah PD k8 W3": dict(rev=dict(arah="searah", lvl="PD", k=8, W=3)),
    "R7 balik PD k8 W3 +stagnan": dict(rev=dict(arah="balik", lvl="PD", k=8, W=3, stag=True)),
    "S1 searah maks 6": dict(searah_maks=6),
    "J1 jeda koin 3h setelah SL": dict(jeda_koin=3),
}


def ke_inti(df):
    return [dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL)) for r in df.itertuples()]


def jalan(nm):
    a = time.time()
    rv.pasang(sb, VAR[nm])
    try:
        df, _ = t0.run_replay()
        df = rv.tandai(t0.add_costs(df))
    finally:
        rv.lepas()
    return df, time.time() - a


if __name__ == "__main__":
    H = {}
    print("| varian | n | rev n | rev R | 20-21 R/thn | 20-21 DD | 20-21 runtun | IS PF | IS %/thn | IS DD | IS runtun | OOS PF | OOS %/thn | OOS DD | OOS runtun | tahun<1R | dtk |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for nm in VAR:
        df, dt_ = jalan(nm); H[nm] = df
        p = df[(df.year >= 2020) & (df.year <= 2021)]
        tp = p.groupby("year").R_REAL.sum()
        IS = inti.nilai(ke_inti(df[(df.year >= 2020) & (df.year <= 2023)]), 1.0)
        OOS = inti.nilai(ke_inti(df[df.year >= 2024]), 1.0)
        th = df[df.year >= 2020].groupby("year").R_REAL.sum()
        r = df[df.rev]
        print(f"| {nm} | {len(df)} | {len(r)} | {r.R_REAL.sum():+.1f} | {tp.mean():.1f} | {t0.maxdd(p.R_REAL.values):.1f} | {rv.runtun(p.R_REAL.values)} | "
              f"{IS['pf']:.2f} | {IS['persen']:+.1f} | {IS['dd']:.1f} | {IS['beruntun']} | {OOS['pf']:.2f} | {OOS['persen']:+.1f} | {OOS['dd']:.1f} | "
              f"{OOS['beruntun']} | {int((th < 1).sum())} | {dt_:.0f} |", flush=True)
    pickle.dump(H, open(f"{DATA}/sesi_1201.pkl", "wb"))
    for nm, df in H.items():
        th = df[df.year >= 2020].groupby("year").R_REAL.sum()
        r = df[df.rev]
        extra = f" · revenge WR {(r.R_REAL > 0).mean() * 100:.0f}% avg {r.R_REAL.mean():+.3f}" if len(r) else ""
        print(nm, " ".join(f"{y % 100:02d}:{v:+.0f}" for y, v in th.items()), extra)
