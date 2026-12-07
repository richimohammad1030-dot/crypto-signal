"""WF berlabuh TETAP per jendela, skor TARGET-DULU + stres (pra-daftar: wf_tetap_2026-12-08_pradaftar.md).
Masukan: folder CSV keluaran k4_mesin_2026-12-04.py (grid, daftar bot) + CSV juara v2 (TANPA_REVENGE, b0).
Argumen: <folder_grid> <juara.csv>
Tidak ada pemilihan selain aturan pra-daftar. Risiko 1%, stres -0,03R/trade."""
import glob, os, sys
import pandas as pd
R0 = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(R0, "..", "..", "massal"), os.path.join(R0, "..", "..")]
import inti, signifikansi as SG

RISK, STRES = 1.0, 0.03
T6 = ("T1", "T3", "T4", "T5", "T6", "T7")
yr = inti.tahun


def muat(fn):
    df = pd.read_csv(fn)
    if "virt" in df: df = df[~df.virt.astype(bool)]
    return sorted([dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL)) for r in df.itertuples()], key=lambda x: x["t1"])


def sub(tr, y0, y1): return [x for x in tr if y0 <= yr(x["t1"]) <= y1]
def st(tr): return [dict(x, r=x["r"] - STRES) for x in tr]
def nil(tr): return inti.nilai(tr, RISK)
def tanpa_top(tr, f=0.02):
    k = max(1, int(round(len(tr) * f))); cut = sorted(x["r"] for x in tr)[-k]
    return [x for x in tr if x["r"] < cut]


def fmt(s):
    if not s: return "-"
    L = s["lolos"]; o = "".join(t[1] if L[t] else "." for t in T6)
    return (f"n {s['n']:5d} WR {s['wr']*100:4.1f}% PF {s['pf']:.2f} {s['persen']:+6.1f}%/thn DD {s['dd']:5.1f}% runtun {s['beruntun']:2d} "
            f"{s['mgg']:.1f}/mgg minus {s['minus'] or '-'} [{o}]")


def P(a, b, c=0.0, t0="2022-01-01"):
    return SG.banding([(x["t1"], x["r"] - c) for x in a], [(x["t1"], x["r"] - c) for x in b], int(inti.ts(t0)), None)["P_rasio_lebih_baik"]


def urai(nm):
    b, k, f, la, j = nm.split("_"); return float(b[1:]), float(k[1:]), float(f[1:]), j


BS, KS = (0, 0.15, 0.2, 0.3, 0.4, 0.5, 0.75), (0, 0.05, 0.1, 0.2, 0.3)


def tetangga(nm, semua):
    b, k, f, j = urai(nm); out = []
    for m in semua:
        b2, k2, f2, j2 = urai(m)
        if f2 != f or j2 != j: continue
        db = abs(BS.index(b2) - BS.index(b)) if b2 in BS and b in BS else 9
        dk = abs(KS.index(k2) - KS.index(k)) if k2 in KS and k in KS else 9
        if (db, dk) in ((1, 0), (0, 1)): out.append(m)
    return out


def skor(tr, y1):
    t = sub(tr, 2020, y1); s, ss = nil(t), nil(st(t))
    if not s or not ss: return None
    sk = sum(s["lolos"][x] for x in T6) + sum(ss["lolos"][x] for x in T6)
    return dict(sk=sk, key=(-sk, ss["beruntun"], ss["dd"], -s["rasio"]), s=s, ss=ss)


