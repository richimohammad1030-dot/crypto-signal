"""FX MILESTONE 13 Des 2026 — (A) WF JUJUR prosedur F027 (lintas F012 x F026) yang melahirkan 7 "PENANTANG SIAP" (P >= 0,90) di
alarm 12 Des, dan (B) lapisan baru ide #40 STOP-HARIAN (T7) di atas prosedur WF yang sama.

=== PRA-REGISTRASI (ditulis SEBELUM dijalankan; tidak diubah setelah hasil) ===
(A) KOLAM: semua varian F027 dari 7 benih malam yang sudah terjadi sejak F027 masuk bank (2026120903, 2026120919, 2026121007,
    2026121021, 2026121109, 2026121122, 2026121209) x 40 = 280 (generator keluarga_usulan.F027_ACAK_lintas persis, deterministik).
    SELEKSI ulang di jendela pilih saja (WF berjangkar wf_ansambel_fx_2026-12-06.JENDELA: <=2018 uji 2019-20 · <=2020 uji 2021-22 ·
    <=2022 uji 2023-24 · <=2024 uji 2025-26), skor W.skor (r - 0,05R; mgg < 3 dibuang; (-tahun minus, target lolos, -runtun, rasio)).
    METODE: ARGMAX (cara penantang malam lahir) · ANSAMBEL5 (rata-rata R 5 teratas). INFO: peringkat 7 penantang siap per jendela.
(B) Ide #40 STOP-HARIAN: dalam satu hari WIB, setelah sebuah trade (semua pair/modul) TUTUP rugi (t1 < t0 trade berikut), trade
    berikutnya di hari itu dibobot w. Alasan: kerugian FX major berkorelasi lewat USD (hari USD searah) -> runtun panjang terbentuk
    dalam 1-2 hari. Langkah 1 (diagnosis, data <= 2018 SAJA): P(rugi | sudah ada rugi tutup hari itu) vs P(rugi) tanpa syarat pada
    trade juara. Langkah 2: w TETAP = 0,5 (satu angka, tanpa grid; w=0 info) dipasang di atas hasil WF (A) ANSAMBEL5 dan di atas
    WF F026 ANSAMBEL5 (kolam 240 ansambel 9 Des) -> tanpa seleksi tambahan, jadi tetap WF jujur.
LOLOS milestone (sama dengan 6/9 Des): uji gabungan 2019-26 T1 tanpa tahun minus, T3 PF > 1,1, T4 WR >= 40%, T5 >= 10%/thn,
  T6 DD <= 20%, T7 runtun <= 10, T8 >= 3/mgg, T9 P_rasio vs juara 2019+ & 2023+ >= 0,90 dan %/thn WF >= 0,7 x versi terakhir;
  T2 = WF lolos + monitor. Stres 0,05R dilaporkan; T1 stres dicatat terpisah.
Jalankan: python riset/fx/eksperimen/wf_f027_fx_2026-12-13.py"""
import os, sys, time, calendar, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06")
A = __import__("wf_f026_fx_2026-12-09")
BENIH = (2026120903, 2026120919, 2026121007, 2026121021, 2026121109, 2026121122, 2026121209)
SIAP = ("#2026120903-18", "#2026120919-38", "#2026121007-12", "#2026121021-15", "#2026121109-35", "#2026121122-5", "#2026121122-38")
WIB = 7 * 3600


def hari(t): return (t + WIB) // 86400


def stop_harian(tr, w):
    """Bobot w untuk trade yang dibuka setelah ada trade lain hari WIB yang sama TUTUP rugi (t1 < t0). Tanpa melihat masa depan."""
    tutup = {}
    for x in tr: tutup.setdefault(hari(x["t0"]), []).append(x)
    out = []
    for x in tr:
        kena = any(y is not x and y["r"] < 0 and y["t1"] < x["t0"] for y in tutup[hari(x["t0"])])
        if kena:
            if w > 0: out.append(dict(x, r=x["r"] * w))
        else: out.append(x)
    return sorted(out, key=lambda z: z["t1"])


def diagnosis(base, y1=2018):
    tr = [x for x in base if inti.tahun(x["t0"]) <= y1]
    g = {}
    for x in tr: g.setdefault(hari(x["t0"]), []).append(x)
    sy, ts = [], []
    for x in tr:
        (sy if any(y is not x and y["r"] < 0 and y["t1"] < x["t0"] for y in g[hari(x["t0"])]) else ts).append(x)
    f = lambda L: (len(L), round(sum(1 for x in L if x["r"] < 0) / max(len(L), 1), 3), round(sum(x["r"] for x in L) / max(len(L), 1), 3))
    return dict(setelah_rugi=f(sy), lainnya=f(ts))


