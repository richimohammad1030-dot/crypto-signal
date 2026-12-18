"""PUSH 18 Des 2026 putaran 5 — P3 + cadangan T8 dari cross (dipilih WF bila PF bersih IS > 1,1) + buang SUS berbiaya/R tinggi
di kondisi tipe-2019 (rng5 < median IS), ambang qB dipilih WF. Pra-registrasi: push_2026_12_18_p5_pradaftar.md (ditulis sebelum run)."""
import os, sys, time, pickle, json, calendar
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
K = __import__("push_2026_12_18_t7aktif"); PT = __import__("pair_tambah_fx_2026-12-03d")
import backtest as B

LAPW = [(2, 0.3, 0.15, True), "L0", (2, 0.3, 0.15, True), (3, 0.3, 0.15, True)]   # putaran 1 (b), tetap
QR3 = [0.80, 0.80, 0.85, 0.85]                                                      # pilihan WF P3, tetap
QB = [None, 0.90, 0.80, 0.70]

if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    M = BANK.Mesin(data); FE = KU._fitur(M)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; memo = {}
    fit = lambda key: (bk[key]["sp"] if key in bk else None, (FE.get((key[0], key[1] // 86400)) or {}).get("rng5"))
    # trade cross per pair (mesin sama, tanpa lapisan)
    CR = {}
    for p in PT.BARU:
        P = B.load(p)
        if P is None: print("tidak ada", p); continue
        CR[p] = PT.mesin([P]); print(p, len(CR[p]), f"{time.time()-t_:.0f} dtk", flush=True)

    def pf(tr):
        g = sum(x["r"] for x in tr if x["r"] > 0); l = -sum(x["r"] for x in tr if x["r"] < 0)
        return g / l if l > 0 else 9.9

    sus_is = lambda a1: [(k, fit(k)) for k, x in bk.items() if x["strat"] == "SUS" and inti.tahun(x["t0"]) <= a1]

    def terap(tr, w):
        lap = LAPW[w]
        if lap == "L0": return tr
        return K.aktif(tr, d["ukuran"][w]["A"], d["ukuran"][w]["B"], 0.5, bk, jalur, *lap, memo)

    uji3, uji5, pil, info, akhir3, akhir5 = [], [], [], {}, None, None
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        v = sus_is(a1); rg = np.array([z[1] for _, z in v if z[1] is not None])
        thr = float(np.quantile(rg, QR3[w])); med = float(np.median(rg))
        sp_lo = np.array([z[0] for _, z in v if z[1] is not None and z[1] < med and z[0] is not None])
        thb = {q: float(np.quantile(sp_lo, q)) for q in QB if q}
        pfis = {p: (round(pf([x for x in tr if inti.tahun(x["t0"]) <= a1]), 3), sum(1 for x in tr if inti.tahun(x["t0"]) <= a1)) for p, tr in CR.items()}
        sel = [p for p, (f, n) in pfis.items() if f > 1.10 and n >= 30]
        tamb = [dict(x) for p in sel for x in CR[p]]
        tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], 0.5)

        def saring(qb):
            out, nb = [], 0
            for x in tr0:
                if x["strat"] == "SUS":
                    sp, r5 = fit((x["pair"], x["t0"], x["strat"]))
                    if r5 is not None and r5 > thr: continue
                    if qb and r5 is not None and r5 < med and sp is not None and sp > thb[qb]: nb += 1; continue
                out.append(x)
            return out, nb
        base3 = terap(saring(None)[0], w)
        uji3 += [x for x in base3 if b0 <= inti.tahun(x["t0"]) <= b1]
        cand = {}
        for qb in QB:
            trf, nb = saring(qb); tr = sorted(terap(trf, w) + tamb, key=lambda z: z["t1"])
            cand[qb] = (W.skor(tr, 2015, a1), tr, nb)
        ok = [q for q in QB if cand[q][0] is not None]; best = max(ok, key=lambda q: cand[q][0]) if ok else None
        tr = cand[best][1]; seg = [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uji5 += seg
        info[w] = dict(pf_is_cross=pfis, cross_dipilih=sel, qB=best, skor={str(q): cand[q][0] for q in QB},
                       n_buang_semua=cand[best][2], n_cross_uji=sum(1 for x in seg if x["pair"] in sel))
        pil.append((sel, best)); print("jendela", w, info[w], f"{time.time()-t_:.0f} dtk", flush=True)
        if w == len(d["jendela"]) - 1: akhir3, akhir5 = base3, tr
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    uj = [x for x in d["base"] if 2019 <= inti.tahun(x["t0"]) <= 2026]; ref = sorted(uji3, key=lambda z: z["t1"])

    def lapor(tag, uji, akhir):
        uji = sorted(uji, key=lambda z: z["t1"]); l1, s1 = W.ring(tag, uji); l2, s2 = W.ring("   stres", uji, None, None, W.STRES)
        la, sa = W.ring("   versi terakhir data penuh", akhir, "2015-06-01")
        P = {}
        for nmP, mul, s, rf in (("2019+", t19, 0.0, uj), ("2019+ stres", t19, W.STRES, uj), ("2023+", t23, 0.0, uj), ("2023+ stres", t23, W.STRES, uj),
                                ("vsP3 2019+", t19, 0.0, ref), ("vsP3 2019+ stres", t19, W.STRES, ref)):
            P[nmP] = SG.banding([(x["t1"], x["r"] - s) for x in rf], [(x["t1"], x["r"] - s) for x in uji], mul, None)["P_rasio_lebih_baik"]
        Lz = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=Lz["T1"], T2=bool(t9 and Lz["T1"]), T3=Lz["T3"], T4=Lz["T4"], T5=Lz["T5"], T6=Lz["T6"], T7=Lz["T7"], T8=Lz["T8"], T9=t9)
        print(l1); print(l2); print(la); print("   P_rasio", P)
        print("   TARGET WF", lol, "| T1 stres", not s2["minus"], "| runtun stres", s2["beruntun"], "| lolos", sum(lol.values()), "/9", flush=True)
        return dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                    runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(uji)), P=P, penuh_persen=round(sa["persen"], 1),
                    stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], runtun=s2["beruntun"], thn=A.per_tahun(uji, W.STRES)))
    out = {"pilihan": pil, "info": info}
    print("\n== P3 direproduksi"); out["P3"] = lapor("P3", uji3, akhir3)
    print("\n== P5 (P3 + cross WF + buang SUS biaya tinggi di vol rendah)"); out["P5"] = lapor("P5", uji5, akhir5)
    json.dump(out, open(os.path.join(HERE, "hasil_push_2026_12_18_p5_cadangan.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
