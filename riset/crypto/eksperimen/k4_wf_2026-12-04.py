"""K4 · penilaian & walk-forward berlabuh JUJUR untuk keluaran k4_mesin_2026-12-04.py (sesi 4 Des 2026).
Aturan (dikunci sebelum melihat hasil uji):
  * Satuan: inti.nilai (r = R_REAL bersih, risiko 1%, tahun WIB dari waktu keluar). Trade bayangan (virt) dibuang.
  * Skor pilih target-dulu di periode pilih: (tahun minus, -target lolos T1/T3-T7, tahun minus STRES -0,03R, -rasio R/thn:DD).
  * WF TETAP (klaim utama): konfigurasi dipilih SEKALI di 2020-2021, lalu TIDAK diubah untuk uji 2022-2026 -> satu versi nyata.
  * WF bergulir (pembanding prosedur): pilih <=2021 uji 2022-23 · <=2023 uji 2024-25 · <=2025 uji 2026. Bila konfigurasi berganti,
    angka sambungan = hasil PROSEDUR, bukan satu versi (AUDIT 3 Des #5).
  * Selalu dilaporkan: stres -0,03R/trade, tanpa 2% trade terbaik, tetangga parameter, P_rasio vs juara & vs K2.
Argumen: <dir_csv> <juara_csv> [nama_tetap]  (nama_tetap: paksa konfigurasi tertentu, mis. untuk PIT tanpa memilih)."""
import calendar, glob, os, sys
import numpy as np, pandas as pd
R0 = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(R0, "..", "..", "massal"), os.path.join(R0, "..", "..")]
import inti, signifikansi as SG

D, JUARA = sys.argv[1], sys.argv[2]
PAKSA = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None
SKOR2 = len(sys.argv) > 4 and sys.argv[4] == "skor2"
# SKOR2 (didefinisikan 4 Des SETELAH melihat hasil skor 1 -> pasca-hoc, dilaporkan terbuka): target-dulu + MARGIN T7 di bawah stres:
# (tahun minus, -target lolos, tahun minus stres, -target lolos stres, runtun stres, -rasio). Alasan: periode pilih 2020-21 hampir
# selalu 7/7, skor 1 jatuh ke rasio dan memilih kunci longgar yang gagal T6/T7 di uji; T7 = target pengikat crypto.
STRES = 0.03


def muat(fn):
    df = pd.read_csv(fn)
    if "virt" in df: df = df[~df.virt]
    return sorted([dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL)) for r in df.itertuples()], key=lambda x: x["t1"])


V = {os.path.basename(f)[:-4]: muat(f) for f in sorted(glob.glob(f"{D}/*.csv"))}
J = muat(JUARA)
K2 = next((n for n in V if n.startswith("b0_k0") or n.startswith("b0.0_k0.0")), None)
yr = inti.tahun
print(f"varian dinilai: {len(V)}")


def sub(tr, y0, y1): return [x for x in tr if y0 <= yr(x["t1"]) <= y1]
def st(tr, c): return [dict(x, r=x["r"] - c) for x in tr]
def nil(tr): return inti.nilai(tr, 1.0)
def tanpa_top(tr, f=0.02):
    k = max(1, int(round(len(tr) * f))); cut = sorted(x["r"] for x in tr)[-k]
    return [x for x in tr if x["r"] < cut]


def skor(tr, y0, y1):
    s = nil(sub(tr, y0, y1)); ss = nil(st(sub(tr, y0, y1), STRES))
    if not s: return (99,)
    if SKOR2: return (len(s["minus"]), -s["n_lolos"], len(ss["minus"]), -ss["n_lolos"], ss["beruntun"], -s["rasio"])
    return (len(s["minus"]), -s["n_lolos"], len(ss["minus"]), -s["rasio"])


def fmt(s):
    if not s: return "-"
    L = s["lolos"]; ok = "".join(t[1] if L[t] else "." for t in ("T1", "T3", "T4", "T5", "T6", "T7"))
    return (f"n {s['n']:5d} WR {s['wr']*100:4.1f}% PF {s['pf']:.2f} {s['persen']:+6.1f}%/thn DD {s['dd']:5.1f}% runtun {s['beruntun']:2d} "
            f"minus {s['minus'] or '-'} [{ok}]")


