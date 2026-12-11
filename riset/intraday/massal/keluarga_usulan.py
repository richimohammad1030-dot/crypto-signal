"""USULAN keluarga baru untuk bank saringan massal riset/massal/intraday.py (ATURAN_BERSAMA F.2c), sesi 25 Nov 2026.
Sesi riset intraday hanya boleh menulis di riset/intraday/ -> keluarga ini DITITIPKAN di sini; salin ke riset/massal/intraday.py
(dan tambahkan ke KELUARGA) dari chat project bila disetujui.
Celah yang diserang: T2 (monitor edge). Uji sesi 25 Nov (eksperimen/sesi_2026-11-25.py) menunjukkan monitor 365 hari tingkat bot
tidak pernah aktif pada juara (PF 365 hari selalu > 1) -> T2 terpenuhi sebagai PENGAMAN, bukan penambah edge. Keluarga ini
memetakan seberapa sensitif monitor per modul/koin terhadap jendela & bobot (tetangga parameter) agar desain T2 dipilih dari
dataran yang stabil, bukan satu angka."""
import itertools
import inti


def IM006_monitor_modul(M):
    """Monitor PF per strategi (A / B) dengan bobot turun bertingkat; w > 0 tidak mengubah slot (pasca-trade = tepat)."""
    base = M.trades()
    for hari, amb, w in itertools.product((120, 180, 270, 365, 540), (0.95, 1.0, 1.05), (0.25, 0.5, 0.75)):
        yield f"IM006 monitorPF modul {hari}h <{amb} w{w}", inti.monitor_pf(base, hari, amb, w, 20, "strat")


# ============================================================== sesi 28 Nov 2026 (review bulanan)
# Keluarga di bawah membutuhkan arah trade (d) dan limit -> trade dihitung ulang dari BI.orders + BI.portfolio (daftar koin bot,
# sama dengan juara di saringan malam). Bobot w > 0 tidak mengubah slot (pasca-trade = tepat); w = 0 hanya saringan kasar.
import numpy as np, bisect as _bis
_CACHE = {}

def _trade_lengkap(M):
    if "tr" not in _CACHE:
        import backtest_intraday as BI, signal_bot as sb
        P = dict(BI.PARAM)
        _, taken = BI.portfolio(BI.orders(M.H1, M.M15, P), sb.COINS, P["CAP"], P["PEND"])
        _CACHE["tr"] = sorted(taken, key=lambda o: o["t_exit"])
    return _CACHE["tr"]

def _struktur(M):
    """Skill 2 STRUKTUR (definisi tahap 0, 25 Nov): pivot fraktal n=3 H1, NAIK = HH+HL, TURUN = LH+LL; peristiwa BOS/CHoCH."""
    if "st" in _CACHE: return _CACHE["st"]
    out = {}
    for c, G in M.H1.items():
        H, L, C = G["H"], G["L"], G["C"]; n = len(C); m = 3
        ph = np.zeros(n, bool); pl = np.zeros(n, bool)
        if n > 2 * m + 1:
            w = np.lib.stride_tricks.sliding_window_view
            ph[m:n - m] = H[m:n - m] >= w(H, 2 * m + 1).max(axis=1); pl[m:n - m] = L[m:n - m] <= w(L, 2 * m + 1).min(axis=1)
        state = np.zeros(n, np.int8); ev = np.zeros(n, np.int8); sh = [np.nan, np.nan]; sl = [np.nan, np.nan]; s = 0
        for k in range(n):
            i = k - m
            if i >= m:
                if ph[i]: sh = [sh[1], H[i]]
                if pl[i]: sl = [sl[1], L[i]]
                if sh[0] == sh[0] and sl[0] == sl[0]:
                    s = 1 if (sh[1] > sh[0] and sl[1] > sl[0]) else (-1 if (sh[1] < sh[0] and sl[1] < sl[0]) else 0)
            if k > 0 and sh[1] == sh[1] and sl[1] == sl[1]:
                up = C[k] > sh[1] >= C[k - 1]; dn = C[k] < sl[1] <= C[k - 1]
                if s == 1: ev[k] = 2 if up else (-1 if dn else 0)
                elif s == -1: ev[k] = -2 if dn else (1 if up else 0)
            state[k] = s
        out[c] = (G["T"], state, ev)
    _CACHE["st"] = out
    return out

def _ke_inti(tr, w_fn):
    return sorted([dict(t0=o["t_fill"], t1=o["t_exit"], r=o["R"] * w_fn(o), w=1.0, strat=o["m"], koin=o["c"]) for o in tr if w_fn(o) > 0],
                  key=lambda x: x["t1"])

