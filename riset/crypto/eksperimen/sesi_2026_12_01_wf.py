"""Sesi 1 Des 2026 · TAHAP B: walk-forward berlabuh, daftar SESUAI MASANYA (_wf.py), biaya REAL, Nov 2017-skrg.
Keluarga yang lolos saringan sesi_2026_12_01.py: REVENGE SEARAH (masuk lagi searah setelah SL penuh, stop di level PERIODE).
Varian (tetangga diuji bersama, ditetapkan SEBELUM melihat hasil WF): level PD/PW/72(non-SNR) × jendela 2/3/5 hari × picu
(SL penuh / + stagnan). Aturan pilih standar _wf (tahun < +1R paling sedikit, lalu R/thn) di periode pilih saja.
Juga: P_rasio vs juara (riset/signifikansi.py, awal uji 2020-01-01), target T1-T8 (inti.nilai) uji tersambung, stres +0,03R,
dan perbandingan PD vs 72 (apakah level SNR lebih baik dari level non-SNR → bukti skill tahap 2).
Pemakaian: python sesi_2026_12_01_wf.py <repo> <data_lama>"""
import os, pickle, sys, time
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _wf, revenge as rv
REPO, DATA = sys.argv[1], sys.argv[2]
_wf.load(REPO, DATA)
sb, t0 = _wf.sb, _wf.t0
sys.path.insert(0, os.path.join(REPO, "riset")); sys.path.insert(0, os.path.join(REPO, "riset", "massal"))
import signifikansi as sig, inti

VAR = {"juara": {}}
for lvl in ("PD", "PW", "72"):
    for W in (2, 3, 5):
        VAR[f"searah {lvl} W{W}"] = dict(rev=dict(arah="searah", lvl=lvl, k=8, W=W))
VAR["searah PD W3 +stagnan"] = dict(rev=dict(arah="searah", lvl="PD", k=8, W=3, stag=True))
VAR["searah PW W3 +stagnan"] = dict(rev=dict(arah="searah", lvl="PW", k=8, W=3, stag=True))


def jalan(nm):
    a = time.time(); rv.pasang(sb, VAR[nm])
    try:
        df = rv.tandai(_wf.run())
    finally:
        rv.lepas()
    t = _wf.per_tahun(df); r = df[df.rev]
    print(f"{nm:<24} n {len(df):5d} rev {len(r):3d} ({r.R_REAL.sum():+6.1f}R, WR {(r.R_REAL > 0).mean() * 100 if len(r) else 0:.0f}%) "
          f"tot {df.R_REAL.sum():7.1f} DD {t0.maxdd(df.R_REAL.values):5.1f} runtun {rv.runtun(df.R_REAL.values)} · "
          + " ".join(f"{y % 100:02d}:{v:+.0f}" for y, v in t.items()) + f" · {time.time() - a:.0f}s", flush=True)
    return nm, df


def ke_inti(df):
    return [dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL)) for r in df.itertuples()]


def lapor(nama, pilih, u, j):
    ju = j[j.year >= 2020]; tab = _wf.per_tahun(u)
    b = sig.banding([(int(x.t_exit), x.R_REAL) for x in ju.itertuples()], [(int(x.t_exit), x.R_REAL) for x in u.itertuples()], mulai=1577836800)
    s, sj = inti.nilai(ke_inti(u), 1.0), inti.nilai(ke_inti(ju), 1.0)
    st = inti.nilai([dict(x, r=x["r"] - 0.03) for x in ke_inti(u)], 1.0)
    print(f"\n== WF {nama} ==\npilihan: {pilih}")
    print("uji per tahun:", {int(y): round(float(r), 1) for y, r in tab.items()})
    print("juara        :", {int(y): round(float(r), 1) for y, r in _wf.per_tahun(ju).items()})
    for nm, x in (("WF", s), ("juara", sj), ("WF stres", st)):
        print(f"  {nm:<9} n {x['n']} PF {x['pf']:.2f} WR {x['wr']*100:.0f}% {x['persen']:+.1f}%/thn DD {x['dd']:.1f}% runtun {x['beruntun']} "
              f"minus {x['minus']} rasio {x['rasio']:.2f} target {x['n_lolos']}/7 {[k for k, v in x['lolos'].items() if not v]}")
    print("signifikansi:", b, flush=True)
    return dict(pilih=pilih, tab=tab, sig=b, s=s, sj=sj, st=st)


if __name__ == "__main__":
    H = dict(jalan(k) for k in VAR)
    pickle.dump(H, open(f"{DATA}/sesi_1201_wf.pkl", "wb"))
    j = H["juara"]; out = {}
    tab, pl, u = _wf.walk(H); out["std"] = lapor("aturan pilih standar (tahun<1R, R/thn)", pl, u, j)
    # SNR vs non-SNR: hanya keluarga PD+PW vs hanya keluarga 72 (masing-masing WF sendiri + juara)
    for nm, keep in (("SNR (PD/PW)", ("PD", "PW")), ("non-SNR (72)", ("72",))):
        sub = {k: v for k, v in H.items() if k == "juara" or any(f" {x} " in k + " " for x in keep)}
        tab, pl, u = _wf.walk(sub); out[nm] = lapor(f"keluarga {nm}", pl, u, j)
    for k in ("searah PD W3", "searah 72 W3"):
        out[k] = lapor(f"{k} tetap (info; dipilih saringan daftar tetap 2020-21)", [k], H[k][H[k].year >= 2020].sort_values("t_exit"), j)
    for k in H: print(k, "P(tahun minus) %:", {y: round(v, 1) for y, v in t0.p_minus(H[k]).items()})
    pickle.dump(out, open(f"{DATA}/sesi_1201_wf_hasil.pkl", "wb"))