def lapor(nm, tr, y0=2020, y1=2026):
    t = sub(tr, y0, y1)
    print(f"  {nm:<34} {fmt(nil(t))}")
    print(f"  {'  stres -0,03R':<34} {fmt(nil(st(t, STRES)))}")
    print(f"  {'  tanpa 2% terbaik':<34} {fmt(nil(tanpa_top(t)))}")
    s = nil(t); print(f"  {'  per tahun %':<34} {s['thn']}")


def P(a, b, t0="2022-01-01", c=0.0):
    g = SG.banding([(x["t1"], x["r"] - c) for x in a], [(x["t1"], x["r"] - c) for x in b], int(inti.ts(t0)), None)
    return g["P_rasio_lebih_baik"]


T22 = 2022
print("\n== Pembanding 2022-26 ==")
lapor("JUARA v2 (live)", J, T22)
if K2: lapor("K2 (v2 + revenge)", V[K2], T22)

if PAKSA:
    tetap = PAKSA
    print(f"\n== KONFIGURASI DIPAKSA (tanpa memilih): {tetap} ==")
else:
    rank = sorted(V, key=lambda n: skor(V[n], 2020, 2021))
    tetap = rank[0]
    print("\n== WF TETAP: pilih di 2020-2021 (10 teratas) ==")
    for n in rank[:10]: print(f"  {n:<34} skor {skor(V[n], 2020, 2021)}  | uji 22-26 {fmt(nil(sub(V[n], 2022, 2026)))}")
    # porsi lolos uji (semua target 2022-26) di 10 teratas vs semua varian
    def lolos_uji(n):
        s = nil(sub(V[n], 2022, 2026)); return s and s["n_lolos"] == 7
    print(f"  porsi lolos T1,T3-T7 uji 22-26: 10 teratas {sum(map(lolos_uji, rank[:10]))}/10 · semua {sum(map(lolos_uji, V))}/{len(V)}")
print(f"\n== VERSI TETAP: {tetap} ==")
lapor("uji 2022-26 (satu konfigurasi)", V[tetap], T22)
lapor("OOS 2024-26", V[tetap], 2024)
lapor("semua 2020-26", V[tetap], 2020)
print(f"  P_rasio 2022+ vs juara {P(J, V[tetap]):.3f} (stres {P(J, V[tetap], c=STRES):.3f})"
      + (f" · vs K2 {P(V[K2], V[tetap]):.3f}" if K2 else ""))

# tetangga parameter (b,k satu langkah; frac & jeda sama)
b, k, f, la, jd = tetap.split("_")
BB = ["0.15", "0.2", "0.3", "0.4", "0.5", "0.75"]; KK = ["0.05", "0.1", "0.2", "0.3"]
tet = []
if b[1:] in BB and k[1:] in KK:
    ib, ik = BB.index(b[1:]), KK.index(k[1:])
    for db, dk in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        if 0 <= ib + db < len(BB) and 0 <= ik + dk < len(KK):
            n = f"b{BB[ib+db]}_k{KK[ik+dk]}_{f}_{la}_{jd}"
            if n in V: tet.append(n)
print("  tetangga (uji 2022-26):")
for n in tet: print(f"    {n:<32} {fmt(nil(sub(V[n], 2022, 2026)))} | stres {fmt(nil(st(sub(V[n], 2022, 2026), STRES)))}")

if not PAKSA:
    print("\n== WF BERGULIR (pembanding prosedur) ==")
    uji, pil = [], []
    for ymax, (a, bb) in ((2021, (2022, 2023)), (2023, (2024, 2025)), (2025, (2026, 2026))):
        n = min(V, key=lambda m: skor(V[m], 2020, ymax)); pil.append(n)
        print(f"  pilih 2020-{ymax}: {n:<32} -> uji {a}-{bb}: {fmt(nil(sub(V[n], a, bb)))}")
        uji += sub(V[n], a, bb)
    uji.sort(key=lambda x: x["t1"])
    satu = len(set(pil)) == 1
    lapor("WF bergulir 2022-26" + (" (SATU konfigurasi)" if satu else " (CAMPURAN - bukan satu versi)"), uji, T22)
    print(f"  P_rasio vs juara {P(J, uji):.3f} (stres {P(J, uji, c=STRES):.3f})")
