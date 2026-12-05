"""FX MILESTONE 6 Des 2026 — WF ANSAMBEL (seleksi tahan-overfit) di atas ruang F017 (kunci/parsial #27 + saringan biaya SUSULAN
+ rng5 + monitor edge), dengan T8 >= 3/mgg sebagai SYARAT KERAS di jendela pilih dan monitor edge WAJIB (syarat T2).

=== PRA-REGISTRASI (ditulis SEBELUM dijalankan; grid & aturan tidak diubah setelah hasil) ===
Latar: 3 Des b (405 varian) & 4 Des: argmax WF <=2018 selalu memilih varian yang rugi di 2019 (-3,5%/-2,8%) walau varian
  F017 malam (b1,0 k0,4 p1,5 f0,33 rng5 lewat biaya w0,5 mon pair+modul) tanpa tahun minus di DATA PENUH (dipilih in-sample).
  Dugaan: kegagalan 2019 sebagian = VARIANS SELEKSI (argmax 1 dari ratusan varian mirip), bukan semata tidak ada edge.
H1 (baru): ANSAMBEL top-K (K=10) varian terbaik di jendela pilih, posisi dibagi rata ke K irisan (tiap irisan memakai aturan keluar
  varian-nya; irisan yang varian-nya melewati trade = tidak dibuka) -> R trade = rata-rata R K varian. Dapat dipasang live sebagai
  K order parsial. Mengurangi ketergantungan pada satu varian. Trade dihitung T8 bila ada irisan yang dibuka.
H2 (pembanding, BUKAN pilihan utama): argmax (aturan 3 Des b) pada ruang yang sama.
RUANG TERDAFTAR (810 varian), sinyal & struktur UTAMA/SUSULAN/LANJUT tetap, risiko 0,75%, 7 major (cross: 3 Des d tanpa edge):
  KUNCI (b,k)  : None, (0,5,0,3), (0,75,0,4), (1,0,0,4), (1,0,0,5), (1,25,0,5)                         [6]
  PARSIAL (p,f): None, (1,0,0,5), (1,5,0,5), (1,5,0,33), (2,0,0,5)                                     [5]
  RNG5 SUS q80 : - | lewat | w0,5                                                                       [3]
  BIAYA SUS    : spread/R > kuantil 75% trade SUS tahun sebelumnya: - | w0,5 | lewat                    [3]
  MONITOR (wajib, T2): pair | modul | pair+modul (PF 365 h < 1 -> 0,5x)                                 [3]
SKOR (jendela pilih 2015..a1, r - 0,05R stres): varian dengan mgg < 3 DIBUANG; lalu (-tahun minus, target lolos, -runtun, rasio).
WF berjangkar: <=2018 uji 2019-20 · <=2020 uji 2021-22 · <=2022 uji 2023-24 · <=2024 uji 2025-26; uji digabung.
LOLOS milestone (terdaftar): uji gabungan WF T1 (tanpa tahun minus), T3 PF>1,1, T4 WR>=40%, T5 >=10%/thn, T6 DD<=20%, T7 runtun<=10,
  T8 >=3/mgg, T9 P_rasio vs juara 2019+ >=0,90 DAN 2023+ >=0,90 dan %/thn WF >= 0,7 x %/thn versi terakhir data penuh, T2 = WF + monitor.
  Stres 0,05R dilaporkan (anti-optimis) — T1 stres dicatat terpisah.
Jalankan: python riset/fx/eksperimen/wf_ansambel_fx_2026-12-06.py"""
import os, sys, time, itertools, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import t7_keluar_fx as T
import fx_live as FL, inti
K2 = __import__("t1_biaya_sus_fx_2026-12-03b")
K1 = __import__("t7_kunci_ketat_fx_2026-12-03b")

KUNCI = [(None, None), (0.5, 0.3), (0.75, 0.4), (1.0, 0.4), (1.0, 0.5), (1.25, 0.5)]
PARSIAL = [(None, 0.0), (1.0, 0.5), (1.5, 0.5), (1.5, 0.33), (2.0, 0.5)]
RNG5 = ["-", "lewat", "w0.5"]
BIAYA = ["-", "w0.5", "lewat"]
MON = ["pair", "modul", "pair+modul"]
STRES, JENDELA, KTOP = 0.05, K1.JENDELA, 10
R = FL.RISK_PCT


def varian(base, jalur, kena_rng5, kena_biaya):
    for (b, k), (p, f) in itertools.product(KUNCI, PARSIAL):
        lap = base if (b is None and p is None) else T.lapis(base, jalur, b, k, p, f)
        for rg, bi, mo in itertools.product(RNG5, BIAYA, MON):
            tr = lap
            if rg != "-": tr = K2.bobot(tr, kena_rng5, 0.0 if rg == "lewat" else 0.5)
            if bi != "-": tr = K2.bobot(tr, kena_biaya, 0.0 if bi == "lewat" else 0.5)
            yield f"b{b} k{k} p{p} f{f} rng5:{rg} biaya:{bi} mon:{mo}", K1.monitor(tr, mo)


