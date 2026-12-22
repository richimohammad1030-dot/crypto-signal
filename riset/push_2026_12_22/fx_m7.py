import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_m6 as M6, fx_m4_nilai as V, fx_m2 as M
def satu(P, D=15, j=None, am=.5, nm=150): return M.wf(P, D, j, am, dasar=2003, kunci="r", nmaks=nm)
def dataran(P):
    ok = 0
    for D, j, am, nm in [(*q, 150) for q in itertools.product((12, 15, 18), (None, 6), (.3, .5))] + [(15, None, .5, 100), (15, None, .5, 200)]:
        t, _ = satu(P, D, j, am, nm); o, o9 = M.nilai(t, 2015), M.nilai(t, 2019); ok += o[0]["n_lolos"] == 7 and nm == 150; g = lambda o: [a for a, v in o[0]["lolos"].items() if not v]
        print("dataran", D, j, am, nm, f"2015-26 {o[0]['n_lolos']}/7 {g(o)} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus { {y: float(o[0]['thn'][y]) for y in o[0]['minus']} } | 2019-26 {o9[0]['n_lolos']}/7 {g(o9)} {o9[0]['persen']:+.1f}% DD {o9[0]['dd']:.1f} | stres {o[1]['persen']:+.1f}%")
    print("dataran lolos", ok, "/12")
if __name__ == "__main__": P = M6.kolam(); V.lapor(P, amb=.5, kunci="r", nmaks=150); dataran(P)