def IM007_struktur_bobot(M):
    """Skill 2 STRUKTUR tahap 2 sebagai BOBOT RISIKO: kecilkan order yang melawan struktur H1 (state berlawanan) atau yang
    didahului CHoCH berlawanan dalam N jam. Modul A / B / AB, w 0 / 0,25 / 0,5. Mencegah: entry melawan tren yang sebenarnya."""
    tr = _trade_lengkap(M); S = _struktur(M)
    def lawan(o, mode, jam):
        T, state, ev = S[o["c"]]; k = _bis.bisect_right(T, o["t"] - 3600) - 1
        if k < 50: return False
        if mode == "S": return int(state[k]) == -o["d"]
        if mode == "N": return int(state[k]) != o["d"]          # tidak searah (lawan atau acak)
        return bool(np.any(ev[max(0, k - jam + 1):k + 1] == -o["d"]))
    for mod in ("A", "B", "AB"):
        for mode, jam in (("S", 0), ("N", 0), ("C", 12), ("C", 24), ("C", 48)):
            for w in (0.0, 0.25, 0.5):
                f = lambda o, mod=mod, mode=mode, jam=jam, w=w: (w if (o["m"] in mod and lawan(o, mode, jam)) else 1.0)
                yield f"IM007 struktur {mode}{jam or ''} {mod} w{w}", _ke_inti(tr, f)

def IM008_snr_bobot(M):
    """Skill 1 SNR cara pakai baru (T10, 28 Nov): jarak limit ke level PERIODE (high/low hari & minggu sebelumnya) sebagai bobot
    risiko. Modul B / B-long / B-short / A, x 0,1-0,75 ATR, w 0 / 0,25 / 0,5 / 0,75."""
    tr = _trade_lengkap(M)
    if "lv" not in _CACHE:
        lv = {}
        for c, G in M.H1.items():
            d = G["T"] // 86400; wk = (d + 3) // 7; tab = []
            for key in (d, wk):
                u, inv = np.unique(key, return_inverse=True)
                mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
                tab.append((dict(zip(u.tolist(), mx.tolist())), dict(zip(u.tolist(), mn.tolist()))))
            lv[c] = tab
        _CACHE["lv"] = lv
    LV = _CACHE["lv"]
    def jarak(o):
        (dh, dl), (wh, wl) = LV[o["c"]]; d = o["t"] // 86400; wk = (d + 3) // 7
        G = M.H1[o["c"]]; k = _bis.bisect_right(G["T"], o["t"] - 3600) - 1; a = float(G["A"][k]); ent = o.get("entry", 0.0)
        lvs = [x for x in (dh.get(d - 1), dl.get(d - 1), wh.get(wk - 1), wl.get(wk - 1)) if x is not None]
        return min((abs(x - ent) / a for x in lvs), default=99.0)
    J = {id(o): jarak(o) for o in tr}
    for mod in ("B", "B1", "B-1", "A"):
        cocok = lambda o, mod=mod: (o["m"] == mod) if mod in ("A", "B") else (o["m"] == "B" and o["d"] == int(mod[1:]))
        for x in (0.1, 0.25, 0.5, 0.75):
            for w in (0.0, 0.25, 0.5, 0.75):
                yield f"IM008 snr-bobot {mod} x{x} w{w}", _ke_inti(tr, lambda o, x=x, w=w, cocok=cocok: w if (cocok(o) and J[id(o)] <= x) else 1.0)


