"""Sesi 3 Des 2026 · SKILL SNR tahap 2 CARA PAKAI BARU (#104): SNR pada OCO (komponen yang sekarang aktif HAMPIR SETIAP HARI di v2;
90 hari terakhir v2 = 64 trade OCO, 0 MR/KOMBO/K6/SUS). Putaran 1-3 + X014 menguji SNR hanya pada MR/KOMBO.
Hipotesis dari tahap 1 (zona SWING memantul lebih sering dari acak): breakout OCO yang langsung menghadap zona swing lawan
(BUY: resistance dengan lo di (e, e + j*ATR]) lebih sering gagal; breakout yang baru MENEMBUS zona (zona di belakang entry,
hi di [e - j*ATR, e] untuk BUY) lebih sering lanjut. Zona diambil dari yang aktif pada jam keputusan 07:00 (tanpa masa depan).
Langkah: (1) PAHAM-pakai: R/trade OCO 2004-2026 (semua hari, 5.900 trade) per kelas & periode; (2) integrasi di v2 (hanya hari
OCO aktif): penghalang -> lewati / 0,5x; tembus -> 1,5x; gabungan; (3) WF berlabuh + P_rasio + stres (fungsi dari uji_1203).
Pemakaian: python uji_1203b.py <data_dir>"""
import sys, os, itertools
import numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.dirname(os.path.abspath(__file__)), os.path.join(REPO, "riset")]
import xau as B, inti, skill_snr as sk, audit_mesin as m, mesin_v2 as V2, signifikansi as sg

D, A, F = B.muat(sys.argv[1]); T = D[0]
OCO = [dict(x, strat="OCO") for x in m.potong(m.replay(D, A=A))]
NR, base, _, aktif = V2.trades(D, A, F, oco=OCO, rinci=True, rev=False)
def full(nyata): return sorted(nyata + V2.revenge(D, A, nyata), key=lambda x: x["t0"])
V2I = B.ke_inti(full(NR))
Z, _ = sk.bangun(D)
arr = lambda zs: {k: np.array([z[k] for z in zs]) for k in ("tav", "exp", "lo", "hi")}
ZZ = dict(SW=arr([z for z in Z if z["jenis"].startswith("SWING")]),
          SWD=arr([z for z in Z if z["jenis"].startswith("SWING") and z["tf"] == "D1"]))
def kelas(x, jn, j):
    S = ZZ[jn]; t = T[x["ip"]] + 3600; e, d, jr = x["e"], x["d"], j * x["a"]
    ak = (S["tav"] <= t) & (S["exp"] > t)
    if d == 1:
        hal = ak & (S["lo"] > e) & (S["lo"] <= e + jr); tem = ak & (S["hi"] <= e) & (S["hi"] >= e - jr)
    else:
        hal = ak & (S["hi"] < e) & (S["hi"] >= e - jr); tem = ak & (S["lo"] >= e) & (S["lo"] <= e + jr)
    return bool(hal.any()), bool(tem.any())
KL = {}
for i, x in enumerate(OCO):
    for jn in ("SW", "SWD"):
        for j in (0.5, 1.0, 1.5): KL[(int(x["t0"]), jn, j)] = kelas(x, jn, j)
rr = lambda xs: (np.mean([x["R"] - 0.4 / x["r0"] for x in xs]), len(xs)) if xs else (float("nan"), 0)
yr = inti.tahun
print("=== (1) OCO semua hari 2004-2026: R/trade bersih per kelas (n) · 04-14 / 15-21 / 22-26 ===")
for jn, j in itertools.product(("SW", "SWD"), (0.5, 1.0, 1.5)):
    for nm, idx in (("penghalang", 0), ("tembus", 1)):
        ya = [x for x in OCO if KL[(int(x["t0"]), jn, j)][idx]]; tdk = [x for x in OCO if not KL[(int(x["t0"]), jn, j)][idx]]
        per = lambda xs: " / ".join(f"{rr([x for x in xs if a <= yr(x['t0']) <= b])[0]:+.3f}" for a, b in ((2004, 2014), (2015, 2021), (2022, 2026)))
        print(f"  {jn:<3} j{j} {nm:<10}: ya {rr(ya)[0]:+.3f} (n {len(ya)}) [{per(ya)}] · tidak {rr(tdk)[0]:+.3f} (n {len(tdk)}) [{per(tdk)}]")

