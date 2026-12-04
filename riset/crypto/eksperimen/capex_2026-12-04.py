"""CAPEX 4 Des 2026 (sore) · uji PRA-DAFTAR K4 @ risiko 0,85% (lihat capex_2026-12-04_pradaftar.md; aturan dikunci sebelum uji).
Masukan: CSV keluaran k4_mesin_2026-12-04.py (mesin live-konsisten). Tidak ada pemilihan konfigurasi/skala di skrip ini.
Argumen: <k4_bot.csv> <juara_bot.csv> [<k4_pit.csv> <juara_pit.csv>]"""
import os, sys
import pandas as pd
R0 = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(R0, "..", "..", "massal"), os.path.join(R0, "..", "..")]
import inti, signifikansi as SG

RISK, STRES = 0.85, 0.03
yr = inti.tahun


def muat(fn):
    df = pd.read_csv(fn)
    if "virt" in df: df = df[~df.virt]
    return sorted([dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL)) for r in df.itertuples()], key=lambda x: x["t1"])


def sub(tr, y0, y1): return [x for x in tr if y0 <= yr(x["t1"]) <= y1]
def st(tr): return [dict(x, r=x["r"] - STRES) for x in tr]
def nil(tr): return inti.nilai(tr, RISK)
def tanpa_top(tr, f=0.02):
    k = max(1, int(round(len(tr) * f))); cut = sorted(x["r"] for x in tr)[-k]
    return [x for x in tr if x["r"] < cut]


def ok6(s): return s is not None and all(s["lolos"][t] for t in ("T1", "T3", "T4", "T5", "T6", "T7"))
def fmt(s):
    if not s: return "-"
    L = s["lolos"]; o = "".join(t[1] if L[t] else "." for t in ("T1", "T3", "T4", "T5", "T6", "T7"))
    return (f"n {s['n']:5d} WR {s['wr']*100:4.1f}% PF {s['pf']:.2f} {s['persen']:+6.1f}%/thn DD {s['dd']:5.1f}% runtun {s['beruntun']:2d} "
            f"{s['mgg']:.1f}/mgg minus {s['minus'] or '-'} [{o}]")


def P(a, b, c=0.0, t0="2022-01-01"):
    return SG.banding([(x["t1"], x["r"] - c) for x in a], [(x["t1"], x["r"] - c) for x in b], int(inti.ts(t0)), None)["P_rasio_lebih_baik"]


def lapor(nm, tr, y0, y1):
    t = sub(tr, y0, y1); s, ss = nil(t), nil(st(t))
    print(f"  {nm:<30} {fmt(s)}\n  {'  stres -0,03R':<30} {fmt(ss)}\n  {'  tanpa 2% terbaik':<30} {fmt(nil(tanpa_top(t)))}")
    print(f"  {'  per tahun % (nominal)':<30} {s['thn']}\n  {'  per tahun % (stres)':<30} {ss['thn']}")
    return s, ss


A = sys.argv[1:]
KB, JB = muat(A[0]), muat(A[1])
hasil = {}
print(f"#### K4 b0.15_k0.1_f0.25_cek_none + K2 @ risiko {RISK}% · stres -{STRES}R/trade")
print("\n== DAFTAR BOT: gerbang latih WF (nominal, T1,T3-T7) ==")
gerbang = True
for ymax in (2021, 2023, 2025):
    s = nil(sub(KB, 2020, ymax)); g = ok6(s); gerbang &= g
    print(f"  latih 2020-{ymax}: {fmt(s)} -> {'LOLOS' if g else 'GAGAL'}")
print(f"  GERBANG LATIH: {'LOLOS' if gerbang else 'GAGAL'}")


def wf(nm, K, J):
    print(f"\n== {nm}: jendela uji WF ==")
    okw = True
    for a, b in ((2022, 2023), (2024, 2025), (2026, 2026)):
        t = sub(K, a, b); s, ss = nil(t), nil(st(t))
        g = s and ss and s["pf"] > 1.1 and not s["minus"] and ss["pf"] > 1.0; okw &= bool(g)
        print(f"  uji {a}-{b}: {fmt(s)}\n  {'':12}stres {fmt(ss)} -> {'OK' if g else 'GAGAL'}")
    print(f"\n== {nm}: sambungan uji 2022-26 (KLAIM) ==")
    s, ss = lapor("2022-26", K, 2022, 2026)
    so, sso = lapor("OOS 2024-26", K, 2024, 2026)
    ref = nil(sub(KB, 2020, 2023))
    t9 = so["pf"] > 1.1 and so["rthn"] >= 0.7 * ref["rthn"]
    pr, prs = P(J, K), P(J, K, STRES)
    print(f"  T9: OOS R/thn {so['rthn']:.1f} vs 0,7 x pembanding 2020-23 daftar bot {ref['rthn']:.1f} -> {0.7*ref['rthn']:.1f}; "
          f"PF OOS {so['pf']:.2f} -> {'LOLOS' if t9 else 'GAGAL'}")
    print(f"  P_rasio 2022+ vs juara {pr:.3f} (stres {prs:.3f})")
    return dict(s=s, ss=ss, so=so, sso=sso, okw=okw, t9=t9, pr=pr, prs=prs)


hasil["bot"] = wf("DAFTAR BOT", KB, JB)
lapor("semua 2020-26 (daftar bot)", KB, 2020, 2026)
if len(A) >= 4:
    hasil["pit"] = wf("PIT", muat(A[2]), muat(A[3]))
U = "pit" if "pit" in hasil else "bot"
h = hasil[U]; s, ss = h["s"], h["ss"]
print(f"\n== VONIS (semesta utama: {U.upper()} 2022-26) ==")
rows = []
for t in ("T1", "T3", "T4", "T5", "T6", "T7"):
    rows.append((t, s["lolos"][t], ss["lolos"][t]))
for t, a, b in rows: print(f"  {t}: nominal {'✅' if a else '❌'} · stres {'✅' if b else '❌'}")
t2 = gerbang and h["okw"]
print(f"  T2 (WF gerbang latih + jendela uji): {'✅' if t2 else '❌'}  ·  T8 {s['mgg']:.1f} trade/mgg (K2 ikut)  ·  T9 {'✅' if h['t9'] else '❌'}")
lolos = all(a and b for _, a, b in rows) and t2 and h["t9"] and h["so"]["pf"] > 1.1 and h["sso"]["pf"] > 1.0
print("VONIS:", "KLAIM — butuh auditor independen" if lolos else "GAGAL")
