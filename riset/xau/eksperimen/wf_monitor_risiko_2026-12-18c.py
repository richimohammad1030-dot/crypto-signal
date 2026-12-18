"""#132 (18 Des 2026 siang, sesi direktur). Lanjutan #130/#131 (wf_stres_monitor_2026-12-18b.py).
Masalah: #131 memasang monitor edge T2 SETELAH seleksi WF, sehingga T5 turun (9,9%). Di sini monitor menjadi bagian dari
setiap kombinasi, dan WF sendiri yang memilih besar potongan dan risiko dasar (ATURAN_BERSAMA: risiko XAU boleh naik bila versi
ber-monitor lolos WF + P_rasio dan DD <= 20%).
Pra-registrasi (ditetapkan sebelum dijalankan):
  basis 6 (sama #129) x kunci-ytd 48 = R0 {0,5 0,75 1,0 1,25}% x L {2 3 4 6}% x wlo {0 0,25 0,5}
  x monitor T2 WAJIB {x0,5, x0,75} (PF trade tutup 365 hari < 1, min 10 trade, dihitung dari r kombinasi itu sendiri) = 576 kombinasi
  seleksi WF per tahun uji 2015-2026 di riwayat STRES -0,03 R/trade (aturan #130), kriteria (-n_lolos, n_minus, -rasio)
  jendela utama bergulir 8 thn; 10 thn = kepekaan. Klaim dari deret WF 2015+ normal DAN stres + P_rasio vs juara."""
import sys, os, bisect, itertools, importlib.util as iu
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen", f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S
s = iu.spec_from_file_location("y", os.path.join(REPO, "riset/xau/eksperimen/ytd_modul2_wf_2026-12-18.py"))
Y9 = iu.module_from_spec(s); s.loader.exec_module(Y9)
yr, terapkan = Y9.yr, Y9.terapkan
KUNCI = list(itertools.product((0.5, 0.75, 1.0, 1.25), (2, 3, 4, 6), (0.0, 0.25, 0.5)))
MON = (0.5, 0.75)
STRES = 0.03


def monitor(tr, f, hari=365, nmin=10):
    tr = sorted(tr, key=lambda x: x["t0"]); tt = sorted(tr, key=lambda x: x["t1"])
    t1s = [x["t1"] for x in tt]; P = [0.0]; N = [0.0]
    for x in tt: P.append(P[-1] + max(x["r"], 0)); N.append(N[-1] + max(-x["r"], 0))
    out = []
    for x in tr:
        lo = bisect.bisect_left(t1s, x["t0"] - hari * 86400); hi = bisect.bisect_right(t1s, x["t0"])
        pos, neg = P[hi] - P[lo], N[hi] - N[lo]
        k = f if hi - lo >= nmin and neg > 0 and pos / neg < 1 else 1.0
        out.append(dict(x, r=x["r"] * k, w=x["w"] * k, _m=k))
    return out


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
    kn, ks = {}, {}
    for b, tr in basis.items():
        for g in KUNCI:
            a, c = terapkan(tr, *g), terapkan(tr, *g, s=STRES)
            for m in MON: kn[(b, g, m)] = monitor(a, m); ks[(b, g, m)] = monitor(c, m)
    print("kombinasi", len(kn))
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15 = int(inti.ts("2015-01-01")); j15 = pj([x for x in j if x["t0"] >= a15])
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                   f"runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")
    nilai = lambda tr: inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
    for n in (8, 10):
        wn, ws, pil = [], [], []
        for Y in range(2015, 2027):
            best = None
            for kk, tr in ks.items():
                sn = inti.nilai(tr, 0.5, f"{Y-n}-01-01", f"{Y}-01-01", 3, Y - n)
                if sn is None: continue
                k = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
                if best is None or k < best[0]: best = (k, kk)
            pil.append((Y, best[1]))
            wn += [x for x in kn[best[1]] if yr(x["t0"]) == Y]; ws += [x for x in ks[best[1]] if yr(x["t0"]) == Y]
        if n == 8:
            for Y, kk in pil: print("  ", Y, *kk)
        sa, sb = nilai(wn), nilai(ws)
        P = S.banding(j15, pj(wn), a15, sims=3000)["P_rasio_lebih_baik"]
        print(f"#132 bergulir {n} | normal", f(sa), f"| P {P:.3f} | dipotong monitor {sum(1 for x in wn if x['_m'] < 1)}/{len(wn)}")
        print("    thn", {k: round(float(v), 1) for k, v in sa["thn"].items()})
        print("    STRES", f(sb)); print("    stres thn", {k: round(float(v), 1) for k, v in sb["thn"].items()})


if __name__ == "__main__":
    main()
