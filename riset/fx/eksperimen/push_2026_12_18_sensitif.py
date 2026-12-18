"""PUSH 18 Des 2026 (f) — kepekaan pendekatan ukuran efektif untuk pilihan WF-AKTIF (wa 0,5) dari run (b):
jendela 1/3/4 = kunci aktif kr2|kr2|kr3 b0,3 k0,15 bersih, jendela 2 = tanpa. Ukuran F012 dikali {1,0 0,75 0,5} (pesimis)."""
import os, sys, pickle, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T, inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
K = __import__("push_2026_12_18_t7aktif")
if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}
    PIL = [(2, 0.3, 0.15, True), None, (2, 0.3, 0.15, True), (3, 0.3, 0.15, True)]
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); uj = [x for x in d["base"] if 2019 <= inti.tahun(x["t0"]) <= 2026]
    for fa in (1.0, 0.75, 0.5):
        uji, nk = [], 0
        for w, (a1, b0, b1) in enumerate(d["jendela"]):
            tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], 0.5)
            ukA = {k: v * fa for k, v in d["ukuran"][w]["A"].items()}
            tr = tr0 if PIL[w] is None else K.aktif(tr0, ukA, d["ukuran"][w]["B"], 0.5, bk, jalur, *PIL[w], {})
            u = [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uji += u
            o = {(x["pair"], x["t0"], x["strat"]): x["r"] for x in tr0}
            nk += sum(1 for x in u if abs(o[(x["pair"], x["t0"], x["strat"])] - x["r"]) > 1e-9)
        l, s = W.ring(f"ukuran F012 x{fa}", sorted(uji, key=lambda z: z["t1"])); print(l, "| trade berubah", nk)
        print("   P_rasio 2019+", SG.banding([(x["t1"], x["r"]) for x in uj], [(x["t1"], x["r"]) for x in uji], t19, None)["P_rasio_lebih_baik"])
