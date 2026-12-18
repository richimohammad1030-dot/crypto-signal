"""#134 putaran 2 (pradaftar: push_2026_12_18_p2_pradaftar.md): basis #133c + modul PDR w{0,0.5} dipilih WF (A) / dipaksa (B).
#133c = #133b dengan batas risiko 0,8% (ATURAN F.8: risiko XAU s.d. ±0,8% disetujui di muka). Hanya varian A target 15%.
#133b (18 Des 2026 sore, sesi PUSH) = push_2026_12_18_a.py + perbaikan: ensemble digabung per trade (runtun/mgg sah),
 juara STRES untuk P stres, kepekaan jendela 10 thn, cek T9 harfiah (OOS WF vs latih). Lanjutan #130/#131 (wf_stres_monitor_2026-12-18b.py).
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
STRES, N, MMAX = 0.03, 8, 1.6
mon = lambda tr: MC.monitor(tr, 0.5)  # versi cepat (bisect) dari #131, identik secara logika


def gabung1(tr):
    """trade sama (t0, t1, strat) dari beberapa kombinasi -> satu trade, r & w dijumlah (ukuran pecahan)."""
    g = {}
    for x in tr:
        k = (x["t0"], x["t1"], x.get("strat"))
        if k in g: g[k] = dict(g[k], r=g[k]["r"] + x["r"], w=g[k]["w"] + x["w"])
        else: g[k] = dict(x)
    return sorted(g.values(), key=lambda x: x["t0"])


def skala(tr, mY):
    return [dict(x, r=x["r"] * mY[yr(x["t0"])], w=x["w"] * mY[yr(x["t0"])]) for x in tr]


def main():
    M = B.Mesin(*B.muat(None)); j = B.ke_inti(M.trades())
    s = iu.spec_from_file_location("w", os.path.join(REPO, "riset/xau/eksperimen/edge_baru_wf_2026-12-03d.py"))
    W = iu.module_from_spec(s); s.loader.exec_module(W)
    E, MD = W.LP.Eng(M.D, M.A, M.F), W.E2.Modul2(M.D, M.A)
    idt = MD.jalan([v for v in W.E2.SEMUA if W.E2.nama(v) == "ID"][0])
    pdr = MD.jalan(W.E2.PDR)
    basis = {}
    for rez, mo, pw in itertools.product(((1, 1), (1, 0)), (None, 0.5, 1.0), (None, 0.5)):
        ek = ([(pdr, pw)] if pw else []) + ([(idt, mo)] if mo else [])
        tr = W.gabung(E, ek, rez, None)
        basis[f"rez{rez} ID{mo} PDR{pw}"] = [dict(t0=x["t0"], t1=x["t1"], r=x["r"], w=x["w"], strat=x.get("strat")) for x in tr]
    print("basis", len(basis), "kombinasi", len(basis) * len(KUNCI), flush=True)
    a07 = int(inti.ts("2006-01-01"))  # monitor 365 h butuh 1 thn sebelum 2007
    sl = lambda L: [dict(t0=x["t0"], t1=x["t1"], r=x["r"], w=x["w"], strat=x.get("strat")) for x in L if x["t0"] >= a07]
    class Lazy(dict):  # hemat memori: kn hanya dihitung untuk kombinasi yang dipakai
        def __missing__(self, kk):
            v = self[kk] = sl(terapkan(basis[kk[0]], *kk[1])); return v
    kn = Lazy()
    ks = {(b, g): sl(terapkan(tr, *g, s=STRES)) for b, tr in basis.items() for g in KUNCI}
    print("ks siap", flush=True)
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15, a25 = int(inti.ts("2015-01-01")), int(inti.ts("2025-02-01"))
    j15 = pj([x for x in j if x["t0"] >= a15])
    js = [dict(x, r=x["r"] - STRES) for x in j]; j15s = pj([x for x in js if x["t0"] >= a15])
    sj = inti.nilai(j, 0.5, "2015-01-01", None, 3, 2015); sjs = inti.nilai(js, 0.5, "2015-01-01", None, 3, 2015)
    nilai = lambda tr: inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                   f"runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")

    # peringkat WF per tahun (riwayat stres, kriteria #130)
    RANK = {}
    for N, sub in ((8, None), ("B", "PDR0.5")):
      rank = RANK[N] = {}
      for Y in range(2015, 2027):
        L = []
        for kk, tr in ks.items():
            if sub and not kk[0].endswith(sub): continue
            sn = inti.nilai(tr, 0.5, f"{Y-8}-01-01", f"{Y}-01-01", 3, Y - 8)
            if sn is None: continue
            L.append(((-sn["n_lolos"], len(sn["minus"]), -sn["rasio"]), kk))
        rank[Y] = [kk for _, kk in sorted(L)]

    def susun(K, NN):
        rank = RANK[NN]; N = 8
        """deret WF normal & stres dari top-K kombinasi (bobot 1/K), plus seri latih stres per tahun (untuk m_Y)."""
        wn, ws, latih = [], [], {}
        for Y in range(2015, 2027):
            top = rank[Y][:K]
            for kk in top:
                wn += [dict(x, r=x["r"] / K, w=x["w"] / K) for x in kn[kk] if yr(x["t0"]) == Y]
                ws += [dict(x, r=x["r"] / K, w=x["w"] / K) for x in ks[kk] if yr(x["t0"]) == Y]
            lt = gabung1([dict(x, r=x["r"] / K, w=x["w"] / K) for kk in top for x in ks[kk]])
            st = inti.nilai(mon(lt), 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)
            latih[Y] = st["dd"]
        return gabung1(wn), gabung1(ws), latih

    def lapor(lab, a, b_):
        sa, sb = nilai(a), nilai(b_)
        P = S.banding(j15, pj(a), a15, sims=3000)
        P25 = S.banding(pj(j), pj(a), a25, sims=3000)
        Ps = S.banding(j15s, pj(b_), a15, sims=3000)["P_rasio_lebih_baik"]
        P25s = S.banding(pj(js), pj(b_), a25, sims=3000)["P_rasio_lebih_baik"]
        print(f"{lab} | normal", f(sa), f"| P_rasio {P['P_rasio_lebih_baik']:.3f} P_R {P['P_R_lebih_baik']:.3f} "
              f"(juara rasio {P['juara']['rasio']} vs {P['penantang']['rasio']}) | P_rasio Feb25+ {P25['P_rasio_lebih_baik']:.3f} "
              f"(juara R/thn {P25['juara']['R_thn']} DD {P25['juara']['DD']} vs {P25['penantang']['R_thn']} DD {P25['penantang']['DD']})")
        print("    thn", {k: round(float(v), 1) for k, v in sa["thn"].items()})
        print("    STRES", f(sb), f"| P_rasio stres vs juara stres {Ps:.3f} | Feb25+ stres {P25s:.3f}")
        print("    stres thn", {k: round(float(v), 1) for k, v in sb["thn"].items()}, flush=True)

    nilai2 = lambda tr: inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
    print("JUARA live v2 2015+ normal", f(sj)); print("JUARA stres", f(sjs))
    for K, N, lab in ((1, 8, "#134 A PDR dipilih WF cap 0,8%"), (1, "B", "#134 B PDR dipaksa cap 0,8%")):
        wn, ws, latih = susun(K, N); rank = RANK[N]
        mn, ms = mon(wn), mon(ws)
        print(f"== {lab}: DD latih stres+monitor per thn", {Y: round(v, 1) for Y, v in latih.items()})
        if True:
            for Y in range(2015, 2027): print("   ", Y, rank[Y][0])
        lapor(f"{lab} +mon @0,5 tetap", mn, ms)
        for T in (15.0,):
            mY = {Y: min(MMAX, T / max(latih[Y], 1e-6)) for Y in latih}
            print(f"  target DD {T}%: risiko/thn", {Y: round(0.5 * v, 2) for Y, v in mY.items()})
            lapor(f"{lab} +mon +risiko ex-ante T{T}", skala(mn, mY), skala(ms, mY))
            if (K, N, T) == (1, 8, 15.0):
                N = 8
                # T9 harfiah: hasil OOS (tahun uji) vs latih (in-sample kombinasi terpilih), dalam R/thn per unit DD latih
                sa = nilai(skala(mn, mY))
                oos = [];  ins = []
                for Y in range(2015, 2027):
                    st = inti.nilai(mon(kn[rank[Y][0]]), 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)
                    ins.append(st["persen"]); oos.append(float(nilai(mn)["thn"].get(Y, 0)))
                print("  T9 harfiah @0,5: %/thn latih (IS) rata", round(sum(ins) / len(ins), 1), "vs OOS WF rata", round(sum(oos) / len(oos), 1),
                      "| rasio OOS/IS", round(sum(oos) / sum(ins), 2))
    print("SELESAI")


if __name__ == "__main__":
    main()
