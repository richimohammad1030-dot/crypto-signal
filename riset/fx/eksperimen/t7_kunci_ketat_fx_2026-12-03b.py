"""FX MILESTONE T1-T9 (sesi 3 Des 2026 bagian b): KUNCI KETAT + monitor per MODUL di atas trade juara live (UTAMA + SUSULAN + LANJUT).
Sinyal/entry TIDAK berubah, SUSULAN & LANJUT tetap (ATURAN J). Lapisan keluar = t7_keluar_fx.lapis (candle isi & candle keluar asli
diabaikan, biaya tiap keluar baru = spread asli pair dalam R + 0,02R). Risiko 0,75%.

DIAGNOSA 2019 (sebelum grid, info): juara 2019 = +2,8R (N3 +4,8 / SUS -2,4 / B3 +0,4; USDCHF -6,0, USDCAD -2,0). Kandidat #27
(b0,75 k0,4 p1,5 f0,5 + rng5 + monPF pair w0,5) 2019 = -1,4R: N3 +1,2 / SUS -3,0 / B3 +0,4 -> lapisan memotong pemenang 2019 dan
SUSULAN adalah modul yang rugi. Spread median dalam R: 0,05-0,10 (NZD/CAD/CHF terbesar) -> kunci k <= 0,1 hampir impas setelah biaya.

GRID TERDAFTAR SEBELUM DIJALANKAN (3 Des 2026, 400 varian):
  KUNCI (b,k)  : None, (0,3,0,1) (0,3,0,2) (0,4,0,1) (0,4,0,2) (0,5,0,1) (0,5,0,2) (0,5,0,3) (0,75,0,2) (0,75,0,4)        [10]
  PARSIAL (p,f): None, (1,0,0,5) (1,5,0,5) (1,5,0,33)                                                                     [4]
  RNG5         : SUSULAN dilewati bila rng5 > q80 WF (tidak/ya)                                                            [2]
  MONITOR      : tidak | PF pair 365h<1 -> 0,5x | PF MODUL (pair x strat) 365h<1 (min 10 trade) -> 0,5x |
                 PF strat 365h<1 -> 0,5x | pair 0,5x lalu modul 0,5x                                                      [5]
SKOR SELEKSI (targets-first, dihitung pada r - STRES 0,05R di jendela pilih 2015-01..a1):
  (-jumlah tahun minus, jumlah target lolos T1,T3-T8 dengan T8 = >= 3 trade/mgg, -runtun kalah, rasio R/thn:DD)
WF berjangkar: pilih <=2018 uji 2019-20, <=2020 uji 2021-22, <=2022 uji 2023-24, <=2024 uji 2025-26; uji digabung (stitched).
Banding: signifikansi.banding gabungan WF vs juara live, 2019+ dan 2023+, r dan r - 0,05R.
Aturan lolos T9 (terdaftar): P_rasio gabungan WF vs juara 2019+ >= 0,90 DAN 2023+ >= 0,90 (keduanya tanpa stres), dan
  %/thn uji gabungan >= 0,7 x %/thn versi terakhir di data penuh (OOS tidak jauh di bawah backtest).
Jalankan: python riset/fx/eksperimen/t7_kunci_ketat_fx_2026-12-03b.py"""
import os, sys, time, itertools, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import fx_live as FL, inti

KUNCI = [(None, None), (0.3, 0.1), (0.3, 0.2), (0.4, 0.1), (0.4, 0.2), (0.5, 0.1), (0.5, 0.2), (0.5, 0.3), (0.75, 0.2), (0.75, 0.4)]
PARSIAL = [(None, 0.0), (1.0, 0.5), (1.5, 0.5), (1.5, 0.33)]
RNG5 = [False, True]
MON = ["-", "pair", "modul", "strat", "pair+modul"]
JENDELA = ((2018, 2019, 2020), (2020, 2021, 2022), (2022, 2023, 2024), (2024, 2025, 2026))
STRES = 0.05


def monitor(tr, mode):
    if mode == "-": return tr
    if mode in ("pair", "pair+modul"): tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "pair")
    if mode in ("modul", "pair+modul"):
        tr = [dict(x, pm=x["pair"] + x["strat"]) for x in tr]; tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 10, "pm")
    if mode == "strat": tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "strat")
    return tr


def varian(base, jalur, keep):
    for (b, k), (p, f) in itertools.product(KUNCI, PARSIAL):
        lap = base if (b is None and p is None) else T.lapis(base, jalur, b, k, p, f)
        for rg, mo in itertools.product(RNG5, MON):
            tr = [x for x in lap if (x["pair"], x["t0"], x["strat"]) in keep] if rg else lap
            yield f"b{b} k{k} p{p} f{f} rng5{int(rg)} mon:{mo}", monitor(tr, mo)


def skor(tr, y0, y1, stres=STRES):
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], FL.RISK_PCT, f"{y0}-01-01", f"{y1 + 1}-01-01", 3.0)
    if s is None: return (-99, 0, -99, 0)
    return (-len(s["minus"]), s["n_lolos"], -s["beruntun"], round(s["rasio"], 4))


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time(); R = FL.RISK_PCT
    data = BANK.muat(None)[0]; M = BANK.Mesin(data)
    base = T.mentah(data); jalur = T.pembuat_jalur(data); FE = KU._fitur(M)
    keep = {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
    V = dict(varian(base, jalur, keep)); print(len(V), "varian", f"{time.time() - t_:.0f} dtk", flush=True)

    def ring(nm, tr, a=None, b=None, stres=0.0):
        s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], R, a, b, 3.0)
        return (f"{nm:<44} n{s['n']} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:+.1f} DD {s['dd']:.1f}% runtun {s['beruntun']} "
                f"mgg {s['mgg']:.2f} minus {s['minus']} lolos {s['n_lolos']}/7 thn {s['thn']}")

    print("\n== juara live ==")
    print(ring("juara semua", base, "2015-06-01")); print(ring("juara semua stres", base, "2015-06-01", None, STRES))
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
    # diagnosa 2019 per modul pilihan terakhir
    for y in (2019,):
        g = {}
        for x in V[akhir]:
            if inti.tahun(x["t1"]) == y: g[x["strat"]] = g.get(x["strat"], 0) + x["r"]
        print("2019 per modul (R):", {k: round(v, 2) for k, v in g.items()})
    print(f"selesai {time.time() - t_:.0f} dtk")
