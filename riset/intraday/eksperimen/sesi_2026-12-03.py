"""Sesi dorong intraday Kamis 3 Des 2026 (bersama pemilik; ATURAN_BERSAMA G/J, MILESTONE T8). SATU skrip, replay penuh PIT.
Tujuan: menutup T8 intraday = REVENGE (ATURAN J) yang lolos, karena hanya ini yang menahan intraday (T1-T9 lain sudah lolos).

Bahan: I-48 (2 Des) 'lanjut' punya edge kecil sendiri (+0,03..+0,05R/trade) tetapi WF memilih sl1-tp1 (DD 22,5R) -> P_rasio 0,20.
Saringan malam IM010 (2 Des): revenge HANYA setelah SL modul A ('lanjut A') lebih baik di OOS (7/7, DD 12,9-14,6%).
Hipotesis yang DIKUNCI sebelum melihat hasil (tidak ditambah setelah melihat):
  H1 modul pemicu: A / B / AB
  H2 bobot risiko revenge w: 0,5 / 1,0 (edge kecil -> risiko kecil memotong sumbangan DD)
  H3 SL 1,0/1,5/2,0 ATR H1, TP 0,75/1,0/1,5 x SL, hold 4/8/12 jam
Seleksi WF (dikunci): berlabuh per 2 tahun seperti 2 Des, skor = (-tahun minus, RASIO R/thn : DD) di jendela pilih
(2 Des memakai R/thn -> memilih varian ber-DD besar; rasio = ukuran milestone T5/T6).
Gerbang: (a) P_rasio WF 2022-26 >= 0,90 (gerbang biasa) DAN stres 0,03R tidak runtuh; (b) dicatat juga P >= 0,5 (netral) karena
revenge WAJIB (ATURAN J) -> keputusan gerbang netral = pemilik. Revenge sendiri wajib positif di tahun uji WF.
Anti-optimis sama dengan 2 Des: market di open 15m berikutnya + taker 0,07%, SL dulu di candle isi, funding nyata, short hanya bila futures ada.
Pemakaian: python riset/intraday/eksperimen/sesi_2026-12-03.py <repo> <data> <out_dir>"""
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

t0 = time.time()
A0 = gen_A(P0); B0 = gen_B(P0); print(f"order A {len(A0)} · B {len(B0)} ({time.time()-t0:.0f}s)", flush=True)
BASE = portfolio(A0 + B0, P0)
S0 = bi.stats(BASE[1], BASE[0])
print(f"JUARA PIT: n {S0['n']} R/tr {S0['avgR']} R {S0['totR']} PF {S0['pf']} WR {S0['win']} DD {S0['maxDD']} beruntun {S0['kalah_beruntun']} th {per_tahun(BASE[1])}", flush=True)

RES = {"off": BASE}; MOD = {}
for mod in ("A", "B", "AB"):
    for w in (0.5, 1.0):
        for slm in (1.0, 1.5, 2.0):
            for tpm in (0.75, 1.0, 1.5):
                for h in (4, 8, 12):
                    nm = f"R-{mod}-w{w}-sl{slm}-tp{tpm}-h{h}"
                    s, t = portfolio(gen_REV(BASE[1], slm, tpm, h, mod, w), dict(P0, CAP=1, PEND=1))
                    MOD[nm] = (s, t); RES[nm] = (BASE[0] + s, sorted(BASE[1] + t, key=lambda o: o["t_exit"]))
print(f"{len(MOD)} varian revenge ({time.time()-t0:.0f}s)", flush=True)

print("\n######## MODUL REVENGE SENDIRI · 15 teratas R/trade (w1,0 dinormalkan) + per tahun")
rows = []
for nm, (s, t) in MOD.items():
    if "-w1.0-" not in nm: continue
    M = bi.stats(t, s); pt = per_tahun(t)
    rows.append((M.get("avgR", 0), nm, M, pt))
for avg, nm, M, pt in sorted(rows, reverse=True)[:15]:
    print(f"  {nm:<28} n {M['n']} win {M['win']} R/tr {avg:+.4f} R {M['totR']:+.1f} DD {M['maxDD']} minus {sum(v < 0 for v in pt.values())} th {pt}", flush=True)
print(f"  porsi modul R/tr > 0: {sum(r[0] > 0 for r in rows)}/{len(rows)} · > 0,03 (lolos stres): {sum(r[0] > 0.03 for r in rows)}/{len(rows)}")
for mod in ("A", "B", "AB"):
    v = [r[0] for r in rows if r[1].startswith(f"R-{mod}-")]
    print(f"  pemicu {mod}: median R/tr {np.median(v):+.4f} · positif {sum(x > 0 for x in v)}/{len(v)}")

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
wf("SEMUA (H1-H3)", list(MOD))
for mod in ("A", "B", "AB"):
    wf(f"pemicu {mod}", [nm for nm in MOD if nm.startswith(f"R-{mod}-")])
for w in (0.5, 1.0):
    wf(f"bobot w{w}", [nm for nm in MOD if f"-w{w}-" in nm])

print("\n######## PASCA-HOC 2022+ (TIDAK dipakai keputusan) · 8 teratas P_rasio vs juara")
ph = []
for nm in MOD:
    g = sg.banding([(o["t_exit"], o["R"]) for o in BASE[1]], [(o["t_exit"], o["R"]) for o in RES[nm][1]], ts(2022), None, sims=1000)
    ph.append((g["P_rasio_lebih_baik"], nm, g["penantang"]))
ph.sort(reverse=True)
for p, nm, pen in ph[:8]: print(f"  {nm:<28} P {p} {pen}")
print(f"  porsi P >= 0,90: {sum(p >= 0.9 for p, *_ in ph)}/{len(ph)} · >= 0,5: {sum(p >= 0.5 for p, *_ in ph)}/{len(ph)}")
lap["pasca"] = ph[:8]
json.dump(lap, open(f"{OUT}/sesi_2026-12-03.json", "w"), indent=1, default=str)
print(f"SELESAI ({(time.time()-t0)/60:.1f} mnt)")