def IM009_ACAK_snr(M, n=200):
    """30 Nov 2026 (pemilik: tidak ada malam menganggur; fokus SNR = T10): pencarian ACAK tiap malam (benih = tanggal) atas cara pakai
    SNR sebagai bobot risiko: jenis level (hari / minggu / keduanya), modul (A, B, B-long, B-short), jarak x ATR, bobot w,
    arah (dekat level = kecilkan ATAU perbesar), digabung opsional dengan monitor PF per modul."""
    import random, inti
    rng = random.Random(getattr(M, "benih", 1)); tr = _trade_lengkap(M)
    if "lv" not in _CACHE:
        next(IM008_snr_bobot(M))                     # membangun cache level (LV) yang sama dengan IM008
    LV = _CACHE["lv"]
    def jarak(o, jenis):
        (dh, dl), (wh, wl) = LV[o["c"]]; d = o["t"] // 86400; wk = (d + 3) // 7
        G = M.H1[o["c"]]; k = _bis.bisect_right(G["T"], o["t"] - 3600) - 1; a = float(G["A"][k]); ent = o.get("entry", 0.0)
        cand = ((dh.get(d - 1), dl.get(d - 1)) if jenis in ("hari", "dua") else ()) + ((wh.get(wk - 1), wl.get(wk - 1)) if jenis in ("minggu", "dua") else ())
        return min((abs(x - ent) / a for x in cand if x is not None), default=99.0)
    J = {}
    for _ in range(n):
        jenis = rng.choice(("hari", "minggu", "dua")); mod = rng.choice(("A", "B", "B1", "B-1"))
        x = rng.choice((0.1, 0.2, 0.3, 0.5, 0.75, 1.0)); w = rng.choice((0.0, 0.25, 0.5, 0.75, 1.25, 1.5))
        if jenis not in J: J[jenis] = {id(o): jarak(o, jenis) for o in tr}
        cocok = (lambda o, mod=mod: (o["m"] == mod)) if mod in ("A", "B") else (lambda o, mod=mod: o["m"] == "B" and o["d"] == int(mod[1:]))
        t = _ke_inti(tr, lambda o, x=x, w=w, cocok=cocok, jj=J[jenis]: w if (cocok(o) and jj[id(o)] <= x) else 1.0)
        nm = f"IM009 ACAK snr {jenis} {mod} x{x:g} w{w:g}"
        if rng.random() < 0.4:
            hari, amb = rng.choice((180, 365)), rng.choice((0.9, 1.0)); t = inti.monitor_pf(t, hari, amb, 0.5, 20, "strat"); nm += f" monPF {hari}h<{amb}"
        yield nm, t


# ============================================================== sesi 2 Des 2026 (ATURAN J: revenge/susulan wajib; intraday belum punya)
def _sim_mkt(D, i0, d, r0, tp_a, hold_bars, P):
    """Market di open candle i0 (taker termasuk slip). Candle isi: SL dulu, TP hanya bila close lewat TP. Funding nyata."""
    import backtest_intraday as BI
    T, O, H, L, C = D["T"], D["O"], D["H"], D["L"], D["C"]; n = len(T)
    fill = float(O[i0]); sl, tp = fill - d * r0, fill + d * tp_a
    for j in range(i0, min(i0 + hold_bars, n)):
        if (d == 1 and L[j] <= sl) or (d == -1 and H[j] >= sl):
            px = sl if j == i0 else (min(sl, O[j]) if d == 1 else max(sl, O[j])); cx = P["TAKER"]; break
        if (d == 1 and H[j] >= tp) or (d == -1 and L[j] <= tp):
            if j == i0 and d * (C[j] - tp) < 0: continue
            px, cx = tp, P["MAKER"]; break
    else:
        j = min(i0 + hold_bars, n) - 1; px, cx = C[j], P["TAKER"]
    pnl = d * (px - fill) - (P["TAKER"] + cx) / 100 * fill - BI.funding_cost(D, int(T[i0]), int(T[j]), d) * fill
    return dict(t0=int(T[i0]), t1=int(T[j]) + 900, r=float(pnl / r0), w=1.0)

def _kirim_lengkap(M):
    if "sent" not in _CACHE:
        import backtest_intraday as BI, signal_bot as sb
        P = dict(BI.PARAM); sent, _ = BI.portfolio(BI.orders(M.H1, M.M15, P), sb.COINS, P["CAP"], P["PEND"])
        _CACHE["sent"] = sent
    return _CACHE["sent"]

def _slot1(tr):
    """slot sendiri CAP 1: trade tindak lanjut tidak tumpang tindih satu sama lain (urut waktu masuk)."""
    out, bebas = [], 0
    for x in sorted(tr, key=lambda x: x["t0"]):
        if x["t0"] >= bebas: out.append(x); bebas = x["t1"]
    return out

