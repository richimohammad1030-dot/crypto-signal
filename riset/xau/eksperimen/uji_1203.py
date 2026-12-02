"""Sesi riset Kamis 3 Des 2026 (XAU). Tiga bagian, semua di atas LIVE v2 (mesin_v2.trades, termasuk REVENGE 30 Nov):
A. SKILL SNR tahap 2 definisi baru X014 (SNR-lokasi). Catatan: X014 TIDAK jalan di saringan malam 30 Nov - 2 Des (sesi 30 Nov
   menandainya 'sudah' di sudah.json) -> dinilai di sini. Perbaikan dibanding keluarga_usulan.X014: REVENGE dihitung ulang dari
   trade yang tersisa (trade MR/KOMBO yang dilewati tidak boleh mewariskan revenge).
B. SUMBER EDGE BARU X015 (#105): isi GAP AKHIR PEKAN Senin 07:00 WIB. Gap = close Jumat terakhir vs close candle sebelum 07:00
   Senin. Fade (ke arah penutupan gap, TP = close Jumat) atau ikut (follow), SL k ATR, tutup 23:00. [lit] French (1980)
   'Stock returns and the weekend effect' (JFE 8) — efek akhir pekan; praktik 'gap fill' FX/emas. Mode: isi-kosong (hanya
   Senin tanpa trade v2) atau prioritas (gantikan trade v2 Senin bila sinyal gap ada).
C. ALARM (aturan H): MR rugi 2 minggu & OCO 3 SL beruntun minggu ini -> PF bergulir per strategi v2, peluang runtun, porsi SL OCO
   historis menurut ATR rel & tren.
Anti-optimis: SL dicek sebelum TP di candle yang sama (strat_mesin._kelola), biaya 0,40 USD, stres +0,03R/trade, tanpa masa depan.
WF berlabuh pilih 2005..Y -> uji Y+1..Y+2 (Y = 2010..2024), skor = tahun minus paling sedikit lalu R/thn; P_rasio vs v2 2011-2026.
Pemakaian: python uji_1203.py <data_dir berisi xau.json tersusun #97>"""
import sys, os, itertools, collections
import numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.dirname(os.path.abspath(__file__)), os.path.join(REPO, "riset")]
import xau as B, inti, skill_snr as sk, audit_mesin as m, mesin_v2 as V2, signifikansi as sg, strat_mesin as smm, multi_mesin as mm

D, A, F = B.muat(sys.argv[1]); T, O, H, L, C = D
print(f"data {m.wib(T[0]):%Y-%m-%d} s.d. {m.wib(T[-1]):%Y-%m-%d %H:%M} · {len(T)} candle")
NR = V2.trades(D, A, F, rev=False)                       # trade nyata v2 tanpa revenge
def full(nyata): return sorted(nyata + V2.revenge(D, A, nyata), key=lambda x: x["t0"])
V2T = full(NR); V2I = B.ke_inti(V2T)
chk = B.ke_inti(V2.trades(D, A, F))
print(f"v2: {len(V2I)} trade (cek V2.trades default {len(chk)}, sama={sorted((x['t0'], round(x['r'], 6)) for x in V2I) == sorted((x['t0'], round(x['r'], 6)) for x in chk)})")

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
        print(f"{nm:<34} " + " ".join(f"{y % 100}:{x_:+.0f}" for y, x_ in th.items()))
        print(f"{'':<34} R/thn {v.mean():+5.1f} · minus {(v < 0).sum()}/16 · terburuk {v.min():+.0f} · DD {dd:.0f}R · P {P:.2f} · "
              f"{len(r) / 16 / 52.18:.1f}/mg · 2025+ P {Ps:.2f} · stres OOS PF {so['pf']:.2f} · 2005-26 minus {len(a5['minus'])}/22 "
              f"DD {a5['dd']:.1f}% beruntun {a5['beruntun']}")
    return dict(nm=nm, rthn=v.mean(), minus=int((v < 0).sum()), worst=v.min(), dd=dd, P=P, Ps=Ps)
def wf(nm, S):
    sel, pil = [], []
    for Y, a, b in WIN:
        best = max((skor(tr, Y), k) for k, tr in S.items()); pil.append((Y, best[1]))
        sel += [x for x in S[best[1]] if a <= yr(x["t1"]) <= b]
    r = ringkas(nm, sel); print("   pilihan:", [f"{Y}:{k}" for Y, k in pil])
    jv, sv = per_tahun(V2I, 2011, 2026), per_tahun(sel, 2011, 2026)
    print("   selisih R per jendela vs v2:", " ".join(f"{a % 100}-{b % 100}:{sv[a] + sv[b] - jv[a] - jv[b]:+.0f}" for _, a, b in WIN))
    return r

print("\n=== LIVE v2 (uji 2011-2026) ===")
ringkas("LIVE v2", V2I)

