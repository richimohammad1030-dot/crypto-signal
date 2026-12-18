"""PUSH 18 Des 2026 putaran 6 — validasi P3 (rng5 SUS dipilih WF + KUNCI AKTIF) di jalur M5 (Dukascopy 4 pair 2020-26).
Tanpa tweak: aturan & pilihan per jendela P3 persis (direproduksi dari p4). Modul mesin tidak diubah.
Metode (jujur, aproksimasi): mesin juara (T.mentah = fx.Mesin) dijalankan ulang di data M5 & H1 4 pair; per trade dasar
(pair, jam t0, strat) dihitung delta R = R_M5 - R_H1 (urutan intrabar terselesaikan di M5 + spread mesin). Delta ditambahkan ke tiap
trade aliran akhir P3 (x bobot w). Trade P3 4-pair 2020-02+ tanpa padanan M5 = DIBUANG (konservatif, dilaporkan).
Varian 'konservatif-sl': delta hanya diambil bila negatif (M5 lebih buruk) -> batas bawah."""
import os, sys, time, pickle, json, calendar, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); A = __import__("wf_f026_fx_2026-12-09"); L = __import__("wf_lintas_fx_2026-12-09")
K = __import__("push_2026_12_18_t7aktif")
LAPW = [(2, 0.3, 0.15, True), "L0", (2, 0.3, 0.15, True), (3, 0.3, 0.15, True)]
GRID = [(None, q) for q in (None, 0.90, 0.85, 0.80)]
nm = lambda g: f"biaya{g[0] or '-'} rng5{g[1] or '-'}"
PAIR4 = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD"]; TM5 = calendar.timegm((2020, 2, 1, 0, 0, 0))

def lapis_rng5(tr, g, th, fit, STR=("SUS",)):
    """Lapisan rng5: buang SUS bila rng5 > kuantil IS jendela (fungsi terpisah, tanpa ubah mesin)."""
    out = []
    for x in tr:
        if x["strat"] in STR and g[1]:
            _, rg = fit((x["pair"], x["t0"], x["strat"]))
            if rg is not None and rg > th[1][g[1]]: continue
        out.append(x)
    return out