def IM010_ACAK_tindaklanjut(M, n=150):
    """ATURAN J (pemilik 30 Nov): REVENGE setelah SL juara (balik/lanjut, modul A/B/AB, SL x ATR, TP y x SL, hold h jam) dan
    SUSULAN order B yang tidak terisi 12 jam (market searah saat kedaluwarsa). Slot sendiri CAP 1, digabung dengan juara.
    Pencarian ACAK berbenih per jam. Short hanya bila koin punya futures saat itu. Uji penuh sesi: eksperimen/sesi_2026-12-02.py."""
    import random, backtest_intraday as BI
    rng = random.Random(getattr(M, "benih", 1) + 10); P = dict(BI.PARAM)
    tr = _trade_lengkap(M); base = _ke_inti(tr, lambda o: 1.0); sent = _kirim_lengkap(M)
    def fut(c, t):
        ts_ = M.H1[c]["fb"][0]; return bool(ts_) and ts_[0] < t
    def atr_o(o):
        G = M.H1[o["c"]]; k = _bis.bisect_right(G["T"], o["t"] - 3600) - 1; return float(G["A"][k])
    for _ in range(n):
        jenis = rng.choice(("rev", "rev", "sus"))
        slm, tpm, hold = rng.choice((0.75, 1.0, 1.5, 2.0)), rng.choice((0.75, 1.0, 1.5, 2.0, 3.0)), rng.choice((4, 8, 12, 24))
        ext = []
        if jenis == "rev":
            arah, mod = rng.choice(("balik", "lanjut")), rng.choice(("A", "B", "AB"))
            for o in tr:
                if o.get("why") != "SL" or o["m"] not in mod: continue
                D = M.M15[o["c"]]; i = int(np.searchsorted(D["T"], o["t_exit"]))
                if i >= len(D["T"]) or D["T"][i] != o["t_exit"]: continue
                d = -o["d"] if arah == "balik" else o["d"]
                if d == -1 and not fut(o["c"], o["t_exit"]): continue
                r0 = slm * atr_o(o); x = _sim_mkt(D, i, d, r0, tpm * r0, hold * 4, P); ext.append(dict(x, strat="R", koin=o["c"]))
            nm = f"IM010 ACAK revenge {arah} {mod} sl{slm:g} tp{tpm:g} h{hold}"
        else:
            for o in sent:
                if o["m"] != "B" or o["filled"]: continue
                D = M.M15[o["c"]]; i = int(np.searchsorted(D["T"], o["t_exp"]))
                if i >= len(D["T"]) or D["T"][i] != o["t_exp"]: continue
                r0 = slm * atr_o(o); x = _sim_mkt(D, i, o["d"], r0, tpm * r0, hold * 4, P); ext.append(dict(x, strat="S", koin=o["c"]))
            nm = f"IM010 ACAK susulan B sl{slm:g} tp{tpm:g} h{hold}"
        yield nm, sorted(base + _slot1(ext), key=lambda x: x["t1"])


# ============================================================== sesi 3 Des 2026 (dorong milestone, pemilik)
# SNR tahap 2 putaran 4 (T10) + paket WAJIB revenge I-51 (ATURAN J: penantang diuji sudah termasuk revenge-nya).
# I-51 = setelah SL modul A -> market long searah di open 15m berikutnya, SL 1 ATR H1, TP 1R, 8 jam, slot sendiri CAP 1.
def _rev_i51(M, tr, syarat=None):
    import backtest_intraday as BI
    P = dict(BI.PARAM); ext = []
    for o in tr:
        if o.get("why") != "SL" or o["m"] != "A": continue
        if syarat is not None and not syarat(o): continue
        D = M.M15[o["c"]]; i = int(np.searchsorted(D["T"], o["t_exit"]))
        if i >= len(D["T"]) or D["T"][i] != o["t_exit"]: continue
        G = M.H1[o["c"]]; k = _bis.bisect_right(G["T"], o["t"] - 3600) - 1; r0 = float(G["A"][k])
        x = _sim_mkt(D, i, 1, r0, r0, 32, P); ext.append(dict(x, strat="R", koin=o["c"]))
    return _slot1(ext)

def _swing_d1(M, n=3):
    key = f"sw{n}"
    if key in _CACHE: return _CACHE[key]
    SW = {}
    for c, G in M.H1.items():
        d_ = G["T"] // 86400; u, inv = np.unique(d_, return_inverse=True); cnt = np.bincount(inv)
        mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
        ok = cnt >= 20; u, mx, mn = u[ok], mx[ok], mn[ok]; px, on = [], []
        for i in range(n, len(u) - n):
            t_on = int(u[i + n]) * 86400 + 86400
            if mx[i] == mx[i - n:i + n + 1].max(): px.append(mx[i]); on.append(t_on)
            if mn[i] == mn[i - n:i + n + 1].min(): px.append(mn[i]); on.append(t_on)
        SW[c] = (np.array(px, float), np.array(on, np.int64))
    _CACHE[key] = SW
    return SW

