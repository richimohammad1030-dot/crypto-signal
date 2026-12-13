"""Sesi rutin XAU Senin 14 Des 2026 — dua uji pra-registrasi (grid ditulis SEBELUM hasil dilihat), WF anchored + P_rasio.

#121 AKSI ATURAN H (live v2 3 minggu rugi: OCO 10 trade 9 SL / 1 menang kecil sejak 30 Nov; PF OCO 365 h tetap 1,38 -> aktif).
     Hipotesis: gerbang OCO absolut (PF 365 h >= 1,2) tidak membandingkan dengan alternatifnya. Aksi "ganti dengan strategi lain
     dari MENU" (aturan H.2): hari d memakai OCO hanya bila PF365(OCO) >= 1,2 DAN PF_h(OCO bayangan) >= PF_h(mesin dasar bayangan),
     h {90, 180, 365} -> 3 varian + juara. PF dasar = bersih (R - 0,40/r0) x w (bobot v2) trade dasar yang sudah tutup (min 8).
#122 T1 2015-26 lewat saringan malam (B-XAU-ARAH): penantang malam 13 Des X011 'kombo_sl2 mr_q0.7 k6_q0.9 w_rez0 mon540/1.1/w0/n15
     oco_amb9e9' = satu-satunya varian 0 tahun minus 2005-26 (2015+) di IS & OOS, TETAPI dipilih dari ±2.000 varian X011 yang dilihat
     pada data penuh. Vonis jujur hanya dari WF: ruang X011 (80 varian acak benih 20261214 + varian itu + juara) dipilih ulang tiap
     jendela dengan skor IS = (-tahun minus sejak 2015, rasio R/DD).
Data: Dukascopy saja s.d. 30 Nov 2026 (#120: riwayat Setra kini bergeser +42/+25 jam -> tidak dipakai). Revenge dihitung ulang
tiap varian (ATURAN J). Biaya 0,40 USD/r0; stres +0,03 R/trade. Pemakaian: python sesi_2026-12-14.py [121|122] [out.json]"""
import json, os, sys, time, random, importlib.util as iu
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset"), os.path.join(REPO, "riset", "massal")]
import mesin_v2 as V2, audit_mesin as m
import signifikansi as SG
import xau as MX
_s = iu.spec_from_file_location("og", os.path.join(HERE, "oco_gerbang_2026-12-10.py")); OG = iu.module_from_spec(_s); _s.loader.exec_module(OG)
ts, seri, metrik, STRES = OG.ts, OG.seri, OG.metrik, OG.STRES
JENDELA = (2014, 2016, 2018, 2020, 2022, 2024)


def wf(hasil, grid, juara, akhir, label):
    out, outs, pilih = [], [], []
    for Y in JENDELA:
        a_is, b_is = ts("2005-01-01"), ts(f"{Y + 1}-01-01"); a_os, b_os = b_is, min(ts(f"{Y + 3}-01-01"), akhir)
        def skor(v):
            mt = metrik(hasil[v]["s"], a_is, b_is)
            return (-len([y for y in mt["minus"] if y >= 2015]), mt["rasio"], v == juara)
        best = max(grid, key=skor); pilih.append((Y, str(best), skor(best)))
        out += [x for x in hasil[best]["s"] if a_os <= x[0] < b_os]; outs += [x for x in hasil[best]["ss"] if a_os <= x[0] < b_os]
        print(f"[{label}] pilih <= {Y}: {best}  skor {skor(best)}  (juara {skor(juara)})")
    a0 = ts("2015-01-01")
    mw, mj = metrik(out, a0, akhir), metrik(hasil[juara]["s"], a0, akhir)
    mws, mjs = metrik(outs, a0, akhir), metrik(hasil[juara]["ss"], a0, akhir)
    sg = SG.banding([x for x in hasil[juara]["s"] if x[0] >= a0], out, a0, akhir)
    sgs = SG.banding([x for x in hasil[juara]["ss"] if x[0] >= a0], outs, a0, akhir)
    print(f"[{label}] WF 2015+ :", mw); print(f"[{label}] juara    :", mj)
    print(f"[{label}] stres WF PF {mws['pf']} %/thn {mws['pthn']} DD {mws['dd']} minus {mws['minus']} | juara PF {mjs['pf']} %/thn {mjs['pthn']} DD {mjs['dd']} minus {mjs['minus']}")
    print(f"[{label}] P_rasio {sg['P_rasio_lebih_baik']} P_R {sg['P_R_lebih_baik']} | stres P_rasio {sgs['P_rasio_lebih_baik']}")
    return dict(pilih=pilih, wf=mw, juara=mj, wf_stres=mws, juara_stres=mjs, P=sg, P_stres=sgs)