def evaluasi(tag, uji, uj, akhir, t19, t23):
    l1, s1 = W.ring(tag, uji); print("\n" + l1); print("   %/tahun", A.per_tahun(uji))
    l2, s2 = W.ring("   stres", uji, None, None, W.STRES); print(l2); print("   %/tahun stres", A.per_tahun(uji, W.STRES))
    import signifikansi as SG
    P = {}
    for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, W.STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, W.STRES)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None); P[nm] = g["P_rasio_lebih_baik"]
    print("   P_rasio", P)
    la, sa = W.ring("   versi terakhir (<=2024) data penuh", akhir, "2015-06-01"); print(la)
    L = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
    lol = dict(T1=L["T1"], T2=bool(t9 and L["T1"]), T3=L["T3"], T4=L["T4"], T5=L["T5"], T6=L["T6"], T7=L["T7"], T8=L["T8"], T9=t9)
    print("   TARGET WF", lol, "| T1 stres", not s2["minus"])
    return dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(uji)), P=P,
                stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], thn=A.per_tahun(uji, W.STRES)))


def wf(V, kt, label):
    SK = {n: [W.skor(V[n], 2015, a1) for a1, _, _ in W.JENDELA] for n in V}
    pil = []
    for w, (a1, b0, b1) in enumerate(W.JENDELA):
        urut = sorted([n for n in V if SK[n][w] is not None], key=lambda n: SK[n][w], reverse=True)
        rk = {s: next((i + 1 for i, n in enumerate(urut) if n.endswith(s)), "-") for s in SIAP} if label == "F027" else {}
        print(f"{label} k{kt} pilih <= {a1}: {len(urut)} lolos T8; teratas {urut[0]}" + (f"; peringkat siap {rk}" if rk else ""), flush=True)
        pil.append(W.ansambel(V, urut[:kt]))
    return pil


def jahit(pil, base, f=None):
    uji, uj = [], []
    for w, (a1, b0, b1) in enumerate(W.JENDELA):
        tr = f(pil[w]) if f else pil[w]
        uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
    return uji, uj


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU
    t_ = time.time(); data = BANK.muat(None)[0]; M = BANK.Mesin(data); base = T.mentah(data)
    print("DIAGNOSIS #40 (trade juara <= 2018): (n, P rugi, R/trade)", diagnosis(base), flush=True)
    V27 = {}
    for bn in BENIH:
        M.benih = bn; V27.update(dict(KU.F027_ACAK_lintas(M, 40))); print("benih", bn, len(V27), f"{time.time()-t_:.0f} dtk", flush=True)
    V26 = {}
    for bn in A.BENIH: M.benih = bn; V26.update(dict(KU.F026_ACAK_ansambel(M, 40)))
    print("F026", len(V26), f"{time.time()-t_:.0f} dtk", flush=True)
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); hasil = {}
    for nm in [n for n in V27 if any(n.endswith(s) for s in SIAP)]:
        print(W.ring("INFO data penuh " + nm[-30:], V27[nm], "2015-06-01")[0])
    P27a = wf(V27, 1, "F027"); P27 = wf(V27, 5, "F027"); P26 = wf(V26, 5, "F026")
    for tag, pil in (("WF F027 ARGMAX", P27a), ("WF F027 ANSAMBEL5", P27), ("WF F026 ANSAMBEL5 (rujukan 9 Des)", P26)):
        uji, uj = jahit(pil, base); hasil[tag] = evaluasi(tag, uji, uj, pil[-1], t19, t23)
    for tag, pil in (("F027 ANSAMBEL5", P27), ("F026 ANSAMBEL5", P26)):
        for w, lab in ((0.5, "[TERDAFTAR]"), (0.0, "[info]")):
            f = lambda tr, w=w: stop_harian(tr, w)
            uji, uj = jahit(pil, base, f); t = f"WF {tag} + STOP-HARIAN w{w} {lab}"
            hasil[t] = evaluasi(t, uji, uj, f(pil[-1]), t19, t23)
    json.dump(hasil, open(os.path.join(HERE, "hasil_wf_f027_fx_2026-12-13.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