def _periode(M):
    if "lv4" in _CACHE: return _CACHE["lv4"]
    LV = {}
    for c, G in M.H1.items():
        d_ = G["T"] // 86400; w_ = (d_ + 3) // 7; tab = []
        for key, need in ((d_, 20), (w_, 140)):
            hi, lo = {}, {}
            u, inv = np.unique(key, return_inverse=True); cnt = np.bincount(inv)
            mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
            for k, kk in enumerate(u):
                if cnt[k] >= need: hi[int(kk)], lo[int(kk)] = float(mx[k]), float(mn[k])
            tab += [hi, lo]
        LV[c] = tab
    _CACHE["lv4"] = LV
    return LV

def _level_fn(M, jenis, n, umur):
    SW = _swing_d1(M, n); LV = _periode(M)
    def sw(c, t):
        px, on = SW[c]; m = (on <= t) & (on + umur * 86400 > t); return list(px[m])
    def pr(c, t):
        dh, dl, wh, wl = LV[c]; d_ = t // 86400; w_ = (d_ + 3) // 7
        return [x for x in (dh.get(d_ - 1), dl.get(d_ - 1), wh.get(w_ - 1), wl.get(w_ - 1)) if x is not None]
    return sw if jenis == "swing" else (lambda c, t: sw(c, t) + pr(c, t))

def IM011_ACAK_snr_tp(M, n=40):
    """SNR putaran 4 (dataran putaran 3, I-53): TP order B DIPOTONG sebelum level lawan di jalur TP (SWING-D1 / dua),
    b ATR sebelum level, hanya bila TP baru >= fmin x jarak asli. Replay penuh (TP berubah -> slot berubah) + revenge I-51."""
    import random, backtest_intraday as BI, signal_bot as sb
    rng = random.Random(getattr(M, "benih", 1) + 11); P = dict(BI.PARAM)
    QA = dict(P, B_ON=False); ordA = BI.orders(M.H1, M.M15, QA)
    for _ in range(n):
        jenis, sn, umur = rng.choice(("swing", "dua")), rng.choice((2, 3, 4)), rng.choice((15, 30, 60))
        b, fmin, arah = rng.choice((0.0, 0.1, 0.25, 0.4)), rng.choice((0.3, 0.5, 0.7)), rng.choice(("semua", "long"))
        lvf = _level_fn(M, jenis, sn, umur); out = list(ordA)
        for c, D in M.M15.items():
            T = D["T"]; G = M.H1[c]; GA = G["A"]; nxt = 0
            for i in np.flatnonzero(T % 86400 == 0):
                if i < max(nxt, 900) or T[i] < P["START"]: continue
                k = D["h1"].get(int(T[i]) - 3600)
                if k is None or k < 400: continue
                a = GA[k]; vr = a / GA[k - 336:k].mean(); tr = int(G["reg"][k])
                if vr < P["B_VR"] or a / G["C"][k] < P["B_ATRP"] or tr == 0: continue
                if P["B_BTC"] and int(G["btc"][k]) != tr: continue
                if tr == -1 and (not P["B_SHORT"] or (BI.funding_avg72(G, int(G["T"][k])) or 0) <= 0): continue
                o = D["O"][i]; lim = o - tr * P["B_K"] * a; tp = lim + tr * P["B_TPF"] * P["B_K"] * a; dist = tr * (tp - lim)
                if arah == "semua" or tr == 1:
                    jl = [x for x in lvf(c, int(T[i])) if 0 < tr * (x - lim) < dist]
                    if jl:
                        x = min(jl, key=lambda x: tr * (x - lim)); nt = x - tr * b * a
                        if tr * (nt - lim) >= fmin * dist: tp = nt
                r, nxt = BI.sim(D, i, tr, lim, P["B_SL"] * a, tp, P["B_VALID_JAM"] * 4, P["B_HOLD_JAM"] * 4, None, P)
                out.append(dict(r, t=int(T[i]), c=c, m="B", d=tr, vr=float(vr)))
        _, taken = BI.portfolio(out, sb.COINS, P["CAP"], P["PEND"])
        base = _ke_inti(taken, lambda o: 1.0); rv = _rev_i51(M, taken)
        yield (f"IM011 ACAK snr-tp {jenis} n{sn} u{umur} b{b:g} f{fmin:g} {arah} +I51",
               sorted(base + rv, key=lambda x: x["t1"]))

