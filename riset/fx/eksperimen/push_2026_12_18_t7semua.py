"""PUSH 18 Des 2026 (e) — KUNCI UNTUK SEMUA TRADE (pra-registrasi, setelah (d)).
Pengamatan (b)-(d): runtun tetap >= 11 di 315 kombinasi; matematika: WR 46% x ±1.400 trade -> runtun terpanjang yang diharapkan ±11.
T7 <= 10 butuh WR naik (±50%+). Uji: kunci b/k (bersih/tidak) untuk SEMUA trade LINTAS (kr = 0), b {0,2 0,3 0,5 0,75}, k {0,05 0,15},
wa 0,5. Pilihan WF di IS (W.skor). Ukuran efektif = pendekatan yang sama (lihat (a))."""
import os, sys, time, pickle, json, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
G = __import__("push_2026_12_18_t7t1"); U = __import__("push_2026_12_18_t7usd")
if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; wa = 0.5
    KON = [None] + [(b, k, bs) for b in (0.2, 0.3, 0.5, 0.75) for k in (0.05, 0.15) for bs in (False, True) if k < b]
    PCs = {c: {key: G.picu(x, jalur, *c) for key, x in bk.items()} for c in KON if c}
    nm = lambda c: "-" if c is None else f"SEMUA b{c[0]} k{c[1]}{' bersih' if c[2] else ''}"
    hasil_uji, skor = {}, {}
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], wa)
        for c in KON:
            tr = tr0 if c is None else G.kunci_runtun(tr0, d["ukuran"][w]["A"], d["ukuran"][w]["B"], wa, PCs[c], 0)
            skor[(nm(c), w)] = W.skor(tr, 2015, a1); hasil_uji.setdefault(nm(c), []).extend([x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1])
    uji, pil = [], []
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        ok = [n for n in hasil_uji if skor[(n, w)] is not None]; best = max(ok, key=lambda n: skor[(n, w)]); pil.append(best)
        uji += [x for x in hasil_uji[best] if b0 <= inti.tahun(x["t0"]) <= b1]
    print("WF pilihan:", pil); l1, s1 = W.ring("WF-KUNCI SEMUA", sorted(uji, key=lambda z: z["t1"])); print(l1)
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); uj = [x for x in d["base"] if 2019 <= inti.tahun(x["t0"]) <= 2026]
    print("   P_rasio 2019+", SG.banding([(x["t1"], x["r"]) for x in uj], [(x["t1"], x["r"]) for x in uji], t19, None)["P_rasio_lebih_baik"])
    print("INFO tetap:"); info = []
    for n, u in hasil_uji.items():
        s = inti.nilai(u, W.R, None, None, 3.0); s2 = inti.nilai([dict(x, r=x["r"] - W.STRES) for x in u], W.R, None, None, 3.0)
        info.append((n, s["minus"], s["beruntun"], round(s["wr"], 3), round(s["mgg"], 2), round(s["persen"], 1), round(s["dd"], 1), round(s["pf"], 3), s2["minus"], s2["beruntun"]))
    for z in sorted(info, key=lambda z: (z[2], len(z[1]))): print("  ", z)
    json.dump(dict(pilihan=pil, info=info), open(os.path.join(HERE, "hasil_push_2026_12_18_t7semua.json"), "w"), indent=1, default=str)
