"""Tetangga C1 (pra-daftar tambahan wf_tetap_2026-12-08_pradaftar.md). Argumen: <folder_csv> [risiko]"""
import glob, os, sys
import pandas as pd
R0 = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(R0, "..", "..", "massal")]
import inti
T6 = ("T1", "T3", "T4", "T5", "T6", "T7"); RISK = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0


def muat(fn):
    df = pd.read_csv(fn); df = df[~df.virt.astype(bool)]
    return sorted([dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL)) for r in df.itertuples()], key=lambda x: x["t1"])


def f(s):
    o = "".join(t[1] if s["lolos"][t] else "." for t in T6)
    return f"n {s['n']:4d} WR {s['wr']*100:3.0f}% PF {s['pf']:.2f} {s['persen']:+5.1f}%/thn DD {s['dd']:4.1f}% runtun {s['beruntun']:2d} {s['mgg']:.1f}/mgg [{o}]"


ok = 0; fs = sorted(glob.glob(os.path.join(sys.argv[1], "*.csv")))
for fn in fs:
    tr = muat(fn); L = []
    for a, b in ((2020, 2023), (2024, 2026), (2022, 2026)):
        t = [x for x in tr if a <= inti.tahun(x["t1"]) <= b]
        L.append((inti.nilai(t, RISK), inti.nilai([dict(x, r=x["r"] - 0.03) for x in t], RISK)))
    g = all(L[0][0]["lolos"][t] and L[1][0]["lolos"][t] for t in T6); ok += g
    print(f"{os.path.basename(fn)[:-4]:<28} {'LOLOS' if g else 'gagal'}\n   IS  {f(L[0][0])} | stres {f(L[0][1])}\n   OOS {f(L[1][0])} | stres {f(L[1][1])}\n   22-26 {f(L[2][0])} | stres {f(L[2][1])}")
print(f"TETANGGA LOLOS {ok}/{len(fs)} = {ok/len(fs):.0%} (syarat ≥ 60%)")
