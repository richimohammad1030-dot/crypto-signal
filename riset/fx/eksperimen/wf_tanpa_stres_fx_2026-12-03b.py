"""FX MILESTONE putaran 3 (3 Des 2026 bagian b) — UJI KEPEKAAN aturan seleksi, didaftarkan SETELAH putaran 1-2
(t7_kunci_ketat_fx_2026-12-03b.py, t1_biaya_sus_fx_2026-12-03b.py) -> TERKONTAMINASI, bukti lebih lemah dari putaran 1.
Temuan putaran 1-2: jendela pilih <=2018 selalu memilih 'tanpa lapisan + rng5 + monitor pair' karena di bawah stres 0,05R tidak ada
varian lapisan dengan 0 tahun minus & runtun < 10 di 2015-2018; akibatnya uji 2019 -3,5% dan runtun gabungan 11.
Pertanyaan: apakah hasil WF berubah bila skor seleksi memakai DEFINISI TARGET ASLI (biaya nyata = spread + 0,02R, TANPA stres)?
Stres 0,05R tetap dilaporkan untuk setiap pilihan (syarat anti-optimis: PF stres > 1 di OOS).
Ruang varian = gabungan grid putaran 1 (400) + putaran 2 (405) persis (tidak ada varian baru).
Skor: (-tahun minus, target lolos T1,T3-T8 (T8 >= 3/mgg), -runtun, rasio) pada r TANPA stres. WF, banding, aturan T9 sama.
Jalankan: python riset/fx/eksperimen/wf_tanpa_stres_fx_2026-12-03b.py"""
import os, sys, time, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T, fx_live as FL, inti
K1 = __import__("t7_kunci_ketat_fx_2026-12-03b"); K2 = __import__("t1_biaya_sus_fx_2026-12-03b")
STRES, JENDELA = K1.STRES, K1.JENDELA
def skor(tr, y0, y1): return K1.skor(tr, y0, y1, 0.0)


def ruang(data, M):
    import keluarga_usulan as KU
    base = T.mentah(data); jalur = T.pembuat_jalur(data); FE = KU._fitur(M)
    semua = {(x["pair"], x["t0"], x["strat"]) for x in base}
    keep = {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
    th = K2.ambang_biaya(base)
    kena_biaya = {(x["pair"], x["t0"], x["strat"]) for x in base if x["strat"] == "SUS" and th.get(inti.tahun(x["t0"])) and x["sp"] > th[inti.tahun(x["t0"])]}
    V = {"P1 " + n: tr for n, tr in K1.varian(base, jalur, keep)}
    V.update({"P2 " + n: tr for n, tr in K2.varian(base, jalur, semua - keep, kena_biaya)})
    return base, V


if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time(); R = FL.RISK_PCT
    data = BANK.muat(None)[0]; M = BANK.Mesin(data); base, V = ruang(data, M)
    print(len(V), "varian", f"{time.time() - t_:.0f} dtk", flush=True)

    def S(tr, a=None, b=None, stres=0.0): return inti.nilai([dict(x, r=x["r"] - stres) for x in tr], R, a, b, 3.0)
    def ring(nm, tr, a=None, b=None, stres=0.0):
        s = S(tr, a, b, stres); th_ = {y: float(v) for y, v in s["thn"].items()}
        return (f"{nm:<56} n{s['n']} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:+.1f} DD {s['dd']:.1f}% runtun {s['beruntun']} "
                f"mgg {s['mgg']:.2f} minus {s['minus']} lolos {s['n_lolos']}/7 thn {th_}")

    print("\n== walk-forward berjangkar (skor TANPA stres) ==")
    uji, uj, pilih = [], [], []
    for a1, b0, b1 in JENDELA:
        best = max(V, key=lambda n: skor(V[n], 2015, a1)); pilih.append(best)
        top3 = sorted(V, key=lambda n: skor(V[n], 2015, a1), reverse=True)[:3]
        print(f"pilih 2015-{a1}: {best} skor {skor(V[best], 2015, a1)} | juara {skor(base, 2015, a1)} | 3 teratas {top3}")
        print("   uji", ring(best, V[best], f"{b0}-01-01", f"{b1 + 1}-01-01"))
        print("   uji stres", ring(best, V[best], f"{b0}-01-01", f"{b1 + 1}-01-01", STRES))
        print("   jr ", ring("juara", base, f"{b0}-01-01", f"{b1 + 1}-01-01"))
        uji += [x for x in V[best] if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
    print("\nSTITCH uji 2019-2026:"); print(ring("WF penantang", uji)); print(ring("juara", uj))
    print(ring("WF penantang stres", uji, None, None, STRES)); print(ring("juara stres", uj, None, None, STRES))
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); P = {}
    for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, STRES)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None); P[nm] = g["P_rasio_lebih_baik"]
        print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']} pen {g['penantang']} jr {g['juara']}")
    akhir = pilih[-1]; print("\nPILIHAN TERAKHIR (<=2024) di data penuh:", akhir)
    for nm, a, s in (("semua", "2015-06-01", 0), ("OOS 2023+", "2023-01-01", 0), ("semua stres", "2015-06-01", STRES), ("OOS stres", "2023-01-01", STRES)):
        print(ring(nm, V[akhir], a, None, s))
    for nm in sorted(set(pilih)):
        if nm != akhir: print(ring("pilihan lain " + nm, V[nm], "2015-06-01"))
    # daftar target (stitched WF = bukti utama; data penuh = pendukung)
    sw, sf = S(uji), S(V[akhir], "2015-06-01")
    T9 = P["2019+"] >= 0.9 and P["2023+"] >= 0.9 and sw["persen"] >= 0.7 * sf["persen"]
    print("\nTARGET (WF gabungan 2019-26):", {k: bool(v) for k, v in sw["lolos"].items()}, "T9", T9, "| data penuh:", {k: bool(v) for k, v in sf["lolos"].items()})
    print(f"selesai {time.time() - t_:.0f} dtk")
