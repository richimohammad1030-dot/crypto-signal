"""PUSH 18 Des 2026 (d) — BATAS PAPARAN USD SEARAH (pra-registrasi, ditulis setelah run (c) push_2026_12_18_t7kombo.py).
Pengamatan (b)/(c): runtun sisa 11 (Jul-Agu 2026, Mei 2024) = beberapa SL penuh yang dibuka BERSAMAAN di pair USD searah
(mis. 7 Agu 2026 12:00 USDJPY/NZDUSD/GBPUSD SUSULAN, satu taruhan USD yang dihitung 3 trade). Kunci tidak menolong (tak pernah +0,3R).
Aturan ex-ante (portofolio klasik, bukan dari data uji): trade baru DILEWATI bila sudah ada >= cap posisi terbuka dengan arah USD sama
(beli XXXUSD = jual USD). cap {1,2,3}; berlaku {semua modul, hanya SUSULAN}; dikombinasi kunci aktif {-, kr2/kr3 b0,3 k0,15 bersih}.
wa 0,5 (versi terdaftar). Pilihan WF per jendela di IS (W.skor, T8 keras)."""
import os, sys, time, pickle, json, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
K = __import__("push_2026_12_18_t7aktif"); C = __import__("push_2026_12_18_t7kombo")


def usd_arah(x, bk):
    bx = bk.get((x["pair"], x["t0"], x["strat"])); d = int(bx["d"]) if bx else 0
    return d if x["pair"].startswith("USD") else -d


def batas_usd(tr, bk, cap, modul=None):
    semua = sorted(tr, key=lambda x: x["t0"]); buka = []; out = []
    for x in semua:
        buka = [y for y in buka if y["t1"] > x["t0"]]
        a = usd_arah(x, bk)
        if (modul is None or x["strat"] in modul) and a != 0 and sum(1 for y in buka if usd_arah(y, bk) == a) >= cap: continue
        out.append(x); buka.append(x)
    return sorted(out, key=lambda z: z["t1"])


if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; memo = {}; wa = 0.5
    KUN = [None, (2, 0.3, 0.15, True), (3, 0.3, 0.15, True)]
    CAP = [None] + [(c, m) for c in (1, 2, 3) for m in ("semua", "SUS")]
    nm = lambda ku, cp: ("-" if ku is None else f"kr{ku[0]} b{ku[1]} k{ku[2]}") + " | " + ("-" if cp is None else f"usd{cp[0]} {cp[1]}")
    hasil_uji, skor, penuh = {}, {}, {}
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], wa)
        for cp in CAP:
            trc = tr0 if cp is None else batas_usd(tr0, bk, cp[0], None if cp[1] == "semua" else ("SUS",))
            for ku in KUN:
                tr = trc if ku is None else K.aktif(trc, d["ukuran"][w]["A"], d["ukuran"][w]["B"], wa, bk, jalur, *ku, memo)
                n = nm(ku, cp); skor[(n, w)] = W.skor(tr, 2015, a1)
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
    for rn, kand in {"WF-USD x kunci": list(hasil_uji), "WF-USD saja": [n for n in hasil_uji if n.startswith("- |")]}.items():
        uji, pil = [], []
        for w, (a1, b0, b1) in enumerate(d["jendela"]):
            ok = [n for n in kand if skor[(n, w)] is not None]; best = max(ok, key=lambda n: skor[(n, w)]); pil.append(best)
            uji += [x for x in hasil_uji[best] if b0 <= inti.tahun(x["t0"]) <= b1]
        print("\n==", rn, "pilihan per jendela:", pil)
        out[rn] = dict(pilihan=pil, **lapor(rn, uji, penuh[pil[-1]]))
    print("\n== INFO tetap (kontaminasi; peta tetangga)"); info = []
    for n, uji in hasil_uji.items():
        s = inti.nilai(uji, W.R, None, None, 0.0); s2 = inti.nilai([dict(x, r=x["r"] - W.STRES) for x in uji], W.R, None, None, 0.0)
        info.append((n, s["minus"], s["beruntun"], round(s["mgg"], 2), round(s["persen"], 1), round(s["dd"], 1), round(s["pf"], 3), s2["minus"], s2["beruntun"], A.per_tahun(uji).get(2023)))
    info.sort(key=lambda z: (len(z[1]), z[2] > 10, z[3] < 3, -z[4]))
    for z in info: print("  ", z)
    lol = [z for z in info if not z[1] and z[2] <= 10 and z[3] >= 3.0]; print("lolos T1+T7+T8 tetap:", len(lol), "dari", len(info))
    out["info"] = info; out["info_lolos_T1_T7_T8"] = lol
    json.dump(out, open(os.path.join(HERE, "hasil_push_2026_12_18_t7usd.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
