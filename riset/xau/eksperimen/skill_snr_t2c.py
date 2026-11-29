"""SKILL 1 SNR · TAHAP 2 putaran 3/3 (sesi Senin 30 Nov 2026, ide #89) — SNR sebagai SYARAT LOKASI di atas LIVE v2.
Temuan PAHAM (23 Nov): sentuhan zona SWING (dan konfluensi >= 3 jenis) MEMANTUL lebih sering dari acak (+1,6..+3,7 poin).
Putaran 1-2 memakai zona sebagai filter lawan / SL / TP -> gagal. Putaran 3: pakai zona sebagai LOKASI masuk:
  trade MR / KOMBO (mean reversion = berharap pantul) dianggap "di lokasi" bila ada zona support aktif yang menahan di
  belakang entry: BUY -> zona dengan lo <= e dan hi >= e - jarak*ATR (cermin SELL: hi >= e dan lo <= e + jarak*ATR).
  Aksi bila TIDAK di lokasi: lewati (w 0) atau risiko 0,5x; atau bila DI lokasi: risiko 1,5x (sisanya tetap).
  Jenis zona: SW (swing H4+D1), SWD (swing D1), K2 (>= 2 jenis berbeda di belakang: SWING/PERIODE/SUPDEM/BULAT25).
  Komponen: MR · KOMBO · MR+KOMBO. Jarak: 1,0 / 1,5 / 2,0 ATR H1 candle keputusan.
  aksi ke-4 'keK6' = hari itu memakai trade K6 (bobot rezim v2) bila ada.
  3 jenis x 3 komponen x 3 jarak x 4 aksi = 108 varian + v2. Semua zona tanpa masa depan (skill_snr.bangun: tav <= t0).
Basis = LIVE v2 (mesin_v2.trades: KOMBO SL 2,0 + bobot rezim + monitor PF + OCO adaptif); hari OCO tidak disentuh.
Penilaian (ATURAN_BERSAMA G + KURIKULUM): WF berlabuh (pilih 2005..Y -> uji Y+1..Y+2, Y = 2010..2024; skor = tahun minus
paling sedikit lalu R/thn), P_rasio vs v2 2011-2026 (signifikansi.banding), Setra/2025+ P, stres +0,03R/trade, dan
dampak pada SL: SL juara yang dicegah vs trade menang yang ikut hilang (per varian tetap terbaik).
Pemakaian: python skill_snr_t2c.py <data_dir berisi xau.json (Dukascopy 2025+ atau Setra)>"""
import sys, os, collections, itertools
import numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.dirname(os.path.abspath(__file__)), os.path.join(REPO, "riset")]
import xau as B, inti, skill_snr as sk, audit_mesin as m, mesin_v2 as V2, signifikansi as sg

D, A, F = B.muat(sys.argv[1]); T, O, H, L, C = D
print(f"data {m.wib(T[0]):%Y-%m-%d} s.d. {m.wib(T[-1]):%Y-%m-%d %H:%M} · {len(T)} candle")
V2T = V2.trades(D, A, F)
Z, _ = sk.bangun(D)
def arr(zs): return {k: np.array([z[k] for z in zs]) for k in ("tav", "exp", "lo", "hi")}
SW = arr([z for z in Z if z["jenis"].startswith("SWING")])
SWD = arr([z for z in Z if z["jenis"].startswith("SWING") and z["tf"] == "D1"])
PER = arr([z for z in Z if z["jenis"][:2] in ("PD", "PW")])
SD = arr([z for z in Z if z["jenis"] in ("DEMAND", "SUPPLY")])

def ada(S, t, e, d, jr):
    ak = (S["tav"] <= t) & (S["exp"] > t)
    if d == 1: k = ak & (S["lo"] <= e) & (S["hi"] >= e - jr)
    else: k = ak & (S["hi"] >= e) & (S["lo"] <= e + jr)
    return bool(k.any())

def bulat(e, d, jr):
    lo, hi = (e - jr, e) if d == 1 else (e, e + jr)
    return np.floor(hi / 25) * 25 >= lo