def IM012_ACAK_snr_revenge(M, n=60):
    """SNR × revenge (T10 + ATURAN J): revenge I-51 hanya bila SL modul A terjadi SETELAH harga menembus level (SWING/periode/dua)
    di antara entry dan SL (tembus = kelanjutan, pelajaran tahap 1) — atau kebalikannya (hanya bila TIDAK ada level)."""
    import random
    rng = random.Random(getattr(M, "benih", 1) + 12); tr = _trade_lengkap(M); base = _ke_inti(tr, lambda o: 1.0)
    for _ in range(n):
        jenis, sn, umur = rng.choice(("swing", "dua", "periode")), rng.choice((2, 3)), rng.choice((15, 30, 60))
        pad, mode = rng.choice((0.0, 0.25, 0.5)), rng.choice(("tembus", "bersih"))
        lvf = _level_fn(M, "dua" if jenis == "periode" else jenis, sn, umur)
        if jenis == "periode":
            LV = _periode(M)
            def lvf(c, t, LV=LV):
                dh, dl, wh, wl = LV[c]; d_ = t // 86400; w_ = (d_ + 3) // 7
                return [x for x in (dh.get(d_ - 1), dl.get(d_ - 1), wh.get(w_ - 1), wl.get(w_ - 1)) if x is not None]
        def syarat(o, lvf=lvf, pad=pad, mode=mode):
            G = M.H1[o["c"]]; k = _bis.bisect_right(G["T"], o["t"] - 3600) - 1; a = float(G["A"][k])
            ada = any(o["exit"] - pad * a <= x <= o["entry"] for x in lvf(o["c"], o["t"]))
            return ada if mode == "tembus" else not ada
        rv = _rev_i51(M, tr, syarat)
        yield f"IM012 ACAK snr-revenge {jenis} n{sn} u{umur} pad{pad:g} {mode}", sorted(base + rv, key=lambda x: x["t1"])

# ============================================================== skill SNR tahap 2 putaran 4b (3 Des 2026, T10)
# SNR sebagai ACUAN KELUAR (eksperimen/skill_snr_keluar_2026-12-03.py): parsial di level pertama di depan (A), trailing di balik
# level yang ditembus (B), kunci +k dipicu tembus level (L), gabungan (AB), dibanding pembanding fixed-R (F: kunci b / parsial p).
# Jalur 15m antara isi & keluar asli; keluar hanya lebih awal; slot tetap (konservatif). Revenge I-51 ditambahkan TANPA lapisan.
def _lapis_keluar(M, o, lvl, mode, b, k, p, f, buf):
    import backtest_intraday as BI
    P = BI.PARAM; D = M.M15[o["c"]]; T = D["T"]
    if o["m"] == "A":
        i = int(np.searchsorted(T, o["t"] - 900)); r0 = P["A_SL"] * float(D["A"][i])
    else:
        G = M.H1[o["c"]]; kk = D["h1"].get(int(o["t"]) - 3600)
        if kk is None: return o["R"]
        r0 = P["B_SL"] * float(G["A"][kk])
    e, d = o["entry"], o["d"]; fee = e / r0 / 100
    i0 = int(np.searchsorted(T, o["t_fill"])); i1 = int(np.searchsorted(T, o["t_exit"] - 900)); s = slice(i0, max(i1 + 1, i0 + 1))
    O, H, L, C = D["O"][s], D["H"][s], D["L"][s], D["C"][s]
    fav = (H - e) / r0 if d == 1 else (e - L) / r0; adv = (L - e) / r0 if d == 1 else (e - H) / r0
    opn = (O - e) * d / r0; cls = (C - e) * d / r0
    tp_asli = (o["exit"] - e) * d / r0 if o["why"] == "TP" else 99.0
    lv = sorted(r for r in ((x - e) * d / r0 for x in lvl(o["c"], o["t_fill"])) if r >= 0.15) if mode != "F" else []
    tp = p
    if mode in ("A", "AB"):
        c_ = [l for l in lv if 0.25 <= l < tp_asli]; tp = c_[0] if c_ else None
    lock = nlock = False; trail = ntrail = -np.inf; part, r_part, sisa = False, 0.0, 1.0
    for j in range(len(O)):
        lock = lock or nlock; trail = max(trail, ntrail); st = max(k if lock else -np.inf, trail)
        if j > 0 and st > -np.inf:
            if opn[j] <= st: return r_part + sisa * (max(opn[j], -1.0) - 0.09 * fee)
            if adv[j] <= st: return r_part + sisa * (st - 0.09 * fee)
        if j == 0: continue
        if tp is not None and not part and fav[j] >= tp and tp < tp_asli: r_part, sisa, part = f * (tp - 0.04 * fee), 1 - f, True
        if b is not None and fav[j] >= b: nlock = True
        if lv and mode in ("B", "AB", "L"):
            br = [l for l in lv if cls[j] > l]
            if br:
                if mode == "L": nlock = True
                else: ntrail = max(ntrail, br[-1] - buf)
    return r_part + sisa * o["R"]

