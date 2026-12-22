import os, sys, pickle, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fx_m4_nilai as V, fx_m2 as M, bongkar as K
def kolam(): return {k: v for k, v in pickle.load(open(K.EXT + "/kolam4.pkl", "rb")).items() if k not in ("S", "SI")}
if __name__ == "__main__":
    P = kolam(); V.lapor(P, amb=.5, kunci="r"); ok = 0
    for D, j, am in itertools.product((12, 15, 18), (None, 6), (.3, .5)):
        t, _ = M.wf(P, D, j, am, dasar=2003, kunci="r"); o, o9 = M.nilai(t, 2015), M.nilai(t, 2019); ok += o[0]["n_lolos"] == 7; g = lambda o: [a for a, v in o[0]["lolos"].items() if not v]
        print("dataran", D, j, am, f"2015-26 {o[0]['n_lolos']}/7 {g(o)} {o[0]['persen']:+.1f}% DD {o[0]['dd']:.1f} run {o[0]['beruntun']} minus { {y: o[0]['thn'][y] for y in o[0]['minus']} } | 2019-26 {o9[0]['n_lolos']}/7 {g(o9)} {o9[0]['persen']:+.1f}% DD {o9[0]['dd']:.1f} | stres {o[1]['persen']:+.1f}%")
    print("dataran lolos", ok, "/12")
