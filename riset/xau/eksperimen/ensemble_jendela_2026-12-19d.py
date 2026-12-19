"""#138 (19 Des 2026 sore, sesi direktur). T9 XAU: ensemble JENDELA di atas #133c.
Alasan: P_rasio #133c 0,70 dibatasi derau seleksi WF (pilihan berganti per tahun; jendela 6/8/10 memberi P 0,65-0,71). Rata-rata
tiga jendela mengurangi derau pilihan tanpa menambah menu (beda dengan #132 yang memperbesar menu dan gagal).
Pra-registrasi (ditetapkan sebelum dijalankan): untuk tiap tahun uji Y dan tiap N in {6, 8, 10}: pilih kombinasi #130 (riwayat stres,
kriteria (-n_lolos, n_minus, -rasio)), pasang monitor #131, skala risiko ex-ante m = min(1,6; 15 / DD latih stres+monitor [Y-N, Y)) seperti
#133c (batas 0,8%). Deret = rata-rata tiga anggota (bobot 1/3, trade sama digabung). Klaim: WF 2015+ normal & stres + P_rasio vs juara
(dan stres vs juara stres). Tidak ada varian lain."""
import sys, os, itertools, importlib.util as iu
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen", f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S
s = iu.spec_from_file_location("c", os.path.join(REPO, "riset/xau/eksperimen/push_2026_12_18_c.py"))
C = iu.module_from_spec(s); s.loader.exec_module(C)
yr, terapkan, KUNCI, mon, gabung1, STRES, MMAX = C.yr, C.terapkan, C.KUNCI, C.mon, C.gabung1, C.STRES, C.MMAX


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
    kn = {(b, g): terapkan(tr, *g) for b, tr in basis.items() for g in KUNCI}
    ks = {(b, g): terapkan(tr, *g, s=STRES) for b, tr in basis.items() for g in KUNCI}
    mn = {k: mon(v) for k, v in kn.items()}; ms = {k: mon(v) for k, v in ks.items()}
    nilai = lambda tr: inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                   f"runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15 = int(inti.ts("2015-01-01")); j15 = pj([x for x in j if x["t0"] >= a15])
    j15s = pj([dict(x, r=x["r"] - STRES) for x in j if x["t0"] >= a15])
    ann, ass, per = [], [], {}
    for N in (6, 8, 10):
        wn, ws = [], []
        for Y in range(2015, 2027):
            best = None
            for kk, tr in ks.items():
                sn = inti.nilai(tr, 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)
                if sn is None: continue
                k = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
                if best is None or k < best[0]: best = (k, kk)
            kk = best[1]
            m = min(MMAX, 15.0 / max(inti.nilai(ms[kk], 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)["dd"], 1e-6))
            wn += [dict(x, r=x["r"] * m, w=x["w"] * m) for x in mn[kk] if yr(x["t0"]) == Y]
            ws += [dict(x, r=x["r"] * m, w=x["w"] * m) for x in ms[kk] if yr(x["t0"]) == Y]
        per[N] = (wn, ws)
        ann += [dict(x, r=x["r"] / 3, w=x["w"] / 3) for x in wn]; ass += [dict(x, r=x["r"] / 3, w=x["w"] / 3) for x in ws]
        print(f"anggota N{N} | normal", f(nilai(wn)), f"| P {S.banding(j15, pj(wn), a15, sims=3000)['P_rasio_lebih_baik']:.3f}", flush=True)
    an, as_ = gabung1(ann), gabung1(ass)
    sa, sb = nilai(an), nilai(as_)
    P = S.banding(j15, pj(an), a15, sims=3000); Ps = S.banding(j15s, pj(as_), a15, sims=3000)["P_rasio_lebih_baik"]
    print("#138 ensemble 6/8/10 | normal", f(sa), f"| P {P['P_rasio_lebih_baik']:.3f} rasio {P['juara']['rasio']} vs {P['penantang']['rasio']}")
    print("    thn", {k: round(float(v), 1) for k, v in sa["thn"].items()})
    print("    STRES", f(sb), f"| P stres vs juara stres {Ps:.3f}")
    print("    stres thn", {k: round(float(v), 1) for k, v in sb["thn"].items()})


if __name__ == "__main__":
    main()