def IM013_ACAK_snr_keluar(M, n=40):
    import random
    rng = random.Random(getattr(M, "benih", 1) + 13); tr = _trade_lengkap(M); rv = _rev_i51(M, tr)
    for _ in range(n):
        mode = rng.choice(("F", "A", "B", "L", "AB")); jenis, sn, umur = rng.choice(("swing", "dua")), rng.choice((2, 3)), rng.choice((30, 60, 120))
        b = rng.choice((None, 0.3, 0.5, 1.0)); k = rng.choice((0.05, 0.1, 0.2)); p = rng.choice((None, 0.5, 1.0)); buf = rng.choice((0.1, 0.25))
        if mode == "F" and b is None and p is None: continue
        if mode != "F": p = None if mode in ("A", "AB") else p
        lvf = _level_fn(M, jenis, sn, umur)
        base = [dict(t0=o["t_fill"], t1=o["t_exit"], r=_lapis_keluar(M, o, lvf, mode, b, k, p, 0.5, buf), w=1.0, strat=o["m"], koin=o["c"]) for o in tr]
        nm = f"IM013 ACAK snr-keluar {mode}{'' if mode == 'F' else ' ' + jenis + f' n{sn} u{umur}'} b{b} k{k} p{p} buf{buf} +I51"
        yield nm, sorted(base + rv, key=lambda x: x["t1"])

# ============================================================== skill SNR tahap 2 putaran 7 (5 Des 2026, T10 add-on)
# DEFINISI BARU (rencana direktur 3 Des): SNR TIMEFRAME TINGGI sebagai KONTEKS REZIM, bukan filter level dekat entry.
# Rezim SNR koin saat order = +1 bila close H1 terakhir > level atas + pad ATR H1 (sudah TEMBUS naik), -1 bila < level bawah - pad,
# 0 di dalam range. Level: high/low HARI sebelumnya, MINGGU sebelumnya, atau SWING-D1 terakhir yang sudah terkonfirmasi (n candle
# kanan). Pelajaran tahap 1: tembusan level D1/W1 lebih sering LANJUT -> trade yang MELAWAN rezim tembus dikecilkan, yang SEARAH
# boleh diperbesar. Bobot pasca-trade w > 0 (slot tidak berubah = tepat); w = 0 hanya saringan kasar. Paket wajib revenge I-51 tanpa bobot.
def _swing_hl(M, n):
    key = f"swhl{n}"
    if key in _CACHE: return _CACHE[key]
    out = {}
    for c, G in M.H1.items():
        d_ = G["T"] // 86400; u, inv = np.unique(d_, return_inverse=True); cnt = np.bincount(inv)
        mx = np.full(len(u), -np.inf); mn = np.full(len(u), np.inf); np.maximum.at(mx, inv, G["H"]); np.minimum.at(mn, inv, G["L"])
        ok = cnt >= 20; u, mx, mn = u[ok], mx[ok], mn[ok]; th, ph, tl, pl = [], [], [], []
        for i in range(n, len(u) - n):
            t_on = int(u[i + n]) * 86400 + 86400                  # aktif setelah n candle D1 kanan selesai
            if mx[i] == mx[i - n:i + n + 1].max(): th.append(t_on); ph.append(mx[i])
            if mn[i] == mn[i - n:i + n + 1].min(): tl.append(t_on); pl.append(mn[i])
        out[c] = (np.array(th, np.int64), np.array(ph), np.array(tl, np.int64), np.array(pl))
    _CACHE[key] = out
    return out

def _rezim_snr(M, o, jenis, n, pad):
    G = M.H1[o["c"]]; k = _bis.bisect_right(G["T"], o["t"] - 3600) - 1
    if k < 50: return 0
    cl, a, t = float(G["C"][k]), float(G["A"][k]), int(G["T"][k]) + 3600
    if jenis == "swing":
        th, ph, tl, pl = _swing_hl(M, n)[o["c"]]; i = np.searchsorted(th, t, "right") - 1; j = np.searchsorted(tl, t, "right") - 1
        hi = ph[i] if i >= 0 else None; lo = pl[j] if j >= 0 else None
    else:
        # hari/minggu dari candle H1 TERAKHIR yang sudah close (T[k]): order B jam 00 UTC dibanding hari/minggu SEBELUM yang baru
        # selesai (hari yang baru selesai memuat candle itu sendiri -> close tidak mungkin di atas high-nya; temuan cek 5 Des)
        dh, dl, wh, wl = _periode(M)[o["c"]]; d_ = int(G["T"][k]) // 86400; w_ = (d_ + 3) // 7
        hi, lo = (dh.get(d_ - 1), dl.get(d_ - 1)) if jenis == "hari" else (wh.get(w_ - 1), wl.get(w_ - 1))
    if hi is not None and cl > hi + pad * a: return 1
    if lo is not None and cl < lo - pad * a: return -1
    return 0

