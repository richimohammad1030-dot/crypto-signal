"""KANDIDAT #133c untuk bayangan harian (uji maju sejak 22 Des 2026, ATURAN B.4). Aturan persis push_2026_12_18_c.py, dihitung otomatis:
tiap tahun uji Y kombinasi (basis x kunci-ytd) dipilih HANYA dari riwayat stres [Y-8, Y), + monitor T2 #131, + risiko ex-ante
m = min(1,6; 15% / DD latih stres) x 0,5%. Keluaran: trade dengan R = r bersih berskala risiko dasar 0,5% (r0 besar -> biaya tidak
dihitung dua kali), w=1. Hanya tahun >= `mulai_thn` yang dihitung (hemat waktu)."""
import os, sys, itertools, importlib.util as iu
HERE = os.path.dirname(os.path.abspath(__file__)); RISET = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [RISET, os.path.join(RISET, "massal"), HERE, os.path.join(RISET, "xau", "massal")]


def trades(D, A, F, mulai_thn, info=None):
    import inti
    def mod(n, f): s = iu.spec_from_file_location(n, os.path.join(HERE, f)); m = iu.module_from_spec(s); s.loader.exec_module(m); return m
    C = mod("c133", "push_2026_12_18_c.py"); W = mod("w133", "edge_baru_wf_2026-12-03d.py")
    yr, terapkan, KUNCI, mon, skala, STRES, N, MMAX, T = C.yr, C.terapkan, C.KUNCI, C.mon, C.skala, C.STRES, 8, C.MMAX, 15.0
    E, MD = W.LP.Eng(D, A, F), W.E2.Modul2(D, A)
    idt = MD.jalan([v for v in W.E2.SEMUA if W.E2.nama(v) == "ID"][0]); basis = {}
    for rez, mo in itertools.product(((1, 1), (1, 0)), (None, 0.5, 1.0)):
        basis[f"rez{rez} ID{mo}"] = [dict(t0=x["t0"], t1=x["t1"], r=x["r"], w=x["w"], strat=x.get("strat")) for x in W.gabung(E, [(idt, mo)] if mo else [], rez, None)]
    kn = {(b, g): terapkan(tr, *g) for b, tr in basis.items() for g in KUNCI}
    ks = {(b, g): terapkan(tr, *g, s=STRES) for b, tr in basis.items() for g in KUNCI}
    wn, mY = [], {}
    for Y in range(mulai_thn - 2, yr(D[0][-1]) + 1):          # 2 tahun sebelumnya hanya untuk riwayat monitor 365 hari
        best = None
        for kk, tr in ks.items():
            sn = inti.nilai(tr, 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)
            if sn is None: continue
            k = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
            if best is None or k < best[0]: best = (k, kk)
        kk = best[1]; dd = inti.nilai(mon(ks[kk]), 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)["dd"]
        mY[Y] = min(MMAX, T / max(dd, 1e-6)); wn += [x for x in kn[kk] if yr(x["t0"]) == Y]
        if info is not None: info[Y] = (kk, round(0.5 * mY[Y], 2))
    return [dict(t0=x["t0"], t1=x["t1"], R=x["r"], r0=1e12, w=1.0, strat=x.get("strat"), d=0) for x in skala(mon(wn), mY) if yr(x["t0"]) >= mulai_thn and x["w"] > 0]


if __name__ == "__main__":                                    # cek: 2025-26 harus sama dengan deret push riset (EXT/x133c.pkl)
    import pickle, xau as B
    M = B.Mesin(*B.muat(None)); inf = {}; t = trades(M.D, M.A, M.F, 2025, inf); import inti
    a = [x for x in pickle.load(open(sys.argv[1], "rb"))["a"] if inti.tahun(x["t0"]) >= 2025 and x["w"] > 0]
    print(inf, len(t), len(a), round(sum(x["R"] for x in t), 3), round(sum(x["r"] for x in a), 3))
