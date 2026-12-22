"""FX #44 (23 Des 2026, sesi direktur; pindah dari XAU). KUNCI LABA TAHUNAN di atas P3 (push 18 Des: LINTAS + rng5 SUS dipilih WF
+ kunci aktif). Mekanisme yang di XAU (#128-#133c) menghapus tahun minus di WF, dipindah ke FX untuk T1 2019/2023 + T9.
Pra-registrasi (ditetapkan sebelum dijalankan):
 - Basis per jendela WF w (latih 2015..a1, uji b0..b1) = deret P3 jendela itu (pilihan rng5 per jendela sama dengan P3:
   0,80/0,80/0,85/0,85; kunci aktif LAPW sama).
 - Kunci laba tahunan: bila laba tahun berjalan (trade sudah tutup, % ekuitas pada risiko k x R) >= L% -> trade berikut dikali wlo.
   Grid 24 = k {0,67 1,0 1,33} x L {2 3 4 6}% x wlo {0,25 0,5} (wlo 0 TIDAK dipakai, demi T8).
 - Pilih per jendela di data latih 2015..a1 dengan biaya stres W.STRES (aturan #130 XAU), kriteria (-n_lolos, n_minus, -rasio).
 - Klaim dari deret uji 2019-2026 disambung (normal + stres W.STRES) dan gerbang T9 P3 (P 2019+ & 2023+ >= 0,90 vs juara dasar,
   %/thn WF >= 0,7 x data penuh). Bila lolos H1 -> validasi M5 cara p6 di sesi berikut."""
import os, sys, time, pickle, calendar, heapq, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06"); L = __import__("wf_lintas_fx_2026-12-09"); A = __import__("wf_f026_fx_2026-12-09")
K = __import__("push_2026_12_18_t7aktif")
LAPW = [(2, 0.3, 0.15, True), "L0", (2, 0.3, 0.15, True), (3, 0.3, 0.15, True)]
PIL_Q = [0.80, 0.80, 0.85, 0.85]
GRID = list(itertools.product((0.67, 1.0, 1.33), (2, 3, 4, 6), (0.25, 0.5)))
R = W.R; yr = inti.tahun


def kunci(tr, k, Lp, wlo, s=0.0):
    out, tunda, ytd = [], [], {}
    for x in sorted(tr, key=lambda z: z["t0"]):
        while tunda and tunda[0][0] <= x["t0"]:
            t1, p = heapq.heappop(tunda); ytd[yr(t1)] = ytd.get(yr(t1), 0.0) + p
        m = k * (1.0 if ytd.get(yr(x["t0"]), 0.0) < Lp else wlo); r = (x["r"] - s) * m
        out.append(dict(x, r=r, w=x.get("w", 1.0) * m)); heapq.heappush(tunda, (x["t1"], r * R))
    return out


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time(); d = pickle.load(open("/tmp/fxpush/lintas.pkl", "rb")); data = BANK.muat(None)[0]; jalur = T.pembuat_jalur(data)
    M = BANK.Mesin(data); FE = KU._fitur(M)
    bk = {(x["pair"], x["t0"], x["strat"]): x for x in d["base"]}; memo = {}
    rg = lambda key: (FE.get((key[0], key[1] // 86400)) or {}).get("rng5")
    uj = [x for x in d["base"] if 2019 <= yr(x["t0"]) <= 2026]
    t19, t23 = calendar.timegm((2019, 1, 1, 0, 0, 0)), calendar.timegm((2023, 1, 1, 0, 0, 0))
    un, us, p3, pil = [], [], [], []
    for w, (a1, b0, b1) in enumerate(d["jendela"]):
        v = np.array([rg(k_) for k_, x in bk.items() if x["strat"] == "SUS" and yr(x["t0"]) <= a1 and rg(k_) is not None])
        th = float(np.quantile(v, PIL_Q[w]))
        tr0 = L.campur(d["pil"][w][0], d["pil"][w][1], 0.5)
        trf = [x for x in tr0 if not (x["strat"] == "SUS" and (rg((x["pair"], x["t0"], x["strat"])) or -1) > th)]
        lap = LAPW[w]; trw = trf if lap == "L0" else K.aktif(trf, d["ukuran"][w]["A"], d["ukuran"][w]["B"], 0.5, bk, jalur, *lap, memo)
        best = None
        for g in GRID:
            sn = inti.nilai(kunci(trw, *g, s=W.STRES), R, "2015-01-01", f"{a1 + 1}-01-01", 3.0)
            if sn is None: continue
            kk = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
            if best is None or kk < best[0]: best = (kk, g)
        g = best[1]; pil.append(g)
        un += [x for x in kunci(trw, *g) if b0 <= yr(x["t0"]) <= b1]
        us += [x for x in kunci(trw, *g, s=W.STRES) if b0 <= yr(x["t0"]) <= b1]
        p3 += [x for x in trw if b0 <= yr(x["t0"]) <= b1]
        print(f"jendela {w} latih ..{a1} uji {b0}-{b1} pilih k{g[0]} L{g[1]} wlo{g[2]} | {time.time()-t_:.0f} dtk", flush=True)
    for tag, U, Us in (("P3 (acuan, tanpa kunci)", p3, [dict(x, r=x["r"] - W.STRES) for x in p3]), ("#44 P3 + kunci laba tahunan", un, us)):
        U = sorted(U, key=lambda z: z["t1"]); l1, s1 = W.ring(tag, U); print(l1)
        s2 = inti.nilai(Us, R, None, None, 3.0); print(f"   stres: minus {s2['minus']} PF {s2['pf']:.2f} %/thn {s2['persen']:+.1f} DD {s2['dd']:.1f} runtun {s2['beruntun']} lolos {s2['n_lolos']}/7 thn {s2['thn']}")
        P = {nmP: SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in U], mul, None)["P_rasio_lebih_baik"]
             for nmP, mul, s in (("2019+", t19, 0.0), ("2023+", t23, 0.0), ("2019+ stres", t19, W.STRES))}
        print("   P_rasio", P, flush=True)
    print(f"selesai {time.time()-t_:.0f} dtk")
