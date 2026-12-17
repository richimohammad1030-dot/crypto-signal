"""#129 (18 Des 2026, sesi direktur): KUNCI LABA TAHUNAN (#128) DI ATAS BASIS PILIHAN WF (modul kedua #112).
Pra-registrasi (ditetapkan sebelum dijalankan):
  basis 6 = rezim {(1,1) tetap, (1,0) K6 rezim mati} x modul kedua {tanpa, ID w0,5, ID w1,0} (edge_baru_wf_2026-12-03d.gabung, tanpa kunci)
  kunci-ytd 36 = R0 {0,5 0,75 1,0} x L {2 3 4 6}% x wlo {0 0,25 0,5}  -> 216 kombinasi
  WF per tahun uji 2015-2026, kriteria pilih = target lolos dulu, lalu jumlah tahun minus, lalu rasio (kriteria WF-2 #128)
  jendela A = anchored 2005..Y-1 ; jendela B = bergulir 8 tahun (Y-8..Y-1)
Klaim hanya dari WF disambung 2015+ (+ stres -0,03 R/trade dan P_rasio vs juara)."""
import sys, os, heapq, datetime as dt, itertools
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen", f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S, importlib.util as iu

yr = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).year
KUNCI = list(itertools.product((0.5, 0.75, 1.0), (2, 3, 4, 6), (0.0, 0.25, 0.5)))


def terapkan(j, R0, L, wlo, s=0.0):
    out, tunda, ytd = [], [], {}
    for x in sorted(j, key=lambda x: x["t0"]):
        while tunda and tunda[0][0] <= x["t0"]:
            t1, p = heapq.heappop(tunda); ytd[yr(t1)] = ytd.get(yr(t1), 0.0) + p
        w = 1.0 if ytd.get(yr(x["t0"]), 0.0) < L else wlo
        if w <= 0: continue
        k = R0 * w / 0.5; r = (x["r"] - s) * k
        out.append(dict(t0=x["t0"], t1=x["t1"], r=r, w=x.get("w", 1.0) * k, strat=x.get("strat"), ip=None))
        heapq.heappush(tunda, (x["t1"], r * 0.5))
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
    kombo = {(b, g): terapkan(tr, *g) for b, tr in basis.items() for g in KUNCI}
    stres = {}
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15 = int(inti.ts("2015-01-01")); j15 = pj([x for x in j if x["t0"] >= a15])
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                   f"runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")
    print("JUARA 2015+ |", f(inti.nilai(j, 0.5, "2015-01-01", None, 3, 2015)))
    for b, tr in basis.items():
        print("basis", b, "2015+ |", f(inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)))
    jendela = [("A anchored", lambda Y: 2005), ("B bergulir 8 thn", lambda Y: Y - 8)]
    if len(sys.argv) > 1:  # uji kepekaan panjang jendela bergulir (BUKAN seleksi): python3 ... 6 10
        jendela = [(f"B{n} bergulir {n} thn", (lambda n: lambda Y: Y - n)(int(n))) for n in sys.argv[1:]]
    for nama, mulai in jendela:
        wf, wfs = [], []
        for Y in range(2015, 2027):
            best = None
            for kk, tr in kombo.items():
                sn = inti.nilai(tr, 0.5, f"{mulai(Y)}-01-01", f"{Y}-01-01", 3, mulai(Y))
                if sn is None: continue
                k = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
                if best is None or k < best[0]: best = (k, kk)
            b, g = best[1]
            uji = [x for x in kombo[best[1]] if yr(x["t0"]) == Y]; wf += uji
            if (b, g) not in stres: stres[(b, g)] = terapkan(basis[b], *g, s=0.03)
            wfs += [x for x in stres[(b, g)] if yr(x["t0"]) == Y]
            if len(sys.argv) == 1: print(nama, Y, "pilih", b, g, "thn %+.1f%%" % (sum(x["r"] for x in uji) * 0.5))
        sw = inti.nilai(wf, 0.5, "2015-01-01", None, 3, 2015); ss = inti.nilai(wfs, 0.5, "2015-01-01", None, 3, 2015)
        P = S.banding(j15, pj(wf), a15, sims=3000)["P_rasio_lebih_baik"]
        print(f"WF {nama} 2015+ |", f(sw), "| stres minus", ss["minus"], f"{ss['persen']:+.1f}%", f"| P_rasio {P:.3f}")
        print("   thn", sw["thn"]); print("   stres thn", ss["thn"])


if __name__ == "__main__":
    main()
