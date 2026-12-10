"""Penilaian #116 sesuai pra-daftar m116_pradaftar_2026-12-11.md (tidak ada pemilihan).
Argumen: <folder_csv> <juara.csv> [risiko utama, default 0,85]"""
import glob, os, sys
import pandas as pd
R0 = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(R0, "..", "..", "massal"), os.path.join(R0, "..", "..")]
import inti, signifikansi as SG

RISK = float(sys.argv[3]) if len(sys.argv) > 3 else 0.85
STRES = 0.03
T6 = ("T1", "T3", "T4", "T5", "T6", "T7")
yr = inti.tahun


def muat(fn):
    df = pd.read_csv(fn)
    if "virt" in df: df = df[~df.virt.astype(bool)]
    return sorted([dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL)) for r in df.itertuples()], key=lambda x: x["t1"])


def sub(tr, y0, y1): return [x for x in tr if y0 <= yr(x["t1"]) <= y1]
def st(tr): return [dict(x, r=x["r"] - STRES) for x in tr]
def tanpa_top(tr, f=0.02):
    k = max(1, int(round(len(tr) * f))); cut = sorted(x["r"] for x in tr)[-k]
    return [x for x in tr if x["r"] < cut]


def fmt(s):
    if not s: return "-"
    o = "".join(t[1] if s["lolos"][t] else "." for t in T6)
    return (f"n {s['n']:5d} WR {s['wr']*100:4.1f}% PF {s['pf']:.2f} {s['persen']:+6.1f}%/thn DD {s['dd']:5.1f}% runtun {s['beruntun']:2d} "
            f"{s['mgg']:.1f}/mgg minus {s['minus'] or '-'} [{o}]")


def P(a, b, c=0.0, t0="2022-01-01"):
    return SG.banding([(x["t1"], x["r"] - c) for x in a], [(x["t1"], x["r"] - c) for x in b], int(inti.ts(t0)), None)["P_rasio_lebih_baik"]


V = {os.path.basename(f)[:-4]: muat(f) for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.csv")))}
J = muat(sys.argv[2])
K4 = next(v for k, v in V.items() if k.endswith("__none"))
sj = inti.nilai(sub(J, 2022, 2026), RISK)
print(f"#### #116 MODE RUNTUN · risiko {RISK}% · stres -{STRES}R · {len(V)} CSV (K4 + varian)")
print(f"juara v2 2022-26: {fmt(sj)}\n            stres {fmt(inti.nilai(st(sub(J, 2022, 2026)), RISK))}")
hasil = {}
for nm, tr in V.items():
    print(f"\n== {nm} ==")
    t = sub(tr, 2022, 2026); s, ss = inti.nilai(t, RISK), inti.nilai(st(t), RISK)
    s1 = inti.nilai(t, 1.0); ss1 = inti.nilai(st(t), 1.0)
    print(f"  2022-26 nominal : {fmt(s)}\n  2022-26 stres   : {fmt(ss)}")
    print(f"  @1% nominal     : {fmt(s1)}\n  @1% stres       : {fmt(ss1)}")
    print(f"  tanpa 2% terbaik: {fmt(inti.nilai(tanpa_top(t), RISK))}")
    print(f"  per tahun % stres {ss['thn']}")
    c1 = all(s["lolos"][x] and ss["lolos"][x] for x in T6)
    okw = True
    for a, b in ((2022, 2023), (2024, 2025), (2026, 2026)):
        w = sub(tr, a, b); sw, ssw = inti.nilai(w, RISK), inti.nilai(st(w), RISK)
        ok = bool(sw and ssw and sw["pf"] > 1.1 and ssw["pf"] > 1.0 and not sw["minus"]); okw &= ok
        print(f"  jendela {a}-{b}: PF {sw['pf']:.2f} runtun {sw['beruntun']} | stres PF {ssw['pf']:.2f} runtun {ssw['beruntun']} DD {ssw['dd']:.1f}% -> {'OK' if ok else 'GAGAL'}")
    ref, ref2 = inti.nilai(sub(tr, 2020, 2023), RISK), inti.nilai(sub(tr, 2021, 2023), RISK)
    oos = sub(tr, 2024, 2026); so = inti.nilai(oos, RISK)
    t9 = so["pf"] > 1.1 and so["rthn"] >= 0.7 * ref["rthn"]
    t8 = s["mgg"] >= sj["mgg"]
    print(f"  T9: OOS 24-26 PF {so['pf']:.2f} R/thn {so['rthn']:.1f} vs 0,7 × {ref['rthn']:.1f} = {0.7*ref['rthn']:.1f} -> {'LOLOS' if t9 else 'GAGAL'}"
          f" · info 0,7 × 2021-23 {ref2['rthn']:.1f} = {0.7*ref2['rthn']:.1f}")
    print(f"  T8: {s['mgg']:.1f} vs juara {sj['mgg']:.1f}/mgg -> {'LOLOS' if t8 else 'GAGAL'}")
    if tr is not K4:
        print(f"  P_rasio 2022+ vs K4: {P(K4, tr):.3f} (stres {P(K4, tr, STRES):.3f}) · vs juara: {P(J, tr):.3f} (stres {P(J, tr, STRES):.3f})")
    hasil[nm] = dict(c1=c1, c2=okw, t9=t9, t8=t8)
    print(f"  SYARAT: (1) T1,T3-T7 nominal+stres {'LOLOS' if c1 else 'GAGAL'} · (2) jendela {'LOLOS' if okw else 'GAGAL'} · (3) T9 {'LOLOS' if t9 else 'GAGAL'} · (4) T8 {'LOLOS' if t8 else 'GAGAL'}")
print("\nRINGKAS:", hasil)
A = next((v for k, v in hasil.items() if k.endswith("__mfill3")), None); B = next((v for k, v in hasil.items() if k.endswith("__mfill5")), None)
if A and B:
    lolos = A["c1"] and A["c2"] and A["t9"] and A["t8"] and B["c1"] and B["c2"]
    print("VONIS #116:", "LOLOS tahap backtest → PIT sekali (A)" if lolos else "GAGAL — tidak ada varian/ambang lain di sesi ini")
