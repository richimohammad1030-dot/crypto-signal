"""SKILL 1 SNR tahap 2 (T10) intraday · putaran 6 · DEFINISI BARU: SNR sebagai SUMBER SINYAL (prioritas direktur 3 Des 2026).
Pelajaran tahap 1 (intraday & crypto): level PERIODE (high/low hari & minggu lalu) dan SWING-D1 lebih sering DITEMBUS daripada
dipantulkan. Maka modul C = ikut TEMBUS: candle 15m TUTUP menembus level (sebelumnya di bawah/atas) searah rezim koin (reg) DAN
rezim BTC -> market di open 15m berikutnya. Gagal sebelumnya: SNR sebagai filter/bobot/TP-SL/acuan keluar (I-30..I-54).
Hipotesis & grid DIKUNCI sebelum hasil (128 varian):
  level  : PD (high/low hari lalu) / PW (minggu lalu) / SW (swing D1 fraktal 3, aktif <= 30 hari, terakhir terkonfirmasi) / PDPW
  SL s   : 1,0 / 1,5 ATR H1 ; TP t : 1,0 / 1,5 x SL ; tahan h : 8 / 16 jam
  arah   : long saja / dua arah (short hanya bila futures ada dan funding rata-rata 72 jam > 0, sama dengan modul B)
  slot   : CAP 1 / 2 slot SENDIRI (tidak memakan slot juara), PEND = CAP; 1 sinyal per koin per hari; koin peringkat < A_RANK_MAX
Paket = versi milestone (juara v3 + I-51 revenge A) + C. Pembanding ADIL = versi milestone TANPA C (bukan juara saja).
Seleksi WF berlabuh (pilih 2020-21/-23/-25, uji 22-23/24-25/26) skor = (-tahun minus, rasio R/thn:DD) di jendela pilih.
Gerbang (TIDAK dilonggarkan): P_rasio WF 2022-26 >= 0,90 vs versi milestone DAN stres -0,03R/trade >= 0,90; modul C sendiri positif.
Anti-optimis: market di open 15m berikutnya + taker 0,07%, SL dulu di candle isi, funding nyata, universe PIT.
Pemakaian: python riset/intraday/eksperimen/skill_snr_sinyal_2026-12-03.py <repo> <data> <out_dir>"""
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
            out.append(dict(r, t=t1, c=c, m="A", d=1, lim=float(lim), atr=float(A[i])))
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
        out.append(dict(r, t=int(o["t_exit"]), c=o["c"], m="R", d=d, pemicu=o["m"]))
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


# ---------------- modul C: SNR sebagai sumber sinyal (ikut tembus)
def _hari(G):
    d_ = G["T"] // 86400; w_ = (d_ + 3) // 7; out = {}
    for nm, key, need in (("d", d_, 20), ("w", w_, 140)):
        u, inv = np.unique(key, return_inverse=True); cnt = np.bincount(inv)
        mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
        ok = cnt >= need; out[nm] = (u[ok], mx[ok], mn[ok])
    return out
def _swing(G, n=3):
    d_ = G["T"] // 86400; u, inv = np.unique(d_, return_inverse=True); cnt = np.bincount(inv)
    mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
    ok = cnt >= 20; u, mx, mn = u[ok], mx[ok], mn[ok]; hi, lo = [], []
    for i in range(n, len(u) - n):
        t_on = int(u[i + n]) * 86400 + 86400
        if mx[i] == mx[i - n:i + n + 1].max(): hi.append((t_on, mx[i]))
        if mn[i] == mn[i - n:i + n + 1].min(): lo.append((t_on, mn[i]))
    return hi, lo
def level_bar(c, jenis):
    """kembalikan (atas, bawah) per bar 15m: level aktif yang tidak memakai data masa depan."""
    D, G = M15[c], H1[c]; T = D["T"]; n = len(T); up = np.full(n, np.nan); dn = np.full(n, np.nan)
    if jenis in ("PD", "PW", "PDPW"):
        hh = _hari(G)
        for nm in (["d"] if jenis == "PD" else ["w"] if jenis == "PW" else ["d", "w"]):
            u, mx, mn = hh[nm]
            key = T // 86400 - 1 if nm == "d" else (T // 86400 + 3) // 7 - 1
            j = np.searchsorted(u, key); ok = (j < len(u)) & (u[np.minimum(j, len(u) - 1)] == key)
            a = np.where(ok, mx[np.minimum(j, len(u) - 1)], np.nan); b = np.where(ok, mn[np.minimum(j, len(u) - 1)], np.nan)
            up = np.where(np.isnan(up), a, np.fmin(up, a)); dn = np.where(np.isnan(dn), b, np.fmax(dn, b))
    else:
        hi, lo = _swing(G)
        for arr, src in ((up, hi), (dn, lo)):
            if not src: continue
            on = np.array([x[0] for x in src]); px = np.array([x[1] for x in src])
            j = np.searchsorted(on, T, side="right") - 1; ok = (j >= 0) & (T - on[np.maximum(j, 0)] < 30 * 86400)
            arr[:] = np.where(ok, px[np.maximum(j, 0)], np.nan)
    return up, dn
