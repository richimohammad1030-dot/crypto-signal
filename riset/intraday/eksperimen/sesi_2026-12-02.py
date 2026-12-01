"""Sesi riset intraday Rabu 2 Des 2026 (riset biasa; ATURAN_BERSAMA E/F/G/H/I/J, KURIKULUM T10). SATU skrip, replay penuh, daftar koin
SESUAI MASANYA (PIT), walk-forward berlabuh per 2 tahun (pilih 2020..Y, uji Y+1..Y+2), P_rasio + STRES 0,03R/trade.

SKILL 1 SNR (T10, satu-satunya skill aktif) — I-47 = DATARAN keluarga massal IM009 (penantang malam 30 Nov 'IM009 ACAK snr dua B1 x1 w0',
  P_semua 0,889 pasca-trade, daftar koin bot). Di sini diuji dengan REPLAY PENUH (filter di generator order -> slot berubah) di PIT:
    I-47a filter: lewati order B (atau B-long saja) bila limit <= x ATR dari level PERIODE (hari / minggu / dua / konf2 = >= 2 level)
    I-47b bobot: order yang sama risiko w (slot tetap)
TINDAK LANJUT (ATURAN J, intraday belum punya; = sumber edge baru, slot sendiri CAP 1):
    I-48 REVENGE: setelah posisi juara kena SL -> market di open candle 15m berikutnya, balik / lanjut arah, SL 1-1,5 ATR, TP 1-2x SL, maks 8 jam
    I-49 SUSULAN: order B tidak terisi dalam 12 jam -> market searah order saat kedaluwarsa, SL 1-1,5 ATR, TP 1-1,5x SL, maks 12 jam
  Anti-optimis: market di open candle berikutnya + taker 0,07% (termasuk slip), di candle isi SL dulu dan TP hanya bila close lewat TP,
  funding nyata, short hanya bila futures sudah ada saat itu.
Pemakaian: python riset/intraday/eksperimen/sesi_2026-12-02.py <repo> <data> <out_dir>"""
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
def gen_A(P, keep):
    out = []
    for c, D in M15.items():
        T, C, A, R2, R14, reg = D["T"], D["C"], D["A"], D["R2"], D["R14"], D["reg"]; nxt = 0
        for i in np.flatnonzero((reg == 1) & ((R2 < 5) | (R14 < 30)) & (A / C >= P["A_VMIN"])):
            if i < max(nxt, 900) or i + 1 >= len(T) or T[i] < P["START"]: continue
            t1 = int(T[i + 1])
            if rank_fn(c, t1) >= P["A_RANK_MAX"] or (P["A_BTC"] and BTC(t1) != 1): continue
            lim, r0 = C[i] - P["A_OFF"] * A[i], P["A_SL"] * A[i]
            if not keep(c, t1, 1, "A", float(lim), float(A[i])): continue
            r, nxt = bi.sim(D, i + 1, 1, lim, r0, lim + P["A_TP_R"] * r0, P["A_VALID_MIN"] // 15, P["A_HOLD_JAM"] * 4, None, P)
            out.append(dict(r, t=t1, c=c, m="A", d=1, lim=float(lim), atr=float(A[i])))
    return out

def gen_B(P, keep):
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
            if not keep(c, int(T[i]), tr, "B", float(lim), float(a)): continue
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
LV = {}
for c, G in H1.items():
    T = G["T"]; d = T // 86400; w = (d + 3) // 7; tab = []
    for key, need in ((d, 20), (w, 140)):
        hi, lo = {}, {}
        u, inv = np.unique(key, return_inverse=True); cnt = np.bincount(inv)
        mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
        for k, kk in enumerate(u):
            if cnt[k] >= need: hi[int(kk)], lo[int(kk)] = float(mx[k]), float(mn[k])
        tab += [hi, lo]
    LV[c] = tab
def periode(c, t):
    dh, dl, wh, wl = LV[c]; d = t // 86400; w = (d + 3) // 7
    return [x for x in (dh.get(d - 1), dl.get(d - 1), wh.get(w - 1), wl.get(w - 1)) if x is not None]
def sim_mkt(D, i0, d, r0, tp_a, hold_bars, P):
    T, O, H, L, C = D["T"], D["O"], D["H"], D["L"], D["C"]; n = len(T)
    fill = float(O[i0]); sl, tp = fill - d * r0, fill + d * tp_a
    for j in range(i0, min(i0 + hold_bars, n)):
        if (d == 1 and L[j] <= sl) or (d == -1 and H[j] >= sl):
            px = sl if j == i0 else (min(sl, O[j]) if d == 1 else max(sl, O[j])); cx, why = P["TAKER"], "SL"; break
        if (d == 1 and H[j] >= tp) or (d == -1 and L[j] <= tp):
            if j == i0 and d * (C[j] - tp) < 0: continue    # di candle isi: SL dulu (dicek di atas), TP hanya bila close lewat
            px, cx, why = tp, P["MAKER"], "TP"; break
    else:
        j = min(i0 + hold_bars, n) - 1; px, cx, why = C[j], P["TAKER"], "WAKTU"
    pnl = d * (px - fill) - (P["TAKER"] + cx) / 100 * fill - bi.funding_cost(D, int(T[i0]), int(T[j]), d) * fill
    return dict(filled=True, t_exp=int(T[i0]) + 900, t_fill=int(T[i0]), t_exit=int(T[j]) + 900, R=float(pnl / r0), why=why,
                entry=fill, exit=float(px)), j + 1

ALLOW = lambda *a: True
def per_tahun(t):
    yr = collections.defaultdict(float)
    for o in t: yr[yr_of(o["t"])] += o["R"]
    return {y: round(yr.get(y, 0.0), 1) for y in YEARS}
def grp(t):
    g = collections.defaultdict(list)
    for o in t: g["A" if o["m"] == "A" else (o["m"] if o["m"] not in ("B",) else ("B-long" if o["d"] == 1 else "B-short"))].append(o["R"])
    return {k: (len(v), round(sum(v), 1), round(float(np.mean(v)), 3)) for k, v in sorted(g.items())}
def seg(t, y0, y1): return [o for o in t if y0 <= yr_of(o["t"]) <= y1]

# ================================================================== SNR (skill 1, T10) cara pakai I-47: dataran IM009
def lvl(c, t, jenis):
    dh, dl, wh, wl = LV[c]; d = t // 86400; w = (d + 3) // 7
    a = (dh.get(d - 1), dl.get(d - 1)) if jenis in ("hari", "dua", "konf2") else ()
    b = (wh.get(w - 1), wl.get(w - 1)) if jenis in ("minggu", "dua", "konf2") else ()
    return [x for x in a + b if x is not None]
def dekat(c, t, lim, atr, jenis, x):
    v = [abs(l - lim) <= x * atr for l in lvl(c, t, jenis)]
    return (sum(v) >= 2) if jenis == "konf2" else any(v)
def f_snr(jenis, mod, x):
    def f(c, t, d, m, lim, atr):
        if m != "B" or (mod == "B1" and d != 1): return True
        return not dekat(c, t, lim, atr, jenis, x)
    return f
def w_snr(trades, jenis, mod, x, w):
    out = []
    for o in trades:
        k = w if (o["m"] == "B" and (mod == "B" or o["d"] == 1) and dekat(o["c"], o["t"], o["lim"], o["atr"], jenis, x)) else 1.0
        out.append(dict(o, R=o["R"] * k))
    return out

# ================================================================== TINDAK LANJUT (ATURAN J): revenge setelah SL & susulan order tidak terisi
def ada_futures(c, t):
    ts_ = H1[c]["fb"][0]
    return bool(ts_) and ts_[0] < t
def gen_REV(base_taken, arah, slm, tpm, hold_jam=8, modul="AB"):
    """Setelah posisi juara kena SL (t_exit = open candle berikutnya): market di open candle itu. arah 'balik' = berlawanan,
    'lanjut' = searah order semula. SL slm x ATR order, TP tpm x SL. Short hanya bila koin punya futures saat itu."""
    out = []
    for o in base_taken:
        if o["why"] != "SL" or o["m"] not in modul: continue
        D = M15[o["c"]]; i = int(np.searchsorted(D["T"], o["t_exit"]))
        if i >= len(D["T"]) or D["T"][i] != o["t_exit"]: continue
        d = -o["d"] if arah == "balik" else o["d"]
        if d == -1 and not ada_futures(o["c"], o["t_exit"]): continue
        G = H1[o["c"]]; k = bisect.bisect_right(G["T"], o["t"] - 3600) - 1     # ATR H1 saat order (A memakai ATR 15m untuk SL juara)
        r0 = slm * float(G["A"][k]); r, _ = sim_mkt(D, i, d, r0, tpm * r0, hold_jam * 4, P0)
        out.append(dict(r, t=int(o["t_exit"]), c=o["c"], m="R", d=d))
    return out
def gen_SUS(base_sent, slm, tpm, hold_jam=12):
    """Order B yang dikirim tetapi TIDAK terisi dalam 12 jam (harga tidak pernah kembali 1 ATR = dorongan searah tren kuat):
    market searah order di open candle saat order kedaluwarsa. SL slm x ATR, TP tpm x SL."""
    out = []
    for o in base_sent:
        if o["m"] != "B" or o["filled"]: continue
        D = M15[o["c"]]; i = int(np.searchsorted(D["T"], o["t_exp"]))
        if i >= len(D["T"]) or D["T"][i] != o["t_exp"]: continue
        r0 = slm * o["atr"]; r, _ = sim_mkt(D, i, o["d"], r0, tpm * r0, hold_jam * 4, P0)
        out.append(dict(r, t=int(o["t_exp"]), c=o["c"], m="S", d=o["d"]))
    return out

# ================================================================== jalankan
t0 = time.time()
A0 = gen_A(P0, ALLOW); B0 = gen_B(P0, ALLOW); print(f"order A {len(A0)} · B {len(B0)} ({time.time()-t0:.0f}s)", flush=True)
BASE = portfolio(A0 + B0, P0)
S0 = bi.stats(BASE[1], BASE[0]); print(f"JUARA PIT: n {S0['n']} R/tr {S0['avgR']} R {S0['totR']} PF {S0['pf']} DD {S0['maxDD']} th {per_tahun(BASE[1])} grup {grp(BASE[1])}", flush=True)
RES = {"off": BASE}; MOD = {}
FAM = collections.OrderedDict()
FAM["SNR filter replay (I-47a)"] = []
for jenis in ("hari", "minggu", "dua", "konf2"):
    for mod in ("B1", "B"):
        for x in (0.5, 0.75, 1.0, 1.25):
            if jenis == "konf2" and x == 0.75: continue
            nm = f"F-{jenis}-{mod}-x{x}"; t1 = time.time()
            RES[nm] = portfolio(A0 + gen_B(P0, f_snr(jenis, mod, x)), P0); FAM["SNR filter replay (I-47a)"].append(nm)
    print(f"  filter {jenis} selesai ({time.time()-t1:.0f}s/varian)", flush=True)
FAM["SNR bobot (I-47b)"] = []
for jenis in ("hari", "minggu", "dua"):
    for mod in ("B1", "B"):
        for x in (0.5, 0.75, 1.0):
            for w in (0.25, 0.5):
                nm = f"W-{jenis}-{mod}-x{x}-w{w}"; RES[nm] = (BASE[0], w_snr(BASE[1], jenis, mod, x, w)); FAM["SNR bobot (I-47b)"].append(nm)
FAM["REVENGE (I-48)"] = []
GRID_R = [(a, s_, t_) for a in ("balik", "lanjut") for s_ in (1.0, 1.5) for t_ in (1.0, 2.0)] + \
         [("lanjut", 1.5, 0.75), ("lanjut", 2.0, 0.75), ("lanjut", 2.0, 1.0)]   # + 3 tetangga 'lanjut' (uji asap massal IM010 sebelum WF)
for arah, slm, tpm in GRID_R:
            nm = f"R-{arah}-sl{slm}-tp{tpm}"; s, t = portfolio(gen_REV(BASE[1], arah, slm, tpm), dict(P0, CAP=1, PEND=1))
            MOD[nm] = (s, t); RES[nm] = (BASE[0] + s, sorted(BASE[1] + t, key=lambda o: o["t_exit"])); FAM["REVENGE (I-48)"].append(nm)
print("  revenge selesai", flush=True)
FAM["SUSULAN (I-49)"] = []
for slm in (1.0, 1.5):
    for tpm in (1.0, 1.5):
        nm = f"S-sl{slm}-tp{tpm}"; s, t = portfolio(gen_SUS(BASE[0], slm, tpm), dict(P0, CAP=1, PEND=1))
        MOD[nm] = (s, t); RES[nm] = (BASE[0] + s, sorted(BASE[1] + t, key=lambda o: o["t_exit"])); FAM["SUSULAN (I-49)"].append(nm)
print("  susulan selesai", flush=True)

# ------------------------------------------------------------------ modul tindak lanjut sendiri per tahun (sumber edge baru: wajib positif sendiri)
print("\n######## MODUL TINDAK LANJUT SENDIRI (slot sendiri CAP 1) · per tahun R (R/trade)")
for nm, (s, t) in MOD.items():
    M = bi.stats(t, s); pt = per_tahun(t)
    stres = sum(o["R"] - 0.03 for o in t)
    print(f"  {nm:<20} n {M.get('n')} win {M.get('win')} R/tr {M.get('avgR')} R {M.get('totR')} stres {stres:+.1f} DD {M.get('maxDD')} minus {sum(v < 0 for v in pt.values())} th {pt}", flush=True)

# ------------------------------------------------------------------ dampak SNR filter pada SL juara (KURIKULUM: SL dicegah vs pemenang hilang)
print("\n######## DAMPAK FILTER SNR pada trade juara (pasca-trade, indikatif; keputusan dari replay penuh)")
nsl = sum(o["why"] == "SL" for o in BASE[1]); IMPACT = {}
for jenis in ("hari", "minggu", "dua", "konf2"):
    for mod in ("B1", "B"):
        for x in (0.5, 1.0):
            f = f_snr(jenis, mod, x); buang = [o for o in BASE[1] if not f(o["c"], o["t"], o["d"], o["m"], o["lim"], o["atr"])]
            sl = sum(o["why"] == "SL" for o in buang); win = sum(o["R"] > 0 for o in buang)
            mae = np.mean([o["R"] for o in buang]) if buang else 0
            IMPACT[f"{jenis}-{mod}-x{x}"] = (len(buang), sl, win, round(sum(o["R"] for o in buang), 1))
            print(f"  {jenis:<6} {mod:<2} x{x:<4} terbuang {len(buang):4d} R {sum(o['R'] for o in buang):+6.1f} R/tr {mae:+.3f} · SL dicegah {sl:3d}/{nsl} · pemenang hilang {win:3d}")

# ------------------------------------------------------------------ WALK-FORWARD per keluarga + STRES 0,03R/trade
E21 = ts(2022)
def skor(t, y0, y1):
    pt = per_tahun(t); yrs = [pt[y] for y in range(y0, y1 + 1)]
    return (-sum(v <= 0 for v in yrs), sum(yrs) / len(yrs))
JEN = (("pilih<=2021", 2020, 2021, 2022, 2023), ("pilih<=2023", 2020, 2023, 2024, 2025), ("pilih<=2025", 2020, 2025, 2026, 2026))
lap = {"juara": S0, "impact": IMPACT}
for fam, vs0 in FAM.items():
    vs = ["off"] + vs0
    print(f"\n######## {fam} walk-forward ({len(vs0)} varian)", flush=True)
    uji_c, uji_j, rows, pil = [], [], [], []
    for jn, a0, a1, b0, b1 in JEN:
        sk = sorted(((skor(RES[nm][1], a0, a1), nm) for nm in vs), reverse=True)
        pilih = sk[0][1]; pil.append(pilih)
        print(f"  {jn}: 5 teratas " + " · ".join(f"{nm} ({-s[0]} minus, {s[1]:+.1f}R/thn)" for s, nm in sk[:5]) +
              f" | off peringkat {[nm for _, nm in sk].index('off') + 1}/{len(sk)} -> PILIH {pilih}")
        tc, tj = seg(RES[pilih][1], b0, b1), seg(BASE[1], b0, b1); uji_c += tc; uji_j += tj
        for y in range(b0, b1 + 1):
            yc = [o["R"] for o in tc if yr_of(o["t"]) == y]; yj = [o["R"] for o in tj if yr_of(o["t"]) == y]
            rows.append((y, pilih, len(yc), round(sum(yc), 1), len(yj), round(sum(yj), 1)))
    for y, pl, nc, rc, nj, rj in rows:
        print(f"  {y}  {pl:<24} {nc:4d} {rc:+6.1f} {rc / max(nc, 1):+.3f} | juara {nj:4d} {rj:+6.1f} {rj / max(nj, 1):+.3f}")
    sc = bi.stats(sorted(uji_c, key=lambda o: o["t_exit"])); sj = bi.stats(sorted(uji_j, key=lambda o: o["t_exit"]))
    sig = sg.banding([(o["t_exit"], o["R"]) for o in uji_j], [(o["t_exit"], o["R"]) for o in uji_c], ts(2022), None)
    sgs = sg.banding([(o["t_exit"], o["R"] - 0.03) for o in uji_j], [(o["t_exit"], o["R"] - 0.03) for o in uji_c], ts(2022), None)
    print(f"  GABUNGAN UJI 2022-2026: penantang n {sc['n']} R {sc['totR']:+.1f} R/tr {sc['avgR']:+.4f} PF {sc['pf']} DD {sc['maxDD']} beruntun {sc['kalah_beruntun']} tanpa2% {sc['tanpa_top2']}"
          f" | juara n {sj['n']} R {sj['totR']:+.1f} R/tr {sj['avgR']:+.4f} PF {sj['pf']} DD {sj['maxDD']} beruntun {sj['kalah_beruntun']} tanpa2% {sj['tanpa_top2']}")
    print(f"  signifikansi (2022-skrg): P_rasio {sig['P_rasio_lebih_baik']} P_R {sig['P_R_lebih_baik']} pen {sig['penantang']} jua {sig['juara']}")
    print(f"  STRES -0,03R/trade: P_rasio {sgs['P_rasio_lebih_baik']} · penantang {sgs['penantang']} · juara {sgs['juara']}")
    # tetangga: 5 varian pasca-hoc terbaik (TIDAK dipakai keputusan)
    ph = []
    for nm in vs0:
        g = sg.banding([(o["t_exit"], o["R"]) for o in BASE[1]], [(o["t_exit"], o["R"]) for o in RES[nm][1]], ts(2022), None, sims=1000)
        ph.append((g["P_rasio_lebih_baik"], nm, g["penantang"]["DD"], g["penantang"]["R_thn"]))
    ph.sort(reverse=True)
    print(f"  pasca-hoc 2022+ (tidak dipakai keputusan; juara R/thn {g['juara']['R_thn']} DD {g['juara']['DD']}): " +
          " · ".join(f"{nm} P {p} DD {dd} R/thn {r}" for p, nm, dd, r in ph[:6]))
    print(f"  porsi varian P_pasca >= 0,90: {sum(p >= 0.9 for p, *_ in ph)}/{len(ph)} · >= 0,5: {sum(p >= 0.5 for p, *_ in ph)}/{len(ph)}")
    lap[fam] = dict(pilih=pil, rows=rows, P=sig["P_rasio_lebih_baik"], P_R=sig["P_R_lebih_baik"], stres=sgs["P_rasio_lebih_baik"],
                    pen=dict(n=sc["n"], R=sc["totR"], avgR=sc["avgR"], pf=sc["pf"], dd=sc["maxDD"], kb=sc["kalah_beruntun"]),
                    jua=dict(n=sj["n"], R=sj["totR"], avgR=sj["avgR"], pf=sj["pf"], dd=sj["maxDD"], kb=sj["kalah_beruntun"]),
                    pasca=ph[:6], pasca90=sum(p >= 0.9 for p, *_ in ph), nvar=len(ph))
    for nm in [x for x in dict.fromkeys(pil) if x != "off"]:
        s, t = RES[nm]; S = bi.stats(t, s)
        print(f"    terpilih {nm:<24} semua periode n {S['n']} R/tr {S['avgR']:+.4f} PF {S['pf']} WR {S['win']} DD {S['maxDD']} beruntun {S['kalah_beruntun']} th {per_tahun(t)} grup {grp(t)}", flush=True)
json.dump(lap, open(f"{OUT}/sesi_2026-12-02.json", "w"), indent=1, default=str)
print(f"SELESAI ({(time.time()-t0)/60:.1f} mnt)")