WIN = [(Y, Y + 1, Y + 2) for Y in range(2010, 2025, 2)]
def per_tahun(tr, y0, y1):
    th = {y: 0.0 for y in range(y0, y1 + 1)}
    for x in tr:
        y = yr(x["t1"])
        if y0 <= y <= y1: th[y] += x["r"]
    return th
def skor(tr, y1):
    v = np.array(list(per_tahun(tr, 2005, y1).values())); return (-(v < 0).sum(), round(v.mean(), 6))
def ringkas(nm, tr):
    th = per_tahun(tr, 2011, 2026); v = np.array(list(th.values()))
    s = sorted([x for x in tr if yr(x["t1"]) >= 2011], key=lambda x: x["t1"]); r = np.array([x["r"] for x in s]); c = np.cumsum(r)
    dd = (np.maximum.accumulate(np.concatenate([[0], c]))[1:] - c).max()
    t0, t1 = int(inti.ts("2011-01-01")), int(inti.ts("2027-01-01")); t25 = int(inti.ts("2025-02-01"))
    jl = [(int(x["t1"]), x["r"]) for x in V2I]; gl = [(int(x["t1"]), x["r"]) for x in tr]
    P = sg.banding(jl, gl, t0, t1)["P_rasio_lebih_baik"]; Ps = sg.banding(jl, gl, t25, t1)["P_rasio_lebih_baik"]
    so = inti.nilai([dict(x, r=x["r"] - 0.03 * x["w"]) for x in tr], 0.5, "2022-01-01", None); a5 = inti.nilai(tr, 0.5, "2005-01-01", None)
    print(f"{nm:<36} " + " ".join(f"{y % 100}:{x_:+.0f}" for y, x_ in th.items()))
    print(f"{'':<36} R/thn {v.mean():+5.1f} · minus {(v < 0).sum()}/16 · terburuk {v.min():+.0f} · DD {dd:.0f}R · P {P:.2f} · "
          f"{len(r) / 16 / 52.18:.1f}/mg · 2025+ P {Ps:.2f} · stres OOS PF {so['pf']:.2f} · 2005-26 minus {len(a5['minus'])}/22 DD {a5['dd']:.1f}% beruntun {a5['beruntun']}")
def wf(nm, S):
    sel, pil = [], []
    for Y, a, b in WIN:
        best = max((skor(tr, Y), k) for k, tr in S.items()); pil.append(f"{Y}:{best[1]}")
        sel += [x for x in S[best[1]] if a <= yr(x["t1"]) <= b]
    ringkas(nm, sel); print("   pilihan:", pil)

print("\n=== (2) integrasi di v2 (hanya hari OCO aktif) ===")
SS = {"v2": V2I}
for jn, j, wh, wt in itertools.product(("SW", "SWD"), (0.5, 1.0, 1.5), (0.0, 0.5, 1.0), (1.0, 1.5)):
    if wh == 1.0 and wt == 1.0: continue
    out = []
    for x in NR:
        if x["strat"] == "OCO":
            h, tm = KL[(int(x["t0"]), jn, j)]
            if h:
                if wh == 0.0: continue
                x = dict(x, w=x["w"] * wh)
            elif tm: x = dict(x, w=x["w"] * wt)
        out.append(x)
    SS[f"OCO {jn} j{j} hal{wh} tem{wt}"] = B.ke_inti(full(out))
ringkas("LIVE v2", V2I)
top = sorted(((skor(tr, 2021), k) for k, tr in SS.items() if k != "v2"), reverse=True)[:5]
for _, k in top: ringkas(f"  {k}", SS[k])
wf("WF SNR-OCO semua", SS)
ringkas("a priori SWD j1.0 hal0.5 tem1.0", SS["OCO SWD j1.0 hal0.5 tem1.0"])