LVC = {}
def gen_C(jenis, s_, t_, h_, dua):
    out = []
    for c, D in M15.items():
        key = (c, jenis)
        if key not in LVC: LVC[key] = level_bar(c, jenis)
        up, dn = LVC[key]; T, C, reg = D["T"], D["C"], D["reg"]; G = H1[c]
        prev = np.concatenate([[np.nan], C[:-1]])
        sig_l = (C > up) & (prev <= up) & (reg == 1)
        sig_s = (C < dn) & (prev >= dn) & (reg == -1) if dua else np.zeros(len(T), bool)
        hari_terakhir = -1
        for i in np.flatnonzero(sig_l | sig_s):
            if i < 900 or i + 1 >= len(T) or T[i] < P0["START"]: continue
            dd = int(T[i]) // 86400
            if dd == hari_terakhir: continue
            t1 = int(T[i + 1]); d = 1 if sig_l[i] else -1
            if rank_fn(c, t1) >= P0["A_RANK_MAX"] or BTC(t1) != d: continue
            k = bisect.bisect_right(G["T"], int(T[i]) - 3600) - 1
            if k < 400: continue
            if d == -1 and (not ada_futures(c, t1) or (bi.funding_avg72(G, int(G["T"][k])) or 0) <= 0): continue
            r0 = s_ * float(G["A"][k]); r, _ = sim_mkt(D, i + 1, d, r0, t_ * r0, h_ * 4, P0)
            out.append(dict(r, t=t1, c=c, m="C", d=d)); hari_terakhir = dd
    return out

t0 = time.time()
BASE = portfolio(gen_A(P0) + gen_B(P0), P0)
REV = portfolio(gen_REV(BASE[1], 1.0, 1.0, 8, "A", 1.0), dict(P0, CAP=1, PEND=1))
MS = (BASE[0] + REV[0], sorted(BASE[1] + REV[1], key=lambda o: o["t_exit"]))       # versi milestone (juara + I-51)
S0 = bi.stats(MS[1], MS[0])
print(f"VERSI MILESTONE (juara+I-51) PIT: n {S0['n']} R {S0['totR']} PF {S0['pf']} WR {S0['win']} DD {S0['maxDD']} beruntun {S0['kalah_beruntun']} th {per_tahun(MS[1])}", flush=True)
class _Lazy(dict):            # hemat memori: paket dibuat saat dipakai
    def __missing__(self, nm):
        sC, tC = MOD[nm]; return (MS[0] + sC, sorted(MS[1] + tC, key=lambda o: o["t_exit"]))
RES = _Lazy({"off": MS}); MOD = {}
for jenis in ("PD", "PW", "SW", "PDPW"):
    for dua in (False, True):
        for s_ in (1.0, 1.5):
            for t_ in (1.0, 1.5):
                for h_ in (8, 16):
                    ords = gen_C(jenis, s_, t_, h_, dua)
                    for cap in (1, 2):
                        nm = f"C-{jenis}-{'dua' if dua else 'long'}-s{s_}-t{t_}-h{h_}-cap{cap}"
                        sC, tC = portfolio(ords, dict(P0, CAP=cap, PEND=cap))
                        MOD[nm] = (sC, tC)
    LVC.clear(); import gc; gc.collect()
    print(f"  level {jenis} selesai ({time.time()-t0:.0f}s)", flush=True)
BASE = MS            # pembanding di wf() = versi milestone
print("\n######## MODUL C SENDIRI · 12 teratas R/trade + per tahun")
rows = []
for nm, (s, t) in MOD.items():
    M = bi.stats(t, s); rows.append((M.get("avgR", 0), nm, M, per_tahun(t)))
