"""PUSH 18 Des 2026 putaran 4 — P3 (rng5 SUS dipilih WF + KUNCI AKTIF) + MONITOR EDGE pair+modul di aliran akhir
(PF 365 h < 1 -> 0,5x, min 10). Pra-registrasi: push_2026_12_18_p4_pradaftar.md (ditulis sebelum run). Satu aturan tetap."""
import os, sys, time, pickle, json, calendar, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
K = __import__("push_2026_12_18_t7aktif")

LAPW = [(2, 0.3, 0.15, True), "L0", (2, 0.3, 0.15, True), (3, 0.3, 0.15, True)]   # pilihan WF putaran 1 (b), tetap
QB = [None, 0.90, 0.80]; QR = [None, 0.90, 0.80]
if True:   # putaran 3 (push_2026_12_18_p3_pradaftar.md): RNG5 saja
    QB = [None]; QR = [None, 0.90, 0.85, 0.80]
GRID = [(qb, qr) for qb in QB for qr in QR]
nm = lambda g: f"biaya{g[0] or '-'} rng5{g[1] or '-'}"

if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    C1 = len(sys.argv) > 1 and sys.argv[1] == "C1"; STR = ("SUS", "N3") if C1 else ("SUS",)
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    M = BANK.Mesin(data); FE = KU._fitur(M)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; memo = {}
    fit = lambda key: (bk[key]["sp"] if key in bk else None, (FE.get((key[0], key[1] // 86400)) or {}).get("rng5"))

    def ambang(a1):
        v = [fit(k) for k, x in bk.items() if x["strat"] in STR and inti.tahun(x["t0"]) <= a1]
        sp = np.array([z[0] for z in v if z[0] is not None]); rg = np.array([z[1] for z in v if z[1] is not None])
        return {q: float(np.quantile(sp, q)) for q in QB if q}, {q: float(np.quantile(rg, q)) for q in QR if q}

    def saring(tr, g, th):
        tb, trg = th; out = []
        for x in tr:
            key = (x["pair"], x["t0"], x["strat"])
            if x["strat"] in STR:
                sp, rg = fit(key)
                if g[0] and sp is not None and sp > tb[g[0]]: continue
                if g[1] and rg is not None and rg > trg[g[1]]: continue
            out.append(x)
        return out

    def mon(tr): return inti.monitor_pf([dict(x, pm=x["pair"] + x["strat"]) for x in tr], 365, 1.0, 0.5, 10, "pm")
    P4 = True
    def terap(tr, w):
        lap = LAPW[w]
        if lap == "L0": return tr
        return K.aktif(tr, d["ukuran"][w]["A"], d["ukuran"][w]["B"], 0.5, bk, jalur, *lap, memo)

    hasil_uji, skor, penuh, buang = {}, {}, {}, collections.defaultdict(list)
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        th = ambang(a1); tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], 0.5); print("jendela", w, "ambang", th, flush=True)
        for g in GRID:
            trf = saring(tr0, g, th); tr = terap(trf, w); skor[(nm(g), w)] = W.skor(tr, 2015, a1)
            hasil_uji.setdefault(nm(g), []).extend([x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1])
            if w == len(d["jendela"]) - 1: penuh[nm(g)] = tr
            kept = {(x["pair"], x["t0"], x["strat"]) for x in trf}
            buang[nm(g)] += [float(x["r"]) for x in tr0 if b0 <= inti.tahun(x["t0"]) <= b1 and x["strat"] in STR and (x["pair"], x["t0"], x["strat"]) not in kept]
        print(f"  {time.time()-t_:.0f} dtk", flush=True)
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    uj = [x for x in d["base"] if 2019 <= inti.tahun(x["t0"]) <= 2026]; ref = sorted(hasil_uji[nm((None, None))], key=lambda z: z["t1"])

    def x0w(x, trw):
        return {(z["pair"], z["t0"], z["strat"]): z.get("w", 1.0) for z in trw}.get((x["pair"], x["t0"], x["strat"]), 1.0) - 1e-9

    def lapor(tag, uji, akhir):
        uji = sorted(uji, key=lambda z: z["t1"]); l1, s1 = W.ring(tag, uji); l2, s2 = W.ring("   stres", uji, None, None, W.STRES)
        la, sa = W.ring("   versi terakhir data penuh", akhir, "2015-06-01")
        P = {}
        for nmP, mul, s, rf in (("2019+", t19, 0.0, uj), ("2019+ stres", t19, W.STRES, uj), ("2023+", t23, 0.0, uj), ("2023+ stres", t23, W.STRES, uj),
                                ("vsP1b 2019+", t19, 0.0, ref), ("vsP1b 2019+ stres", t19, W.STRES, ref)):
            P[nmP] = SG.banding([(x["t1"], x["r"] - s) for x in rf], [(x["t1"], x["r"] - s) for x in uji], mul, None)["P_rasio_lebih_baik"]
        Lz = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=Lz["T1"], T2=bool(t9 and Lz["T1"]), T3=Lz["T3"], T4=Lz["T4"], T5=Lz["T5"], T6=Lz["T6"], T7=Lz["T7"], T8=Lz["T8"], T9=t9)
        print(l1); print(l2); print(la); print("   P_rasio", P)
        print("   TARGET WF", lol, "| T1 stres", not s2["minus"], "| runtun stres", s2["beruntun"], "| lolos", sum(lol.values()), "/9", flush=True)
        return dict(lolos=lol, wf=dict(wr=round(s1["wr"], 3), pf=round(s1["pf"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                    runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(uji)), P=P, penuh_persen=round(sa["persen"], 1),
                    stres=dict(pf=round(s2["pf"], 3), minus=s2["minus"], runtun=s2["beruntun"], thn=A.per_tahun(uji, W.STRES)))
    out = {"varian": "P4 monitor pair+modul aliran akhir"}
    uji, uji4, pil, nmon = [], [], [], {}
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        ok = [g for g in GRID if skor[(nm(g), w)] is not None]; best = max(ok, key=lambda g: skor[(nm(g), w)]); pil.append(nm(best))
        uji += [x for x in hasil_uji[nm(best)] if b0 <= inti.tahun(x["t0"]) <= b1]
        trw = terap(saring(L.campur(d["pil"][w][0], d["pil"][w][1], 0.5), best, ambang(a1)), w); tm = mon(trw)
        seg = [x for x in tm if b0 <= inti.tahun(x["t0"]) <= b1]; uji4 += seg
        nmon[w] = (len(seg), sum(1 for x in seg if x["w"] < x0w(x, trw)))
        if w == len(d["jendela"]) - 1: akhir4 = tm
    print("\n== P3 direproduksi, pilihan per jendela:", pil)
    out["P3"] = dict(pilihan=pil, **lapor("P3 (rng5 + kunci aktif)", uji, penuh[nm(best)]))
    ref = sorted(uji, key=lambda z: z["t1"])
    print("\n== P4 (P3 + monitor pair+modul aliran akhir):", "trade kena 0,5x per jendela (n, kena):", nmon)
    out["P4"] = dict(kena=nmon, **lapor("P4 monitor", uji4, akhir4))
    print("   (baris 'vsP1b' di atas = vs P3)")
    json.dump(out, open(os.path.join(HERE, "hasil_push_2026_12_18_p4_monitor.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
