"""PUSH 18 Des 2026 · syarat auditor SZ1.5 (dataran q, DD MTM batas atas, stres sebanding cr) · pra-daftar push_2026_12_18_pradaftar.md.
Basis: CAPEX 4 Des 2026 (sore b) · PRIORITAS biaya/R & ukuran 0,5x (bukan buang) · pra-daftar capex_2026-12-04b_pradaftar.md.
Turunan dari capex_2026-12-04.py. · intraday · perbesar margin stres -0,03R. Hipotesis, grid, WF & kriteria DIKUNCI di
eksperimen/capex_2026-12-04_pradaftar.md (ditulis sebelum data & hasil). Replay penuh PIT live-konsisten seperti sesi_2026-12-03.py:
saringan biaya/R dipasang DI DALAM generator order (order yang dilewati tidak memajukan kunci per koin, slot portofolio berubah),
revenge I-51 dihitung dari posisi juara yang benar-benar diambil setelah saringan.
Pemakaian: python riset/intraday/eksperimen/b9_funding_hl.py <repo> <data> <out_dir> <hl_dir> <D0|D1|D2>
B9 (22 Des 2026): syarat arah short memakai funding Hyperliquid = sumber bot live. Pra-daftar b9_funding_hl_pradaftar.md."""
import bisect, calendar, collections, json, os, sys, time
REPO, DATA, OUT, HLD, DEF = sys.argv[1:6]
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

HL_AWAL = 1683849600                                     # 12 Mei 2023: awal riwayat funding Hyperliquid
_HL = {}
for c in H1:
    p = f"{HLD}/{c}.json"
    if os.path.exists(p):
        x = json.load(open(p)); _HL[c] = ([a[0] for a in x], [a[1] for a in x])
HIT = collections.Counter()
def fund_syarat(c, G, t):
    if DEF == "D0" or t < HL_AWAL: return bi.funding_avg72(G, t)
    ts_, rs = _HL.get(c, ([], [])); a, b = bisect.bisect_right(ts_, t - 72 * 3600), bisect.bisect_right(ts_, t)
    if b - a >= 24: HIT["hl"] += 1; return sum(rs[a:b]) / (b - a)
    HIT["tanpa_hl"] += 1
    return bi.funding_avg72(G, t) if DEF == "D1" else None

