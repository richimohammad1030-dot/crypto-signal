"""FX MILESTONE 9 Des 2026 (b) — WF ANSAMBEL F026 + JEDA BERUNTUN (T7) — ide #38.

=== PRA-REGISTRASI (ditulis SETELAH wf_f026_fx_2026-12-09 [ANSAMBEL5: minus 2019 -0,3%, runtun 11, P 2019+ 0,69] dan
SEBELUM run ini; tidak diubah setelah hasil) ===
Celah: T7 (runtun 11 di WF) & 2019 hampir impas. Hipotesis: jeda setelah k kalah beruntun (trade berikutnya dilewati sampai
  satu trade bayangan menang; inti.jeda_beruntun, kausal) memotong runtun di tahun tanpa edge (2019) tanpa membuang banyak
  frekuensi (T8) karena jeda hanya aktif di runtun.
KOLAM: 240 ansambel F026 (6 benih malam, sama dengan run a) x jeda k in {tanpa, 5, 6, 7, 8} = 1.200 varian.
SELEKSI, skor, jendela, metode (ARGMAX & ANSAMBEL top-5) dan syarat LOLOS = persis wf_f026_fx_2026-12-09.py.
Catatan: rata-rata top-5 di atas varian ber-jeda = irisan yang jeda tidak dibuka (R irisan 0); trade dihitung T8 bila ada irisan terbuka.
Jalankan: python riset/fx/eksperimen/wf_f026_jeda_fx_2026-12-09.py"""
import os, sys, time, calendar, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06")
A = __import__("wf_f026_fx_2026-12-09")

if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time(); data = BANK.muat(None)[0]; M = BANK.Mesin(data); base = T.mentah(data)
    V0 = {}
    for bn in A.BENIH:
        M.benih = bn; V0.update(dict(KU.F026_ACAK_ansambel(M, 40)))
    V = {}
    for n, tr in V0.items():
        V[n + " jeda-"] = tr
        for k in (5, 6, 7, 8): V[f"{n} jeda{k}"] = inti.jeda_beruntun(tr, k)
    print(len(V), "varian", f"{time.time()-t_:.0f} dtk", flush=True)
    SK = {n: [W.skor(V[n], 2015, a1) for a1, _, _ in W.JENDELA] for n in V}
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); hasil = {}
    for metode, kt in (("ARGMAX", 1), ("ANSAMBEL5", 5)):
        print(f"\n== WF {metode} + JEDA ==")
        uji, uj, pilih = [], [], []
        for w, (a1, b0, b1) in enumerate(W.JENDELA):
            urut = sorted([n for n in V if SK[n][w] is not None], key=lambda n: SK[n][w], reverse=True)
            pil = urut[:kt]; tr = W.ansambel(V, pil); pilih.append((pil, tr))
            print(f"pilih <= {a1}: {len(urut)} lolos T8; pilihan {[p[-12:] for p in pil]}")
            print("   uji", W.ring(metode, tr, f"{b0}-01-01", f"{b1 + 1}-01-01")[0])
            uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
        l1, s1 = W.ring("WF " + metode, uji); print("STITCH 2019-26:"); print(l1)
        l2, s2 = W.ring("WF " + metode + " stres", uji, None, None, W.STRES); print(l2)
        P = {}
        for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, W.STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, W.STRES)):
            g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None); P[nm] = g["P_rasio_lebih_baik"]
        print("P_rasio", P)
        la, sa = W.ring("versi terakhir (<=2024) data penuh", pilih[-1][1], "2015-06-01"); print(la)
        L = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=L["T1"], T2=bool(t9 and L["T1"]), T3=L["T3"], T4=L["T4"], T5=L["T5"], T6=L["T6"], T7=L["T7"], T8=L["T8"], T9=t9)
        print("TARGET WF", metode, lol, "| T1 stres", not s2["minus"])
        hasil[metode] = dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                             runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(uji)), P=P,
                             stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], thn=A.per_tahun(uji, W.STRES)), akhir=pilih[-1][0])
    json.dump(hasil, open(os.path.join(HERE, "hasil_wf_f026_jeda_fx_2026-12-09.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
