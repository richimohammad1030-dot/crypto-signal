"""XAU V2/V3 (validasi, bukan pencarian): reproduksi #133c, lalu P_rasio terhadap (a) 'juara' yang dipakai sesi 18-22 Des
(B.Mesin.trades = mesin v1 lama) dan (b) MESIN LIVE sebenarnya sekarang (mesin_v2.trades: v2 + revenge, OCO mati sejak 21 Des).
Juga T9 harfiah (OOS vs backtest) sebagai INFO. Simpan deret ke $EXT/x133c.pkl."""
import sys, os, itertools, pickle, importlib.util as iu, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); X = f"{REPO}/riset/xau/eksperimen"
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", X, f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S, mesin_v2 as V2
def mod(n, f): s = iu.spec_from_file_location(n, f"{X}/{f}"); m = iu.module_from_spec(s); s.loader.exec_module(m); return m
C = mod("c", "push_2026_12_18_c.py"); W = mod("w", "edge_baru_wf_2026-12-03d.py")
yr, terapkan, KUNCI, mon, skala, STRES, N, MMAX, T = C.yr, C.terapkan, C.KUNCI, C.mon, C.skala, C.STRES, 8, C.MMAX, 15.0
M = B.Mesin(*B.muat(None)); j1 = B.ke_inti(M.trades())
v2 = V2.trades(M.D, M.A, M.F); v2 = v2[0] if isinstance(v2, tuple) else v2; j2 = B.ke_inti(v2)
E, MD = W.LP.Eng(M.D, M.A, M.F), W.E2.Modul2(M.D, M.A); idt = MD.jalan([v for v in W.E2.SEMUA if W.E2.nama(v) == "ID"][0]); basis = {}
for rez, mo in itertools.product(((1, 1), (1, 0)), (None, 0.5, 1.0)):
    basis[f"rez{rez} ID{mo}"] = [dict(t0=x["t0"], t1=x["t1"], r=x["r"], w=x["w"], strat=x.get("strat")) for x in W.gabung(E, [(idt, mo)] if mo else [], rez, None)]
kn = {(b, g): terapkan(tr, *g) for b, tr in basis.items() for g in KUNCI}; ks = {(b, g): terapkan(tr, *g, s=STRES) for b, tr in basis.items() for g in KUNCI}
wn, ws, mY, IS, PIL = [], [], {}, {}, {}
TETAP = pickle.load(open(os.environ["TETAP"], "rb")) if os.environ.get("TETAP") else None      # pilihan per tahun dari sumber data lain
for Y in range(2015, 2027):
    best = None
    for kk, tr in ks.items():
        sn = inti.nilai(tr, 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)
        if sn is None: continue
        k = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
        if best is None or k < best[0]: best = (k, kk)
    kk = TETAP[Y] if TETAP else best[1]; PIL[Y] = kk; mY[Y] = min(MMAX, T / max(inti.nilai(mon(ks[kk]), 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)["dd"], 1e-6))
    IS[Y] = inti.nilai(mon(kn[kk]), 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)["persen"] * mY[Y]
    wn += [x for x in kn[kk] if yr(x["t0"]) == Y]; ws += [x for x in ks[kk] if yr(x["t0"]) == Y]
a, b_ = skala(mon(wn), mY), skala(mon(ws), mY)
print("pilihan per tahun", PIL); pickle.dump(PIL, open(os.environ.get("EXT", "/home/claude/ext") + "/pil133c.pkl", "wb"))
pickle.dump(dict(a=a, s=b_, j1=j1, j2=j2), open(os.environ.get("EXT", "/home/claude/ext") + "/x133c.pkl", "wb"))
a15 = int(inti.ts("2015-01-01")); pj = lambda tr, s=0: [(int(x["t1"]), float(x["r"]) - s) for x in tr if x["t0"] >= a15]
nl = lambda tr: inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
f = lambda s: f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% runtun {s['beruntun']} mgg {s['mgg']:.1f}"
print("#133c", f(nl(a))); print("  stres", f(nl(b_))); print("v1 lama", f(nl(j1))); print("LIVE v2 (OCO mati)", f(nl(j2)))
st = lambda tr: [dict(x, r=x["r"] - STRES * x["w"]) for x in tr]
print("LIVE v2 stres", f(nl(st(j2))))
for nm, j in (("v1 lama (dipakai s.d. 22 Des)", j1), ("LIVE v2 sekarang", j2)):
    for lab, tr, jj in (("normal", a, j), ("stres", b_, st(j))):
        for aw in ("2015-01-01", "2019-01-01"):
            q = S.banding(pj(jj), pj(tr), int(inti.ts(aw)), sims=5000); print(f"P vs {nm:<30} {lab:<6} {aw[:4]}+ P_rasio {q['P_rasio_lebih_baik']:.3f} P_R {q['P_R_lebih_baik']:.3f} rasio {q['juara']['rasio']} -> {q['penantang']['rasio']}")
sa = nl(a); print("INFO T9 harfiah: rata %/thn backtest di jendela latih", round(np.mean(list(IS.values())), 1), "vs uji WF", round(sa["persen"], 1), "rasio", round(sa["persen"] / np.mean(list(IS.values())), 2))
print("per thn latih->uji", {Y: (round(IS[Y], 1), sa["thn"].get(Y)) for Y in IS})
