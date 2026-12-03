"""FX MILESTONE putaran 2 (3 Des 2026 bagian b): T1 2019 lewat SARINGAN BIAYA SUSULAN + rng5 bobot (frekuensi T8 tetap).
DIDAFTARKAN SETELAH melihat t7_kunci_ketat_fx_2026-12-03b.py (kunci ketat b0,3-0,5 tidak menang setelah spread; WF <=2018 tetap
memilih tanpa lapisan -> uji 2019 -3,5%) DAN setelah diagnosa data penuh: R/trade SUSULAN per kuartil spread/R = +0,14 +0,19 +0,15
+0,02 (kuartil biaya teratas ~ impas); median spread/R per tahun tertinggi di 2019 (0,093). -> IDE BERASAL DARI DATA PENUH =
TERKONTAMINASI (jendela uji WF ikut terlihat saat ide dibuat); ambang tetap walk-forward (kuantil trade SUS tahun-tahun SEBELUMNYA).
Alasan ekonomi: spread/R tinggi = SL sempit relatif biaya -> edge breakout habis dimakan biaya (bisa dihitung sebelum order).

GRID TERDAFTAR (405 varian), sinyal & SUSULAN/LANJUT tetap (ATURAN J), risiko 0,75%:
  KUNCI (b,k)   : None, (0,5,0,3), (0,75,0,2), (0,75,0,4), (1,0,0,4)                    [5]
  PARSIAL (p,f) : None, (1,0,0,5), (1,5,0,5)                                             [3]
  RNG5 SUS q80  : tidak | dilewati | bobot 0,5 (trade tetap dihitung T8)                [3]
  BIAYA SUS     : spread/R > kuantil 75% trade SUS tahun sebelumnya (min 100, mulai 2016): tidak | bobot 0,5 | dilewati  [3]
  MONITOR       : tidak | PF pair 365h<1 -> 0,5x | pair lalu MODUL (pair x strat, min 10) 0,5x                          [3]
SKOR (sama dengan putaran 1): pada r - 0,05R di jendela pilih: (-tahun minus, target lolos T1,T3-T8 (T8 >= 3/mgg), -runtun, rasio).
WF berjangkar & aturan T9 sama dengan t7_kunci_ketat_fx_2026-12-03b.py.
Jalankan: python riset/fx/eksperimen/t1_biaya_sus_fx_2026-12-03b.py"""
import os, sys, time, itertools, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import t7_keluar_fx as T
import fx_live as FL, inti
K1 = __import__("t7_kunci_ketat_fx_2026-12-03b")

KUNCI = [(None, None), (0.5, 0.3), (0.75, 0.2), (0.75, 0.4), (1.0, 0.4)]
PARSIAL = [(None, 0.0), (1.0, 0.5), (1.5, 0.5)]
RNG5 = ["-", "lewat", "w0.5"]
BIAYA = ["-", "w0.5", "lewat"]
MON = ["-", "pair", "pair+modul"]
STRES, JENDELA, skor, monitor = K1.STRES, K1.JENDELA, K1.skor, K1.monitor


def ambang_biaya(base, q=0.75):
    th = {}
    for Y in range(2015, 2028):
        v = [x["sp"] for x in base if x["strat"] == "SUS" and inti.tahun(x["t0"]) < Y]
        th[Y] = float(np.quantile(v, q)) if len(v) >= 100 else None
    return th


def bobot(tr, kunci_set, w):
    """kunci_set: set (pair,t0,strat) yang kena aturan -> bobot w (0 = dibuang)."""
    out = []
    for x in tr:
        if (x["pair"], x["t0"], x["strat"]) in kunci_set:
            if w == 0: continue
            x = dict(x, r=x["r"] * w, w=x.get("w", 1.0) * w)
        out.append(x)
    return out