for avg, nm, M, pt in sorted(rows, reverse=True)[:12]:
    print(f"  {nm:<32} n {M['n']} win {M['win']} R/tr {avg:+.4f} R {M['totR']:+.1f} DD {M['maxDD']} minus {sum(v < 0 for v in pt.values())} th {pt}", flush=True)
for jenis in ("PD", "PW", "SW", "PDPW"):
    v = [r[0] for r in rows if r[1].startswith(f"C-{jenis}-")]
    print(f"  level {jenis}: median R/tr {np.median(v):+.4f} positif {sum(x > 0 for x in v)}/{len(v)}")
JEN = (("pilih<=2021", 2020, 2021, 2022, 2023), ("pilih<=2023", 2020, 2023, 2024, 2025), ("pilih<=2025", 2020, 2025, 2026, 2026))
def skor(t, y0, y1):
    pt = per_tahun(t); return (-sum(pt[y] <= 0 for y in range(y0, y1 + 1)), round(rasio(t, y0, y1), 4))
lap = {"milestone": S0}
def wf(nama, vs):
    print(f"\n######## WALK-FORWARD {nama} ({len(vs)} varian + off)", flush=True)
    uji_c, uji_j, uji_r, pil = [], [], [], []
    for jn, a0, a1, b0, b1 in JEN:
        sk = sorted(((skor(RES[nm][1], a0, a1), nm) for nm in ["off"] + vs), reverse=True)
        pilih = sk[0][1]; pil.append(pilih)
        print(f"  {jn}: teratas " + " · ".join(f"{nm} ({-s[0]} minus, rasio {s[1]:.3f})" for s, nm in sk[:4]) +
              f" | off peringkat {[nm for _, nm in sk].index('off') + 1}/{len(sk)} -> PILIH {pilih}")
        uji_c += seg(RES[pilih][1], b0, b1); uji_j += seg(BASE[1], b0, b1)
        if pilih != "off": uji_r += seg(MOD[pilih][1], b0, b1)
    sc = bi.stats(sorted(uji_c, key=lambda o: o["t_exit"])); sj = bi.stats(sorted(uji_j, key=lambda o: o["t_exit"]))
    sig = sg.banding([(o["t_exit"], o["R"]) for o in uji_j], [(o["t_exit"], o["R"]) for o in uji_c], ts(2022), None)
    sgs = sg.banding([(o["t_exit"], o["R"] - 0.03) for o in uji_j], [(o["t_exit"], o["R"] - 0.03) for o in uji_c], ts(2022), None)
    pr = per_tahun(uji_r)
    print(f"  UJI 2022-26: penantang n {sc['n']} R {sc['totR']:+.1f} PF {sc['pf']} WR {sc['win']} DD {sc['maxDD']} beruntun {sc['kalah_beruntun']}"
          f" | juara n {sj['n']} R {sj['totR']:+.1f} PF {sj['pf']} DD {sj['maxDD']} beruntun {sj['kalah_beruntun']}")
    print(f"  revenge sendiri di tahun uji: {[(y, pr[y]) for y in range(2022, 2027)]}")
    print(f"  P_rasio {sig['P_rasio_lebih_baik']} P_R {sig['P_R_lebih_baik']} pen {sig['penantang']} jua {sig['juara']}")
    print(f"  STRES -0,03R/trade: P_rasio {sgs['P_rasio_lebih_baik']} pen {sgs['penantang']} jua {sgs['juara']}", flush=True)
    for nm in [x for x in dict.fromkeys(pil) if x != "off"]:
        s, t = RES[nm]; S = bi.stats(t, s)
        print(f"    {nm:<28} semua n {S['n']} PF {S['pf']} WR {S['win']} DD {S['maxDD']} beruntun {S['kalah_beruntun']} th {per_tahun(t)}")
    lap[nama] = dict(pilih=pil, P=sig["P_rasio_lebih_baik"], P_R=sig["P_R_lebih_baik"], stres=sgs["P_rasio_lebih_baik"],
                     pen=sc, jua=sj, rev_tahun=pr)
    return sig["P_rasio_lebih_baik"]
wf("SEMUA modul C", list(MOD))
for jenis in ("PD", "PW", "SW", "PDPW"):
    wf(f"level {jenis}", [nm for nm in MOD if nm.startswith(f"C-{jenis}-")])
json.dump(lap, open(f"{OUT}/skill_snr_sinyal_2026-12-03.json", "w"), indent=1, default=str)
print(f"SELESAI ({(time.time()-t0)/60:.1f} mnt)")