LOK = {}
for idx, x in enumerate(V2T):
    if x["strat"] not in ("MR", "KOMBO"): continue
    a = A[x["i0"] - 1]; t, e, d = x["t0"], x["e"], x["d"]
    for j in (1.0, 1.5, 2.0):
        jr = j * a; sw = ada(SW, t, e, d, jr)
        k2 = sw + ada(PER, t, e, d, jr) + ada(SD, t, e, d, jr) + bulat(e, d, jr)
        LOK[(idx, j)] = dict(SW=sw, SWD=ada(SWD, t, e, d, jr), K2=k2 >= 2)

import multi_mesin as mm
K6ALL = {int(x["t0"] // 86400): x for x in mm.trades_k6(D, A, F)}
ER = V2.er20_harian(D); TAB = V2.ambang_tabel(D, A, F)
def k6_hari(x):
    k = K6ALL.get(int(x["t0"] // 86400))
    if k is None: return None
    thr = TAB.get(m.wib(k["t0"]).year, (None, None))[1]; er = ER.get(int(T[x["ip"]] + 3600) // 86400)
    return dict(k, strat="K6", w=V2.W_REZ if (thr is not None and er is not None and er > thr) else 1.0)

def varian(jenis, komp, j, aksi):
    out = []
    for idx, x in enumerate(V2T):
        if x["strat"] in komp:
            di = LOK[(idx, j)][jenis]
            if aksi == "lewati" and not di: continue
            if aksi == "keK6" and not di:
                k = k6_hari(x)
                if k is not None: out.append(k)
                continue
            if aksi == "0,5x" and not di: x = dict(x, w=x["w"] * 0.5)
            if aksi == "1,5x" and di: x = dict(x, w=x["w"] * 1.5)
        out.append(x)
    return B.ke_inti(out)

V2I = B.ke_inti(V2T)
SIS = {"v2": V2I}
for jenis, komp, j, aksi in itertools.product(("SW", "SWD", "K2"), (("MR",), ("KOMBO",), ("MR", "KOMBO")), (1.0, 1.5, 2.0),
                                              ("lewati", "0,5x", "1,5x", "keK6")):
    SIS[f"{jenis} {'+'.join(komp)} j{j} {aksi}"] = varian(jenis, komp, j, aksi)
print(f"varian: {len(SIS) - 1} + v2")

# porsi di lokasi
for jenis in ("SW", "SWD", "K2"):
    for st in ("MR", "KOMBO"):
        ks = [(i, x) for i, x in enumerate(V2T) if x["strat"] == st]
        di = [LOK[(i, 1.5)][jenis] for i, _ in ks]
        rin = [x for (i, x), v in zip(ks, di) if v]; rout = [x for (i, x), v in zip(ks, di) if not v]
        f = lambda xs: np.mean([(x["R"] - 0.4 / x["r0"]) for x in xs]) if xs else float("nan")
        print(f"  {st:<5} {jenis:<3} j1.5: di lokasi {len(rin)}/{len(ks)} · R/trade (w=1) di {f(rin):+.3f} vs luar {f(rout):+.3f}")

yr = inti.tahun
WIN = [(Y, Y + 1, Y + 2) for Y in range(2010, 2025, 2)]
def per_tahun(tr, y0, y1):
    th = {y: 0.0 for y in range(y0, y1 + 1)}
    for x in tr:
        y = yr(x["t1"])
        if y0 <= y <= y1: th[y] += x["r"]
    return th
def skor(tr, y1):
    v = np.array(list(per_tahun(tr, 2005, y1).values())); return (-(v < 0).sum(), round(v.mean(), 6))
def ringkas(nm, tr, cetak=True):
    th = per_tahun(tr, 2011, 2026); v = np.array(list(th.values()))
    s = sorted([x for x in tr if yr(x["t1"]) >= 2011], key=lambda x: x["t1"]); r = np.array([x["r"] for x in s]); c = np.cumsum(r)
    dd = (np.maximum.accumulate(np.concatenate([[0], c]))[1:] - c).max()
    t0, t1 = int(inti.ts("2011-01-01")), int(inti.ts("2027-01-01")); t25 = int(inti.ts("2025-02-01"))
    jl = [(int(x["t1"]), x["r"]) for x in V2I]; gl = [(int(x["t1"]), x["r"]) for x in tr]
    P = sg.banding(jl, gl, t0, t1)["P_rasio_lebih_baik"]; Ps = sg.banding(jl, gl, t25, t1)["P_rasio_lebih_baik"]
    st = [dict(x, r=x["r"] - 0.03 * x["w"]) for x in tr]; so = inti.nilai(st, 0.5, "2022-01-01", None)
    a5 = inti.nilai(tr, 0.5, "2005-01-01", None)
    if cetak:
        print(f"{nm:<30} " + " ".join(f"{y % 100}:{x_:+.0f}" for y, x_ in th.items()))
        print(f"{'':<30} R/thn {v.mean():+5.1f} · minus {(v < 0).sum()}/16 · terburuk {v.min():+.0f} · DD {dd:.0f}R · P {P:.2f} · "
              f"{len(r) / 16 / 52.18:.1f}/mg · 2025+ P {Ps:.2f} · stres OOS PF {so['pf']:.2f} · 2005-26 minus {len(a5['minus'])}/22 DD {a5['dd']:.1f}% beruntun {a5['beruntun']}")
    return dict(nm=nm, rthn=v.mean(), minus=int((v < 0).sum()), worst=v.min(), dd=dd, P=P, Ps=Ps)
def wf(nm, S):
    sel, pil = [], []
    for Y, a, b in WIN:
        best = max((skor(tr, Y), k) for k, tr in S.items()); pil.append((Y, best[1]))
        sel += [x for x in S[best[1]] if a <= yr(x["t1"]) <= b]
    r = ringkas(nm, sel); print("   pilihan:", pil)
    jv, sv = per_tahun(V2I, 2011, 2026), per_tahun(sel, 2011, 2026)
    print("   selisih R per jendela vs v2:", " ".join(f"{a % 100}-{b % 100}:{sv[a] + sv[b] - jv[a] - jv[b]:+.0f}" for _, a, b in WIN))
    return r

print("\n=== v2 (uji 2011-2026) ===")
ringkas("LIVE v2", V2I)
print("\n=== 8 varian tetap terbaik menurut skor IS 2005-2021 (bukan bukti) ===")
top = sorted(((skor(tr, 2021), k) for k, tr in SIS.items() if k != "v2"), reverse=True)[:8]
for _, k in top: ringkas(f"  {k}", SIS[k])
print("\n=== WALK-FORWARD (108 varian + v2) ===")
R1 = wf("WF SNR-LOKASI semua", SIS)
for aksi in ("lewati", "0,5x", "1,5x", "keK6"):
    wf(f"WF hanya aksi {aksi}", {k: v for k, v in SIS.items() if k == "v2" or k.endswith(aksi)})

# dampak SL (KURIKULUM: SL dicegah vs pemenang hilang) untuk varian tetap teratas 'lewati'/'0,5x'
print("\n=== Dampak pada SL juara (2005-2026, trade MR/KOMBO v2) ===")
for _, k in top[:4]:
    jenis, komp, j, aksi = k.split(" ")
    if aksi in ("1,5x", "keK6"): continue
    jj = float(j[1:]); kk = komp.split("+")
    luar = [x for i, x in enumerate(V2T) if x["strat"] in kk and not LOK[(i, jj)][jenis]]
    sl = sum(1 for x in luar if x.get("why") == "SL"); men = sum(1 for x in luar if x["R"] - 0.4 / x["r0"] > 0)
    print(f"  {k}: di luar lokasi {len(luar)} trade · SL {sl} · menang {men} · R bersih {sum((x['R'] - 0.4 / x['r0']) * x['w'] for x in luar):+.1f}")
