"""FX MILESTONE 9 Des 2026 (c) — WF ANSAMBEL LINTAS KELUARGA: F012 (bobot SNR/rezim) x F026 (lapisan keluar #27) — ide #39.

=== PRA-REGISTRASI (ditulis SETELAH run a/b hari ini dan wf_f012_siap_fx_2026-12-09, SEBELUM run ini; tidak diubah) ===
Pengamatan (data WF, bukan data penuh): F026 ANSAMBEL5 uji 2019 -0,3% tetapi 2023 +3,4%; F012 ANSAMBEL10 uji 2019 +3,9% tetapi
  2023 -7,2%. Tahun gagal BERBEDA -> hipotesis: rata-rata dua prosedur (tiap jendela memilih sendiri-sendiri, lalu R = 0,5 x F012-top10
  + 0,5 x F026-top5) menutup tahun minus masing-masing. Ini SATU aturan tetap (bobot 0,5/0,5, tanpa grid).
Bahaya yang diakui: ide lahir dari melihat tahun uji WF kedua prosedur -> hasil ini KONTAMINASI tingkat-2; lolos pun hanya = kandidat
  bayangan, bukan bukti. Varian kepekaan (info): bobot 0,33/0,67 dan 0,67/0,33.
KOLAM: F012 = 500 varian (benih 2026120600 + 2026120800, sama dengan wf_f012_siap_fx_2026-12-09); F026 = 240 ansambel (6 benih).
Skor, jendela, syarat LOLOS = wf_f026_fx_2026-12-09.py.
Jalankan: python riset/fx/eksperimen/wf_lintas_fx_2026-12-09.py"""
import os, sys, time, calendar, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06")
A = __import__("wf_f026_fx_2026-12-09")


def campur(tra, trb, wa):
    acc = {}
    for tr, w in ((tra, wa), (trb, 1 - wa)):
        for x in tr:
            key = (x["pair"], x["t0"], x["strat"]); a = acc.setdefault(key, dict(x, r=0.0, t1=x["t1"]))
            a["r"] += x["r"] * w; a["t1"] = max(a["t1"], x["t1"])
    return sorted(acc.values(), key=lambda z: z["t1"])


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time(); data = BANK.muat(None)[0]; M = BANK.Mesin(data); base = T.mentah(data)
    VA, VB = {}, {}
    for bn in (2026120600, 2026120800): M.benih = bn; VA.update(dict(KU.F012_ACAK(M, 250)))
    for bn in A.BENIH: M.benih = bn; VB.update(dict(KU.F026_ACAK_ansambel(M, 40)))
    print(len(VA), len(VB), f"{time.time()-t_:.0f} dtk", flush=True)
    SA = {n: [W.skor(VA[n], 2015, a1) for a1, _, _ in W.JENDELA] for n in VA}
    SB = {n: [W.skor(VB[n], 2015, a1) for a1, _, _ in W.JENDELA] for n in VB}
    pil = []
    for w, (a1, b0, b1) in enumerate(W.JENDELA):
        ua = sorted([n for n in VA if SA[n][w] is not None], key=lambda n: SA[n][w], reverse=True)[:10]
        ub = sorted([n for n in VB if SB[n][w] is not None], key=lambda n: SB[n][w], reverse=True)[:5]
        pil.append((W.ansambel(VA, ua), W.ansambel(VB, ub)))
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); hasil = {}
    for wa in (0.5, 0.33, 0.67):
        uji, uj = [], []
        for w, (a1, b0, b1) in enumerate(W.JENDELA):
            tr = campur(pil[w][0], pil[w][1], wa)
            uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
        tag = f"LINTAS F012 {wa} / F026 {round(1-wa, 2)}" + ("  [TERDAFTAR]" if wa == 0.5 else "  [info]")
        l1, s1 = W.ring(tag, uji); print("\n" + l1); print("   %/tahun", A.per_tahun(uji))
        l2, s2 = W.ring("   stres", uji, None, None, W.STRES); print(l2)
        P = {}
        for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, W.STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, W.STRES)):
            g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None); P[nm] = g["P_rasio_lebih_baik"]
        print("   P_rasio", P)
        akhir = campur(pil[-1][0], pil[-1][1], wa); la, sa = W.ring("   versi terakhir data penuh", akhir, "2015-06-01"); print(la)
        L = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=L["T1"], T2=bool(t9 and L["T1"]), T3=L["T3"], T4=L["T4"], T5=L["T5"], T6=L["T6"], T7=L["T7"], T8=L["T8"], T9=t9)
        print("   TARGET WF", lol, "| T1 stres", not s2["minus"])
        hasil[str(wa)] = dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                              runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(uji)), P=P,
                              stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], thn=A.per_tahun(uji, W.STRES)))
    json.dump(hasil, open(os.path.join(HERE, "hasil_wf_lintas_fx_2026-12-09.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
