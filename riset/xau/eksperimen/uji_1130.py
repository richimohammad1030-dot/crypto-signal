"""UJI PENUH sesi Senin 30 Nov 2026: keluarga baru (riset/xau/massal/keluarga_usulan.py) di atas LIVE v2 ->
WALK-FORWARD BERLABUH (pilih 2005..Y -> uji Y+1..Y+2, Y = 2010..2024; skor = tahun minus paling sedikit lalu R/thn) + P_rasio vs v2
2011-2026 (signifikansi.banding) + P 2025+ + stres OOS (+0,03R/trade) + T6/T7 2005-2026 untuk varian tetap teratas.
  X012 mitigasi SL #90 (MR lawan tren H1 x ATR rel)    X013 SUMBER EDGE BARU: jam sesi London/fix mengisi hari kosong v2
Pemakaian: python uji_1130.py <data_dir berisi xau.json> X012_mitigasi_mr_lawan_tren X013_sesi_fix"""
import sys, os
import numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.dirname(os.path.abspath(__file__)), os.path.join(REPO, "riset"),
                os.path.join(REPO, "riset", "xau", "massal")]
import xau as B, inti, signifikansi as sg, keluarga_usulan as K, collections

M = B.Mesin(*B.muat(sys.argv[1])); _, V2I = B.juara(M); yr = inti.tahun
WIN = [(Y, Y + 1, Y + 2) for Y in range(2010, 2025, 2)]
def per_tahun(tr, y0, y1):
    th = {y: 0.0 for y in range(y0, y1 + 1)}
    for x in tr:
        y = yr(x["t1"])
        if y0 <= y <= y1: th[y] += x["r"]
    return th
def skor(tr, y1):
    v = np.array(list(per_tahun(tr, 2005, y1).values())); return (-(v < 0).sum(), round(v.mean(), 6))
def ringkas(nm, tr, penuh=True):
    th = per_tahun(tr, 2011, 2026); v = np.array(list(th.values()))
    s = sorted([x for x in tr if yr(x["t1"]) >= 2011], key=lambda x: x["t1"]); r = np.array([x["r"] for x in s]); c = np.cumsum(r)
    dd = (np.maximum.accumulate(np.concatenate([[0], c]))[1:] - c).max()
    t0, t1 = int(inti.ts("2011-01-01")), int(inti.ts("2027-01-01")); t25 = int(inti.ts("2025-02-01"))
    jl = [(int(x["t1"]), x["r"]) for x in V2I]; gl = [(int(x["t1"]), x["r"]) for x in tr]
    P = sg.banding(jl, gl, t0, t1)["P_rasio_lebih_baik"]; Ps = sg.banding(jl, gl, t25, t1)["P_rasio_lebih_baik"]
    so = inti.nilai([dict(x, r=x["r"] - 0.03 * x["w"]) for x in tr], 0.5, "2022-01-01", None)
    a5 = inti.nilai(tr, 0.5, "2005-01-01", None)
    print(f"{nm:<44} " + " ".join(f"{y % 100}:{x_:+.0f}" for y, x_ in th.items()))
    print(f"{'':<44} R/thn {v.mean():+5.1f} · minus {(v < 0).sum()}/16 · terburuk {v.min():+.0f} · DD {dd:.0f}R · {len(r) / 16 / 52.18:.1f}/mg · "
          f"P {P:.2f} · 2025+ P {Ps:.2f} · stres OOS PF {so['pf']:.2f}" + (f" · 2005-26 minus {len(a5['minus'])}/22 DD {a5['dd']:.1f}% "
          f"beruntun {a5['beruntun']} WR {a5['wr'] * 100:.0f}%" if penuh else ""))
    return dict(nm=nm, rthn=v.mean(), minus=int((v < 0).sum()), dd=dd, P=P, Ps=Ps)
def wf(nm, S):
    sel, pil = [], []
    for Y, a, b in WIN:
        best = max((skor(tr, Y), k) for k, tr in S.items()); pil.append((Y, best[1]))
        sel += [x for x in S[best[1]] if a <= yr(x["t1"]) <= b]
    r = ringkas(nm, sel, penuh=False); print("   pilihan:", collections.Counter(p for _, p in pil).most_common())
    jv, sv = per_tahun(V2I, 2011, 2026), per_tahun(sel, 2011, 2026)
    print("   selisih R per jendela vs v2:", " ".join(f"{a % 100}-{b % 100}:{sv[a] + sv[b] - jv[a] - jv[b]:+.0f}" for _, a, b in WIN))
    return r

print("=== LIVE v2 ===")
ringkas("LIVE v2", V2I)
for fam in sys.argv[2:]:
    S = {"v2": V2I, **dict(getattr(K, fam)(M))}
    print(f"\n=== {fam}: {len(S) - 1} varian ===")
    top = sorted(((skor(tr, 2021), k) for k, tr in S.items() if k != "v2"), reverse=True)[:4]
    for _, k in top: ringkas(f"  tetap {k}", S[k])
    wf(f"WF {fam}", S)
    if fam.startswith("X013"):          # informasi mandiri trade FIX (tidak dipakai memilih)
        for _, k in top[:2]:
            fx = [x for x in S[k] if x["strat"] == "FIX"]
            for a_, b_ in (("2005-01-01", "2015-01-01"), ("2015-01-01", "2022-01-01"), ("2022-01-01", "2027-01-01")):
                v = [x["r"] for x in fx if inti.ts(a_) <= x["t0"] < inti.ts(b_)]
                print(f"     {k} FIX {a_[:4]}-{int(b_[:4]) - 1}: n {len(v)} R/trade {np.mean(v) if v else 0:+.3f}")