# ---------------- A. X014 SNR-lokasi (revenge dihitung ulang) ----------------
print("\n######## A. SKILL SNR · X014 SNR-lokasi (132 varian) ########")
Z, _ = sk.bangun(D)
arr = lambda zs: {k: np.array([z[k] for z in zs]) for k in ("tav", "exp", "lo", "hi")}
ZZ = dict(SW=arr([z for z in Z if z["jenis"].startswith("SWING")]),
          SWD=arr([z for z in Z if z["jenis"].startswith("SWING") and z["tf"] == "D1"]))
def ada(S, t, e, d, jr):
    ak = (S["tav"] <= t) & (S["exp"] > t)
    k = ak & ((S["lo"] <= e) & (S["hi"] >= e - jr) if d == 1 else (S["hi"] >= e) & (S["lo"] <= e + jr))
    return bool(k.any())
K6ALL = {int(x["t0"] // 86400): x for x in mm.trades_k6(D, A, F)}
ER = V2.er20_harian(D); TAB = V2.ambang_tabel(D, A, F)
def k6(x):
    k = K6ALL.get(int(x["t0"] // 86400))
    if k is None: return None
    thr = TAB.get(m.wib(k["t0"]).year, (None, None))[1]; er = ER.get(int(T[x["ip"]] + 3600) // 86400)
    return dict(k, strat="K6", w=V2.W_REZ if (thr is not None and er is not None and er > thr) else 1.0)
LOK = {}
for idx, x in enumerate(NR):
    if x["strat"] in ("MR", "KOMBO"):
        a = A[x["i0"] - 1]
        for jn in ("SW", "SWD"):
            for j in (0.75, 1.0, 1.5): LOK[(idx, jn, j)] = ada(ZZ[jn], x["t0"], x["e"], x["d"], j * a)
SA = {"v2": V2I}
for jn, j, komp, wi, wo in itertools.product(("SWD", "SW"), (0.75, 1.0, 1.5), (("MR", "KOMBO"), ("MR",)),
                                             (1.0, 1.25, 1.5), (0.0, 0.5, 1.0, "K6")):
    if wi == 1.0 and wo == 1.0: continue
    out = []
    for idx, x in enumerate(NR):
        if x["strat"] in komp:
            if LOK[(idx, jn, j)]: x = dict(x, w=x["w"] * wi)
            elif wo == "K6":
                k = k6(x)
                if k is not None: out.append(k)
                continue
            elif wo == 0.0: continue
            else: x = dict(x, w=x["w"] * wo)
        out.append(x)
    SA[f"{jn} j{j} {'+'.join(komp)} di{wi} luar{wo}"] = B.ke_inti(full(out))
print(f"varian {len(SA) - 1} + v2")
top = sorted(((skor(tr, 2021), k) for k, tr in SA.items() if k != "v2"), reverse=True)[:6]
print("-- 6 varian tetap terbaik menurut skor IS 2005-2021 (bukan bukti) --")
RA = [ringkas(f"  {k}", SA[k]) for _, k in top]
print("-- WALK-FORWARD --")
WA = wf("WF X014 semua", SA)
WA2 = wf("WF X014 hanya bobot (tanpa lewati)", {k: v for k, v in SA.items() if k == "v2" or "luar0.0" not in k})

# ---------------- B. X015 gap akhir pekan (sumber edge baru) ----------------
print("\n######## B. SUMBER EDGE BARU X015 · gap akhir pekan Senin 07:00 WIB ########")
HR = ((T // 3600) % 24).astype(int)
SEN = []                     # (q = candle 00:00 UTC Senin, close Jumat)
for f in np.flatnonzero(np.diff(T) > 40 * 3600) + 1:
    for q in range(f, min(f + 6, len(T) - 1)):
        if HR[q] == 0 and m.wib(T[q]).weekday() == 0:
            SEN.append((q, C[f - 1])); break
print(f"Senin dengan gap akhir pekan: {len(SEN)}")
hari_v2 = {int(x["t0"] // 86400) for x in NR}
def gap_trades(g, k, arah):
    out = []
    for q, cf in SEN:
        if q < 500: continue
        a = A[q - 1]; gp = C[q - 1] - cf
        if abs(gp) < g * a or a <= 0: continue
        d = (-1 if gp > 0 else 1) if arah == "fade" else (1 if gp > 0 else -1)
        e = O[q]; dist = k * a
        tp = cf if arah == "fade" else None
        if arah == "fade" and (tp - e) * d <= 0.1 * a: continue      # gap sudah tertutup saat 07:00
        ex, t1, why = smm._kelola(D, q, d, e, e - d * dist, tp)
        out.append(dict(d=d, e=e, ex=ex, r0=dist, t0=T[q], t1=t1, why=why, w=1.0, i0=q, ip=q - 1, R=(ex - e) * d / dist, strat="GAP"))
    return out
print("-- mandiri (tanpa v2), 2005-2026 dan per periode, R/trade bersih biaya --")
GAPS = {}
for g, k, arah in itertools.product((0.25, 0.5, 1.0, 1.5), (1.0, 1.5, 2.0), ("fade", "ikut")):
    tr = gap_trades(g, k, arah); GAPS[(g, k, arah)] = tr
    rr = lambda xs: np.mean([x["R"] - 0.4 / x["r0"] for x in xs]) if xs else float("nan")
    p1 = [x for x in tr if yr(x["t0"]) <= 2014]; p2 = [x for x in tr if 2015 <= yr(x["t0"]) <= 2021]; p3 = [x for x in tr if yr(x["t0"]) >= 2022]
    wr = np.mean([x["R"] - 0.4 / x["r0"] > 0 for x in tr]) if tr else 0
    print(f"  g{g} sl{k} {arah:<4}: n {len(tr):4d} · WR {wr:.0%} · R/trade {rr(tr):+.3f} · 05-14 {rr(p1):+.3f} · 15-21 {rr(p2):+.3f} · 22-26 {rr(p3):+.3f}")
SB = {"v2": V2I}
for (g, k, arah), tr in GAPS.items():
    isi = [x for x in tr if int(x["t0"] // 86400) not in hari_v2]
    SB[f"isi g{g} sl{k} {arah}"] = B.ke_inti(full(sorted(NR + isi, key=lambda x: x["t0"])))
    if arah == "fade":
        hg = {int(x["t0"] // 86400) for x in tr}
        SB[f"prior g{g} sl{k} {arah}"] = B.ke_inti(full(sorted([x for x in NR if int(x["t0"] // 86400) not in hg] + tr, key=lambda x: x["t0"])))
print(f"varian integrasi {len(SB) - 1} + v2")
top = sorted(((skor(tr, 2021), k) for k, tr in SB.items() if k != "v2"), reverse=True)[:4]
print("-- 4 varian tetap terbaik IS 2005-2021 (bukan bukti) --")
for _, k in top: ringkas(f"  {k}", SB[k])
WB = wf("WF X015 gap", SB)
ringkas("tetap: isi g0.5 sl1.5 fade (a priori)", SB["isi g0.5 sl1.5 fade"])

# ---------------- C. Alarm: MR & OCO ----------------
print("\n######## C. ALARM · PF bergulir per strategi v2 & runtun ########")
now = T[-1]
for st in ("KOMBO", "MR", "K6", "SUS", "OCO", "REV"):
    xs = [x for x in V2I if x["strat"] == st]
    def pf(h):
        r = [x["r"] for x in xs if now - h * 86400 <= x["t1"] <= now]
        g, l = sum(v for v in r if v > 0), -sum(v for v in r if v < 0)
        return f"{len(r):3d} tr PF {g / l if l else float('inf'):.2f} R {sum(r):+.1f}"
    r_all = [x["r"] for x in xs]
    print(f"  {st:<5} 90h {pf(90)} · 180h {pf(180)} · 365h {pf(365)} · semua n {len(xs)} R/trade {np.mean(r_all) if r_all else 0:+.3f}")
oco = sorted([x for x in V2T if x["strat"] == "OCO"], key=lambda x: x["t0"])
if oco:
    wr = np.mean([x["R"] > 0 for x in oco]); print(f"OCO v2 historis n {len(oco)} WR {wr:.0%} · peluang 3 SL beruntun (iid) {(1 - wr) ** 3:.0%}")
    run = mx = 0; runs = collections.Counter()
    for x in oco:
        run = run + 1 if x["R"] <= 0 else 0
        if x["R"] > 0 and run == 0: pass
        mx = max(mx, run)
    print(f"  runtun kalah OCO terpanjang historis: {mx}")
    # porsi SL OCO menurut tren H1 (searah EMA200) & ATR rel
    E = np.empty(len(C)); E[0] = C[0]; aa = 2 / 201
    for i in range(1, len(C)): E[i] = aa * C[i] + (1 - aa) * E[i - 1]
    cA = np.cumsum(np.insert(A, 0, 0.0))
    def arel(i): return A[i] / ((cA[i] - cA[i - 480]) / 480) if i >= 480 else np.nan
    grp = collections.defaultdict(list)
    for x in oco:
        i = x.get("ip") if x.get("ip") is not None else x["i0"] - 1
        se = (C[i] > E[i]) == (x["d"] == 1); ar = arel(i)
        b = "0,9-1,3" if 0.9 <= ar < 1.3 else ("<0,9" if ar < 0.9 else "≥1,3")
        grp[("searah" if se else "lawan", b)].append(x)
    for kk in sorted(grp):
        xs = grp[kk]; print(f"  OCO {kk[0]:<6} ATRrel {kk[1]:<7}: n {len(xs):4d} · SL {np.mean([x.get('why') == 'SL' for x in xs]):.0%} · R/trade {np.mean([x['R'] - 0.4 / x['r0'] for x in xs]):+.3f}")
mrw = collections.defaultdict(float)
for x in V2I:
    if x["strat"] == "MR" and x["t1"] >= now - 70 * 86400: mrw[m.wib(x["t1"]).strftime("%G-W%V")] += x["r"]
print("MR per minggu (10 minggu, R):", dict(sorted(mrw.items())))
