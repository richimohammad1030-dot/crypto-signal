"""#133 (18 Des 2026 sore, sesi PUSH). Lanjutan #130/#131 (wf_stres_monitor_2026-12-18b.py).
Pra-registrasi (ditetapkan SEBELUM dijalankan; tidak disetel pada hasil uji):
 A) #130 + monitor T2 #131 (PF trade tutup 365 hari < 1, >= 10 trade -> risiko x0,5) + RISIKO EX-ANTE per tahun uji Y:
    m_Y = TARGET_DD / DD_latih, DD_latih = DD % (risiko dasar 0,5%) dari deret STRES kombinasi terpilih + monitor pada
    jendela latih [Y-8, Y). Batas m <= 2,0 (risiko maks 1,0%). TARGET_DD utama = 15% (kepekaan 12,5% / 17,5% hanya dilaporkan).
    Risiko dasar yang dipakai tahun Y = 0,5% x m_Y. Ambang kunci-ytd ikut berskala (seluruh sistem x m).
 B) ide P_rasio: ENSEMBLE top-3 kombinasi WF (bobot 1/3 masing-masing; peringkat = kriteria #130 di riwayat stres)
    + monitor + risiko ex-ante sama (target 15%). Alasan: diversifikasi parameter kunci mengurangi DD tanpa memilih ulang.
 Jendela utama bergulir 8 thn. Klaim hanya dari deret WF 2015+ (normal DAN stres -0,03 R/trade) + P_rasio vs juara
 (2015+ dan jendela Feb 2025 - Nov 2026 Dukascopy sebagai proksi Setra)."""
import sys, os, itertools, importlib.util as iu
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen", f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S
s = iu.spec_from_file_location("y", os.path.join(REPO, "riset/xau/eksperimen/ytd_modul2_wf_2026-12-18.py"))
Y9 = iu.module_from_spec(s); s.loader.exec_module(Y9)
s = iu.spec_from_file_location("m", os.path.join(REPO, "riset/xau/eksperimen/wf_monitor_risiko_2026-12-18c.py"))
MC = iu.module_from_spec(s); s.loader.exec_module(MC)
yr, terapkan, KUNCI = Y9.yr, Y9.terapkan, Y9.KUNCI
STRES, N, MMAX = 0.03, 8, 2.0
mon = lambda tr: MC.monitor(tr, 0.5)  # versi cepat (bisect) dari #131, identik secara logika


def skala(tr, mY):
    return [dict(x, r=x["r"] * mY[yr(x["t0"])], w=x["w"] * mY[yr(x["t0"])]) for x in tr]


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
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15, a25 = int(inti.ts("2015-01-01")), int(inti.ts("2025-02-01"))
    j15 = pj([x for x in j if x["t0"] >= a15])
    nilai = lambda tr: inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                   f"runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")

    # peringkat WF per tahun (riwayat stres, kriteria #130)
    rank = {}
    for Y in range(2015, 2027):
        L = []
        for kk, tr in ks.items():
            sn = inti.nilai(tr, 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)
            if sn is None: continue
            L.append(((-sn["n_lolos"], len(sn["minus"]), -sn["rasio"]), kk))
        rank[Y] = [kk for _, kk in sorted(L)]

    def susun(K):
        """deret WF normal & stres dari top-K kombinasi (bobot 1/K), plus seri latih stres per tahun (untuk m_Y)."""
        wn, ws, latih = [], [], {}
        for Y in range(2015, 2027):
            top = rank[Y][:K]
            for kk in top:
                wn += [dict(x, r=x["r"] / K, w=x["w"] / K) for x in kn[kk] if yr(x["t0"]) == Y]
                ws += [dict(x, r=x["r"] / K, w=x["w"] / K) for x in ks[kk] if yr(x["t0"]) == Y]
            lt = [dict(x, r=x["r"] / K, w=x["w"] / K) for kk in top for x in ks[kk]]
            st = inti.nilai(mon(lt), 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)
            latih[Y] = st["dd"]
        return wn, ws, latih

    def lapor(lab, a, b_):
        sa, sb = nilai(a), nilai(b_)
        P = S.banding(j15, pj(a), a15, sims=3000)
        P25 = S.banding(pj(j), pj(a), a25, sims=3000)
        Ps = S.banding(j15, pj(b_), a15, sims=3000)["P_rasio_lebih_baik"]
        print(f"{lab} | normal", f(sa), f"| P_rasio {P['P_rasio_lebih_baik']:.3f} P_R {P['P_R_lebih_baik']:.3f} "
              f"(juara rasio {P['juara']['rasio']} vs {P['penantang']['rasio']}) | P_rasio Feb25+ {P25['P_rasio_lebih_baik']:.3f} "
              f"(juara R/thn {P25['juara']['R_thn']} DD {P25['juara']['DD']} vs {P25['penantang']['R_thn']} DD {P25['penantang']['DD']})")
        print("    thn", {k: round(float(v), 1) for k, v in sa["thn"].items()})
        print("    STRES", f(sb), f"| P_rasio stres {Ps:.3f}")
        print("    stres thn", {k: round(float(v), 1) for k, v in sb["thn"].items()}, flush=True)

    for K, lab in ((1, "A #130"), (3, "B ensemble top-3")):
        wn, ws, latih = susun(K)
        mn, ms = mon(wn), mon(ws)
        print(f"== {lab}: DD latih stres+monitor per thn", {Y: round(v, 1) for Y, v in latih.items()})
        if K == 1:
            for Y in range(2015, 2027): print("   ", Y, rank[Y][0])
        lapor(f"{lab} +mon @0,5 tetap", mn, ms)
        for T in ((15.0, 12.5, 17.5) if K == 1 else (15.0,)):
            mY = {Y: min(MMAX, T / max(latih[Y], 1e-6)) for Y in latih}
            print(f"  target DD {T}%: risiko/thn", {Y: round(0.5 * v, 2) for Y, v in mY.items()})
            lapor(f"{lab} +mon +risiko ex-ante T{T}", skala(mn, mY), skala(ms, mY))
    print("SELESAI")


if __name__ == "__main__":
    main()