A = sys.argv[1:]
V = {os.path.basename(f)[:-4]: muat(f) for f in sorted(glob.glob(os.path.join(A[0], "*.csv")))}
J = muat(A[1])
print(f"#### WF TETAP target-dulu · {len(V)} konfigurasi (daftar bot) · risiko {RISK}% · stres -{STRES}R")
pilih, uji_all = {}, []
for w, (y1, u0, u1) in enumerate(((2021, 2022, 2023), (2023, 2024, 2025), (2025, 2026, 2026)), 1):
    S = {nm: skor(tr, y1) for nm, tr in V.items()}
    S = {k: v for k, v in S.items() if v}
    urut = sorted(S, key=lambda k: S[k]["key"])
    print(f"\n== W{w}: latih 2020-{y1} → uji {u0}-{u1} ==")
    print("  5 teratas latih (skor maks 12):")
    for nm in urut[:5]:
        print(f"   {S[nm]['sk']:2d} {nm:<30} stres runtun {S[nm]['ss']['beruntun']} DD {S[nm]['ss']['dd']:.1f}%")
    pick = None
    for nm in urut:
        tt = [m for m in tetangga(nm, S) if S[m]["sk"] >= S[nm]["sk"] - 1]
        if tt: pick = nm; break
        print(f"   (lewat {nm}: tidak ada tetangga skor ≥ {S[nm]['sk']-1})")
    pilih[w] = pick
    print(f"  TERPILIH: {pick} (skor {S[pick]['sk']}) · tetangga lolos: {', '.join(m for m in tetangga(pick, S) if S[m]['sk'] >= S[pick]['sk']-1)}")
    print(f"  latih  : {fmt(S[pick]['s'])}\n  latih stres: {fmt(S[pick]['ss'])}")
    t = sub(V[pick], u0, u1); s, ss = nil(t), nil(st(t))
    ok = bool(s and ss and s["pf"] > 1.1 and ss["pf"] > 1.0 and not s["minus"])
    print(f"  UJI    : {fmt(s)}\n  UJI stres: {fmt(ss)} -> {'OK' if ok else 'GAGAL'}")
    pilih[f"ok{w}"] = ok
    uji_all += t

print("\n== SAMBUNGAN UJI 2022-26 (bukti PROSEDUR" + (", campuran konfigurasi" if len({pilih[1], pilih[2], pilih[3]}) > 1 else ", satu konfigurasi") + ") ==")
s, ss = nil(uji_all), nil(st(uji_all))
print(f"  nominal  : {fmt(s)}\n  stres    : {fmt(ss)}\n  tanpa 2% : {fmt(nil(tanpa_top(uji_all)))}")
print(f"  per tahun % nominal {s['thn']}\n  per tahun % stres   {ss['thn']}")
oos = [x for x in uji_all if yr(x["t1"]) >= 2024]; so, sso = nil(oos), nil(st(oos))
ref = nil(sub(V[pilih[2]], 2020, 2023)); ref2 = nil(sub(V[pilih[2]], 2021, 2023))
t9 = so["pf"] > 1.1 and so["rthn"] >= 0.7 * ref["rthn"]
print(f"  OOS 2024-26: {fmt(so)} · stres PF {sso['pf']:.2f}")
print(f"  T9: OOS R/thn {so['rthn']:.1f} vs 0,7 × {ref['rthn']:.1f} (W2 latih 2020-23) = {0.7*ref['rthn']:.1f} -> {'LOLOS' if t9 else 'GAGAL'}"
      f"  · info tanpa 2020: 0,7 × {ref2['rthn']:.1f} = {0.7*ref2['rthn']:.1f}")
jj = sub(J, 2022, 2026); sj = nil(jj)
print(f"  juara v2 2022-26: {fmt(sj)} · stres {fmt(nil(st(jj)))}")
print(f"  P_rasio 2022+ vs juara: {P(J, uji_all):.3f} (stres {P(J, uji_all, STRES):.3f})")
lolos_a = all(s["lolos"][t] and ss["lolos"][t] for t in T6) and pilih["ok1"] and pilih["ok2"] and pilih["ok3"]
t8 = s["mgg"] >= sj["mgg"]

print(f"\n== VERSI MILESTONE = terpilih W3: {pilih[3]} (OOS sebenarnya hanya 2026) ==")
VM = V[pilih[3]]
for a, b in ((2020, 2021), (2022, 2023), (2024, 2025), (2026, 2026), (2022, 2026)):
    t = sub(VM, a, b); print(f"  {a}-{b}: {fmt(nil(t))}\n  {'':9} stres {fmt(nil(st(t)))}")
print(f"\n  (a) sambungan nominal+stres+jendela: {'LOLOS' if lolos_a else 'GAGAL'} · (b) T8 {s['mgg']:.1f} vs juara {sj['mgg']:.1f}/mgg: "
      f"{'LOLOS' if t8 else 'GAGAL'} · (c) T9: {'LOLOS' if t9 else 'GAGAL'}")
print("VONIS (a-c):", "LANJUT PIT (d)" if (lolos_a and t8 and t9) else "GAGAL — tidak ada klaim")
