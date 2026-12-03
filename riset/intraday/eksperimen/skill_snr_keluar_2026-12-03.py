"""SKILL SNR · TAHAP 2 PUTARAN 4 (intraday, 3 Des 2026) — SNR sebagai ACUAN KELUAR (lapisan manajemen keluar) di atas versi
milestone (juara v3 + I-51 revenge A, sl1 tp1 h8 w1, slot sendiri CAP 1). DIDAFTARKAN SEBELUM MELIHAT HASIL.
Replay penuh PIT (daftar koin sesuai masanya) seperti sesi_2026-12-03.py; lapisan keluar dijalankan pada jalur candle 15m antara isi
dan keluar asli (keluar hanya bisa LEBIH AWAL; slot portofolio tetap dipakai sampai keluar asli = konservatif, tidak ada trade tambahan).
Level (dari candle H1 yang sudah tutup, dibekukan saat isi): PER = high/low hari UTC & minggu (Senin) sebelumnya; SW = pivot fraktal D1
n=3 (konfirmasi 3 hari, umur <= 120 hari); ALL = gabungan. "Di depan" = sisi untung dari harga isi, jarak >= 0,15R.
Keluarga F (TANPA SNR, pembanding wajib = "versi sama tanpa SNR"): kunci b/k (SL ke +0,1R setelah +b R) dan/atau parsial 50% di +p R:
  F1 b0,5 · F2 b1,0 · F3 p0,5 · F4 p1,0 · F5 b0,5+p1,0.
Keluarga S (SNR) — hipotesis:
  H1 A  : parsial 50% di level pertama di depan (limit di level), bila 0,25R <= jarak < TP asli; tanpa level → tanpa parsial.
  H2 B  : trailing: tiap candle 15m TUTUP melewati level di depan → SL sisa ke level − 0,1R (candle berikutnya; tidak pernah mundur).
  H3 L  : kunci dipicu SNR: setelah candle 15m tutup melewati level pertama di depan → SL ke +0,1R.
  H4 AB : A + B.  Grid S = {PER, SW, ALL} × {A, B, L, AB} = 12 varian. Total varian dinilai: 5 F + 12 S + off.
Anti-optimis: candle isi tidak dipakai untuk untung; STOP dicek dulu tiap candle; parsial tidak dihitung di candle keluar; gap → open;
  biaya: parsial = maker 0,02% sisi keluar, keluar stop baru = taker 0,07% (+ maker isi), dalam R = %·harga/r0; funding tetap dari asli.
WF (sama sesi_2026-12-03.py): berlabuh pilih 2020-21→uji 2022-23, 2020-23→2024-25, 2020-25→2026; skor (−tahun minus, rasio R/thn:DD).
  WF_S = pilih dalam S; WF_F = pilih dalam F (aturan sama). GERBANG LULUS: banding(WF_F, WF_S) P_rasio >= 0,90 DAN stres −0,03R >= 0,90
  DAN tidak ada target T1/T3-T7 memburuk. Dilaporkan juga P vs versi milestone tanpa lapisan (off) dan vs juara v3 (tanpa I-51).
Pemakaian: python riset/intraday/eksperimen/skill_snr_keluar_2026-12-03.py <repo> <data> <out_dir>"""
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
_prep0 = bi.prep
def _prep_hemat(rows):          # hemat memori (batas 4,5 GB): RSI float32, rezim int8; harga/ATR tetap float64
    D = _prep0(rows); D["R2"] = D["R2"].astype(np.float32); D["R14"] = D["R14"].astype(np.float32); D["reg"] = D["reg"].astype(np.int8)
    return D
bi.prep = _prep_hemat
ALL = sorted({c for m in pit._SNAP for c in pit.ranked(DATA, m)[:70]} | set(sb.COINS))
H1, M15 = bi.load(DATA, ALL)
first = {c: int(D["T"][900]) for c, D in M15.items() if len(D["T"]) > 900}
uni = pit.universe_fn(DATA, lambda c, t: c in first and c in H1 and first[c] <= t)
BTC = bi.btc_regime_fn(H1)
rank_fn = lambda c, t: uni(t).index(c) if c in uni(t) else 999
print(f"koin dimuat {len(M15)}", flush=True)

