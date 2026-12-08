"""ALARM "PENANTANG SIAP" (8 Des, sesi 9 Des): F012 ACAK snr0.25/1.5 SUS+N3 vol atas q0.85 w0 SUS er5 atas q0.8 w0.5 monPF pair 180h<1.1 (P >= 0,90 data penuh).
PRA-REGISTRASI 6 Des: varian itu dipilih dari ±250 varian acak/malam pada DATA PENUH -> P data penuh bias seleksi. WF jujur = ulangi
SELEKSI di jendela pilih saja: kolam = kolam malam ASLI tempat varian siap lahir (250 varian, benih jam UTC run saringan 6 Des) + 250 varian benih 2026120800,
aturan skor & WF & ANSAMBEL top-10 sama persis dengan wf_ansambel_fx_2026-12-06.py (T8 >= 3 syarat keras). Info: varian siap tetap.
Jalankan: python riset/fx/eksperimen/wf_f012_siap_fx_2026-12-09.py"""
import os, sys, time, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06")
SIAP = "F012 ACAK snr0.25/1.5 SUS+N3 vol atas q0.85 w0 SUS er5 atas q0.8 w0.5 monPF pair 180h<1.1"

if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time(); data = BANK.muat(None)[0]; M = BANK.Mesin(data); base = T.mentah(data)
    V = {}
    for bn in (2026120600, 2026120614, 2026120601, 2026120615, 2026120613):   # run malam 6 Des (benih dari F026 6 Des)
        M.benih = bn; kol = dict(KU.F012_ACAK(M, 250))
        if SIAP in kol: V.update(kol); print("benih asli", bn); break
    M.benih = 2026120800; V.update(dict(KU.F012_ACAK(M, 250)))
    print(len(V), "varian; siap ada:", SIAP in V, f"{time.time()-t_:.0f} dtk", flush=True)
    if SIAP in V:
        print(W.ring("SIAP data penuh", V[SIAP], "2015-06-01")[0]); print(W.ring("SIAP stres", V[SIAP], "2015-06-01", None, W.STRES)[0])
    SK = {n: [W.skor(V[n], 2015, a1) for a1, _, _ in W.JENDELA] for n in V}
    for metode in ("ANSAMBEL", "ARGMAX"):
        uji, uj = [], []
        for w, (a1, b0, b1) in enumerate(W.JENDELA):
            urut = sorted([n for n in V if SK[n][w] is not None], key=lambda n: SK[n][w], reverse=True)
            pil = urut[:W.KTOP] if metode == "ANSAMBEL" else urut[:1]; tr = W.ansambel(V, pil)
            print(f"{metode} pilih <= {a1}: {len(urut)} lolos T8; siap di peringkat {urut.index(SIAP)+1 if SIAP in urut else '-'}; teratas {pil[0]}")
            uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
        print(W.ring("WF " + metode, uji)[0]); print(W.ring("WF " + metode + " stres", uji, None, None, W.STRES)[0])
        for nm, y in (("2019+", 2019), ("2023+", 2023)):
            g = SG.banding([(x["t1"], x["r"]) for x in uj], [(x["t1"], x["r"]) for x in uji], calendar.timegm((y, 1, 1, 0, 0, 0)), None)
            print(f"  P_rasio {nm}: {g['P_rasio_lebih_baik']}")
    print(f"selesai {time.time()-t_:.0f} dtk")
