"""#128 lanjutan (17 Des 2026 c, ditetapkan SETELAH melihat WF-1 = dihitung jujur sebagai revisi):
WF-1 (kunci inti: minus dulu) selalu memilih wlo 0 -> 0 minus tapi +2,8%/thn, 0,6 trade/mgg (gagal T5/T8).
WF-2: kriteria pilih = target lolos dulu (T1..T8 di jendela pilih), lalu minus, lalu rasio.
Juga: dekade 2005-2014 sebagai uji tahan untuk grid (minus_lama) + P_rasio tiap varian vs juara 2015+."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import importlib.util as iu
s = iu.spec_from_file_location("yk", os.path.join(os.path.dirname(__file__), "ytd_kunci_2026-12-17c.py")); Y = iu.module_from_spec(s); s.loader.exec_module(Y)
B, inti, S, yr = Y.B, Y.inti, Y.S, Y.yr

def main():
    M = B.Mesin(*B.muat(None)); j = B.ke_inti(M.trades())
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15 = int(inti.ts("2015-01-01")); j15 = pj([x for x in j if x["t0"] >= a15])
    print("== grid: dekade 2005-2014 (tahan) + P_rasio 2015+ ==")
    for g in Y.GRID:
        tr = Y.terapkan(j, *g)
        d = inti.nilai(tr, 0.5, "2005-01-01", "2015-01-01", 3, 2005); s15 = inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
        P = S.banding(j15, pj([x for x in tr if x["t0"] >= a15]), a15, sims=2000)["P_rasio_lebih_baik"]
        print(g, f"2005-14 minus {d['minus']} {d['persen']:+.1f}%/thn lolos {d['n_lolos']}/7 | 2015+ minus {s15['minus']} {s15['persen']:+.1f}% lolos {s15['n_lolos']}/7 | P {P:.2f}")
    print("== WF-2 anchored (target lolos dulu) ==")
    wf = []
    for T in range(2015, 2027):
        best = None
        for g in Y.GRID:
            sn = inti.nilai(Y.terapkan(j, *g), 0.5, "2005-01-01", f"{T}-01-01", 3, 2005)
            k = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
            if best is None or k < best[0]: best = (k, g)
        tr = [x for x in Y.terapkan(j, *best[1]) if yr(x["t0"]) == T]; wf += tr
        print(T, "pilih", best[1], "thn %+.1f%%" % (sum(x["r"] for x in tr) * 0.5))
    s = inti.nilai(wf, 0.5, "2015-01-01", None, 3, 2015)
    print("WF-2 2015+ | minus", s["minus"], f"PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")
    print("P_rasio WF-2 vs juara 2015+:", round(S.banding(j15, pj(wf), a15, sims=3000)["P_rasio_lebih_baik"], 3))

if __name__ == "__main__":
    main()