def uji121(D, A, F, akhir):
    T = D[0]
    out0, base, oco, akt0 = V2.trades(D, A, F, rinci=True)
    oc = sorted(oco, key=lambda x: x["t1"]); ro = [x["R"] - 0.40 / x["r0"] for x in oc]
    ot = ([x["t1"] for x in oc], np.cumsum([max(v, 0) for v in ro]), np.cumsum([max(-v, 0) for v in ro]))
    bs = sorted(base, key=lambda x: x["t1"]); rb = [(x["R"] - 0.40 / x["r0"]) * x["w"] for x in bs]
    bt = ([x["t1"] for x in bs], np.cumsum([max(v, 0) for v in rb]), np.cumsum([max(-v, 0) for v in rb]))
    jam07 = sorted({int(t) for t in T if (int(t) // 3600) % 24 == 23})
    GRID = [("JUARA",)] + [("REL", h) for h in (90, 180, 365)]
    hasil = {}
    for v in GRID:
        ak = {}
        for t in jam07:
            tt = t + 3600; p365 = V2._pf_jendela(*ot, tt, 365, 8); a = p365 is not None and p365 >= 1.2
            if a and v[0] == "REL":
                po = V2._pf_jendela(*ot, tt, v[1], 8); pd = V2._pf_jendela(*bt, tt, v[1], 8)
                a = po is None or pd is None or po >= pd
            ak[t // 86400] = a
        tr = OG.rakit(D, A, [dict(x) for x in base], oco, ak)
        hasil[v] = dict(tr=tr, s=seri(tr), ss=seri(tr, STRES), hari_oco=sum(ak.values()))
    print("cek juara = mesin_v2:", len(hasil[GRID[0]]["tr"]), "vs", len(out0))
    lap = {}
    for v in GRID:
        mt = metrik(hasil[v]["s"], ts("2015-01-01"), akhir); m22 = metrik(hasil[v]["s"], ts("2022-01-01"), akhir)
        ms = metrik(hasil[v]["ss"], ts("2015-01-01"), akhir)
        print(f"{str(v):<14} hariOCO {hasil[v]['hari_oco']:>4} PF {mt['pf']} WR {mt['wr']} %/thn {mt['pthn']} DD {mt['dd']} runtun {mt['runtun']} "
              f"minus {mt['minus']} stres {ms['minus']} | 2022+ %/thn {m22['pthn']} DD {m22['dd']} | 2025 {mt['th'].get(2025)} 2026 {mt['th'].get(2026)}")
        lap[str(v)] = dict(penuh=mt, stres=ms, oos2022=m22, hari_oco=hasil[v]["hari_oco"])
    lap["wf"] = wf(hasil, GRID, GRID[0], akhir, "121")
    return lap


KUNCI = ("KOMBO_SL", "MR_Q", "K6_Q", "W_REZ", "MON_HARI", "MON_AMB", "MON_W", "MON_N", "OCO_HARI", "OCO_AMB", "OCO_N")
LIVE = dict(KOMBO_SL=2.0, MR_Q=0.6, K6_Q=0.8, W_REZ=0.5, MON_HARI=365, MON_AMB=1.0, MON_W=0.5, MON_N=20, OCO_HARI=365, OCO_AMB=1.2, OCO_N=8)
MALAM = dict(KOMBO_SL=2.0, MR_Q=0.7, K6_Q=0.9, W_REZ=0.0, MON_HARI=540, MON_AMB=1.1, MON_W=0.0, MON_N=15, OCO_HARI=180, OCO_AMB=9e9, OCO_N=20)


def uji122(D, A, F, akhir, n=80):
    rng = random.Random(20261214); grid = [("LIVE",), ("MALAM",)]; P = {("LIVE",): LIVE, ("MALAM",): MALAM}
    while len(grid) < n + 2:
        p = dict(KOMBO_SL=rng.choice((1.5, 1.75, 2.0, 2.25, 2.5)), MR_Q=rng.choice((0.5, 0.6, 0.7, 0.8)), K6_Q=rng.choice((0.6, 0.7, 0.8, 0.9)),
                 W_REZ=rng.choice((0.0, 0.25, 0.5, 0.75)), MON_HARI=rng.choice((180, 270, 365, 540)), MON_AMB=rng.choice((0.9, 1.0, 1.1)),
                 MON_W=rng.choice((0.0, 0.25, 0.5)), MON_N=rng.choice((15, 20, 30)), OCO_HARI=rng.choice((180, 270, 365, 540)),
                 OCO_AMB=rng.choice((1.1, 1.2, 1.3, 1.5, 9e9)), OCO_N=rng.choice((8, 12, 20)))
        k = ("ACAK",) + tuple(p[q] for q in KUNCI)
        if k not in P: P[k] = p; grid.append(k)
    asli = {k: getattr(V2, k) for k in KUNCI}; basis = {}
    oco = [dict(x, strat="OCO") for x in m.potong(m.replay(D, A=A))]
    hasil = {}; t0 = time.time()
    try:
        for g in grid:
            for k, v in P[g].items(): setattr(V2, k, v)
            if P[g]["KOMBO_SL"] not in basis: basis[P[g]["KOMBO_SL"]] = V2.dasar(D, A, F)
            tr = [x for x in V2.trades(D, A, F, base=[dict(x) for x in basis[P[g]["KOMBO_SL"]]], oco=oco) if x["w"] > 0]   # bobot 0 = tidak ditransaksikan
            hasil[g] = dict(s=seri(tr), ss=seri(tr, STRES))
    finally:
        for k, v in asli.items(): setattr(V2, k, v)
    print(f"122: {len(grid)} varian dihitung dalam {time.time() - t0:.0f} dtk")
    lap = {}
    for g in grid[:2]:
        mt = metrik(hasil[g]["s"], ts("2015-01-01"), akhir); ms = metrik(hasil[g]["ss"], ts("2015-01-01"), akhir)
        print(f"{g[0]:<6} PF {mt['pf']} WR {mt['wr']} %/thn {mt['pthn']} DD {mt['dd']} runtun {mt['runtun']} minus {mt['minus']} stres {ms['minus']} th {mt['th']}")
        lap[g[0]] = dict(penuh=mt, stres=ms)
    nol = [g for g in grid if not metrik(hasil[g]["s"], ts("2015-01-01"), akhir)["minus"]]
    print("varian tanpa tahun minus 2015-26 (data penuh, informasi):", len(nol), "dari", len(grid))
    lap["nol_minus"] = len(nol)
    lap["wf"] = wf(hasil, grid, ("LIVE",), akhir, "122")
    lap["wf"]["pilih"] = [(Y, str(P[eval(b)] if b.startswith("(") else b), s) for Y, b, s in lap["wf"]["pilih"]]
    return lap


if __name__ == "__main__":
    D, A, F = MX.muat(None); D = tuple(D); akhir = int(D[0][-1]) + 1
    print("data", time.strftime("%Y-%m-%d", time.gmtime(D[0][0])), "s.d.", time.strftime("%Y-%m-%d %H:%M", time.gmtime(D[0][-1])))
    mode = sys.argv[1] if len(sys.argv) > 1 else "121"
    lap = uji121(D, A, F, akhir) if mode == "121" else uji122(D, A, F, akhir)
    if len(sys.argv) > 2: json.dump(lap, open(sys.argv[2], "w"), indent=1, default=str)
