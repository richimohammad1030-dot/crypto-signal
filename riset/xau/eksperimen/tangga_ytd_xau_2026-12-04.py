"""CAPEX 4 Des 2026 (sore) · XAU · TANGGA RISIKO YTD di atas #112. Pra-daftar: capex_2026-12-04_pradaftar.md.
Jalankan: nice -n 10 python riset/xau/eksperimen/tangga_ytd_xau_2026-12-04.py"""
import calendar, itertools, json, os, sys, time
import importlib.util as iu
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]


def _imp(nm, f):
    s = iu.spec_from_file_location(nm, f); x = iu.module_from_spec(s); s.loader.exec_module(x); return x


W = _imp("wf_d", os.path.join(HERE, "edge_baru_wf_2026-12-03d.py"))
TG = _imp("tangga_fx", os.path.join(REPO, "riset", "fx", "eksperimen", "tangga_ytd_fx_2026-12-04.py"))
B, inti, SG, V2, E2, LP = W.B, W.inti, W.SG, W.V2, W.E2, W.LP
RIS, ST = 0.65, 0.03
FINAL = (((("ID",), 1.0),), (1, 0), (4, 0.75, 0.2))


def nil(tr, r, a=None, b=None, s=0.0):
    return inti.nilai([dict(x, r=x["r"] - s * x.get("m", 1.0)) for x in tr], r, a, b, B.MINGGU_MIN, B.T1_MULAI)


def skor(tr, a1):
    s = nil(tr, RIS, "2005-01-01", f"{a1 + 1}-01-01", ST)
    return (-99,) if not s else (-len(s["minus"]), int(s["n_lolos"]), -s["beruntun"], round(s["rasio"], 6))


def ring(nm, s): return f"{nm:<34} {W.ringkas(s)} thn2015+ {{{', '.join(f'{k}: {float(v):+.1f}' for k, v in s['thn'].items() if k >= 2015)}}}"


if __name__ == "__main__":
    t = time.time(); D, A, F = B.muat(None); E = LP.Eng(D, A, F); M = E2.Modul2(D, A)
    mt = {E2.nama(v): M.jalan(v) for v in E2.SEMUA}
    J = W.gabung(E, None, (1, 1), None)
    dasar = W.gabung(E, [(mt[E2.nama(v)], w) for v, w in FINAL[0]], FINAL[1], FINAL[2])
    for x in dasar: x["m"] = 1.0
    print("dasar #112 n", len(dasar), f"{time.time() - t:.0f} dtk", flush=True)
    V = {"DASAR #112": dasar}
    for mu, b, f, uk in TG.GRID: V[f"tangga m{mu} b{b:g} f{f:g} {uk}"] = TG.tangga(dasar, mu, b, f, uk)
    print("\n== 2015-2026 @0,65 (nominal | stres 0,03) ==")
    for n, tr in V.items():
        for s in (0.0, ST): print(ring(f"{n} s{s}", nil(tr, RIS, "2015-01-01", None, s)))
    print(ring("juara v2+rev @0,5 s0", nil(J, 0.5, "2015-01-01"))); print(ring("juara v2+rev @0,5 s0.03", nil(J, 0.5, "2015-01-01", None, ST)))
    print("\n== WF anchored ==")
    uji, uj, pilih = [], [], []
    for a1, b0, b1 in W.JEN:
        best = max(V, key=lambda n: skor(V[n], a1)); pilih.append(best)
        print(f"pilih <= {a1}: {best} skor {skor(V[best], a1)} | dasar {skor(dasar, a1)}")
        uji += W.potong(V[best], b0, b1); uj += W.potong(J, b0, b1)
    hasil = dict(pilih=pilih)
    for nm, tr, r, s in (("WF tangga @0,65", uji, RIS, 0.0), ("WF tangga stres", uji, RIS, ST), ("juara @0,5", uj, 0.5, 0.0), ("juara stres", uj, 0.5, ST)):
        z = nil(tr, r, None, None, s); print(ring(nm, z)); hasil[nm] = W.ringkas(z)
    t18 = calendar.timegm((2018, 1, 1, 0, 0, 0))
    G = SG.banding([(int(x["t1"]), x["r"]) for x in uj], [(int(x["t1"]), x["r"]) for x in uji], t18, None)
    GS = SG.banding([(int(x["t1"]), x["r"] - ST) for x in uj], [(int(x["t1"]), x["r"] - ST * x.get("m", 1.0)) for x in uji], t18, None)
    print(f"P_rasio 2018+ {G['P_rasio_lebih_baik']} (stres {GS['P_rasio_lebih_baik']})"); hasil.update(P=G["P_rasio_lebih_baik"], P_stres=GS["P_rasio_lebih_baik"])
    json.dump(hasil, open(os.path.join(HERE, "hasil_tangga_ytd_xau_2026-12-04.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time() - t:.0f} dtk")