def skor(tr, y0, y1, stres=STRES):
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], R, f"{y0}-01-01", f"{y1 + 1}-01-01", 3.0)
    if s is None or s["mgg"] < 3.0: return None
    return (-len(s["minus"]), s["n_lolos"], -s["beruntun"], round(s["rasio"], 4))


def ansambel(V, nama):
    acc = {}
    for nm in nama:
        for x in V[nm]:
            key = (x["pair"], x["t0"], x["strat"]); a = acc.setdefault(key, dict(x, r=0.0, t1=x["t1"]))
            a["r"] += x["r"] / len(nama); a["t1"] = max(a["t1"], x["t1"])
    return sorted(acc.values(), key=lambda z: z["t1"])


def ring(nm, tr, a=None, b=None, stres=0.0):
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], R, a, b, 3.0)
    return (f"{nm:<46} n{s['n']} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:+.1f} DD {s['dd']:.1f}% runtun {s['beruntun']} "
            f"mgg {s['mgg']:.2f} minus {s['minus']} lolos {s['n_lolos']}/7 thn {s['thn']}"), s


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time()
    data = BANK.muat(None)[0]; M = BANK.Mesin(data)
    base = T.mentah(data); jalur = T.pembuat_jalur(data); FE = KU._fitur(M)
    semua = {(x["pair"], x["t0"], x["strat"]) for x in base}
    kena_rng5 = semua - {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
    th = K2.ambang_biaya(base)
    kena_biaya = {(x["pair"], x["t0"], x["strat"]) for x in base if x["strat"] == "SUS" and th.get(inti.tahun(x["t0"])) and x["sp"] > th[inti.tahun(x["t0"])]}
    V = dict(varian(base, jalur, kena_rng5, kena_biaya)); print(len(V), "varian", f"{time.time() - t_:.0f} dtk", flush=True)
    SK = {n: [skor(V[n], 2015, a1) for a1, _, _ in JENDELA] for n in V}

    print("\n== juara live ==")
    print(ring("juara semua", base, "2015-06-01")[0]); print(ring("juara semua stres", base, "2015-06-01", None, STRES)[0])
    hasil = {}
    for metode in ("ANSAMBEL", "ARGMAX"):
        print(f"\n== WF {metode} ==")
        uji, uj, pilih = [], [], []
        for w, (a1, b0, b1) in enumerate(JENDELA):
            ok = [n for n in V if SK[n][w] is not None]
            urut = sorted(ok, key=lambda n: SK[n][w], reverse=True)
            pil = urut[:KTOP] if metode == "ANSAMBEL" else urut[:1]
            tr = ansambel(V, pil); pilih.append((pil, tr))
            print(f"pilih 2015-{a1}: {len(ok)} varian lolos T8 pilih; {pil[:3]}{' ...' if len(pil) > 3 else ''}")
            print("   uji", ring(metode, tr, f"{b0}-01-01", f"{b1 + 1}-01-01")[0])
            uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
        print("STITCH uji 2019-2026:")
        l1, s1 = ring("WF " + metode, uji); print(l1); print(ring("juara", uj)[0])
        l2, s2 = ring("WF " + metode + " stres", uji, None, None, STRES); print(l2); print(ring("juara stres", uj, None, None, STRES)[0])
        t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); P = {}
        for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, STRES)):
            g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None); P[nm] = g["P_rasio_lebih_baik"]
            print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']} pen {g['penantang']} jr {g['juara']}")
        akhir = pilih[-1][1]
        la, sa = ring("versi terakhir (<=2024) data penuh", akhir, "2015-06-01"); print(la)
        print(ring("versi terakhir OOS 2023+", akhir, "2023-01-01")[0]); print(ring("versi terakhir data penuh stres", akhir, "2015-06-01", None, STRES)[0])
        L = s1["lolos"]
        t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=L["T1"], T2=t9 and True, T3=L["T3"], T4=L["T4"], T5=L["T5"], T6=L["T6"], T7=L["T7"], T8=L["T8"], T9=t9)
        print("TARGET WF", metode, lol, "| T1 stres", not s2["minus"])
        hasil[metode] = dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                             runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=s1["thn"]), P=P,
                             stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"]), akhir=pilih[-1][0])
        # 2019 per modul
        g = {}
        for x in uji:
            if inti.tahun(x["t1"]) == 2019: g[x["strat"]] = g.get(x["strat"], 0) + x["r"]
        print("2019 per modul (R):", {k: round(v, 2) for k, v in g.items()})
    import json
    json.dump(hasil, open(os.path.join(HERE, "hasil_wf_ansambel_fx_2026-12-06.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time() - t_:.0f} dtk")
