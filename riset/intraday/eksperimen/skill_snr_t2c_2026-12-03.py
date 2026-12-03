"""SKILL 1 SNR tahap 2 BISA MEMAKAI (T10) intraday · 3 Des 2026 sesi dorong. Putaran 3 = DEFINISI/CARA PAKAI BARU (KURIKULUM butir 4):
SNR sebagai PENEMPATAN TP/SL (belum pernah diuji di intraday; filter & bobot gagal: I-30/35/36/39/43/47).
Pelajaran tahap 1 intraday/crypto: level PERIODE & SWING-D1 lebih sering DITEMBUS daripada dipantulkan.
Hipotesis DIKUNCI sebelum hasil (modul A / B / AB × level PERIODE / SWING-D1 / dua):
  CAP-b   : level LAWAN di jalur TP (antara harga masuk dan TP) -> TP = level - b ATR (b 0 / 0,25), hanya bila TP baru >= 0,5x jarak asli
  EXT-e   : (arah tembus) level di jalur TP -> TP = level + e ATR bila itu lebih jauh dari TP asli (e 0,25 / 0,5), maks 2x jarak asli
  SLLV    : level SEARAH di belakang harga masuk (support di bawah long) dalam 0,5-1,5x jarak SL asli -> SL = level - 0,25 ATR
            (lebih dalam karena level sering ditembus = SL di balik level + ruang); R dinormalkan ke jarak SL baru (risiko tetap 1%)
ATR = ATR yang dipakai modul (A: ATR 15m, B: ATR H1). Seleksi WF = rasio (sama dengan sesi revenge 3 Des), gerbang P_rasio WF >= 0,90
DAN stres 0,03R >= 0,90 (TIDAK dilonggarkan, pemilik 3 Des).
Pemakaian: python riset/intraday/eksperimen/sesi_2026-12-03c.py <repo> <data> <out_dir>"""
import bisect, calendar, collections, json, os, sys, time
REPO, DATA, OUT = sys.argv[1:4]
sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "riset"))
import numpy as np
import backtest_intraday as bi, pit, signal_bot as sb, signifikansi as sg

os.makedirs(OUT, exist_ok=True)
P0 = dict(bi.PARAM)
YEARS = list(range(2020, 2027))
ts = lambda y: calendar.timegm((y, 1, 1, 0, 0, 0))
yr_of = lambda t: time.gmtime(t).tm_year

pit._load(DATA)
ALL = sorted({c for m in pit._SNAP for c in pit.ranked(DATA, m)[:70]} | set(sb.COINS))
H1, M15 = bi.load(DATA, ALL)
first = {c: int(D["T"][900]) for c, D in M15.items() if len(D["T"]) > 900}
uni = pit.universe_fn(DATA, lambda c, t: c in first and c in H1 and first[c] <= t)
BTC = bi.btc_regime_fn(H1)
rank_fn = lambda c, t: uni(t).index(c) if c in uni(t) else 999
print(f"koin dimuat {len(M15)}", flush=True)


# ---- level
LV = {}
for c, G in H1.items():
    d_ = G["T"] // 86400; w_ = (d_ + 3) // 7; tab = []
    for key, need in ((d_, 20), (w_, 140)):
        hi, lo = {}, {}
        u, inv = np.unique(key, return_inverse=True); cnt = np.bincount(inv)
        mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
        for k, kk in enumerate(u):
            if cnt[k] >= need: hi[int(kk)], lo[int(kk)] = float(mx[k]), float(mn[k])
        tab += [hi, lo]
    LV[c] = tab
SW = {}
for c, G in H1.items():
    d_ = G["T"] // 86400; u, inv = np.unique(d_, return_inverse=True); cnt = np.bincount(inv)
    mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
    ok = cnt >= 20; u, mx, mn = u[ok], mx[ok], mn[ok]; px, on = [], []
    for i in range(3, len(u) - 3):
        t_on = int(u[i + 3]) * 86400 + 86400
        if mx[i] == mx[i - 3:i + 4].max(): px.append(mx[i]); on.append(t_on)
        if mn[i] == mn[i - 3:i + 4].min(): px.append(mn[i]); on.append(t_on)
    SW[c] = (np.array(px, float), np.array(on, np.int64))
