"""Keluarga BARU untuk bank saringan massal XAU (sesi 26 Nov 2026) — USULAN SALIN ke riset/massal/xau.py.
Sesi riset XAU hanya boleh menulis di riset/xau/ (bank riset/massal/xau.py di luar wewenang sesi & tidak tersalin ke main),
jadi keluarga ditulis di sini dalam format bank yang sama: fungsi(M) -> yield (nama, trade inti). Untuk dipakai workflow
saringan-malam: tambahkan `from keluarga_usulan import X008_tom` (sys.path riset/xau/massal) lalu masukkan ke KELUARGA.
Uji lokal: python riset/xau/massal/keluarga_usulan.py <data_dir>

X008 TOM (sumber edge baru, saringan_1126/uji_1126): BUY 07:00 di hari pergantian bulan (hari bursa terakhir n_akhir +
n_awal pertama), SL k ATR, tutup 23:00 — edge mandiri stabil +0,106/+0,035/+0,118 R/trade (2005-14/15-21/22-26), korelasi
+0,12 dengan live. Celah yang diserang: tahun minus (cara gabung TD/TB memberi 3/16 vs 4/16). Cara gabung (maks 1 posisi/hari):
TA ganti non-KOMBO · TB ganti trade SELL + isi kosong · TC isi hari kosong · TD lewati trade SELL hari TOM.
[lit] Ariel (1987) "A monthly effect in stock returns"; Baur (2013) "The autumn effect of gold"."""
import os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset", "xau", "eksperimen")]
import strat_mesin as sm, audit_mesin as m
import inti