def varian(base, jalur, kena_rng5, kena_biaya):
    for (b, k), (p, f) in itertools.product(KUNCI, PARSIAL):
        lap = base if (b is None and p is None) else T.lapis(base, jalur, b, k, p, f)
        for rg, bi, mo in itertools.product(RNG5, BIAYA, MON):
            tr = lap
            if rg != "-": tr = bobot(tr, kena_rng5, 0.0 if rg == "lewat" else 0.5)
            if bi != "-": tr = bobot(tr, kena_biaya, 0.0 if bi == "lewat" else 0.5)
            yield f"b{b} k{k} p{p} f{f} rng5:{rg} biaya:{bi} mon:{mo}", monitor(tr, mo)


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time(); R = FL.RISK_PCT
    data = BANK.muat(None)[0]; M = BANK.Mesin(data)
    base = T.mentah(data); jalur = T.pembuat_jalur(data); FE = KU._fitur(M)
    semua = {(x["pair"], x["t0"], x["strat"]) for x in base}
    kena_rng5 = semua - {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
    th = ambang_biaya(base); print("ambang biaya SUS per tahun:", {y: round(v, 3) for y, v in th.items() if v})
    kena_biaya = {(x["pair"], x["t0"], x["strat"]) for x in base if x["strat"] == "SUS" and th.get(inti.tahun(x["t0"])) and x["sp"] > th[inti.tahun(x["t0"])]}
    print("kena rng5", len(kena_rng5), "kena biaya", len(kena_biaya), "dari", len(base))
    V = dict(varian(base, jalur, kena_rng5, kena_biaya)); print(len(V), "varian", f"{time.time() - t_:.0f} dtk", flush=True)

    def ring(nm, tr, a=None, b=None, stres=0.0):
        s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], R, a, b, 3.0)
        th_ = {y: float(v) for y, v in s["thn"].items()}
        return (f"{nm:<52} n{s['n']} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:+.1f} DD {s['dd']:.1f}% runtun {s['beruntun']} "
                f"mgg {s['mgg']:.2f} minus {s['minus']} lolos {s['n_lolos']}/7 thn {th_}")

    print("\n== 12 teratas data penuh (skor stres; INFO, bukan pilihan) ==")
    for n in sorted(V, key=lambda n: skor(V[n], 2015, 2026), reverse=True)[:12]: print(ring(n, V[n], "2015-06-01"), "|", skor(V[n], 2015, 2026))
    print("\n== walk-forward berjangkar ==")
    uji, uj, pilih = [], [], []
    for a1, b0, b1 in JENDELA:
        best = max(V, key=lambda n: skor(V[n], 2015, a1)); pilih.append(best)
        top3 = sorted(V, key=lambda n: skor(V[n], 2015, a1), reverse=True)[:3]
        print(f"pilih 2015-{a1}: {best} skor {skor(V[best], 2015, a1)} | juara {skor(base, 2015, a1)} | 3 teratas {top3}")
        print("   uji", ring(best, V[best], f"{b0}-01-01", f"{b1 + 1}-01-01"))
        print("   jr ", ring("juara", base, f"{b0}-01-01", f"{b1 + 1}-01-01"))
        uji += [x for x in V[best] if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
    print("\nSTITCH uji 2019-2026:"); print(ring("WF penantang", uji)); print(ring("juara", uj))
    print(ring("WF penantang stres", uji, None, None, STRES)); print(ring("juara stres", uj, None, None, STRES))
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, STRES)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None)
        print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']} pen {g['penantang']} jr {g['juara']}")
    akhir = pilih[-1]; print("\nPILIHAN TERAKHIR (<=2024) di data penuh:", akhir)
    for nm, a, s in (("semua", "2015-06-01", 0), ("OOS 2023+", "2023-01-01", 0), ("semua stres", "2015-06-01", STRES), ("OOS stres", "2023-01-01", STRES)):
        print(ring(nm, V[akhir], a, None, s))
    for nm in sorted(set(pilih)):
        if nm != akhir: print(ring("pilihan lain " + nm, V[nm], "2015-06-01"))
    print(f"selesai {time.time() - t_:.0f} dtk")
