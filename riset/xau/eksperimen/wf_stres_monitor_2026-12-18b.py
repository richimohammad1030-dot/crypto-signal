"""#130 + #131 (18 Des 2026 pagi, sesi direktur). Lanjutan #129 (ytd_modul2_wf_2026-12-18.py).
Pra-registrasi (ditetapkan sebelum dijalankan):
 #130 SELEKSI TAHAN-STRES: 216 kombinasi sama dengan #129, tetapi riwayat seleksi WF dinilai SETELAH biaya stres
      -0,03 R/trade (kombinasi yang tetap lolos target walau biaya naik). Kriteria sama: (-n_lolos, n_minus, -rasio).
      Jendela utama = bergulir 8 thn; 6/10 thn hanya uji kepekaan. Hasil dilaporkan di biaya normal DAN stres.
 #131 MONITOR EDGE T2: di atas deret WF, sebelum tiap entri hitung PF trade yang sudah tutup 365 hari terakhir
      (r sebelum monitor); bila >=10 trade dan PF < 1 -> risiko trade itu x0,5. Tidak ada parameter lain.
Klaim hanya dari WF disambung 2015+, stres, dan P_rasio vs juara."""
import sys, os, datetime as dt, itertools, importlib.util as iu
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen", f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S
s = iu.spec_from_file_location("y", os.path.join(REPO, "riset/xau/eksperimen/ytd_modul2_wf_2026-12-18.py"))
Y9 = iu.module_from_spec(s); s.loader.exec_module(Y9)
yr, terapkan, KUNCI = Y9.yr, Y9.terapkan, Y9.KUNCI
STRES = 0.03


def monitor(tr, hari=365, nmin=10, f=0.5):
    tr = sorted(tr, key=lambda x: x["t0"]); out = []
    for x in tr:
        tut = [y["r"] for y in tr if x["t0"] - hari * 86400 <= y["t1"] <= x["t0"]]
        pos = sum(r for r in tut if r > 0); neg = -sum(r for r in tut if r < 0)
        k = f if len(tut) >= nmin and (neg > 0 and pos / neg < 1) else 1.0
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
    kn = {(b, g): terapkan(tr, *g) for b, tr in basis.items() for g in KUNCI}
    ks = {(b, g): terapkan(tr, *g, s=STRES) for b, tr in basis.items() for g in KUNCI}
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15 = int(inti.ts("2015-01-01")); j15 = pj([x for x in j if x["t0"] >= a15])
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                   f"runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")
    nilai = lambda tr: inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
    for n in (8, 6, 10):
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
            for Y, (b, g) in pil: print("  ", Y, b, g)
        for lab, a, b_ in (("#130", wn, ws), ("#130+#131", monitor(wn), monitor(ws))):
            sa, sb = nilai(a), nilai(b_)
            P = S.banding(j15, pj(a), a15, sims=3000)["P_rasio_lebih_baik"]
            print(f"{lab} bergulir {n} | normal", f(sa), f"| P {P:.3f}")
            print("    thn", {k: round(v, 1) for k, v in sa["thn"].items()})
            print("    STRES", f(sb)); print("    stres thn", {k: round(v, 1) for k, v in sb["thn"].items()})
            if lab != "#130": print("    trade dipotong monitor:", sum(1 for x in a if x["_m"] < 1), "/", len(a))


if __name__ == "__main__":
    main()
