"""V2b: #133c dihitung ulang (seleksi WF ikut diulang) dengan candle H1 dari sumber LAIN: HistData mulai 2010, Dukascopy hanya 2004-2009
dan setelah 13 Nov 2026 tidak dipakai. Menguji apakah T1-T8 bergantung pada satu penyedia data."""
import os, runpy, sys, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen"]
import xau as B, audit_mesin as m
D, A, F = B.muat(None); z = np.load(os.environ.get("EXT", "/home/claude/ext") + "/m5/XAUUSD.npz"); k = z["t"] // 3600; u, s = np.unique(k, return_index=True); e = np.append(s[1:], len(k))
n = np.add.reduceat(z["n"], s); H = [u * 3600.0, z["o"][s], np.maximum.reduceat(z["h"], s), np.minimum.reduceat(z["l"], s), z["c"][e - 1]]
H = [x[n >= 5] for x in H]                                             # jam nyaris kosong dibuang
c = D[0] < H[0][0]; D2 = [np.concatenate([D[i][c], H[i]]) for i in range(5)]; A2 = np.array(m.atr(list(D2[2]), list(D2[3]), list(D2[4]), B.gb.ATR_N)); F2 = m.fitur(D2, A2)
print("candle", len(D[0]), "->", len(D2[0])); B.muat = lambda d: (D2, A2, F2); os.environ["EXT"] = "/tmp"
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "xau_v133c.py"), run_name="__main__")