def gen_A(P, skip=lambda m, cr: False):
    out = []
    for c, D in M15.items():
        T, C, A, R2, R14, reg = D["T"], D["C"], D["A"], D["R2"], D["R14"], D["reg"]; nxt = 0
        for i in np.flatnonzero((reg == 1) & ((R2 < 5) | (R14 < 30)) & (A / C >= P["A_VMIN"])):
            if i < max(nxt, 900) or i + 1 >= len(T) or T[i] < P["START"]: continue
            t1 = int(T[i + 1])
            if rank_fn(c, t1) >= P["A_RANK_MAX"] or (P["A_BTC"] and BTC(t1) != 1): continue
            lim, r0 = C[i] - P["A_OFF"] * A[i], P["A_SL"] * A[i]
            cr = (P["TAKER"] + P["MAKER"]) / 100 * lim / r0
            if skip("A", cr): continue
            r, nxt = bi.sim(D, i + 1, 1, lim, r0, lim + P["A_TP_R"] * r0, P["A_VALID_MIN"] // 15, P["A_HOLD_JAM"] * 4, None, P)
            out.append(dict(r, t=t1, c=c, m="A", d=1, lim=float(lim), atr=float(A[i]), cr=float(cr)))
    return out

def gen_B(P, skip=lambda m, cr: False):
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
            if tr == -1 and (not P["B_SHORT"] or (fund_syarat(c, G, int(G["T"][k])) or 0) <= 0): continue
            o = D["O"][i]; lim = o - tr * P["B_K"] * a
            cr = (P["TAKER"] + P["MAKER"]) / 100 * lim / (P["B_SL"] * a)
            if skip("B", cr): continue
            r, nxt = bi.sim(D, i, tr, lim, P["B_SL"] * a, lim + tr * P["B_TPF"] * P["B_K"] * a, P["B_VALID_JAM"] * 4, P["B_HOLD_JAM"] * 4, None, P)
            out.append(dict(r, t=int(T[i]), c=c, m="B", d=tr, lim=float(lim), atr=float(a), cr=float(cr)))
    return out

def portfolio(ords, P, prio=False):
    rank_of = lambda o: uni(o["t"]).index(o["c"])
    ords = [o for o in ords if o["c"] in uni(o["t"])]
    ev = sorted(ords, key=(lambda o: (o["t"], o.get("cr", 0.0), rank_of(o))) if prio else (lambda o: (o["t"], rank_of(o))))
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

def gen_REV(base_taken, slm, tpm, hold_jam, modul, w, szf=lambda cr: 1.0):
    """Revenge 'lanjut': setelah posisi juara (modul pemicu) kena SL -> market searah di open 15m berikutnya, risiko w x 1%."""
    out = []
    for o in base_taken:
        if o["why"] != "SL" or o["m"] not in modul: continue
        D = M15[o["c"]]; i = int(np.searchsorted(D["T"], o["t_exit"]))
        if i >= len(D["T"]) or D["T"][i] != o["t_exit"]: continue
        d = o["d"]
        if d == -1 and not ada_futures(o["c"], o["t_exit"]): continue
        G = H1[o["c"]]; k = bisect.bisect_right(G["T"], o["t"] - 3600) - 1
        r0 = slm * float(G["A"][k]); cr = 2 * P0["TAKER"] / 100 * float(D["C"][i - 1]) / r0
        ww = w * szf(cr)
        r, _ = sim_mkt(D, i, d, r0, tpm * r0, hold_jam * 4, P0)
        r["R"] *= ww
        out.append(dict(r, t=int(o["t_exit"]), c=o["c"], m="R", d=d, pemicu=o["m"], cr=float(cr), w=ww))
    return out

STRES = 0.03
yw = lambda t: time.gmtime(t + 7 * 3600).tm_year          # tahun WIB waktu keluar (konvensi audit)
def per_tahun(t, s=0.0):
    yr = collections.defaultdict(float)
    for o in t: yr[yw(o["t_exit"])] += o["R"] - s * o.get("w", 1.0)
    return {y: round(yr.get(y, 0.0), 1) for y in YEARS}
def seg(t, y0, y1): return [o for o in t if y0 <= yw(o["t_exit"]) <= y1]
def ddR_harian(t, s=0.0):
    day = collections.defaultdict(float)
    for o in t: day[o["t_exit"] // 86400] += o["R"] - s * o.get("w", 1.0)
    if not day: return 0.0
    eq = np.cumsum([day[k] for k in sorted(day)]); return float((np.maximum.accumulate(np.concatenate([[0], eq]))[1:] - eq).max())
def rasio(t, y0, y1, s=0.0):
    x = seg(t, y0, y1)
    return (sum(o["R"] - s * o.get("w", 1.0) for o in x) / (y1 - y0 + 1)) / max(ddR_harian(x, s), 1.0) if x else 0.0
def ukur(t, s=0.0):
    t = sorted(t, key=lambda o: o["t_exit"]); R = np.array([o["R"] - s * o.get("w", 1.0) for o in t])
    eq, pk, ddp, ddr, cum, pkr = 1.0, 1.0, 0.0, 0.0, 0.0, 0.0
    for r in R:                                          # % majemuk @1% dan R per trade
        eq *= 1 + 0.01 * r; pk = max(pk, eq); ddp = max(ddp, 1 - eq / pk)
        cum += r; pkr = max(pkr, cum); ddr = max(ddr, pkr - cum)
    l = bl = 0
    for r in R: l = l + 1 if r <= 0 else 0; bl = max(bl, l)
    yrs = (t[-1]["t_exit"] - t[0]["t"]) / 31557600
    pt = per_tahun(t, s)
    mg = {}
    for y in YEARS:
        x = [o for o in t if yw(o["t_exit"]) == y]
        if x: mg[y] = round(len(x) / max((min(x[-1]["t_exit"], ts(y + 1)) - max(min(o["t"] for o in x), ts(y))) / 604800, 1), 1)
    return dict(n=len(R), WR=round(float((R > 0).mean() * 100), 1), PF=round(float(R[R > 0].sum() / -R[R <= 0].sum()), 3),
                pthn=round(float(R.sum() / yrs), 1), DDh=round(ddR_harian(t, s), 1), DDt=round(ddr, 1), DDp=round(ddp * 100, 1),
                runtun=bl, minus=[y for y, v in pt.items() if v < 0], th=pt, mgg_min=min(mg.values()), mgg=mg)
def target(u, rev_n):
    return dict(T1=not u["minus"], T3=u["PF"] > 1.1, T4=u["WR"] >= 40, T5=u["pthn"] >= 10, T6=max(u["DDp"], u["DDh"]) <= 20 and u["DDp"] < 20.0001,
                T7=u["runtun"] <= 10, T8=rev_n > 0 and u["mgg_min"] >= 5)


t0 = time.time()
A0 = gen_A(P0); B0 = gen_B(P0)
crs = np.array([o["cr"] for o in A0 + B0 if o["t"] < ts(2022)]); MED_DATA = float(np.median(crs)); MED = 0.0204
print(f"order A {len(A0)} · B {len(B0)} · median biaya/R 2020-21 data baru = {MED_DATA:.4f} · dipakai konstanta {MED} ({time.time()-t0:.0f}s)", flush=True)
TPR = {"A": P0["A_TP_R"], "B": P0["B_TPF"] * P0["B_K"] / P0["B_SL"], "R": 1.0}
VAR = {"SZ1.5": 1.5}                                     # versi LIVE saja; tidak ada penyetelan
def sized(ords, q):
    return [dict(o, R=o["R"] * (0.5 if (q is not None and o["cr"] > q * MED) else 1.0), w=0.5 if (q is not None and o["cr"] > q * MED) else 1.0) if "R" in o
            else dict(o, w=0.5 if (q is not None and o["cr"] > q * MED) else 1.0) for o in ords]
def stres_fn(model):
    if model == "S1": return lambda o: 0.03 * o.get("w", 1.0)
    if model == "S2": return lambda o: 0.03
    return lambda o: 0.03 * (o["cr"] / MED) * o.get("w", 1.0)
def per_th(t, f):
    yr = collections.defaultdict(float)
    for o in t: yr[yw(o["t_exit"])] += o["R"] - f(o)
    return {y: round(yr.get(y, 0.0), 1) for y in YEARS}
def dd_tutup(t, f):
    cum = pk = dd = 0.0
    for o in sorted(t, key=lambda o: o["t_exit"]): cum += o["R"] - f(o); pk = max(pk, cum); dd = max(dd, pk - cum)
    return dd
def dd_mtm_atas(t, f):
    """Batas atas DD mark-to-market: amplop bawah (posisi terbuka = -w(1+cr)) vs puncak amplop atas (posisi terbuka = +w*TP)."""
    ev = []
    for o in t:
        w = o.get("w", 1.0); lo = -w * (1.0 + o["cr"]); hi = w * TPR[o["m"]]
        ev.append((o["t_fill"], 0, lo, hi, 0.0)); ev.append((o["t_exit"], 1, -lo, -hi, o["R"] - f(o)))
    ev.sort(key=lambda e: (e[0], -e[1]))     # tutup dulu pada stempel sama (konservatif netral)
    closed = olo = ohi = 0.0; pk = 0.0; dd = 0.0
    for tt, k, dlo, dhi, r in ev:
        closed += r; olo += dlo; ohi += dhi
        pk = max(pk, closed + ohi); dd = max(dd, pk - (closed + olo))
    return dd
def mg_min(t):
    mg = {}
    for y in YEARS:
        x = [o for o in t if yw(o["t_exit"]) == y]
        if x: mg[y] = len(x) / max((min(max(o["t_exit"] for o in x), ts(y + 1)) - max(min(o["t"] for o in x), ts(y))) / 604800, 1)
    return round(min(mg.values()), 1)
lap = {"MED_data": MED_DATA, "MED": MED, "var": {}}
for nm, q in VAR.items():
    szf = (lambda cr: 1.0) if q is None else (lambda cr, q=q: 0.5 if cr > q * MED else 1.0)
    base = portfolio(sized(A0, q) + sized(B0, q), P0)
    _, rv = portfolio(gen_REV(base[1], 1.0, 1.0, 8, "A", 1.0, szf), dict(P0, CAP=1, PEND=1))
    al = sorted(base[1] + rv, key=lambda o: o["t_exit"])
    for o in al: o.setdefault("w", 1.0)
    R = np.array([o["R"] for o in al]); l = bl = 0
    for r in R: l = l + 1 if r <= 0 else 0; bl = max(bl, l)
    yrs = (al[-1]["t_exit"] - al[0]["t"]) / 31557600
    nom = dict(n=len(al), n05=sum(o["w"] < 1 for o in al), rev=len(rv), WR=round(float((R > 0).mean() * 100), 1),
               PF=round(float(R[R > 0].sum() / -R[R <= 0].sum()), 3), pthn=round(float(R.sum() / yrs), 1), runtun=bl, mgg_min=mg_min(al),
               th=per_th(al, lambda o: 0.0), DDtutup=round(dd_tutup(al, lambda o: 0.0), 1), DDmtm_atas=round(dd_mtm_atas(al, lambda o: 0.0), 1),
               t_akhir=time.strftime("%Y-%m-%d", time.gmtime(al[-1]["t_exit"])))
    eq = pk = 1.0; ddp = 0.0
    for r in R: eq *= 1 + .01 * r; pk = max(pk, eq); ddp = max(ddp, 1 - eq / pk)
    sh = [o for o in al if o["d"] == -1 and o["t"] >= HL_AWAL]
    print(f"{DEF} DD majemuk {ddp*100:.1f}% | short sejak Mei 2023: {len(sh)} trade {sum(o['R'] for o in sh):+.1f}R | {dict(HIT)}")
    json.dump([[o["c"], o["m"], o["d"], o["t"], o["t_fill"], o["t_exit"], round(o["R"], 4), o["w"]] for o in al], open(f"{OUT}/b9_{DEF}.json", "w"))
    st = {}
    for m in ("S1", "S2", "S3"):
        f = stres_fn(m); Rs = np.array([o["R"] - f(o) for o in al]); th = per_th(al, f)
        st[m] = dict(PF=round(float(Rs[Rs > 0].sum() / -Rs[Rs <= 0].sum()), 3), WR=round(float((Rs > 0).mean() * 100), 1), pthn=round(float(Rs.sum() / yrs), 1),
                     th=th, minus=[y for y, v in th.items() if v < 0], DDtutup=round(dd_tutup(al, f), 1), DDmtm_atas=round(dd_mtm_atas(al, f), 1))
    lap["var"][nm] = dict(nom=nom, stres=st)
    print(f"{nm:<7} NOM n {nom['n']} (0,5x {nom['n05']}, rev {nom['rev']}) WR {nom['WR']} PF {nom['PF']} R/thn {nom['pthn']} runtun {nom['runtun']} mgg_min {nom['mgg_min']} "
          f"DD tutup {nom['DDtutup']}R · MTM<= {nom['DDmtm_atas']}R · akhir {nom['t_akhir']} th {nom['th']}", flush=True)
    for m, s in st.items():
        print(f"{'':<7} {m} PF {s['PF']} WR {s['WR']} R/thn {s['pthn']} minus {s['minus']} DD tutup {s['DDtutup']}R · MTM<= {s['DDmtm_atas']}R th {s['th']}", flush=True)
json.dump(lap, open(f"{OUT}/b9_ringkas_{DEF}.json", "w"), indent=1, default=str)
print(f"SELESAI ({(time.time()-t0)/60:.1f} mnt)")
