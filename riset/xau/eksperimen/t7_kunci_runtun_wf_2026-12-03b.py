"""#109b WALK-FORWARD kunci-saat-runtun TAHAN BIAYA (+ opsi monitor edge per strategi, TANPA bobot KOMBO) di atas LIVE v2 + revenge.
Latar: WF pertama (t1t7_wf_2026-12-03b.py, 988 varian) gagal (P_rasio 0,08; bobot KOMBO 2x & monitor = overfit 2005-17) dan kunci
k=0,15 kotor hanya bersih ±+0,04R (r0 kecil 2007) -> runtun kembali 15 saat stres -0,03. PRA-REGISTRASI (sebelum WF ini):
GRID (17 x 19 = 323 varian) x risiko {0,5 0,65 0,8}:
  kunci saat runtun, k BERSIH (N, b, k): None | N {4,5,6,8} x b {0,5 0,75} x k_bersih {0,1 0,2}
  monitor per strategi: sama dengan t1t7_wf (None | {180,270,365} x {0,9 1,0 1,1} x {0 0,5}); bobot KOMBO tetap 1,0.
Skor, jendela, penilaian, signifikansi & stres = t1t7_wf_2026-12-03b.py.
Opsi --tanpa-monitor (pra-registrasi kedua, ditulis setelah run pertama gagal karena monitor overfit, SEBELUM melihat hasilnya):
  grid hanya kunci saat runtun (17 varian) = uji murni lapisan T7.
Pemakaian: python riset/xau/eksperimen/t7_kunci_runtun_wf_2026-12-03b.py [--tanpa-monitor] [out.json]"""
import itertools, os, sys
import importlib.util as iu
HERE = os.path.dirname(os.path.abspath(__file__))
_s = iu.spec_from_file_location("t1t7_wf", os.path.join(HERE, "t1t7_wf_2026-12-03b.py")); W = iu.module_from_spec(_s); _s.loader.exec_module(W)

KUN2 = [None] + [(n, b, k) for n in (4, 5, 6, 8) for b in (0.5, 0.75) for k in (0.1, 0.2)]
W.GRID = list(itertools.product(W.MON, KUN2, (1.0,)))
W.JUARA = (None, None, 1.0)


def jalan(E, g):
    mon, kun, wk = g
    return E.jalan(mon, *(kun if kun else (None, 0.5, 0.1)), wk=wk, k_bersih=True)


W.jalan = jalan

if __name__ == "__main__":
    arg = [a for a in sys.argv[1:] if a != "--tanpa-monitor"]
    if "--tanpa-monitor" in sys.argv: W.GRID = list(itertools.product([None], KUN2, (1.0,)))
    W.utama(arg[0] if arg else None)
