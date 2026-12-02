"""Sesi 3 Des 2026 · ATURAN J: optimasi REVENGE v2 (keluarga X017, 53 varian + live) dengan WF berlabuh + P_rasio + stres.
Pemakaian: python uji_1203c.py <data_dir>"""
import sys, os
import numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset", "xau", "massal"), os.path.dirname(os.path.abspath(__file__)), os.path.join(REPO, "riset")]
import xau as B, inti, signifikansi as sg, keluarga_usulan as K
M = B.Mesin(*B.muat(sys.argv[1])); _, V2I = B.juara(M); yr = inti.tahun
S = {"live (sl4 tp3 jam7 w1)": V2I}; S.update(dict(K.X017_revenge_v2(M)))
WIN = [(Y, Y + 1, Y + 2) for Y in range(2010, 2025, 2)]
def pt(tr, y0, y1):
    th = {y: 0.0 for y in range(y0, y1 + 1)}
    for x in tr:
        y = yr(x["t1"])
        if y0 <= y <= y1: th[y] += x["r"]
    return th
def skor(tr, y1): v = np.array(list(pt(tr, 2005, y1).values())); return (-(v < 0).sum(), round(v.mean(), 6))
def ringkas(nm, tr):
    v = np.array(list(pt(tr, 2011, 2026).values())); s = sorted([x for x in tr if yr(x["t1"]) >= 2011], key=lambda x: x["t1"])
    c = np.cumsum([x["r"] for x in s]); dd = (np.maximum.accumulate(np.concatenate([[0], c]))[1:] - c).max()
    jl = [(int(x["t1"]), x["r"]) for x in V2I]; gl = [(int(x["t1"]), x["r"]) for x in tr]
    P = sg.banding(jl, gl, int(inti.ts("2011-01-01")), int(inti.ts("2027-01-01")))["P_rasio_lebih_baik"]
    Ps = sg.banding(jl, gl, int(inti.ts("2025-02-01")), int(inti.ts("2027-01-01")))["P_rasio_lebih_baik"]
    so = inti.nilai([dict(x, r=x["r"] - 0.03 * x["w"]) for x in tr], 0.5, "2022-01-01", None); a5 = inti.nilai(tr, 0.5, "2005-01-01", None)
    rv = [x["r"] for x in tr if x["strat"] == "REV"]
    print(f"{nm:<28} R/thn {v.mean():+5.1f} · minus {(v < 0).sum()}/16 · terburuk {v.min():+.0f} · DD {dd:.0f}R · P {P:.2f} · 2025+ P {Ps:.2f} · "
          f"stres OOS PF {so['pf']:.2f} · 05-26 minus {len(a5['minus'])}/22 DD {a5['dd']:.1f}% runtun {a5['beruntun']} · REV n {len(rv)} {np.mean(rv):+.3f}R/tr")
ringkas("live", V2I)
for _, k in sorted(((skor(tr, 2021), k) for k, tr in S.items()), reverse=True)[:5]: ringkas(k, S[k])
sel, pil = [], []
for Y, a, b in WIN:
    best = max((skor(tr, Y), k) for k, tr in S.items()); pil.append(f"{Y}:{best[1]}"); sel += [x for x in S[best[1]] if a <= yr(x["t1"]) <= b]
ringkas("WF X017", sel); print("  pilihan:", pil)
