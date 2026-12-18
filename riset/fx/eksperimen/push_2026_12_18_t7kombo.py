"""PUSH 18 Des 2026 (c) — KOMBO kunci-aktif + jeda (pra-registrasi, ditulis setelah run (b) push_2026_12_18_t7aktif.py).
Pengamatan (b): kunci aktif kr2 b0,3 k0,15 bersih memperbaiki 2023 (WF +0,4%) dan memecah runtun Agu 2023, tetapi lantai runtun = 11
(183/183 kombinasi tetap >= 11): runtun Jul-Agu 2026 & Mei 2024 berisi rugi SL penuh yang tidak pernah mencapai +0,3R (kunci tak
berdaya) + rugi kecil keluar-waktu (-0,01..-0,19R). Sisa jalan T7: MENGURANGI trade saat runtun (jeda), dengan cadangan T8 3,40/mgg.
Grid (wa 0,5 tetap = versi terdaftar 9 Des): kunci aktif {kr2,kr3} x b {0,3 0,5} x k {0,05 0,15} bersih (+ tanpa kunci)
  x jeda {-, J6..J9 (semua modul, inti.jeda_beruntun), S4..S8 (hanya SUSULAN dilewati)}. Status runtun jeda dihitung dari hasil SETELAH
  kunci (aturan kausal: sinyal bayangan ikut dikunci). Pilihan WF per jendela di IS (W.skor: stres 0,05R, T8 >= 3 keras)."""
import os, sys, time, pickle, json, calendar, heapq
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
K = __import__("push_2026_12_18_t7aktif")


def jeda(trades, k, modul=None):
    """Seperti inti.jeda_beruntun; bila modul diberikan hanya trade modul itu yang dilewati selama jeda."""
    semua = sorted(trades, key=lambda x: x["t0"]); tutup = sorted(semua, key=lambda x: x["t1"])
    out, ambil, j, runtun, jd = [], set(), 0, 0, False
    for x in semua:
        while j < len(tutup) and tutup[j]["t1"] < x["t0"]:
            y = tutup[j]; j += 1
            if id(y) in ambil:
                runtun = runtun + 1 if y["r"] < 0 else 0
                if runtun >= k: jd = True
                if jd and y["r"] > 0: jd, runtun = False, 0
            elif jd and y["r"] > 0: jd, runtun = False, 0
        if not jd or (modul is not None and x["strat"] not in modul): ambil.add(id(x)); out.append(x)
    return sorted(out, key=lambda x: x["t1"])


if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; memo = {}; wa = 0.5
    KUN = [None] + [(kr, b, k, True) for kr in (2, 3) for b in (0.3, 0.5) for k in (0.05, 0.15)]
    JD = [None] + [("J", k) for k in (6, 7, 8, 9)] + [("S", k) for k in (4, 5, 6, 7, 8)]
    nm = lambda ku, jd: ("-" if ku is None else f"kr{ku[0]} b{ku[1]} k{ku[2]}") + " | " + ("-" if jd is None else f"{jd[0]}{jd[1]}")
    def terap(w, ku, jd, cache):
        if ku not in cache:
            tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], wa)
            cache[ku] = tr0 if ku is None else K.aktif(tr0, d["ukuran"][w]["A"], d["ukuran"][w]["B"], wa, bk, jalur, *ku, memo)
        tr = cache[ku]
        if jd is None: return tr
        return jeda(tr, jd[1], None if jd[0] == "J" else ("SUS",))
    hasil_uji, skor, penuh = {}, {}, {}
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        cache = {}
        for ku in KUN:
            for jd in JD:
                tr = terap(w, ku, jd, cache); n = nm(ku, jd); skor[(n, w)] = W.skor(tr, 2015, a1)
                hasil_uji.setdefault(n, []).extend([x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1])
                if w == 3: penuh[n] = tr
        print("jendela", w, f"{time.time()-t_:.0f} dtk", flush=True)
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    uj = [x for x in d["base"] if 2019 <= inti.tahun(x["t0"]) <= 2026]; ref = sorted(hasil_uji["- | -"], key=lambda z: z["t1"])
    def lapor(tag, uji, akhir):
        uji = sorted(uji, key=lambda z: z["t1"]); l1, s1 = W.ring(tag, uji); l2, s2 = W.ring("   stres", uji, None, None, W.STRES)
        la, sa = W.ring("   versi terakhir data penuh", akhir, "2015-06-01"); P = {}
        for nmP, mul, s, rf in (("2019+", t19, 0.0, uj), ("2019+ stres", t19, W.STRES, uj), ("2023+", t23, 0.0, uj), ("2023+ stres", t23, W.STRES, uj),
                                ("vsLINTAS 2019+", t19, 0.0, ref), ("vsLINTAS 2019+ stres", t19, W.STRES, ref)):
            P[nmP] = SG.banding([(x["t1"], x["r"] - s) for x in rf], [(x["t1"], x["r"] - s) for x in uji], mul, None)["P_rasio_lebih_baik"]
        Lz = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=Lz["T1"], T2=bool(t9 and Lz["T1"]), T3=Lz["T3"], T4=Lz["T4"], T5=Lz["T5"], T6=Lz["T6"], T7=Lz["T7"], T8=Lz["T8"], T9=t9)
        print(l1); print(l2); print(la); print("   P_rasio", P)
        print("   TARGET WF", lol, "| T1 stres", not s2["minus"], "| runtun stres", s2["beruntun"], "| lolos", sum(lol.values()), "/9", flush=True)
        return dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                    runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(uji)), P=P, penuh_persen=round(sa["persen"], 1),
                    stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], runtun=s2["beruntun"], thn=A.per_tahun(uji, W.STRES)))
    out = {}
    for rn, kand in {"WF-KOMBO (kunci aktif x jeda)": list(hasil_uji), "WF-JEDA saja": [n for n in hasil_uji if n.startswith("- |")]}.items():
        uji, pil = [], []
        for w, (a1, b0, b1) in enumerate(d["jendela"]):
            ok = [n for n in kand if skor[(n, w)] is not None]; best = max(ok, key=lambda n: skor[(n, w)]); pil.append(best)
            uji += [x for x in hasil_uji[best] if b0 <= inti.tahun(x["t0"]) <= b1]
        print("\n==", rn, "pilihan per jendela:", pil)
        out[rn] = dict(pilihan=pil, **lapor(rn, uji, penuh[pil[-1]]))
    print("\n== INFO tetap (kontaminasi; peta tetangga)"); info = []
    for n, uji in hasil_uji.items():
        s = inti.nilai(uji, W.R, None, None, 3.0); s2 = inti.nilai([dict(x, r=x["r"] - W.STRES) for x in uji], W.R, None, None, 3.0)
        info.append((n, s["minus"], s["beruntun"], round(s["mgg"], 2), round(s["persen"], 1), round(s["dd"], 1), round(s["pf"], 3), s2["minus"], s2["beruntun"], A.per_tahun(uji).get(2023)))
    info.sort(key=lambda z: (len(z[1]), z[2] > 10, z[3] < 3, -z[4]))
    for z in info[:25]: print("  ", z)
    lol = [z for z in info if not z[1] and z[2] <= 10 and z[3] >= 3.0]; print("lolos T1+T7+T8 tetap:", len(lol), "dari", len(info))
    for z in lol: print("   *", z)
    out["info_top25"] = info[:25]; out["info_lolos_T1_T7_T8"] = lol
    json.dump(out, open(os.path.join(HERE, "hasil_push_2026_12_18_t7kombo.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
