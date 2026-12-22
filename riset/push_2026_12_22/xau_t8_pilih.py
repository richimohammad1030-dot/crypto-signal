"""Pilih 5 konfigurasi XAU-T8 (aturan beku: 8 thn, 5 teratas, DD 16, gab, duka, tanpa DI, batas 1,0%) untuk 2026 & 2027. BATAS=1.0. EXT/x4_bahan.pkl menentukan data."""
import os, sys, json, numpy as np
os.environ["BATAS"] = "1.0"; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import xau_x5 as Z
def pilih(Y, n=0, KE=5, TDD=16):
    S = np.zeros((len(Z.C), 4, 9)); N = (8, 10)[n]
    for i, c in enumerate(Z.C):
        for a, (s, st) in enumerate(Z.SS): A = Z.BH[(s, c[0], c[1])]; S[i, a] = Z.Q.stat(A["t0"], A["t1"], Z.W[(i, a)].astype(float), A["y1"], Z.X.TS(Y - N), Z.X.TS(Y), .5, A["ot"])
    ok = np.array([c[1][1] == 0 for c in Z.C]); m = np.minimum(Z.MX, TDD / np.maximum(S[:, 1, 4], 1e-6)); mm = m[:, None]; q = S
    lol = ((q[:, :, 7] == 0).astype(int) + (q[:, :, 1] > 1.1) + (q[:, :, 2] >= .4) + (q[:, :, 3] * mm >= 10) + (q[:, :, 4] * mm <= 20) + (q[:, :, 5] <= 10) + (q[:, :, 6] >= 3)).sum(1)
    o = np.lexsort((-(q[:, :, 3] / np.maximum(q[:, :, 4], 1e-6)).min(1), q[:, :, 7].sum(1), -lol)); return [dict(basis=Z.C[i][0], tx=Z.C[i][1][0], jeda=Z.C[i][2], kunci=list(Z.C[i][3]), m=float(m[i])) for i in o if ok[i]][:KE]
if __name__ == "__main__": print(json.dumps({str(Y): pilih(Y) for Y in (2026, 2027)}, indent=1))