def lv_periode(c, t):
    dh, dl, wh, wl = LV[c]; d_ = t // 86400; w_ = (d_ + 3) // 7
    return [x for x in (dh.get(d_ - 1), dl.get(d_ - 1), wh.get(w_ - 1), wl.get(w_ - 1)) if x is not None]
def lv_swing(c, t):
    px, on = SW[c]; m = (on <= t) & (on + 30 * 86400 > t); return list(px[m])
LVF = {"periode": lv_periode, "swing": lv_swing, "dua": lambda c, t: lv_periode(c, t) + lv_swing(c, t)}

def ubah(cara, jenis, modul):
    """kembalikan fungsi (c, t, d, lim, r0, tp, atr, m) -> (r0, tp)."""
    f = LVF[jenis]
    def g(c, t, d, lim, r0, tp, atr, m):
        if m not in modul: return r0, tp
        L = f(c, t); dist = d * (tp - lim)
        if cara.startswith("CAP"):
            b = float(cara.split("-")[1]); jalur = [x for x in L if 0 < d * (x - lim) < dist]
            if jalur:
                x = min(jalur, key=lambda x: d * (x - lim)); nt = x - d * b * atr
                if d * (nt - lim) >= 0.5 * dist: return r0, nt
            return r0, tp
        if cara.startswith("EXT"):
            e = float(cara.split("-")[1]); jalur = [x for x in L if 0 < d * (x - lim) < dist]
            if jalur:
                x = max(jalur, key=lambda x: d * (x - lim)); nt = x + d * e * atr
                if dist < d * (nt - lim) <= 2 * dist: return r0, nt
            return r0, tp
        if cara == "SLLV":
            bel = [x for x in L if 0.5 * r0 <= d * (lim - x) <= 1.5 * r0]
            if bel:
                x = min(bel, key=lambda x: d * (lim - x)); return d * (lim - x) + 0.25 * atr, tp
            return r0, tp
        return r0, tp
    return g
NOP = lambda c, t, d, lim, r0, tp, atr, m: (r0, tp)

