"""PASCA-HOC (didaftarkan SETELAH melihat cek cepat F021 ansambel acak 6 Des): ANSAMBEL SEMUA = rata-rata seluruh 810 varian ruang
wf_ansambel_fx_2026-12-06.py (tanpa seleksi data sama sekali -> tidak ada bias pilih ATAS ruang ini, tetapi komponen ruang (#27, rng5,
biaya, monitor) lahir dari data penuh sesi 27 Nov-3 Des = TERKONTAMINASI). Status maksimum: kandidat bayangan, BUKAN bukti milestone.
Jalankan: python riset/fx/eksperimen/ansambel_semua_fx_2026-12-06.py"""
import os, sys, time, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06")
K2 = W.K2
if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    data = BANK.muat(None)[0]; M = BANK.Mesin(data); base = T.mentah(data); jalur = T.pembuat_jalur(data); FE = KU._fitur(M)
    semua = {(x["pair"], x["t0"], x["strat"]) for x in base}
    kr = semua - {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
    th = K2.ambang_biaya(base)
    kb = {(x["pair"], x["t0"], x["strat"]) for x in base if x["strat"] == "SUS" and th.get(inti.tahun(x["t0"])) and x["sp"] > th[inti.tahun(x["t0"])]}
    V = dict(W.varian(base, jalur, kr, kb)); A = W.ansambel(V, list(V)); print(len(V), "varian dirata-rata")
    for nm, a, s in (("ANSAMBEL SEMUA data penuh", "2015-06-01", 0), ("  IS 2015-22", "2015-06-01", 0), ("  OOS 2023+", "2023-01-01", 0),
                     ("  uji 2019+", "2019-01-01", 0), ("  data penuh stres 0,05", "2015-06-01", W.STRES), ("  data penuh stres 0,03", "2015-06-01", 0.03)):
        b = "2023-01-01" if "IS" in nm else None
        print(W.ring(nm, A, a, b, s)[0])
    print(W.ring("juara data penuh", base, "2015-06-01")[0])
    for nm, y, s in (("2019+", 2019, 0), ("2019+ stres", 2019, W.STRES), ("2023+", 2023, 0), ("2023+ stres", 2023, W.STRES), ("semua", 2015, 0)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in base], [(x["t1"], x["r"] - s) for x in A], calendar.timegm((y, 1, 1, 0, 0, 0)), None)
        print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']}")
    # rata-rata posisi: berapa irisan dibuka per trade (bobot rata-rata)
    import numpy as np
    print("trade:", len(A), "juara:", len(base))