def IM014_ACAK_snr_rezim(M, n=60):
    import random
    rng = random.Random(getattr(M, "benih", 1) + 14); tr = _trade_lengkap(M); rv = _rev_i51(M, tr); RZ = {}
    for _ in range(n):
        jenis, sn, pad = rng.choice(("hari", "minggu", "swing")), rng.choice((2, 3, 5)), rng.choice((0.0, 0.25, 0.5))
        mod = rng.choice(("A", "B", "AB")); wl, ws = rng.choice((0.0, 0.25, 0.5, 1.0)), rng.choice((1.0, 1.25, 1.5))
        if wl == 1.0 and ws == 1.0: continue
        kk = (jenis, sn if jenis == "swing" else 0, pad)
        if kk not in RZ: RZ[kk] = {id(o): _rezim_snr(M, o, jenis, sn, pad) for o in tr}
        z = RZ[kk]
        f = lambda o, z=z, mod=mod, wl=wl, ws=ws: (1.0 if o["m"] not in mod else (wl if z[id(o)] == -o["d"] else (ws if z[id(o)] == o["d"] else 1.0)))
        nm = f"IM014 ACAK snr-rezim {jenis}{' n' + str(sn) if jenis == 'swing' else ''} pad{pad:g} {mod} lawan{wl:g} searah{ws:g} +I51"
        yield nm, sorted(_ke_inti(tr, f) + rv, key=lambda x: x["t1"])

# ============================================================== sesi 12 Des 2026 (ATURAN G/H: mitigasi SL B-short klaster + kontrol ukuran A)
# Penyebab SL live 6-7 Des: 5 SL B-short BTC/ETH/BNB terisi pada candle/jam yang sama (klaster koin besar berkorelasi) -> satu gerakan
# pasar = beberapa SL. Uji sesi (eksperimen/aksi_bshort_2026-12-12.py): WF P_rasio 0,533 -> belum ada aksi yang lolos. Keluarga ini
# memetakan dataran klaster (jumlah B-short terbuka saat isi, korelasi koin besar) x bobot, plus kontrol 'modul A x w' (IM014 'searah 1,5'
# ternyata sebagian besar = risiko A dinaikkan; A x1,25 semua P_rasio 0,77 tanpa SNR). Bobot w > 0 pasca-trade = tepat; w = 0 kasar.
def IM015_ACAK_klaster_bshort(M, n=40):
    import random
    rng = random.Random(getattr(M, "benih", 1) + 15); tr = _trade_lengkap(M); rv = _rev_i51(M, tr)
    bs = sorted([o for o in tr if o["m"] != "A" and o["d"] == -1], key=lambda o: o["t_fill"])
    besar = {"BTC", "ETH", "BNB", "SOL", "XRP"}
    KL = {id(o): sum(1 for x in bs if x is not o and x["t_fill"] <= o["t_fill"] < x["t_exit"]) for o in bs}
    KB = {id(o): sum(1 for x in bs if x is not o and x["c"] in besar and x["t_fill"] <= o["t_fill"] < x["t_exit"]) for o in bs}
    seen = set()
    for _ in range(n):
        jenis = rng.choice(("semua", "besar")); K = rng.choice((1, 2, 3)); w = rng.choice((0.0, 0.25, 0.5, 0.75)); wa = rng.choice((1.0, 1.0, 1.25, 1.5))
        if (jenis, K, w, wa) in seen: continue
        seen.add((jenis, K, w, wa)); C = KL if jenis == "semua" else KB
        f = lambda o, C=C, K=K, w=w, wa=wa: (wa if o["m"] == "A" else (w if id(o) in C and C[id(o)] >= K and (jenis == "semua" or o["c"] in besar) else 1.0))
        yield f"IM015 ACAK klaster-bshort {jenis} K{K} w{w:g} A{wa:g} +I51", sorted(_ke_inti(tr, f) + rv, key=lambda x: x["t1"])