def gen_A(P, ub=NOP):
    out = []
    for c, D in M15.items():
        T, C, A, R2, R14, reg = D["T"], D["C"], D["A"], D["R2"], D["R14"], D["reg"]; nxt = 0
        for i in np.flatnonzero((reg == 1) & ((R2 < 5) | (R14 < 30)) & (A / C >= P["A_VMIN"])):
            if i < max(nxt, 900) or i + 1 >= len(T) or T[i] < P["START"]: continue
            t1 = int(T[i + 1])
            if rank_fn(c, t1) >= P["A_RANK_MAX"] or (P["A_BTC"] and BTC(t1) != 1): continue
            lim, r0 = C[i] - P["A_OFF"] * A[i], P["A_SL"] * A[i]
            r0, tp = ub(c, t1, 1, float(lim), float(r0), float(lim + P["A_TP_R"] * r0), float(A[i]), "A")
            r, nxt = bi.sim(D, i + 1, 1, lim, r0, tp, P["A_VALID_MIN"] // 15, P["A_HOLD_JAM"] * 4, None, P)
            out.append(dict(r, t=t1, c=c, m="A", d=1, lim=float(lim), atr=float(A[i])))
    return out

def gen_B(P, ub=NOP):
    out = []
    for c, D in M15.items():
        T = D["T"]; G = H1[c]; GA = G["A"]; nxt = 0
        for i in np.flatnonzero(T % 86400 == 0):
            if i < max(nxt, 900) or T[i] < P["START"]: continue
            k = D["h1"].get(int(T[i]) - 3600)
            if k is None or k < 400: continue
            a = GA[k]; vr = a / GA[k - 336:k].mean(); tr = int(G["reg"][k])
            if vr < P["B_VR"] or a / G["C"][k] < P["B_ATRP"] or tr == 0: continue
            if P["B_BTC"] and int(G["btc"][k]) != tr: continue
            if tr == -1 and (not P["B_SHORT"] or (bi.funding_avg72(G, int(G["T"][k])) or 0) <= 0): continue
            o = D["O"][i]; lim = o - tr * P["B_K"] * a
            r0, tp = ub(c, int(T[i]), tr, float(lim), float(P["B_SL"] * a), float(lim + tr * P["B_TPF"] * P["B_K"] * a), float(a), "B")
            r, nxt = bi.sim(D, i, tr, lim, r0, tp, P["B_VALID_JAM"] * 4, P["B_HOLD_JAM"] * 4, None, P)
            out.append(dict(r, t=int(T[i]), c=c, m="B", d=tr, lim=float(lim), atr=float(a)))
    return out

def portfolio(ords, P):
    rank_of = lambda o: uni(o["t"]).index(o["c"])
    ords = [o for o in ords if o["c"] in uni(o["t"])]
    ev = sorted(ords, key=lambda o: (o["t"], rank_of(o)))
    pend, pos, sent, taken = [], [], [], []
    def settle(now):
        nonlocal pend, pos
        while True:
            cand = [(o["t_fill"], rank_of(o), k) for k, (_, o) in enumerate(pend) if o["filled"] and o["t_fill"] < now]
            if not cand: break
            tf, _, k = min(cand); o = pend[k][1]
            pos = [(e, c) for e, c in pos if e > tf]
            pend = [p for p in pend if p[1] is not o and p[0] > tf]
            if len(pos) < P["CAP"]:
                pos.append((o["t_exit"], o["c"])); taken.append(o)
                if len(pos) >= P["CAP"]: pend = []
        pend = [p for p in pend if p[0] > now]; pos = [(e, c) for e, c in pos if e > now]
    for o in ev:
        settle(o["t"])
        if o["c"] in {c for _, c in pos} | {x["c"] for _, x in pend} or len(pend) >= P["PEND"] or len(pos) >= P["CAP"]: continue
        sent.append(o); pend.append(((o["t_fill"] + 1) if o["filled"] else o["t_exp"], o))
    settle(2_000_000_000)
    return sent, sorted(taken, key=lambda o: o["t_exit"])

def per_tahun(t):
    yr = collections.defaultdict(float)
    for o in t: yr[yr_of(o["t"])] += o["R"]
    return {y: round(yr.get(y, 0.0), 1) for y in YEARS}
def seg(t, y0, y1): return [o for o in t if y0 <= yr_of(o["t"]) <= y1]
def rasio(t, y0, y1):
    s = seg(t, y0, y1)
    if not s: return 0.0
    day = collections.defaultdict(float)
    for o in s: day[o["t_exit"] // 86400] += o["R"]
    eq = np.cumsum([day[k] for k in sorted(day)]); dd = float((np.maximum.accumulate(np.concatenate([[0], eq]))[1:] - eq).max())
    return (sum(o["R"] for o in s) / (y1 - y0 + 1)) / max(dd, 1.0)


t0 = time.time()
BASE = portfolio(gen_A(P0) + gen_B(P0), P0); S0 = bi.stats(BASE[1], BASE[0])
print(f"JUARA PIT: n {S0['n']} R {S0['totR']} PF {S0['pf']} WR {S0['win']} DD {S0['maxDD']} beruntun {S0['kalah_beruntun']} th {per_tahun(BASE[1])}", flush=True)
RES = {"off": BASE}; MOD = {}; FAM = collections.OrderedDict()
CA = {}
for modul in ("A", "B", "AB"):
    for jenis in ("periode", "swing", "dua"):
        for cara in ("CAP-0", "CAP-0.25", "EXT-0.25", "EXT-0.5", "SLLV"):
            nm = f"{cara}-{jenis}-{modul}"; ub = ubah(cara, jenis, modul)
            RES[nm] = portfolio((gen_A(P0, ub) if "A" in modul else gen_A(P0)) + (gen_B(P0, ub) if "B" in modul else gen_B(P0)), P0)
            FAM.setdefault(cara.split("-")[0], []).append(nm)
    print(f"  modul {modul} selesai ({time.time()-t0:.0f}s)", flush=True)
print("\n######## SEMUA VARIAN (semua periode)")
for nm in [n for v in FAM.values() for n in v]:
    S = bi.stats(RES[nm][1], RES[nm][0]); pt = per_tahun(RES[nm][1])
    print(f"  {nm:<22} n {S['n']} R {S['totR']:+.1f} PF {S['pf']} WR {S['win']} DD {S['maxDD']} beruntun {S['kalah_beruntun']} minus {sum(v < 0 for v in pt.values())} rasio22+ {rasio(RES[nm][1], 2022, 2026):.2f} (juara {rasio(BASE[1], 2022, 2026):.2f})")
JEN = (("pilih<=2021", 2020, 2021, 2022, 2023), ("pilih<=2023", 2020, 2023, 2024, 2025), ("pilih<=2025", 2020, 2025, 2026, 2026))
def skor(t, y0, y1):
    pt = per_tahun(t); return (-sum(pt[y] <= 0 for y in range(y0, y1 + 1)), round(rasio(t, y0, y1), 4))
lap = {"juara": S0}
def wf(nama, vs):
    print(f"\n######## WALK-FORWARD {nama} ({len(vs)} varian + off)", flush=True)
    uji_c, uji_j, uji_r, pil = [], [], [], []
    for jn, a0, a1, b0, b1 in JEN:
        sk = sorted(((skor(RES[nm][1], a0, a1), nm) for nm in ["off"] + vs), reverse=True)
        pilih = sk[0][1]; pil.append(pilih)
        print(f"  {jn}: teratas " + " · ".join(f"{nm} ({-s[0]} minus, rasio {s[1]:.3f})" for s, nm in sk[:4]) +
              f" | off peringkat {[nm for _, nm in sk].index('off') + 1}/{len(sk)} -> PILIH {pilih}")
        uji_c += seg(RES[pilih][1], b0, b1); uji_j += seg(BASE[1], b0, b1)
        pass
    sc = bi.stats(sorted(uji_c, key=lambda o: o["t_exit"])); sj = bi.stats(sorted(uji_j, key=lambda o: o["t_exit"]))
    sig = sg.banding([(o["t_exit"], o["R"]) for o in uji_j], [(o["t_exit"], o["R"]) for o in uji_c], ts(2022), None)
    sgs = sg.banding([(o["t_exit"], o["R"] - 0.03) for o in uji_j], [(o["t_exit"], o["R"] - 0.03) for o in uji_c], ts(2022), None)
    pr = {y: 0 for y in range(2020, 2027)}
    print(f"  UJI 2022-26: penantang n {sc['n']} R {sc['totR']:+.1f} PF {sc['pf']} WR {sc['win']} DD {sc['maxDD']} beruntun {sc['kalah_beruntun']}"
          f" | juara n {sj['n']} R {sj['totR']:+.1f} PF {sj['pf']} DD {sj['maxDD']} beruntun {sj['kalah_beruntun']}")
    print(f"  P_rasio {sig['P_rasio_lebih_baik']} P_R {sig['P_R_lebih_baik']} pen {sig['penantang']} jua {sig['juara']}")
    print(f"  STRES -0,03R/trade: P_rasio {sgs['P_rasio_lebih_baik']} pen {sgs['penantang']} jua {sgs['juara']}", flush=True)
    for nm in [x for x in dict.fromkeys(pil) if x != "off"]:
        s, t = RES[nm]; S = bi.stats(t, s)
        print(f"    {nm:<28} semua n {S['n']} PF {S['pf']} WR {S['win']} DD {S['maxDD']} beruntun {S['kalah_beruntun']} th {per_tahun(t)}")
    lap[nama] = dict(pilih=pil, P=sig["P_rasio_lebih_baik"], P_R=sig["P_R_lebih_baik"], stres=sgs["P_rasio_lebih_baik"],
                     pen=sc, jua=sj, rev_tahun=pr)
    return sig["P_rasio_lebih_baik"]
for fam, vs in FAM.items(): wf(fam, vs)
wf("SEMUA cara SNR", [n for v in FAM.values() for n in v])
print("\n######## PASCA-HOC 2022+ (TIDAK dipakai keputusan)")
ph = []
for nm in [n for v in FAM.values() for n in v]:
    g = sg.banding([(o["t_exit"], o["R"]) for o in BASE[1]], [(o["t_exit"], o["R"]) for o in RES[nm][1]], ts(2022), None, sims=1000)
    ph.append((g["P_rasio_lebih_baik"], nm, g["penantang"]))
ph.sort(reverse=True)
for p, nm, pen in ph[:8]: print(f"  {nm:<22} P {p} {pen}")
print(f"  porsi P >= 0,90: {sum(p >= 0.9 for p, *_ in ph)}/{len(ph)} · >= 0,5: {sum(p >= 0.5 for p, *_ in ph)}/{len(ph)}")
lap["pasca"] = ph[:8]
json.dump(lap, open(f"{OUT}/sesi_2026-12-03c.json", "w"), indent=1, default=str)
print(f"SELESAI ({(time.time()-t0)/60:.1f} mnt)")