def gen_A(P):
    out = []
    for c, D in M15.items():
        T, C, A, R2, R14, reg = D["T"], D["C"], D["A"], D["R2"], D["R14"], D["reg"]; nxt = 0
        for i in np.flatnonzero((reg == 1) & ((R2 < 5) | (R14 < 30)) & (A / C >= P["A_VMIN"])):
            if i < max(nxt, 900) or i + 1 >= len(T) or T[i] < P["START"]: continue
            t1 = int(T[i + 1])
            if rank_fn(c, t1) >= P["A_RANK_MAX"] or (P["A_BTC"] and BTC(t1) != 1): continue
            lim, r0 = C[i] - P["A_OFF"] * A[i], P["A_SL"] * A[i]
            r, nxt = bi.sim(D, i + 1, 1, lim, r0, lim + P["A_TP_R"] * r0, P["A_VALID_MIN"] // 15, P["A_HOLD_JAM"] * 4, None, P)
            out.append(dict(r, t=t1, c=c, m="A", d=1, lim=float(lim), atr=float(A[i]), r0=float(r0), w=1.0))
    return out

def gen_B(P):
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
            r, nxt = bi.sim(D, i, tr, lim, P["B_SL"] * a, lim + tr * P["B_TPF"] * P["B_K"] * a, P["B_VALID_JAM"] * 4, P["B_HOLD_JAM"] * 4, None, P)
            out.append(dict(r, t=int(T[i]), c=c, m="B", d=tr, lim=float(lim), atr=float(a), r0=float(P["B_SL"] * a), w=1.0))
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

def sim_mkt(D, i0, d, r0, tp_a, hold_bars, P):
    T, O, H, L, C = D["T"], D["O"], D["H"], D["L"], D["C"]; n = len(T)
    fill = float(O[i0]); sl, tp = fill - d * r0, fill + d * tp_a
    for j in range(i0, min(i0 + hold_bars, n)):
        if (d == 1 and L[j] <= sl) or (d == -1 and H[j] >= sl):
            px = sl if j == i0 else (min(sl, O[j]) if d == 1 else max(sl, O[j])); cx, why = P["TAKER"], "SL"; break
        if (d == 1 and H[j] >= tp) or (d == -1 and L[j] <= tp):
            if j == i0 and d * (C[j] - tp) < 0: continue
            px, cx, why = tp, P["MAKER"], "TP"; break
    else:
        j = min(i0 + hold_bars, n) - 1; px, cx, why = C[j], P["TAKER"], "WAKTU"
    pnl = d * (px - fill) - (P["TAKER"] + cx) / 100 * fill - bi.funding_cost(D, int(T[i0]), int(T[j]), d) * fill
    return dict(filled=True, t_exp=int(T[i0]) + 900, t_fill=int(T[i0]), t_exit=int(T[j]) + 900, R=float(pnl / r0), why=why,
                entry=fill, exit=float(px)), j + 1

def ada_futures(c, t):
    ts_ = H1[c]["fb"][0]
    return bool(ts_) and ts_[0] < t

def gen_REV(base_taken, slm, tpm, hold_jam, modul, w):
    """Revenge 'lanjut': setelah posisi juara (modul pemicu) kena SL -> market searah di open 15m berikutnya, risiko w x 1%."""
    out = []
    for o in base_taken:
        if o["why"] != "SL" or o["m"] not in modul: continue
        D = M15[o["c"]]; i = int(np.searchsorted(D["T"], o["t_exit"]))
        if i >= len(D["T"]) or D["T"][i] != o["t_exit"]: continue
        d = o["d"]
        if d == -1 and not ada_futures(o["c"], o["t_exit"]): continue
        G = H1[o["c"]]; k = bisect.bisect_right(G["T"], o["t"] - 3600) - 1
        r0 = slm * float(G["A"][k]); r, _ = sim_mkt(D, i, d, r0, tpm * r0, hold_jam * 4, P0)
        r["R"] *= w
        out.append(dict(r, t=int(o["t_exit"]), c=o["c"], m="R", d=d, pemicu=o["m"], r0=float(r0), w=w))
    return out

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
A0 = gen_A(P0); B0 = gen_B(P0); print(f"order A {len(A0)} · B {len(B0)} ({time.time()-t0:.0f}s)", flush=True)
BASE = portfolio(A0 + B0, P0)
RV = portfolio(gen_REV(BASE[1], 1.0, 1.0, 8, "A", 1.0), dict(P0, CAP=1, PEND=1))
MS = sorted(BASE[1] + RV[1], key=lambda o: o["t_exit"])
S0 = bi.stats(BASE[1]); SM = bi.stats(MS)
print(f"JUARA PIT n {S0['n']} PF {S0['pf']} DD {S0['maxDD']} | MILESTONE (+I-51) n {SM['n']} PF {SM['pf']} WR {SM['win']} DD {SM['maxDD']} beruntun {SM['kalah_beruntun']} th {per_tahun(MS)}", flush=True)

LV = {}
def level_koin(c):
    if c in LV: return LV[c]
    G = H1[c]; T = np.asarray(G["T"], np.int64); Hh = np.asarray(G["H"], float); Ll = np.asarray(G["L"], float)
    day = T // 86400; ud, st = np.unique(day, return_index=True)
    DH = np.maximum.reduceat(Hh, st); DL = np.minimum.reduceat(Ll, st)
    uw, sw = np.unique((ud + 3) // 7, return_index=True); WH = np.maximum.reduceat(DH, sw); WL = np.minimum.reduceat(DL, sw)
    n = 3; piv = []
    for i in range(n, len(ud) - n):
        if DH[i] == DH[i - n:i + n + 1].max(): piv.append(((ud[i + n] + 1) * 86400, DH[i], ud[i]))
        if DL[i] == DL[i - n:i + n + 1].min(): piv.append(((ud[i + n] + 1) * 86400, DL[i], ud[i]))
    piv.sort()
    LV[c] = dict(ud=ud, DH=DH, DL=DL, uw=uw, WH=WH, WL=WL, pt=np.array([p[0] for p in piv]), pp=np.array([p[1] for p in piv]), pd_=np.array([p[2] for p in piv]))
    return LV[c]

def level_di(c, t0_, jenis):
    v = level_koin(c); out = []; d0 = t0_ // 86400
    if jenis in ("PER", "ALL"):
        j = np.searchsorted(v["ud"], d0) - 1
        if j >= 0: out += [v["DH"][j], v["DL"][j]]
        j = np.searchsorted(v["uw"], (d0 + 3) // 7) - 1
        if j >= 0: out += [v["WH"][j], v["WL"][j]]
    if jenis in ("SW", "ALL"):
        m = (v["pt"] <= t0_) & (v["pd_"] >= d0 - 120); out += list(v["pp"][m])
    return np.array(out, float)

def lapis1(o, jenis=None, mode=None, b=None, k=0.1, p=None, f=0.5, buf=0.1):
    if not o.get("filled", True) or o.get("entry") is None or not o.get("r0"): return o
    D = M15[o["c"]]; T = D["T"]; i0 = int(np.searchsorted(T, o["t_fill"])); i1 = int(np.searchsorted(T, o["t_exit"] - 900))
    s = slice(i0, max(i1 + 1, i0 + 1)); TT, O, H, L, C = T[s], D["O"][s], D["H"][s], D["L"][s], D["C"][s]
    e, d, r0, w = o["entry"], o["d"], o["r0"], o.get("w", 1.0)
    fee = e / r0 / 100
    fav = (H - e) / r0 if d == 1 else (e - L) / r0
    adv = (L - e) / r0 if d == 1 else (e - H) / r0
    opn = (O - e) * d / r0; cls = (C - e) * d / r0
    tp_asli = (o["exit"] - e) * d / r0 if o["why"] == "TP" else 99.0
    lv = []
    if jenis:
        a = level_di(o["c"], o["t_fill"], jenis); rr = (a - e) * d / r0
        lv = sorted(set(np.round(rr[rr >= 0.15], 6)))
    tp = p
    if mode in ("A", "AB"):
        c_ = [l for l in lv if 0.25 <= l < tp_asli]
        tp = c_[0] if c_ else None
    lock = nlock = False; trail = ntrail = -np.inf
    part = False; r_part = 0.0; sisa = 1.0; r_rest = None; t_out = None
    for j in range(len(TT)):
        lock = lock or nlock; trail = max(trail, ntrail)
        st = max(k if lock else -np.inf, trail)
        if j > 0 and st > -np.inf:
            if opn[j] <= st: r_rest, t_out = max(opn[j], -1.0) - (0.02 + 0.07) * fee, int(TT[j]) + 900; break
            if adv[j] <= st: r_rest, t_out = st - (0.02 + 0.07) * fee, int(TT[j]) + 900; break
        if j == 0: continue
        if tp is not None and not part and fav[j] >= tp and tp < tp_asli:
            r_part, sisa, part = f * (tp - 0.04 * fee), 1 - f, True
        if b is not None and fav[j] >= b: nlock = True
        if lv and mode in ("B", "AB", "L"):
            br = [l for l in lv if cls[j] > l]
            if br:
                if mode == "L": nlock = True
                else: ntrail = max(ntrail, br[-1] - buf)
    if r_rest is None: return dict(o, R=r_part * w + sisa * o["R"])
    return dict(o, R=w * (r_part + sisa * r_rest), t_exit=min(max(t_out, o["t_fill"] + 900), o["t_exit"]))

def lapis(**kw): return sorted([lapis1(o, **kw) for o in MS], key=lambda o: o["t_exit"])
FAM = {"F": {"F1 b0.5": dict(b=0.5), "F2 b1.0": dict(b=1.0), "F3 p0.5": dict(p=0.5), "F4 p1.0": dict(p=1.0), "F5 b0.5+p1.0": dict(b=0.5, p=1.0)}, "S": {}}
for jen in ("PER", "SW", "ALL"):
    for mode in ("A", "B", "L", "AB"):
        FAM["S"][f"S {jen} {mode}"] = dict(jenis=jen, mode=mode, k=0.1)
RES = {"off": MS}
for fam in FAM.values():
    for nm, kw in fam.items(): RES[nm] = lapis(**kw)
print(f"{len(RES)} calon ({time.time()-t0:.0f}s)", flush=True)
ref_off = [o for o in MS if o["t"] >= ts(2022)]
for nm, t in RES.items():
    S = bi.stats(t); g = sg.banding([(o["t_exit"], o["R"]) for o in ref_off], [(o["t_exit"], o["R"]) for o in t if o["t"] >= ts(2022)], ts(2022), None, sims=1000)
    print(f"  {nm:<16} n {S['n']} R {S['totR']:+.1f} PF {S['pf']} WR {S['win']} DD {S['maxDD']} beruntun {S['kalah_beruntun']} th {per_tahun(t)} | tetap 2022-26 vs off P {g['P_rasio_lebih_baik']}", flush=True)

JEN = (("pilih<=2021", 2020, 2021, 2022, 2023), ("pilih<=2023", 2020, 2023, 2024, 2025), ("pilih<=2025", 2020, 2025, 2026, 2026))
def skor(t, y0, y1):
    pt = per_tahun(t); return (-sum(pt[y] <= 0 for y in range(y0, y1 + 1)), round(rasio(t, y0, y1), 4))
def wf(nama, vs):
    uji, pil = [], []
    for jn, a0, a1, b0, b1 in JEN:
        sk = sorted(((skor(RES[nm], a0, a1), nm) for nm in vs), reverse=True); pil.append(sk[0][1])
        print(f"  {nama} {jn}: " + " · ".join(f"{nm} ({-s[0]} minus, rasio {s[1]:.3f})" for s, nm in sk[:3]), flush=True)
        uji += seg(RES[sk[0][1]], b0, b1)
    return sorted(uji, key=lambda o: o["t_exit"]), pil
WS, pS = wf("WF_S", list(FAM["S"])); WF_, pF = wf("WF_F", list(FAM["F"]))
J22 = seg(BASE[1], 2022, 2026); M22 = seg(MS, 2022, 2026)
lap = dict(pilih_S=pS, pilih_F=pF)
for nm, t in (("WF_S", WS), ("WF_F", WF_), ("milestone", M22), ("juara", J22)):
    S = bi.stats(t); lap[nm] = S
    print(f"UJI 2022-26 {nm:<10} n {S['n']} R {S['totR']:+.1f} PF {S['pf']} WR {S['win']} DD {S['maxDD']} beruntun {S['kalah_beruntun']} th {per_tahun(t)}", flush=True)
for nm, ref in (("vs_F", WF_), ("vs_milestone", M22), ("vs_juara", J22)):
    g = sg.banding([(o["t_exit"], o["R"]) for o in ref], [(o["t_exit"], o["R"]) for o in WS], ts(2022), None)
    gs = sg.banding([(o["t_exit"], o["R"] - 0.03) for o in ref], [(o["t_exit"], o["R"] - 0.03) for o in WS], ts(2022), None)
    lap[nm] = dict(P=g["P_rasio_lebih_baik"], P_R=g["P_R_lebih_baik"], stres=gs["P_rasio_lebih_baik"], pen=g["penantang"], ref=g["juara"])
    print(f"WF_S {nm}: P_rasio {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']} pen {g['penantang']} ref {g['juara']} | stres {gs['P_rasio_lebih_baik']}", flush=True)
g = sg.banding([(o["t_exit"], o["R"]) for o in M22], [(o["t_exit"], o["R"]) for o in WF_], ts(2022), None)
print(f"info WF_F vs milestone P_rasio {g['P_rasio_lebih_baik']}"); lap["F_vs_milestone"] = g["P_rasio_lebih_baik"]
json.dump(lap, open(os.path.join(OUT, "intraday_snr_keluar.json"), "w"), indent=1, default=str)