def X008_tom(M):
    import xau as B
    T, O, H, L, C = M.D; A = M.A; N = len(T); HR = ((T // 3600) % 24).astype(int)
    i07 = np.flatnonzero(HR == sm.PLACE)
    bl = np.array([m.wib(T[i]).year * 12 + m.wib(T[i]).month for i in i07])
    awal = np.array([k - np.searchsorted(bl, bl[k]) for k in range(len(i07))])
    sisa = np.array([np.searchsorted(bl, bl[k], side="right") - 1 - k for k in range(len(i07))])
    RAW = [x for x in M.trades() if x["w"] > 0]
    hari = lambda i: int(np.searchsorted(i07, i, side="right") - 1)
    kraw = [hari(x["ip"] if x.get("ip") is not None else x["i0"] - 1) for x in RAW]
    for na, nw, k in itertools.product((1, 2), (2, 3, 4), (1.5, 2.0, 3.0)):
        tom = {}
        for kk, i in enumerate(i07):
            if (awal[kk] < nw or sisa[kk] < na) and i + 1 < N and k * A[i] > 0.5:
                e = O[i + 1]; slp = e - k * A[i]; ex, t1, why = sm._kelola(M.D, i + 1, 1, e, slp, None)
                tom[kk] = dict(d=1, e=e, ex=ex, r0=k * A[i], t0=T[i + 1], t1=t1, why=why, w=1.0, i0=i + 1, ip=i,
                               R=(ex - e) / (k * A[i]), strat="TOM")
        for mode in ("TA", "TB", "TC", "TD"):
            out, pakai = [], set()
            for x, kk in zip(RAW, kraw):
                if kk in tom:
                    pakai.add(kk)
                    if mode == "TA" and x["strat"] != "KOMBO": out.append(tom[kk]); continue
                    if mode == "TB" and x["d"] == -1: out.append(tom[kk]); continue
                    if mode == "TD" and x["d"] == -1: continue
                out.append(x)
            if mode in ("TA", "TB", "TC"): out += [t for kk, t in tom.items() if kk not in pakai]
            if mode == "TD" and k != 1.5: continue          # TD tidak memakai trade TOM -> SL tidak berpengaruh
            yield f"X008 TOM {mode} akhir{na} awal{nw} sl{k}", B.ke_inti(out)


# ---------------- sesi 27 Nov 2026: rezim pasar (WF) ----------------
# X009: bobot strategi menurut rezim hari sebelumnya (fitur D1 yang sudah close), ambang = kuantil trade strategi itu
# pada tahun-tahun SEBELUMNYA (walk-forward, tanpa lihat masa depan). Hipotesis dari IS 2005-21 (rezim_fitur_2026_11_27.py):
# MR/KOMBO melemah saat efisiensi tren 20 hari (ER20) tinggi; SUS tanpa edge di IS (-1,7R/883 trade 2005-26).
_FX = {}
def _fitur_xau(M):
    if "fe" in _FX: return _FX["fe"]
    T, O, H, L, C = M.D
    day = (T // 86400).astype(int); ud, st = np.unique(day, return_index=True); en = np.append(st[1:], len(T))
    dh = np.maximum.reduceat(H, st); dl = np.minimum.reduceat(L, st); dc = C[en - 1]
    tr_ = np.maximum(dh[1:] - dl[1:], np.maximum(abs(dh[1:] - dc[:-1]), abs(dl[1:] - dc[:-1]))); tr_ = np.insert(tr_, 0, dh[0] - dl[0])
    def sma(x, n):
        c = np.cumsum(np.insert(x, 0, 0)); o = np.full(len(x), np.nan); o[n - 1:] = (c[n:] - c[:-n]) / n; return o
    a14, a100 = sma(tr_, 14), sma(tr_, 100); FE = {}
    for k in range(110, len(ud)):
        j = k - 1
        er = lambda n: abs(dc[j] - dc[j - n]) / max(np.sum(np.abs(np.diff(dc[j - n:j + 1]))), 1e-12)
        FE[int(ud[k])] = dict(er20=er(20), er5=er(5), vol=a14[j] / a100[j], rng5=(dh[j - 4:j + 1].max() - dl[j - 4:j + 1].min()) / a14[j],
                              mom20=abs(dc[j] - dc[j - 20]) / a14[j])
    _FX["fe"] = FE; return FE


def _wf_xau(RAW, FE, aturan, mulai=2008):
    yr = lambda t: m.wib(t).year; th = {}
    def ambang(strats, f, q, Y):
        k = (strats, f, q, Y)
        if k not in th:
            v = [FE[int(x["t0"] // 86400)][f] for x in RAW if x["strat"] in strats and int(x["t0"] // 86400) in FE and yr(x["t0"]) < Y]
            th[k] = float(np.quantile(v, q)) if len(v) > 150 else None
        return th[k]
    out = []
    for x in RAW:
        k = 1.0; fe = FE.get(int(x["t0"] // 86400)); Y = yr(x["t0"])
        for strats, f, arah, q, w in aturan:
            if x["strat"] not in strats: continue
            if f is None: k *= w; continue
            a = ambang(strats, f, q, Y) if fe and Y >= mulai else None
            if a is not None and ((fe[f] > a) if arah == "atas" else (fe[f] < a)): k *= w
        out.append(dict(x, w=x["w"] * k))
    return out


def X009_rezim(M):
    import xau as B
    FE = _fitur_xau(M); RAW = [x for x in M.trades() if x["w"] > 0]
    for strats, f, arah, q, w in itertools.product((("MR", "KOMBO"), ("MR",), ("KOMBO",), ("K6",), ("SUS",)),
                                                    ("er20", "er5", "vol", "rng5", "mom20"), ("atas", "bawah"), (0.2, 0.4, 0.6, 0.8), (0.0, 0.5)):
        if (arah == "atas") != (q >= 0.6): continue
        yield f"X009 {'+'.join(strats)} {f} {arah} q{q} w{w}", B.ke_inti(_wf_xau(RAW, FE, [(strats, f, arah, q, w)]))


def X010_rezim_gabung(M):
    """Gabungan rezim + nasib SUS (celah tahun minus/DD/beruntun) + monitor PF per strategi."""
    import xau as B
    FE = _fitur_xau(M); RAW = [x for x in M.trades() if x["w"] > 0]
    for wsus, q, wmr, k6, mon in itertools.product((1.0, 0.5, 0.0), (0.6, 0.8), (0.5, 0.0), (False, True), (False, True)):
        at = [(("SUS",), None, "", 0, wsus), (("MR", "KOMBO"), "er20", "atas", q, wmr)]
        if k6: at.append((("K6",), "er20", "atas", 0.8, 0.5))
        tr = B.ke_inti(_wf_xau(RAW, FE, at))
        if mon: tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "strat")
        yield f"X010 SUS{wsus} MR/KOMBO er20>q{q} w{wmr}{' K6 er20>q0.8 w0.5' if k6 else ''}{' + monitorPF strat' if mon else ''}", tr



# ---------------- 29 Nov 2026: PENCARIAN ACAK di atas LIVE v2 (jalan tiap malam, benih = tanggal) ----------------
def X011_ACAK_v2(M, n=300):
    """Mutasi acak parameter v2 (mesin_v2): ambang rezim MR/K6, bobot, monitor PF, ambang & jendela OCO, SL KOMBO, bobot SUS.
    Celah yang diincar: T1 tahun minus, T7 runtun, T9, P_rasio. Semua ambang tetap walk-forward."""
    import random, mesin_v2 as V2, xau as B
    rng = random.Random(getattr(M, "benih", 1)); asli = {k: getattr(V2, k) for k in
        ("KOMBO_SL", "MR_Q", "K6_Q", "W_REZ", "MON_HARI", "MON_AMB", "MON_W", "MON_N", "OCO_HARI", "OCO_AMB", "OCO_N")}
    basis = {}; oco = [dict(x, strat="OCO") for x in m.potong(m.replay(M.D, A=M.A))]
    try:
        for _ in range(n):
            p = dict(KOMBO_SL=rng.choice((1.5, 1.75, 2.0, 2.25, 2.5)), MR_Q=rng.choice((0.5, 0.6, 0.7, 0.8)),
                     K6_Q=rng.choice((0.6, 0.7, 0.8, 0.9)), W_REZ=rng.choice((0.0, 0.25, 0.5, 0.75)),
                     MON_HARI=rng.choice((180, 270, 365, 540)), MON_AMB=rng.choice((0.9, 1.0, 1.1)), MON_W=rng.choice((0.0, 0.25, 0.5)),
                     MON_N=rng.choice((15, 20, 30)), OCO_HARI=rng.choice((180, 270, 365, 540)), OCO_AMB=rng.choice((1.1, 1.2, 1.3, 1.5, 9e9)),
                     OCO_N=rng.choice((8, 12, 20)))
            for k, v in p.items(): setattr(V2, k, v)
            if p["KOMBO_SL"] not in basis: basis[p["KOMBO_SL"]] = V2.dasar(M.D, M.A, M.F)
            base = [dict(x) for x in basis[p["KOMBO_SL"]]]
            tr = V2.trades(M.D, M.A, M.F, base=base, oco=oco)
            nm = "X011 ACAK " + " ".join(f"{k.lower()}{v:g}" for k, v in p.items())
            yield nm, B.ke_inti(tr)
    finally:
        for k, v in asli.items(): setattr(V2, k, v)


# ---------------- 30 Nov 2026: MITIGASI SL (ATURAN G) + SUMBER EDGE BARU, keduanya di atas LIVE v2 ----------------
def _v2raw(M):
    import mesin_v2 as V2
    if "v2raw" not in M._c: M._c["v2raw"] = V2.trades(M.D, M.A, M.F)
    return M._c["v2raw"]


def _ema(x, n):
    a = 2 / (n + 1); o = np.empty(len(x)); o[0] = x[0]
    for i in range(1, len(x)): o[i] = a * x[i] + (1 - a) * o[i - 1]
    return o


def X012_mitigasi_mr_lawan_tren(M):
    """Mitigasi SL #90 (CELAH berulang live: MR BUY lawan tren H1 = close < EMA200 H1, SL 3 dari 4 sejak 29 Okt; MR rugi 4 minggu
    berturut sejak 2 Nov). ATR rel = ATR H1 candle keputusan / rata ATR 480 candle sebelumnya (tanpa masa depan).
    Varian: band ATR rel x sisi (BUY saja / dua arah cermin) x aksi (lewati / 0,5x). Hari OCO v2 tidak disentuh."""
    import xau as B
    T, O, H, L, C = M.D; A = M.A; E = _ema(C, 200); RAW = _v2raw(M)
    cA = np.cumsum(np.insert(A, 0, 0.0))
    def arel(i): return A[i] / ((cA[i] - cA[i - 480]) / 480) if i >= 480 else np.nan
    for (lo, hi), sisi, w in itertools.product(((1.0, 1.3), (1.0, 9.0), (1.1, 9.0), (0.9, 1.3), (1.2, 9.0)), ("BUY", "2ARAH"), (0.0, 0.5)):
        out = []
        for x in RAW:
            if x["strat"] == "MR" and x.get("ip") is not None:
                i = x["ip"]; lawan = (C[i] < E[i]) if x["d"] == 1 else (C[i] > E[i])
                kena = lawan and (sisi == "2ARAH" or x["d"] == 1) and lo <= arel(i) < hi
                if kena:
                    if w == 0: continue
                    x = dict(x, w=x["w"] * w)
            out.append(x)
        yield f"X012 MR lawan-tren H1 ATRrel {lo}-{hi} {sisi} w{w}", B.ke_inti(out)


def X013_sesi_fix(M):
    """SUMBER EDGE BARU (bukan tambalan juara): pola jam sesi emas di sekitar LBMA PM fix/auction (15:00 London = 21:00/22:00 WIB).
    [lit] Caminschi & Heaney (2014) 'Fixing a leaky fixing: short-term market reactions to the London PM gold price fixing',
    Journal of Futures Markets 34(11). Hanya mengisi hari TANPA trade v2 (maks 1 posisi/hari tetap), masuk market di open jam
    h WIB, arah tetap BUY/SELL atau searah EMA200 H1, SL k ATR, tutup 23:00 WIB (aturan tetap)."""
    import xau as B, strat_mesin as sm
    T, O, H, L, C = M.D; A = M.A; N = len(T); E = _ema(C, 200); RAW = _v2raw(M)
    HR = ((T // 3600) % 24).astype(int); hari_ada = {int(x["t0"] // 86400) for x in RAW}
    for hw, arah, k in itertools.product((14, 15, 19, 20, 21, 22), ("BUY", "SELL", "TREN"), (1.0, 1.5)):
        hu = hw - 7; extra = []
        for q in np.flatnonzero(HR == hu):
            if q < 250 or int(T[q] // 86400) in hari_ada or T[q] - T[q - 1] != 3600: continue
            d = 1 if arah == "BUY" else -1 if arah == "SELL" else (1 if C[q - 1] > E[q - 1] else -1)
            dist = k * A[q - 1]
            if dist <= 0.5: continue
            e = O[q]; ex, t1, why = sm._kelola(M.D, q, d, e, e - d * dist, None)
            extra.append(dict(d=d, e=e, ex=ex, r0=dist, t0=T[q], t1=t1, why=why, w=1.0, i0=q, ip=q - 1,
                              R=(ex - e) * d / dist, strat="FIX"))
        yield f"X013 FIX isi-kosong {hw}WIB {arah} sl{k}", B.ke_inti(sorted(RAW + extra, key=lambda x: x["t0"]))


def X014_snr_lokasi(M):
    """SKILL SNR tahap 2 definisi baru (setelah putaran 3/3 30 Nov, skill_snr_t2c.py): zona SWING sebagai SYARAT LOKASI trade
    mean reversion v2 (MR/KOMBO). Di lokasi = zona aktif (tanpa masa depan) yang menahan di belakang entry dalam j ATR H1.
    Putaran 3: 'lewati di luar lokasi SWD j1.0' memberi 2/16 tahun minus, DD 22R, beruntun 10 tetapi R/thn turun, 3,5/mg,
    P 0,57; '1,5x di lokasi' P 0,72 (tetap) / 0,28 (WF). Keluarga ini: GABUNGAN bobot di lokasi (1; 1,25; 1,5) x di luar
    (0; 0,5; 1; ke K6) x jenis (SWD, SW) x j (0,75; 1; 1,5) x komponen (MR+KOMBO, MR) = 132 varian (T1/T6/T7 + frekuensi T8)."""
    import xau as B, skill_snr as sk, multi_mesin as mm, mesin_v2 as V2
    D, A = M.D, M.A; T = D[0]; RAW = _v2raw(M)
    if "snrz" not in M._c:
        Z, _ = sk.bangun(D)
        arr = lambda zs: {k: np.array([z[k] for z in zs]) for k in ("tav", "exp", "lo", "hi")}
        M._c["snrz"] = dict(SW=arr([z for z in Z if z["jenis"].startswith("SWING")]),
                            SWD=arr([z for z in Z if z["jenis"].startswith("SWING") and z["tf"] == "D1"]))
    ZZ = M._c["snrz"]
    def ada(S, t, e, d, jr):
        ak = (S["tav"] <= t) & (S["exp"] > t)
        k = ak & ((S["lo"] <= e) & (S["hi"] >= e - jr) if d == 1 else (S["hi"] >= e) & (S["lo"] <= e + jr))
        return bool(k.any())
    K6ALL = {int(x["t0"] // 86400): x for x in mm.trades_k6(D, A, M.F)}
    ER = V2.er20_harian(D); TAB = V2.ambang_tabel(D, A, M.F)
    def k6(x):
        k = K6ALL.get(int(x["t0"] // 86400))
        if k is None: return None
        thr = TAB.get(m.wib(k["t0"]).year, (None, None))[1]; er = ER.get(int(T[x["ip"]] + 3600) // 86400)
        return dict(k, strat="K6", w=V2.W_REZ if (thr is not None and er is not None and er > thr) else 1.0)
    LOK = {}
    for idx, x in enumerate(RAW):
        if x["strat"] in ("MR", "KOMBO"):
            a = A[x["i0"] - 1]
            for jn in ("SW", "SWD"):
                for j in (0.75, 1.0, 1.5): LOK[(idx, jn, j)] = ada(ZZ[jn], x["t0"], x["e"], x["d"], j * a)
    for jn, j, komp, wi, wo in itertools.product(("SWD", "SW"), (0.75, 1.0, 1.5), (("MR", "KOMBO"), ("MR",)),
                                                 (1.0, 1.25, 1.5), (0.0, 0.5, 1.0, "K6")):
        if wi == 1.0 and wo == 1.0: continue
        out = []
        for idx, x in enumerate(RAW):
            if x["strat"] in komp:
                if LOK[(idx, jn, j)]: x = dict(x, w=x["w"] * wi)
                elif wo == "K6":
                    k = k6(x)
                    if k is not None: out.append(k)
                    continue
                elif wo == 0.0: continue
                else: x = dict(x, w=x["w"] * wo)
            out.append(x)
        yield f"X014 SNR-lokasi {jn} j{j} {'+'.join(komp)} di{wi} luar{wo}", B.ke_inti(out)

# ---------------- 3 Des 2026 (uji_1203.py / uji_1203b.py): edge baru gap pekan, SNR pada OCO, optimasi revenge (ATURAN J) --------
def _nr(M):
    """Trade nyata v2 TANPA revenge (revenge dihitung ulang dari trade yang tersisa per varian)."""
    import mesin_v2 as V2
    if "v2nr" not in M._c:
        oco = [dict(x, strat="OCO") for x in m.potong(m.replay(M.D, A=M.A))]
        M._c["v2nr"] = V2.trades(M.D, M.A, M.F, oco=oco, rev=False); M._c["oco_all"] = oco
    return M._c["v2nr"]


def X015_gap_pekan(M):
    """SUMBER EDGE BARU #105: gap akhir pekan Senin 07:00 WIB (close Jumat vs close candle sebelum 07:00 Senin), fade ke close Jumat
    (TP) atau ikut, SL k ATR, tutup 23:00. [lit] French (1980) weekend effect. Sesi 3 Des: mandiri 2005-26 R/trade -0,01..-0,15
    (fade) dan -0,10..-0,16 (ikut); isi-kosong hanya ±1 trade/thn -> GAGAL sebagai edge. Di bank untuk konfirmasi data baru."""
    import xau as B, mesin_v2 as V2
    T, O, H, L, C = M.D; A = M.A; NR = _nr(M); HR = ((T // 3600) % 24).astype(int); hv = {int(x["t0"] // 86400) for x in NR}
    SEN = []
    for f in np.flatnonzero(np.diff(T) > 40 * 3600) + 1:
        for q in range(f, min(f + 6, len(T) - 1)):
            if HR[q] == 0: SEN.append((q, C[f - 1])); break
    for g, k, arah, mode in itertools.product((0.25, 0.5, 1.0), (1.0, 1.5, 2.0), ("fade", "ikut"), ("isi", "prior")):
        tr = []
        for q, cf in SEN:
            if q < 500: continue
            a = A[q - 1]; gp = C[q - 1] - cf
            if a <= 0 or abs(gp) < g * a: continue
            d = (-1 if gp > 0 else 1) if arah == "fade" else (1 if gp > 0 else -1); e = O[q]; dist = k * a
            tp = cf if arah == "fade" else None
            if arah == "fade" and (tp - e) * d <= 0.1 * a: continue
            ex, t1, why = sm._kelola(M.D, q, d, e, e - d * dist, tp)
            tr.append(dict(d=d, e=e, ex=ex, r0=dist, t0=T[q], t1=t1, why=why, w=1.0, i0=q, ip=q - 1, R=(ex - e) * d / dist, strat="GAP"))
        if mode == "isi": nyata = NR + [x for x in tr if int(x["t0"] // 86400) not in hv]
        else:
            hg = {int(x["t0"] // 86400) for x in tr}; nyata = [x for x in NR if int(x["t0"] // 86400) not in hg] + tr
        nyata.sort(key=lambda x: x["t0"])
        yield f"X015 GAP-pekan {mode} g{g} sl{k} {arah}", B.ke_inti(sorted(nyata + V2.revenge(M.D, M.A, nyata), key=lambda x: x["t0"]))


def X016_snr_oco(M):
    """SKILL SNR tahap 2 cara pakai baru #104: zona SWING pada OCO (komponen aktif hampir setiap hari di v2 sejak 2025).
    Penghalang = zona swing lawan di depan entry dalam j ATR -> bobot wh; tembus = zona di belakang entry dalam j ATR -> wt.
    Sesi 3 Des: OCO semua hari 2004-21 penghalang SW j0,5 -0,13 R/trade lebih buruk (konsisten 2 periode), 2022-26 tidak;
    integrasi v2 WF P 0,30 -> gagal. Di bank untuk konfirmasi."""
    import xau as B, mesin_v2 as V2, skill_snr as sk
    T = M.D[0]; NR = _nr(M)
    if "snrz" not in M._c:
        Z, _ = sk.bangun(M.D)
        arr = lambda zs: {k: np.array([z[k] for z in zs]) for k in ("tav", "exp", "lo", "hi")}
        M._c["snrz"] = dict(SW=arr([z for z in Z if z["jenis"].startswith("SWING")]),
                            SWD=arr([z for z in Z if z["jenis"].startswith("SWING") and z["tf"] == "D1"]))
    ZZ = M._c["snrz"]
    def kelas(x, jn, j):
        S = ZZ[jn]; t = T[x["ip"]] + 3600; e, d, jr = x["e"], x["d"], j * x["a"]; ak = (S["tav"] <= t) & (S["exp"] > t)
        if d == 1: return bool((ak & (S["lo"] > e) & (S["lo"] <= e + jr)).any()), bool((ak & (S["hi"] <= e) & (S["hi"] >= e - jr)).any())
        return bool((ak & (S["hi"] < e) & (S["hi"] >= e - jr)).any()), bool((ak & (S["lo"] >= e) & (S["lo"] <= e + jr)).any())
    for jn, j, wh, wt in itertools.product(("SW", "SWD"), (0.5, 1.0, 1.5), (0.0, 0.5, 1.0), (1.0, 1.5)):
        if wh == 1.0 and wt == 1.0: continue
        out = []
        for x in NR:
            if x["strat"] == "OCO":
                h, tm = kelas(x, jn, j)
                if h:
                    if wh == 0.0: continue
                    x = dict(x, w=x["w"] * wh)
                elif tm: x = dict(x, w=x["w"] * wt)
            out.append(x)
        yield f"X016 SNR-OCO {jn} j{j} hal{wh} tem{wt}", B.ke_inti(sorted(out + V2.revenge(M.D, M.A, out), key=lambda x: x["t0"]))


def X017_revenge_v2(M):
    """#106 ATURAN J (revenge wajib dioptimasi): REV live 90 hari PF 0,68 (-2,6R/24), 365 hari PF 1,14; edge historis +0,026 R/trade.
    Grid SL ATR x TP R x jam keputusan maks (UTC) x bobot, di atas trade nyata v2 (OCO adaptif). Seleksi WAJIB WF (bukan per
    strategi asal, overfit 30 Nov)."""
    import xau as B, mesin_v2 as V2
    NR = _nr(M); asli = (V2.REV_SL, V2.REV_TP, V2.REV_JAM_MAKS)
    try:
        for sl, tp, jm, w in itertools.product((3.0, 4.0, 5.0), (2.0, 3.0, 4.0), (4, 7, 10), (0.5, 1.0)):
            if (sl, tp, jm, w) == (4.0, 3.0, 7, 1.0): continue
            V2.REV_SL, V2.REV_TP, V2.REV_JAM_MAKS = sl, tp, jm
            rv = [dict(x, w=x["w"] * w) for x in V2.revenge(M.D, M.A, NR)]
            yield f"X017 REV sl{sl} tp{tp} jam{jm} w{w}", B.ke_inti(sorted(NR + rv, key=lambda x: x["t0"]))
    finally:
        V2.REV_SL, V2.REV_TP, V2.REV_JAM_MAKS = asli


if __name__ == "__main__":
    import xau as B, inti
    M = B.Mesin(*B.muat(sys.argv[1])); (a, b), (c, d) = B.PERIODE
    j = B.ke_inti(M.trades()); ji, jo = inti.nilai(j, 0.5, a, b, 3), inti.nilai(j, 0.5, c, d, 3)
    hs = []
    for nm, tr in X008_tom(M):
        si, so = inti.nilai(tr, 0.5, a, b, 3), inti.nilai(tr, 0.5, c, d, 3); hs.append((inti.kunci(si), nm, si, so))
    hs.sort(key=lambda h: h[0])
    print(f"JUARA | {inti.baris(ji)} | {inti.baris(jo)}")
    for _, nm, si, so in hs[:10]:
        print(f"{nm} | {inti.baris(si)} | {inti.baris(so)} | penantang {inti.penantang(si, so, ji, jo)}")
    print(f"varian {len(hs)} · penantang {sum(inti.penantang(h[2], h[3], ji, jo) for h in hs)}")


# ---------------- 3 Des 2026 (sesi dorong T7, arahan direktur): LAPISAN KELUAR di atas LIVE v2 (#107) ----------------
def X018_ACAK_t7_keluar(M, n=60):
    """#107 T7 runtun 15 -> <= 10 lewat manajemen keluar TANPA mengubah sinyal/entry v2 (riset/xau/eksperimen/t7_keluar_xau.py):
    KUNCI (setelah +b R, SL ke +k R mulai candle berikutnya), PARSIAL (f bagian di +p R), jeda beruntun j. Revenge dihitung ULANG
    sesudah lapisan (trade keluar kunci tidak memicu revenge; ATURAN J). Anti-optimis: candle isi tidak dipakai, ambigu = terburuk,
    +0,02 R per keluar baru. WF pra-registrasi 3 Des (336 varian): P_rasio 0,525 -> gagal; keluarga acak ini menjelajah ruang
    lebih lebar (b kecil/k > biaya, p kecil) — tetap WAJIB WF + P_rasio sebelum dipakai."""
    import random, t7_keluar_xau as TK
    rng = random.Random(getattr(M, "benih", 1) + 18)
    if "lapis" not in M._c: M._c["lapis"] = TK.Lapis(M.D, M.A, M.F)
    L = M._c["lapis"]; dilihat = set()
    for _ in range(n):
        b, k = rng.choice((None, 0.3, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0)), rng.choice((0.1, 0.2, 0.25, 0.3, 0.5, 0.75))
        if b is not None and k >= b: continue
        p, f = rng.choice(((None, 0.0), (0.25, 0.25), (0.4, 0.33), (0.5, 0.33), (0.5, 0.5), (0.75, 0.33), (1.0, 0.33), (1.0, 0.5),
                           (1.5, 0.33), (2.0, 0.5)))
        jd = rng.choice((None, None, 4, 6, 8))
        g = (b, k if b is not None else None, p, f, jd)
        if (b is None and p is None) or g in dilihat: continue
        dilihat.add(g)
        tr = L.jalan(b, k, p, f, jd)
        yield f"X018 ACAK t7-keluar b{b} k{g[1]} p{p} f{f} jeda{jd}", [{kk: v for kk, v in x.items() if kk not in ("_id", "induk")} for x in tr]


def X019_ACAK_kunci_runtun(M, n=60):
    """#109/#110 (sesi 3 Des b): lapisan di atas LIVE v2 + revenge (riset/xau/eksperimen/lapis_t1t7_2026-12-03b.py):
    KUNCI SAAT RUNTUN (T7: hanya bila bot sedang kalah beruntun >= N, trade berikutnya memakai kunci b/k BERSIH biaya) +
    monitor edge per strategi (T2/T1: PF bayangan strategi `hari` < ambang -> bobot w; REV ikut induk) + bobot KOMBO wk.
    WF pra-registrasi 3 Des b: kunci murni -> runtun WF 7 (juara 10) tetapi P_rasio 0,41; + monitor/KOMBO -> P_rasio 0,08-0,09
    (overfit 2005-17: 2018/2019/2021 minus di uji). Keluarga acak ini menjelajah N/b/k/hari/ambang lain — WAJIB WF + P_rasio."""
    import random, importlib.util as iu
    rng = random.Random(getattr(M, "benih", 1) + 19)
    if "lapis_t1t7" not in M._c:
        p = os.path.join(REPO, "riset", "xau", "eksperimen", "lapis_t1t7_2026-12-03b.py")
        s = iu.spec_from_file_location("lapis_t1t7", p); LP = iu.module_from_spec(s); s.loader.exec_module(LP)
        M._c["lapis_t1t7"] = LP.Eng(M.D, M.A, M.F)
    E = M._c["lapis_t1t7"]; dilihat = set()
    for _ in range(n):
        kn = rng.choice((None, 3, 4, 5, 6, 7, 8))
        b, k = rng.choice((0.4, 0.5, 0.6, 0.75, 1.0)), rng.choice((0.05, 0.1, 0.15, 0.2, 0.3))
        mon = rng.choice((None, None, (rng.choice((120, 180, 270, 365, 540)), rng.choice((0.8, 0.9, 1.0, 1.1)), rng.choice((0.0, 0.25, 0.5)))))
        wk = rng.choice((1.0, 1.0, 1.25, 1.5))
        g = (kn, b if kn else None, k if kn else None, mon, wk)
        if (kn is None and mon is None and wk == 1.0) or g in dilihat or (kn and k >= b): continue
        dilihat.add(g)
        tr = E.jalan(mon, kn, b, k, wk=wk, k_bersih=True)
        yield f"X019 ACAK kunci-runtun N{kn} b{g[1]} k{g[2]} mon{mon} kombo{wk}", [dict({kk: v for kk, v in x.items() if kk not in ("why", "kunci")}, ip=None) for x in tr]


# ---------------- 3 Des 2026 c (agen riset, arahan direktur: SUMBER EDGE BARU 2018-21) — ide #111 ----------------
def X020_ACAK_pdr_posisi2(M, n=40):
    """#111 (edge_baru_2026-12-03c.py + edge_baru_wf_2026-12-03c.py): modul POSISI KEDUA di atas LIVE v2 + revenge (+ kunci saat
    runtun #109b). PDR = tembus rentang hari UTC kemarin: close candle keputusan (jam UTC >= 07 = 14:00 WIB, sesudah revenge)
    > high kemarin (+buf ATR) -> BUY, < low kemarin -> SELL, market open berikutnya, SL s ATR, TP opsional, tutup 23:00 WIB.
    Maks 2 posisi/hari (revenge v2 didahulukan). Mandiri 2005-14/15-17/18-21/22-26: +0,036/+0,189/+0,124/+0,209 R/trade (ikut,
    SL 1); WF pra-registrasi 3 Des c: P_rasio 0,81 (P_R 0,96) tetapi T1 gagal (2019; WF 2018/19/21). Acak: jam {7,8,9,10} x SL
    {0,75..2} x TP {-,2,3} x buf {0,0,25,0,5} x bobot {0,5 0,75 1} x kunci {-, N3-6 b0,5-0,75 k0,1-0,2} — WAJIB WF + P_rasio."""
    import random, importlib.util as iu
    rng = random.Random(getattr(M, "benih", 1) + 20)
    if "edge_wf" not in M._c:
        p = os.path.join(REPO, "riset", "xau", "eksperimen", "edge_baru_wf_2026-12-03c.py")
        s = iu.spec_from_file_location("edge_baru_wf", p); W = iu.module_from_spec(s); s.loader.exec_module(W)
        M._c["edge_wf"] = (W, W.LP.Eng(M.D, M.A, M.F), W.EB.Modul(M.D, M.A))
    W, E, MD = M._c["edge_wf"]; dilihat = set()
    for _ in range(n):
        v = ("PDR", "ikut", rng.choice((0.75, 1.0, 1.25, 1.5, 2.0)), rng.choice((None, None, 2.0, 3.0)),
             rng.choice((7, 8, 9, 10)), rng.choice((0.0, 0.0, 0.25, 0.5)))
        wm = rng.choice((0.5, 0.75, 1.0))
        kun = rng.choice((None, (rng.choice((3, 4, 5, 6)), rng.choice((0.5, 0.75)), rng.choice((0.1, 0.2)))))
        g = (v, wm, kun)
        if g in dilihat: continue
        dilihat.add(g)
        tr = W.jalan_gabung(E, MD.jalan(v), kun, wm)
        yield (f"X020 ACAK pdr2 s{v[2]} tp{v[3]} jam{v[4]} buf{v[5]} w{wm} kunci{kun}",
               [dict({kk: x2 for kk, x2 in x.items() if kk not in ("why", "kunci")}, ip=None) for x in tr])


def X021_ACAK_modul2_rezim(M, n=40):
    """#112 (edge_baru_2026-12-03d.py + edge_baru_wf_2026-12-03d.py): modul kedua multi-hari (PWR rentang pekan lalu, VCE kontraksi
    5/20 hari -> tembus 5 hari, ID inside day -> tembus hari induk, GAP gerak semalam >= 0,5 rentang harian, DON Donchian 20, PDR)
    sebagai POSISI KEDUA (keputusan close 07 UTC = 15:00 WIB, sesudah revenge; maks 2/hari) + REZIM ex-ante (faktor 0/1 untuk MR/K6
    yang sudah dikecilkan rezim v2, ER20 tinggi) + kunci saat runtun #109b. WF pra-registrasi 3 Des d: P_rasio 0,71 (grid) / 0,54
    (admisi), T1 gagal 2019/2021; rezim K6=0 dipilih konsisten di 3-4 jendela. Acak: 1-2 modul x bobot {0,5 0,75 1} x rezim x kunci
    {-, N3-5 b0,5-0,75 k0,1-0,2} — WAJIB WF + P_rasio."""
    import random, importlib.util as iu
    rng = random.Random(getattr(M, "benih", 1) + 21)
    if "edge_wf_d" not in M._c:
        p = os.path.join(REPO, "riset", "xau", "eksperimen", "edge_baru_wf_2026-12-03d.py")
        s = iu.spec_from_file_location("edge_baru_wf_d", p); W = iu.module_from_spec(s); s.loader.exec_module(W)
        E, MD = W.LP.Eng(M.D, M.A, M.F), W.E2.Modul2(M.D, M.A)
        M._c["edge_wf_d"] = (W, E, {W.E2.nama(v): MD.jalan(v) for v in W.E2.SEMUA})
    W, E, mt = M._c["edge_wf_d"]; dilihat = set(); nm = sorted(mt)
    for _ in range(n):
        mods = tuple(sorted(rng.sample(nm, rng.choice((1, 1, 2)))))
        mo = tuple((k, rng.choice((0.5, 0.75, 1.0))) for k in mods)
        rez = rng.choice(W.REZ)
        kun = rng.choice((None, (rng.choice((3, 4, 5)), rng.choice((0.5, 0.75)), rng.choice((0.1, 0.2)))))
        g = (mo, rez, kun)
        if g in dilihat: continue
        dilihat.add(g)
        tr = W.gabung(E, [(mt[k], w) for k, w in mo], rez, kun)
        yield (f"X021 ACAK modul2 {'+'.join(f'{k}w{w}' for k, w in mo)} rezim{rez} kunci{kun}",
               [dict({kk: x2 for kk, x2 in x.items() if kk not in ("why", "kunci")}, ip=None) for x in tr])


# ---------------- 7 Des 2026 (sesi rutin) — mitigasi SL ATURAN G b: OCO searah tren kena SL 4x beruntun 30 Nov-3 Des ----------------
def X022_oco_konfirmasi(M):
    """#115 MITIGASI SL OCO (kategori CELAH 'OCO searah tren H1' 4x dalam 7 hari, 30 Nov-3 Des; 3 dari 4 kena SL <= 8 jam, 2 dalam
    1 jam = tembusan palsu). Hipotesis: stop entry OCO tepat di tepi range 3 candle terlalu dekat -> tembusan palsu sesi Asia/awal
    London mengisi lalu berbalik. Mitigasi diuji: entry digeser buf x ATR di luar range (konfirmasi tembus lebih jauh) {0,1 0,25 0,5}
    x SL OCO {1,5 (live) 2,0} ATR x geser SL ke impas setelah +1R {tidak, ya}. Gerbang OCO adaptif v2 (PF 365 h >= 1,2) dihitung
    dari OCO varian itu sendiri; revenge dihitung ulang (ATURAN J). 12 varian, pra-registrasi; WAJIB WF + P_rasio sebelum klaim.
    Catatan: 4 SL beruntun OCO masih di dalam rentang historis (370 episode >= 4 sejak 2004; PF OCO 365 h 1,38 per 4 Des)."""
    import xau as B, mesin_v2 as V2
    for buf, sl, be in itertools.product((0.1, 0.25, 0.5), (1.5, 2.0), (None, 1.0)):
        oco = [dict(x, strat="OCO") for x in m.potong(m.replay(M.D, A=M.A, buf=buf, sl_atr=sl, be_r=be))]
        tr = V2.trades(M.D, M.A, M.F, oco=oco)
        yield f"X022 OCO-konfirmasi buf{buf} sl{sl} be{be}", B.ke_inti(tr)


# ---------------- 10 Des 2026 (sesi rutin) — aksi ATURAN H + mitigasi SL ATURAN G b: OCO 7 SL + 1 kecil dari 8 trade 30 Nov-9 Des ------
def X023_oco_gerbang(M):
    """#117/#118 GERBANG & SISI OCO ADAPTIF (eksperimen/oco_gerbang_2026-12-10.py, oco_sl_cepat_2026-12-10.py). Live v2 rugi 2 minggu
    (OCO 8 kalah beruntun = runtun >= 8 PERTAMA saat OCO aktif sejak 2004; 3 dari 4 SL 3-9 Des dalam 1 jam). Hipotesis: (a) gerbang
    PF 365 h terlalu lambat -> PF {90 180 365} h x ambang {1,1 1,2 1,3}, gerbang ganda PF365 >= 1,2 & PF90 >= {0,8 1,0}, mati setelah
    N {4 6 8} kalah bayangan beruntun; (b) sisi OCO LAWAN tren EMA200 H1 lebih buruk di 2005-21 DAN 2022-26 -> bobot lawan {1 0,5 0}.
    Lokal WF 10 Des: (a) P_rasio 0,64 (gerbang cepat 90/180 h menambah hari OCO buruk; 2023 jadi minus), (b) WF memilih live di 6/6
    jendela (P 0,50). Di bank untuk pemantauan malam (penilaian inti sama); revenge dihitung ulang (ATURAN J). 3x(9+2+3) = 42 varian."""
    import bisect
    import xau as B, mesin_v2 as V2
    D, A = M.D, M.A; T, C = D[0], D[4]
    if "x023" not in M._c:
        _, base, oco, _ = V2.trades(D, A, M.F, rinci=True, rev=False)
        E200 = m.ema(C, 200); M._c["x023"] = (base, oco, E200)
    base, oco, E200 = M._c["x023"]
    jam07 = sorted({int(t) for t in T if (int(t) // 3600) % 24 == 23})
    hari = lambda x: int(T[x["ip"]] // 86400)
    gerb = [("PF", h, a) for h in (90, 180, 365) for a in (1.1, 1.2, 1.3)] + [("DUA", 0.8), ("DUA", 1.0)] + [("RUN", n) for n in (4, 6, 8)]
    for wl in (1.0, 0.5, 0.0):
        oc = sorted([dict(x, w=1.0 if x["d"] == (1 if C[x["ip"]] > E200[x["ip"]] else -1) else wl) for x in oco], key=lambda x: x["t1"])
        r = [(x["R"] - V2.BIAYA / x["r0"]) * x["w"] for x in oc]; t1s = [x["t1"] for x in oc]
        ot = (t1s, np.cumsum([max(v, 0) for v in r]), np.cumsum([max(-v, 0) for v in r]))
        for g in gerb:
            if wl == 1.0 and g == ("PF", 365, 1.2): continue          # = juara live
            ak = {}
            for t in jam07:
                tt = t + 3600
                if g[0] == "PF":
                    pf = V2._pf_jendela(*ot, tt, g[1], 8); a = pf is not None and pf >= g[2]
                else:
                    pf = V2._pf_jendela(*ot, tt, 365, 8); a = pf is not None and pf >= 1.2
                    if g[0] == "DUA":
                        p9 = V2._pf_jendela(*ot, tt, 90, 8); a = a and (p9 is None or p9 >= g[1])
                    else:
                        j = bisect.bisect_left(t1s, tt); n = 0
                        while j - 1 - n >= 0 and r[j - 1 - n] < 0: n += 1
                        a = a and n < g[1]
                ak[t // 86400] = a
            out = [x for x in base if not ak.get(hari(x), False)] + [x for x in oc if ak.get(hari(x), False) and x["w"] > 0]
            out = out + V2.revenge(D, A, out); out.sort(key=lambda x: x["t0"])
            yield f"X023 OCO-gerbang lawan{wl} {'-'.join(str(v) for v in g)}", B.ke_inti(out)


# ---------------- 14 Des 2026 (sesi rutin) — aksi ATURAN H #121: OCO 10 trade 9 SL sejak 30 Nov, PF OCO 365 h tetap 1,38 ----------------
def X027_oco_relatif(M):
    """#121 GERBANG OCO RELATIF (eksperimen/sesi_2026-12-14.py): hari d memakai OCO hanya bila PF_h(OCO bayangan) >= marjin x
    PF_h(mesin dasar bayangan, bersih x bobot v2) — aksi aturan H.2 'ganti dengan strategi lain dari MENU' secara otomatis.
    Lokal 14 Des (3 varian, syarat PF365 >= 1,2 tetap): WF memilih live 5/6 jendela, P_rasio 0,55 -> gagal; bank ini menjelajah
    h {60 90 120 180 365} x marjin {1,0 1,15} x syarat dasar {PF365 >= 1,2 (live), tanpa}. 20 varian; revenge dihitung ulang (ATURAN J)."""
    import xau as B, mesin_v2 as V2
    D, A = M.D, M.A; T = D[0]
    if "x027" not in M._c:
        _, base, oco, _ = V2.trades(D, A, M.F, rinci=True, rev=False)
        cum = lambda xs, f: ([x["t1"] for x in xs], np.cumsum([max(f(x), 0) for x in xs]), np.cumsum([max(-f(x), 0) for x in xs]))
        oc = sorted(oco, key=lambda x: x["t1"]); bs = sorted(base, key=lambda x: x["t1"])
        M._c["x027"] = (base, oco, cum(oc, lambda x: x["R"] - V2.BIAYA / x["r0"]), cum(bs, lambda x: (x["R"] - V2.BIAYA / x["r0"]) * x["w"]))
    base, oco, ot, bt = M._c["x027"]
    jam07 = sorted({int(t) for t in T if (int(t) // 3600) % 24 == 23}); hari = lambda x: int(T[x["ip"]] // 86400)
    for h, mj, syarat in itertools.product((60, 90, 120, 180, 365), (1.0, 1.15), (True, False)):
        ak = {}
        for t in jam07:
            tt = t + 3600; p365 = V2._pf_jendela(*ot, tt, 365, 8)
            a = (p365 is not None and p365 >= 1.2) if syarat else True
            po = V2._pf_jendela(*ot, tt, h, 8); pd = V2._pf_jendela(*bt, tt, h, 8)
            a = a and po is not None and (pd is None or po >= mj * pd)
            ak[t // 86400] = a
        out = [x for x in base if not ak.get(hari(x), False)] + [dict(x, w=1.0) for x in oco if ak.get(hari(x), False)]
        out = out + V2.revenge(D, A, out); out.sort(key=lambda x: x["t0"])
        yield f"X027 OCO-relatif h{h} marjin{mj} syarat365{int(syarat)}", B.ke_inti(out)


def _nfp_hari(M):
    """Candle rilis NFP (Employment Situation, 08:30 ET = 12:30 UTC saat DST AS / 13:30 UTC di luar DST) per bulan.
    Kalender NFP diketahui di muka; di sini hari rilis DIPROKSI dari data: di antara Jumat tanggal 1-10, ambil yang range candle
    jam rilisnya (H-L)/ATR terbesar (rilis NFP hampir selalu gerak jam terbesar). Kembali {hari_unix: indeks candle rilis}."""
    import datetime as _dt
    if "nfp" in M._c: return M._c["nfp"]
    T, O, H, L, C = M.D; A = M.A
    def dst(t):
        d = _dt.datetime.utcfromtimestamp(int(t)); y = d.year
        def minggu_ke(bulan, n):                      # Minggu ke-n bulan itu (n=-1 terakhir)
            if n > 0:
                x = _dt.datetime(y, bulan, 1); x += _dt.timedelta(days=(6 - x.weekday()) % 7); return x + _dt.timedelta(weeks=n - 1)
            x = _dt.datetime(y, bulan + 1, 1) - _dt.timedelta(days=1); return x - _dt.timedelta(days=(x.weekday() + 1) % 7)
        a, b = (minggu_ke(3, 2), minggu_ke(11, 1)) if y >= 2007 else (minggu_ke(4, 1), minggu_ke(10, -1))
        return a <= d < b
    idx = {int(t): i for i, t in enumerate(T)}; calon = {}
    for i, t in enumerate(T):
        d = _dt.datetime.utcfromtimestamp(int(t))
        if d.weekday() != 4 or d.day > 10 or d.hour != (12 if dst(t) else 13) or i < 500 or A[i - 1] <= 0: continue
        sk = (H[i] - L[i]) / A[i - 1]; k = (d.year, d.month)
        if k not in calon or sk > calon[k][0]: calon[k] = (sk, i)
    M._c["nfp"] = {int(T[i]) // 86400: i for _, i in calon.values()}
    return M._c["nfp"]


def X028_nfp(M):
    """#125 SUMBER EDGE/RISIKO BARU: hari rilis NFP (Jumat pertama, 19:30/20:30 WIB). [lit] Andersen, Bollerslev, Diebold & Vega (2003)
    AER 'Micro effects of macro announcements' (harga menyesuaikan cepat tetapi ada lanjutan); Elder, Miao & Ramchander (2012) J. Futures
    Markets 'Impact of macroeconomic news on metal futures' (emas bereaksi kuat & cepat ke NFP). Hipotesis T1/T7: rugi besar mesin
    v2 sebagian datang dari posisi yang sedang terbuka saat berita; dan arah 1 jam pasca-rilis berlanjut s.d. 23:00 WIB.
    Pra-registrasi 12 varian (15 Des 2026): A lewati semua trade hari NFP · B tutup posisi terbuka di open candle rilis · C = B + tanpa
    entry baru setelah rilis · D drift: arah candle rilis bila |C-O| >= g ATR, masuk open candle berikutnya, SL k ATR, tutup 23:00,
    g {0,5 1,0} x k {1,0 1,5} x {isi = hanya hari tanpa trade, kedua = posisi kedua bila hari itu < 2 trade} · E = B + D(g0,5 k1,5 kedua).
    Revenge dihitung ulang dari trade tersisa (ATURAN J). Biaya: ke_inti (BIAYA 0,40 USD/r0) + stres oleh jalan.py."""
    import xau as B, mesin_v2 as V2
    D, A = M.D, M.A; T, O, H, L, C = D; NR = _nr(M); NF = _nfp_hari(M)
    hari = lambda t: int(t) // 86400

    def ubah(mode):
        out = []
        for x in NR:
            q = NF.get(hari(x["t0"]))
            if q is None: out.append(x); continue
            tr = int(T[q])
            if mode == "A": continue
            if x["t0"] >= tr:
                if mode == "C": continue
                out.append(x); continue
            if x["t1"] >= tr:                          # masih terbuka saat candle rilis dibuka -> tutup di open candle rilis
                ex = O[q]; out.append(dict(x, ex=ex, t1=tr, why="NFP", R=(ex - x["e"]) * x["d"] / x["r0"]))
            else: out.append(x)
        out = out + V2.revenge(D, A, out); out.sort(key=lambda x: x["t0"]); return out

    def drift(dasar, g, k, cara):
        n_h = {}
        for x in dasar: n_h[hari(x["t0"])] = n_h.get(hari(x["t0"]), 0) + 1
        tam = []
        for dd, q in NF.items():
            if q + 1 >= len(T) or A[q - 1] <= 0: continue
            if (cara == "isi" and n_h.get(dd, 0) > 0) or (cara == "kedua" and n_h.get(dd, 0) >= 2): continue
            gr = C[q] - O[q]
            if abs(gr) < g * A[q - 1]: continue
            d = 1 if gr > 0 else -1; e = O[q + 1]; dist = k * A[q - 1]
            ex, t1, why = sm._kelola(D, q + 1, d, e, e - d * dist, None)
            tam.append(dict(d=d, e=e, ex=ex, r0=dist, t0=T[q + 1], t1=t1, why=why, w=1.0, i0=q + 1, ip=q, R=(ex - e) * d / dist, strat="NFP"))
        return sorted(dasar + tam, key=lambda x: x["t0"])

    for mode in ("A", "B", "C"):
        yield f"X028 NFP {mode}", B.ke_inti(ubah(mode))
    dasar = ubah(None)
    for g, k, cara in itertools.product((0.5, 1.0), (1.0, 1.5), ("isi", "kedua")):
        yield f"X028 NFP D g{g} sl{k} {cara}", B.ke_inti(drift(dasar, g, k, cara))
    yield "X028 NFP E tutup+drift g0.5 sl1.5 kedua", B.ke_inti(drift(ubah("B"), 0.5, 1.5, "kedua"))


def X029_vol_kelola(M):
    """#126 UKURAN POSISI TERKELOLA VOLATILITAS di atas live v2 (sinyal/entry/keluar tetap; hanya bobot risiko per trade).
    [lit] Moreira & Muir (2017) J. Finance 'Volatility-managed portfolios'; Harvey, Hoyle, Korgaonkar, Rattray, Sargaison & Van Hemert
    (2018) J. Portfolio Mgmt 'The impact of volatility targeting'. Bobot trade = clip((ATR_ref / ATR_kini)^p, 0,5, 1,5) dengan ATR_kini =
    ATR H1 candle sebelum entry dan ATR_ref = median ATR H1 N hari bursa sebelumnya (tanpa data masa depan). Hipotesis T1/T6: rugi 2021
    (Jun/Agu) & DD terkumpul di lonjakan vol. Pra-registrasi 4 varian: N {120 250} hari x p {0,5 1,0}. Revenge ikut bobot induknya."""
    import xau as B
    T = M.D[0]; A = M.A
    base = B.ke_inti(M.trades())
    cA = np.concatenate([[0.0], np.cumsum(np.nan_to_num(A))])
    for N, p in itertools.product((120, 250), (0.5, 1.0)):
        L = N * 23; out = []
        for x in base:
            i = int(np.searchsorted(T, x["t0"])) - 1
            if i <= L: w = 1.0
            else:
                ref = float(np.median(A[i - L:i])); cur = float(A[i])
                w = 1.0 if cur <= 0 or not np.isfinite(ref) else min(1.5, max(0.5, (ref / cur) ** p))
            out.append(dict(x, r=x["r"] * w))
        yield f"X029 vol-kelola N{N} p{p}", out


# ---------------- 17 Des 2026 b (sesi direktur) — ide #127 ----------------
def X030_biaya_relatif(M):
    """#127 post-mortem 2018/2021: edge mentah v2 positif (2018 +16,7R, 2021 +2,9R, tanpa biaya) tetapi biaya tetap
    0,40 USD/r0 memakan 18,6R (2018) dan 10,5R (2021) -> tahun vol rendah = r0 kecil = biaya per R besar (K6 2018: −1,4R mentah ->
    −9,1R bersih). Aturan: LEWATI trade bila BIAYA/r0 > c (biaya > c R; diketahui saat masuk, tanpa lihat masa depan).
    Pra-registrasi 8 varian: c {0,04 0,06 0,08 0,10} x cakupan {semua, K6 saja}. Revenge tidak dihitung ulang (pendekatan)."""
    import xau as B
    raw = M.trades()
    for c in (0.04, 0.06, 0.08, 0.10):
        for cak in ("semua", "K6"):
            out = [x for x in raw if not ((cak == "semua" or x.get("strat") == "K6") and B.BIAYA / x["r0"] > c)]
            yield f"X030 biaya-relatif c{c} {cak}", B.ke_inti(out)


# ---------------- 17 Des 2026 c (sesi direktur, arahan pemilik: boleh ganti risiko) — ide #128 ----------------
def X031_kunci_ytd(M):
    """#128 KUNCI LABA TAHUN BERJALAN: risiko = R0 x w, w = 1 s.d. laba tahun berjalan (trade TUTUP sebelum t0) >= L %, lalu wlo
    s.d. 31 Des (reset 1 Jan). Grid 36: R0 {0,5 0,75 1,0} x L {2 3 4 6} x wlo {0 0,25 0,5}. Skrip + WF: eksperimen/ytd_kunci_*_2026-12-17c.py.
    WF-2 (target dulu) 2015+: minus [2018 −0,9%], 2021 +2,1%, +8,1%/thn, DD 8,7%, P 0,65. Dekade 2005-14 tetap 4 tahun minus."""
    import xau as B, importlib.util as iu
    p = os.path.join(REPO, "riset", "xau", "eksperimen", "ytd_kunci_2026-12-17c.py")
    s = iu.spec_from_file_location("ytd_kunci", p); Y = iu.module_from_spec(s); s.loader.exec_module(Y)
    j = B.ke_inti(M.trades())
    for g in Y.GRID:
        yield f"X031 kunci-ytd R0{g[0]} L{g[1]} wlo{g[2]}", Y.terapkan(j, *g)
