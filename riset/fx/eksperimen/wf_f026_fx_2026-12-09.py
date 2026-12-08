"""FX MILESTONE 9 Des 2026 — WF JUJUR prosedur F026 (ansambel acak) yang menghasilkan penantang malam 8-9 Des
(F026 ACAK ansambel K5 #2026120817-21: data penuh tanpa tahun minus, IS & OOS 7/7, tetapi DIPILIH dari 40 ansambel/malam
dengan OOS 2023+ sudah terlihat di tabel malam -> bias seleksi).

=== PRA-REGISTRASI (ditulis SEBELUM dijalankan; tidak diubah setelah hasil) ===
KOLAM: semua ansambel F026 dari 6 benih malam yang sudah terjadi (2026120600, 2026120614, 2026120700, 2026120717,
  2026120806, 2026120817) x 40 = 240 ansambel (generator keluarga_usulan.F026_ACAK_ansambel persis, deterministik per benih).
SELEKSI ulang di jendela pilih saja (WF berjangkar wf_ansambel_fx_2026-12-06.JENDELA: <=2018 uji 2019-20 · <=2020 uji 2021-22 ·
  <=2022 uji 2023-24 · <=2024 uji 2025-26), skor W.skor (r - 0,05R stres; mgg < 3 dibuang; (-tahun minus, target lolos, -runtun, rasio)).
METODE: (A) ARGMAX = 1 ansambel teratas (meniru cara penantang malam lahir) · (B) ANSAMBEL top-5 ansambel (rata-rata R).
LOLOS milestone (sama dengan 6 Des): uji gabungan 2019-26 T1 tanpa tahun minus, T3 PF > 1,1, T4 WR >= 40%, T5 >= 10%/thn,
  T6 DD <= 20%, T7 runtun <= 10, T8 >= 3/mgg, T9 P_rasio vs juara 2019+ & 2023+ >= 0,90 dan %/thn WF >= 0,7 x versi terakhir;
  T2 = WF lolos + monitor (monitor WAJIB di F026). Stres 0,05R dilaporkan; T1 stres dicatat terpisah.
INFO (bukan bukti): penantang malam #2026120817-21 dan -29 di data penuh + stres per tahun.
Jalankan: python riset/fx/eksperimen/wf_f026_fx_2026-12-09.py"""
import os, sys, time, calendar, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06")
BENIH = (2026120600, 2026120614, 2026120700, 2026120717, 2026120806, 2026120817)
INFO = ("F026 ACAK ansambel K5 #2026120817-21", "F026 ACAK ansambel K5 #2026120817-29")
KTOP_B = 5


def per_tahun(tr, stres=0.0):
    g = {}
    for x in tr: g.setdefault(inti.tahun(x["t1"]), 0.0); g[inti.tahun(x["t1"])] += (x["r"] - stres) * W.R
    return {y: round(v, 1) for y, v in sorted(g.items())}


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time(); data = BANK.muat(None)[0]; M = BANK.Mesin(data); base = T.mentah(data)
    V = {}
    for bn in BENIH:
        M.benih = bn; V.update(dict(KU.F026_ACAK_ansambel(M, 40))); print("benih", bn, len(V), f"{time.time()-t_:.0f} dtk", flush=True)
    for nm in INFO:
        if nm in V:
            print(W.ring("INFO " + nm[-14:], V[nm], "2015-06-01")[0]); print("   %/tahun", per_tahun(V[nm]))
            print(W.ring("INFO stres", V[nm], "2015-06-01", None, W.STRES)[0]); print("   %/tahun stres", per_tahun(V[nm], W.STRES))
    SK = {n: [W.skor(V[n], 2015, a1) for a1, _, _ in W.JENDELA] for n in V}
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); hasil = {}
    for metode, kt in (("ARGMAX", 1), ("ANSAMBEL5", KTOP_B)):
        print(f"\n== WF {metode} ==")
        uji, uj, pilih = [], [], []
        for w, (a1, b0, b1) in enumerate(W.JENDELA):
            urut = sorted([n for n in V if SK[n][w] is not None], key=lambda n: SK[n][w], reverse=True)
            pil = urut[:kt]; tr = W.ansambel(V, pil); pilih.append((pil, tr))
            rk = {nm: (urut.index(nm) + 1 if nm in urut else "-") for nm in INFO}
            print(f"pilih <= {a1}: {len(urut)} lolos T8; teratas {pil[0]}; peringkat info {rk}")
            print("   uji", W.ring(metode, tr, f"{b0}-01-01", f"{b1 + 1}-01-01")[0])
            uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
        l1, s1 = W.ring("WF " + metode, uji); print("STITCH 2019-26:"); print(l1); print("   %/tahun", per_tahun(uji))
        l2, s2 = W.ring("WF " + metode + " stres", uji, None, None, W.STRES); print(l2); print("   %/tahun stres", per_tahun(uji, W.STRES))
        print(W.ring("juara", uj)[0])
        P = {}
        for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, W.STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, W.STRES)):
            g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None); P[nm] = g["P_rasio_lebih_baik"]
        print("P_rasio", P)
        la, sa = W.ring("versi terakhir (<=2024) data penuh", pilih[-1][1], "2015-06-01"); print(la)
        L = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=L["T1"], T2=bool(t9 and L["T1"]), T3=L["T3"], T4=L["T4"], T5=L["T5"], T6=L["T6"], T7=L["T7"], T8=L["T8"], T9=t9)
        print("TARGET WF", metode, lol, "| T1 stres", not s2["minus"])
        g = {}
        for x in uji:
            if inti.tahun(x["t1"]) == 2019: g[x["strat"]] = g.get(x["strat"], 0) + x["r"]
        print("2019 per modul (R):", {k: round(v, 2) for k, v in g.items()})
        hasil[metode] = dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                             runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=per_tahun(uji)), P=P,
                             stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], thn=per_tahun(uji, W.STRES)), akhir=pilih[-1][0])
    json.dump(hasil, open(os.path.join(HERE, "hasil_wf_f026_fx_2026-12-09.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
