"""#141 (20 Des 2026 pagi, sesi direktur). UJI KETAHANAN #133c untuk laporan akhir (bukan seleksi, tidak mengubah versi terbaik).
Pra-registrasi: pilihan kombinasi per tahun tetap aturan #133c (riwayat stres -0,03R, bergulir 8 thn, monitor #131, risiko ex-ante
target DD 15%). Diukur: (a) biaya lebih berat -0,05 dan -0,08 R/trade di tahun uji; (b) batas risiko 0,6% dan 0,7% (selain 0,8%);
(c) per sub-periode 2015-18 / 2019-22 / 2023-26. Lolos ketahanan = 0 tahun minus dan T5 >= 10% di (a) -0,05R dan (b) 0,6%."""
import sys, os, itertools, importlib.util as iu
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen", f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S
s = iu.spec_from_file_location("c", os.path.join(REPO, "riset/xau/eksperimen/push_2026_12_18_c.py"))
C = iu.module_from_spec(s); s.loader.exec_module(C)
yr, terapkan, KUNCI, mon, skala, STRES = C.yr, C.terapkan, C.KUNCI, C.mon, C.skala, C.STRES


def main():
    M = B.Mesin(*B.muat(None)); j = B.ke_inti(M.trades())
    s = iu.spec_from_file_location("w", os.path.join(REPO, "riset/xau/eksperimen/edge_baru_wf_2026-12-03d.py"))
    W = iu.module_from_spec(s); s.loader.exec_module(W)
    E, MD = W.LP.Eng(M.D, M.A, M.F), W.E2.Modul2(M.D, M.A)
    idt = MD.jalan([v for v in W.E2.SEMUA if W.E2.nama(v) == "ID"][0])
    basis = {}
    for rez, mo in itertools.product(((1, 1), (1, 0)), (None, 0.5, 1.0)):
        tr = W.gabung(E, [(idt, mo)] if mo else [], rez, None)
        basis[f"rez{rez} ID{mo}"] = [dict(t0=x["t0"], t1=x["t1"], r=x["r"], w=x["w"], strat=x.get("strat")) for x in tr]
    ks = {(b, g): terapkan(tr, *g, s=STRES) for b, tr in basis.items() for g in KUNCI}
    pil, dd = {}, {}
    for Y in range(2015, 2027):
        best = None
        for kk, tr in ks.items():
            sn = inti.nilai(tr, 0.5, f"{Y-8}-01-01", f"{Y}-01-01", 3, Y - 8)
            if sn is None: continue
            k = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
            if best is None or k < best[0]: best = (k, best[1] if False else kk)
        pil[Y] = best[1]; dd[Y] = inti.nilai(mon(ks[best[1]]), 0.5, f"{Y-8}-01-01", f"{Y}-01-01", 3, Y - 8)["dd"]
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15 = int(inti.ts("2015-01-01")); j15 = pj([x for x in j if x["t0"] >= a15])
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% runtun {s['beruntun']} "
                   f"mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")
    def deret(sb, cap):
        w = []
        for Y, (b, g) in pil.items():
            w += [x for x in terapkan(basis[b], *g, s=sb) if yr(x["t0"]) == Y]
        mY = {Y: min(cap / 0.5, 15.0 / max(dd[Y], 1e-6)) for Y in pil}
        return skala(mon(w), mY)
    for lab, sb, cap in (("acuan #133c", 0.0, 0.8), ("stres -0,03", 0.03, 0.8), ("stres -0,05", 0.05, 0.8), ("stres -0,08", 0.08, 0.8),
                         ("batas 0,7%", 0.0, 0.7), ("batas 0,6%", 0.0, 0.6), ("batas 0,6% stres -0,03", 0.03, 0.6)):
        a = deret(sb, cap); sa = inti.nilai(a, 0.5, "2015-01-01", None, 3, 2015)
        print(f"{lab:24s} |", f(sa), "| thn min", min(sa["thn"].items(), key=lambda kv: kv[1]))
        if lab == "acuan #133c":
            for p0, p1 in (("2015", "2019"), ("2019", "2023"), ("2023", None)):
                sp = inti.nilai(a, 0.5, f"{p0}-01-01", f"{p1}-01-01" if p1 else None, 3, int(p0))
                P = S.banding(j15, pj(a), int(inti.ts(f"{p0}-01-01")), int(inti.ts(f"{p1}-01-01")) if p1 else None, sims=2000)["P_rasio_lebih_baik"]
                print(f"   sub {p0}-{p1 or 'skrg'}: {sp['persen']:+.1f}%/thn DD {sp['dd']:.1f}% lolos {sp['n_lolos']}/7 P {P:.3f}")


if __name__ == "__main__":
    main()