if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG, backtest as B
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    M = BANK.Mesin(data); FE = KU._fitur(M)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; memo = {}
    fit = lambda key: (bk[key]["sp"] if key in bk else None, (FE.get((key[0], key[1] // 86400)) or {}).get("rng5"))
    def ambang(a1):
        rg = np.array([z for z in (fit(k)[1] for k, x in bk.items() if x["strat"] == "SUS" and inti.tahun(x["t0"]) <= a1) if z is not None])
        return {}, {q: float(np.quantile(rg, q)) for _, q in GRID if q}
    def terap(tr, w):
        lap = LAPW[w]
        return tr if lap == "L0" else K.aktif(tr, d["ukuran"][w]["A"], d["ukuran"][w]["B"], 0.5, bk, jalur, *lap, memo)
    uji, pil, akhir = [], [], None
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        th = ambang(a1); tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], 0.5); sk = {}; trs = {}
        for g in GRID:
            trs[g] = terap(lapis_rng5(tr0, g, th, fit), w); sk[g] = W.skor(trs[g], 2015, a1)
        best = max([g for g in GRID if sk[g] is not None], key=lambda g: sk[g]); pil.append(nm(best))
        uji += [x for x in trs[best] if b0 <= inti.tahun(x["t0"]) <= b1]; akhir = trs[best]
        print("jendela", w, nm(best), f"{time.time()-t_:.0f} dtk", flush=True)
    print("P3 pilihan:", pil, "n uji", len(uji), flush=True)
    # mesin juara di H1 vs M5 (4 pair)
    h1 = [B.load(p) for p in PAIR4]; os.environ["FX_DATA"] = "data_m5/{pair}_m5_*.json.gz"; m5 = [B.load(p) for p in PAIR4]
    del os.environ["FX_DATA"]
    bh = T.mentah(h1); print("mentah H1", len(bh), f"{time.time()-t_:.0f} dtk", flush=True)
    bm = T.mentah(m5); print("mentah M5", len(bm), f"{time.time()-t_:.0f} dtk", flush=True)
    kj = lambda x: (x["pair"], x["t0"] // 3600, x["strat"])
    rh = {kj(x): float(x["r"]) for x in bh if x["t0"] >= TM5}; rm = {kj(x): float(x["r"]) for x in bm if x["t0"] >= TM5}
    sama = set(rh) & set(rm); dl = np.array([rm[k] - rh[k] for k in sama])
    print(f"padanan dasar 2020-02+: H1 {len(rh)} M5 {len(rm)} sama {len(sama)} | delta R rata {dl.mean():+.3f} med {np.median(dl):+.3f} "
          f"sum {dl.sum():+.1f} | hanya H1 {len(set(rh)-set(rm))} hanya M5 {len(set(rm)-set(rh))}", flush=True)
    def ubah(tr, kons, simpan=False):
        out, buang, kena = [], 0, 0
        for x in tr:
            if x["pair"] in PAIR4 and x["t0"] >= TM5:
                k = kj(x)
                if k not in sama:
                    buang += 1
                    if simpan: out.append(x)
                    continue
                dd = rm[k] - rh[k]
                if kons: dd = min(dd, 0.0)
                if abs(dd) > 1e-9: kena += 1
                x = dict(x, r=x["r"] + dd * x.get("w", 1.0))
            out.append(x)
        return out, buang, kena
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    ub = [x for x in d["base"] if 2019 <= inti.tahun(x["t0"]) <= 2026]; ref = sorted(uji, key=lambda z: z["t1"])
    def lapor(tag, u, ak):
        u = sorted(u, key=lambda z: z["t1"]); l1, s1 = W.ring(tag, u); l2, s2 = W.ring("   stres", u, None, None, W.STRES)
        la, sa = W.ring("   data penuh", ak, "2015-06-01"); P = {}
        for nmP, mul, s, rf in (("2019+", t19, 0.0, ub), ("2023+", t23, 0.0, ub), ("2019+ stres", t19, W.STRES, ub), ("vsP3H1 2019+", t19, 0.0, ref)):
            P[nmP] = SG.banding([(x["t1"], x["r"] - s) for x in rf], [(x["t1"], x["r"] - s) for x in u], mul, None)["P_rasio_lebih_baik"]
        Lz = s1["lolos"]; t9 = P["2019+"] >= 0.90 and P["2023+"] >= 0.90 and s1["persen"] >= 0.7 * sa["persen"]
        lol = dict(T1=Lz["T1"], T2=bool(t9 and Lz["T1"]), T3=Lz["T3"], T4=Lz["T4"], T5=Lz["T5"], T6=Lz["T6"], T7=Lz["T7"], T8=Lz["T8"], T9=t9)
        print(l1); print(l2); print(la); print("   P_rasio", P); print("   TARGET", lol, "| lolos", sum(lol.values()), "/9", flush=True)
        return dict(lolos=lol, P=P, wf=dict(pf=round(s1["pf"], 3), wr=round(s1["wr"], 3), persen=round(s1["persen"], 1), dd=round(s1["dd"], 1),
                    runtun=s1["beruntun"], mgg=round(s1["mgg"], 2), minus=s1["minus"], thn=A.per_tahun(u)), penuh=round(sa["persen"], 1),
                    stres=dict(minus=s2["minus"], runtun=s2["beruntun"]))
    out = dict(pilihan=pil, padanan=dict(h1=len(rh), m5=len(rm), sama=len(sama), dmean=float(dl.mean()), dsum=float(dl.sum())))
    out["P3_H1"] = lapor("P3 H1 (acuan)", uji, akhir)
    for kons, sim, tg in ((False, False, "P3 M5"), (True, False, "P3 M5 konservatif (delta negatif saja)"),
                          (False, True, "P3 M5 kepekaan (tanpa padanan disimpan R H1)")):
        u2, nb, nk = ubah(uji, kons, sim); a2, _, _ = ubah(akhir, kons, sim); print(f"\n== {tg}: buang tanpa padanan {nb}, R berubah {nk}")
        out[tg] = dict(buang=nb, berubah=nk, **lapor(tg, u2, a2))
    json.dump(out, open(os.path.join(HERE, "hasil_push_2026_12_18_p6_mesin.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
