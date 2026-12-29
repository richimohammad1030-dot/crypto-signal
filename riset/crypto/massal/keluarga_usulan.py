"""Keluarga usulan sesi riset CRYPTO SWING (dimuat otomatis riset/massal/jalan.py; fungsi <KODE><3 digit>_... = satu keluarga).
Ditambahkan 27 Nov 2026 (sesi riset crypto) — fokus milestone T7 (kalah beruntun <= 10) + mitigasi penyebab SL terbesar.

Temuan analisis SL/runtun 27 Nov (eksperimen/runtun_sl.py, juara daftar tetap 2020-skrg, R_REAL):
  kalah = 743 cut-loss stagnan (-272R) + 550 rugi kecil trailing (-228R) + 171 SL penuh (-172R) dari 2.452 trade.
  20 runtun >= 11; isinya ±55% stagnan, tersebar 5-12 hari (bukan satu hari pembalikan) → batas posisi searah / jeda tidak
  cukup; dihitung per HARI pun runtun masih 15. Agar runtun <= 10 dengan ±2.400 trade, WR harus ±55%+ → yang perlu diubah
  adalah STRUKTUR KELUAR (trade yang sempat untung jangan berakhir rugi), bukan filter entry.

Keluarga di sini = REPLAY MESIN ASLI (daftar tetap, ±10 dtk/varian) dengan konstanta/aturan keluar diubah sementara.
Anti-optimis (ATURAN_BERSAMA G): SL dicek sebelum TP di candle yang sama (mesin asli); SL pindah ke impas baru berlaku candle
BERIKUTNYA setelah TP sebagian terisi; biaya REAL + stres 0,03R dari jalan.py."""
import os, sys, itertools

_RP = None


def _siap():
    """Muat mesin replay sekali (data_dir = argumen ke-2 jalan.py)."""
    global _RP
    if _RP is not None: return _RP
    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    data = sys.argv[2]
    eks = os.path.join(repo, "riset", "crypto", "eksperimen"); sys.path.insert(0, eks)
    simpan = sys.argv[:]; sys.argv = [sys.argv[0], repo, data]
    try:
        import tahap0_semua_tahun as t0
    finally:
        sys.argv = simpan
    if not t0.rp.DATA: t0.rp.load(repo, data)
    _RP = t0
    return t0


def _jalan(ubah=None, impas=None, kecil=None):
    """Replay juara dengan konstanta signal_bot diubah (ubah) dan/atau SL pindah ke entry + impas*r0 setelah TP sebagian.
    kecil = (R_picu, R_kunci): setelah harga close candle cek >= R_picu, SL minimal di entry + R_kunci*r0 (tanpa TP)."""
    t0 = _siap(); sb = t0.rp.sb
    asli = {k: getattr(sb, k) for k in (ubah or {})}
    for k, v in (ubah or {}).items(): setattr(sb, k, v)
    f_asli, c_asli = sb.Engine.step_fill_exit, sb.Engine.step_check

    def fe(self, coin, i, D):
        f_asli(self, coin, i, D)
        p = (self.s["coins"].get(coin) or {}).get("pos")
        if impas is not None and p is not None and sb.pos_ext(p).get("part") and p[3] < D["T"][i]:
            d, e = p[0], p[1]; lv = e + d * impas * sb.pos_r0(p)
            if (lv - p[2]) * d > 0: p[2] = lv

    def ck(self, coin, i, D, allow):
        p = (self.s["coins"].get(coin) or {}).get("pos")
        if kecil is not None and p is not None:
            d, e = p[0], p[1]; r0 = sb.pos_r0(p)
            if r0 and (D["C"][i] - e) * d / r0 >= kecil[0]:
                lv = e + d * kecil[1] * r0
                if (lv - p[2]) * d > 0: p[2] = lv
        return c_asli(self, coin, i, D, allow)

    sb.Engine.step_fill_exit, sb.Engine.step_check = fe, ck
    try:
        df, _ = t0.run_replay()
        df = t0.add_costs(df)
    finally:
        sb.Engine.step_fill_exit, sb.Engine.step_check = f_asli, c_asli
        for k, v in asli.items(): setattr(sb, k, v)
    return [dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL), w=1.0, strat="BUY" if r.d == 1 else "SELL", koin=r.coin)
            for r in df.itertuples()]


def CM005_keluar_t7(M):
    """T7 + mitigasi 'rugi kecil trailing': TP sebagian lebih awal/lebih besar + SL impas setelah TP sebagian.
    Trade yang sudah menyentuh TP sebagian tidak bisa lagi berakhir rugi → WR naik, runtun kalah memendek.
    (#67 lama hanya TP 25%@1R + impas dan dinilai dari rasio; di sini dinilai terhadap T7 + semua target.)"""
    for tr, fr, be in itertools.product((0.5, 0.75, 1.0), (0.25, 0.5), (None, 0.0, 0.1)):
        if (tr, fr, be) == (1.0, 0.25, None): continue
        yield f"CM005 TP{fr:g}@{tr:g}R impas{'-' if be is None else f'+{be:g}R'}", _jalan(dict(TP1_R=tr, TP1_FRAC=fr), impas=be)


def CM006_stagnan(M):
    """Mitigasi penyebab SL terbesar (cut-loss stagnan: 743 trade, -272R): ubah umur/ambang cut-loss.
    Stagnan memotong rugi tetapi juga menambah jumlah 'kalah' → diuji apakah runtun & PF lebih baik bila lebih longgar/ketat."""
    for hari, amb in itertools.product((1.0, 2.0, 3.0, 4.0, 99.0), (-0.1, -0.2, -0.35, -0.5)):
        if (hari, amb) == (2.0, -0.2) or (hari == 99.0 and amb != -0.2): continue
        yield f"CM006 stagnan {hari:g}h <{amb:g}R" if hari < 99 else "CM006 tanpa stagnan", _jalan(dict(STAG_DAYS=hari, STAG_R=amb))


def CM007_kunci_untung(M):
    """T7: kunci untung kecil tanpa TP — begitu close candle cek >= picu R, SL minimal di entry + kunci R."""
    for picu, kunci in ((0.5, 0.05), (0.75, 0.1), (1.0, 0.1), (1.0, 0.25), (1.5, 0.25), (1.5, 0.5), (2.0, 0.5)):
        yield f"CM007 kunci +{kunci:g}R setelah close >= {picu:g}R", _jalan(kecil=(picu, kunci))


def CM008_tp_awal_jeda(M):
    """Lanjutan CM005 (27 Nov): TP sebagian AWAL tanpa impas (terbaik T7 di CM005: TP50%@0,5R → runtun 12/13, PF IS 2,00 OOS 1,56)
    + kombinasi dengan jeda setelah k kalah beruntun (inti.jeda_beruntun, pasca-proses: slot yang kosong TIDAK diisi sinyal lain
    = konservatif untuk jumlah trade, tetapi wajib replay penuh bila lolos)."""
    import inti
    for tr, fr in itertools.product((0.3, 0.4, 0.5, 0.6), (0.5, 0.67, 0.75)):
        dasar = _jalan(dict(TP1_R=tr, TP1_FRAC=fr))
        yield f"CM008 TP{fr:g}@{tr:g}R", dasar
        for k in (5, 6, 7):
            yield f"CM008 TP{fr:g}@{tr:g}R + jeda {k} kalah", inti.jeda_beruntun(dasar, k)


def CM009_ACAK_keluar(M, n=40):
    """29 Nov 2026: pencarian ACAK tiap malam (benih = tanggal) atas struktur keluar (TP sebagian, impas, kunci untung,
    stagnan) — celah T7 runtun <= 10 TANPA memangkas untung tahunan seperti kandidat #91 (ditolak pemilik 27 Nov).
    Replay mesin asli ±10 dtk/varian -> 40 varian/malam."""
    import random
    rng = random.Random(getattr(M, "benih", 1))
    for _ in range(n):
        ubah = dict(TP1_R=rng.choice((0.4, 0.5, 0.75, 1.0, 1.25)), TP1_FRAC=rng.choice((0.2, 0.25, 0.33, 0.5)),
                    STAG_DAYS=rng.choice((1.5, 2.0, 3.0, 4.0)), STAG_R=rng.choice((-0.1, -0.2, -0.35)))
        impas = rng.choice((None, 0.0, 0.1, 0.2))
        kecil = rng.choice((None, (1.0, 0.1), (1.5, 0.25), (2.0, 0.5), (3.0, 1.0)))
        nm = (f"CM009 ACAK TP{ubah['TP1_FRAC']:g}@{ubah['TP1_R']:g}R stag{ubah['STAG_DAYS']:g}h<{ubah['STAG_R']:g}"
              f" impas{'-' if impas is None else f'+{impas:g}'} kunci{'-' if kecil is None else f'{kecil[1]:g}@{kecil[0]:g}'}")
        yield nm, _jalan(ubah, impas=impas, kecil=kecil)


def _jalan_cfg(cfg):
    """1 Des 2026: replay juara dengan REVENGE / aturan struktural T7 (eksperimen/revenge.py) — tanpa ubah konstanta."""
    t0 = _siap(); sb = t0.rp.sb
    import revenge as rv
    rv.pasang(sb, cfg)
    try:
        df, _ = t0.run_replay()
        df = t0.add_costs(df)
    finally:
        rv.lepas()
    return [dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL), w=1.0, strat="BUY" if r.d == 1 else "SELL", koin=r.coin)
            for r in df.itertuples()]


def CM010_revenge_snr(M):
    """1 Des 2026 · ATURAN J (revenge wajib, crypto belum punya) + SKILL SNR tahap 2 putaran 3 (definisi baru: level PERIODE sebagai
    pemicu revenge). Setelah posisi utama kena SL penuh (opsi: juga cut-loss stagnan), selama W hari pasang STOP di level
    PD (high/low hari UTC lalu) / PW (minggu lalu) / 72 (high/low 72 candle = pembanding non-SNR), SL k ATR, pengelolaan juara.
    Saringan sesi 1 Des (daftar tetap): searah PD W3 → revenge 78 trade +0,18R/trade, 2025 +34 vs +26R; berbalik rugi (WR 22-29%).
    Sumber edge = masuk lagi setelah tersapu (shakeout) di level yang terbukti lebih sering DITEMBUS (tahap 1)."""
    for lvl, W, k, stg in itertools.product(("PD", "PW", "72"), (2, 3, 5), (4, 8), (False, True)):
        yield (f"CM010 revenge searah {lvl} W{W} k{k}{' +stag' if stg else ''}",
               _jalan_cfg(dict(rev=dict(arah="searah", lvl=lvl, k=k, W=W, stag=stg))))
    for W, stg in itertools.product((2, 3, 5), (False, True)):
        yield (f"CM010 revenge balik PW W{W} k8{' +stag' if stg else ''}",
               _jalan_cfg(dict(rev=dict(arah="balik", lvl="PW", k=8, W=W, stag=stg))))


def CM011_t7_struktural(M):
    """1 Des 2026 · T7 'jalan lain' (pemilik B2): batas posisi searah bersamaan & jeda per koin setelah SL, sendiri dan dengan
    revenge searah PD W3. Saringan sesi: searah maks 6 → runtun IS 25→18 tetapi OOS 19→22 & %/thn -50%; jeda 3h memperburuk."""
    for n in (4, 5, 7, 8):
        yield f"CM011 searah maks {n}", _jalan_cfg(dict(searah_maks=n))
    for h in (1, 2, 5):
        yield f"CM011 jeda koin {h}h setelah SL", _jalan_cfg(dict(jeda_koin=h))
    for n in (7, 8):
        yield f"CM011 searah maks {n} + revenge searah PD W3", _jalan_cfg(dict(searah_maks=n, rev=dict(arah="searah", lvl="PD", k=8, W=3)))


def CM012_snr_bobot_risiko(M):
    """1 Des 2026 · SKILL SNR tahap 2 putaran 4 (definisi baru, T10: 'jarak ke level sebagai bobot risiko'): ukuran posisi
    (bukan filter, slot tidak berubah → pasca-proses sah) dinaikkan bila breakout juga menembus level PERIODE yang dekat
    (konfluensi: PWH/PDH untuk BUY, PWL/PDL untuk SELL, dalam x ATR di bawah/atas entry) dan diturunkan selain itu.
    Level = high/low hari/minggu UTC SEBELUMNYA pada candle fill (diketahui sebelum fill). Bobot dinilai pada %/thn @DD20
    (inti persen20) agar kenaikan risiko saja tidak terhitung perbaikan. Putaran 3 (revenge di level PD/PW) kalah dari level
    non-SNR 72 candle (WF P_rasio 0,47 vs 0,67)."""
    import bisect
    import numpy as np
    t0 = _siap(); rp = t0.rp
    import revenge as rv
    df, _ = t0.run_replay(); df = t0.add_costs(df)
    feat = {}
    for jen in ("PD", "PW"):
        jar = []
        for r in df.itertuples():
            D = rp.DATA[r.coin]; i = rp.IDX[r.coin].get(int(r.t_fill))
            if i is None: i = bisect.bisect_right(D["T"], int(r.t_fill)) - 1
            lv = rv.level(r.coin, D, i, r.d, jen); A = D["A"][i]
            jar.append(np.nan if (lv is None or A <= 0) else (r.e - lv) * r.d / A)   # >= 0: level sudah ditembus di belakang entry
        feat[jen] = np.asarray(jar)
    base = [dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL), w=1.0, strat="BUY" if r.d == 1 else "SELL", koin=r.coin)
            for r in df.itertuples()]
    for jen, x, (wk, wl) in itertools.product(("PD", "PW"), (0.25, 0.5, 1.0),
                                               ((1.25, 1.0), (1.0, 0.75), (1.25, 0.75), (1.5, 0.75), (1.0, 0.5))):
        kon = (feat[jen] >= 0) & (feat[jen] <= x)
        tr = [dict(b, r=b["r"] * (wk if k else wl), w=(wk if k else wl)) for b, k in zip(base, kon)]
        yield f"CM012 SNR bobot konfluensi {jen} <= {x:g}ATR kon x{wk:g} lain x{wl:g}", tr


def CM010_ACAK_revenge(M, n=30):
    """1 Des 2026 (pemilik: 'atasi' blocker B3 → (a) K2 bayangan 4 minggu + (c) cari definisi lain TERUS-MENERUS):
    pencarian ACAK tiap putaran saringan atas definisi REVENGE/T7 (ATURAN J) di mesin asli crypto swing
    (riset/crypto/eksperimen/revenge.py): arah balik/searah, level PD/PW/72, SL k ATR, jendela W hari, filter funding,
    pemicu juga dari cut-loss stagnan, + aturan struktural searah_maks / jeda_koin. ±10 dtk/varian."""
    import random
    rng = random.Random(getattr(M, "benih", 1))
    t0 = _siap(); sb = t0.rp.sb
    eks = os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")), "riset", "crypto", "eksperimen")
    if eks not in sys.path: sys.path.insert(0, eks)
    import revenge as RV
    for _ in range(n):
        rev = dict(arah=rng.choice(("balik", "searah")), lvl=rng.choice(("PD", "PW", "72")), k=rng.choice((3, 4, 6, 8, 10)),
                   W=rng.choice((1, 2, 3, 5)), fund=rng.random() < 0.7, stag=rng.random() < 0.3)
        cfg = dict(rev=rev, searah_maks=rng.choice((None, None, 4, 6, 8)), jeda_koin=rng.choice((None, None, 1, 2, 3)))
        RV.pasang(sb, cfg)
        try:
            df, _ = t0.run_replay(); df = t0.add_costs(df)
        finally:
            RV.lepas()
        nm = (f"CM010 ACAK rev {rev['arah']} {rev['lvl']} k{rev['k']} W{rev['W']}{' fund' if rev['fund'] else ''}{' +stag' if rev['stag'] else ''}"
              f"{'' if cfg['searah_maks'] is None else ' searah<=' + str(cfg['searah_maks'])}{'' if cfg['jeda_koin'] is None else ' jeda' + str(cfg['jeda_koin']) + 'h'}")
        yield nm, [dict(t0=int(r.t_fill), t1=int(r.t_exit), r=float(r.R_REAL), w=1.0, strat="BUY" if r.d == 1 else "SELL", koin=r.coin)
                   for r in df.itertuples()]


# ============================================================== sesi dorong 3 Des 2026 (pemilik: T7 tanpa melonggarkan target)
# T7 lewat MANAJEMEN KELUAR (riset/massal/t7_overlay.py) + jeda setelah k kalah. Bukti awal 3 Des (pasca-hoc, daftar bot):
# kunci +0,2R setelah +0,5R + parsial 50% di +1R + jeda 3 -> WR 60%, runtun 9, DD 9,1%, +54%/thn (juara 83%/thn, DD 16,2%, runtun 25);
# WF 2022-26 BELUM stabil (pilihan berganti, 2022-23 runtun 15) -> dataran dicari di sini, keputusan tetap lewat WF + P_rasio.
def CM013_ACAK_t7_keluar(M, n=60):
    import random, json as _j, numpy as _np
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "massal"))
    import t7_overlay as T7, crypto as _C, inti
    rng = random.Random(getattr(M, "benih", 1) + 13); K = {}
    def jalur(x):
        c = x["koin"]
        if c not in K:
            K[c] = _np.array(_j.load(open(os.path.join(_C.DATA_DIR, "klines", f"{c}.json"))), float)
        a = K[c]; T = a[:, 0].astype(_np.int64); i0 = _np.searchsorted(T, x["t0"]); i1 = _np.searchsorted(T, x["t1"])
        s = slice(i0, max(i1, i0 + 1)); return T[s], a[s, 1], a[s, 2], a[s, 3], a[s, 4]
    for _ in range(n):
        b, k = rng.choice((None, 0.4, 0.5, 0.6, 0.75, 1.0)), rng.choice((0.05, 0.1, 0.2, 0.3))
        p, f = rng.choice(((None, 0.0), (0.5, 0.33), (0.5, 0.5), (0.75, 0.5), (1.0, 0.33), (1.0, 0.5), (1.5, 0.5)))
        jd = rng.choice((None, 2, 3, 4, 5, 6))
        if b is None and p is None: continue
        tr = T7.lapis(M.base, jalur, b, k, p, f)
        if jd: tr = inti.jeda_beruntun(tr, jd)
        yield f"CM013 ACAK t7-keluar b{b} k{k} p{p} f{f} jeda{jd}", tr


# ============================================================== skill SNR tahap 2 putaran 5 (3 Des 2026, T10)
# SNR sebagai ACUAN KELUAR di atas lapisan T7 (eksperimen/skill_snr_keluar_2026-12-03.py). Temuan sesi: t7_overlay.lapis menghitung
# parsial setelah kunci keluar (optimis, +318R pada K3) -> keluarga ini memakai mesin sim() yang sudah diperbaiki. Level PD/PW hampir
# tidak pernah di depan harga (entry = tembus 72 candle); SW/ALL ada. Pencarian acak mode K3/A/B/AB/C/D × level × kunci × parsial × jeda.
def CM014_ACAK_snr_keluar(M, n=40):
    import random, importlib.util as _iu
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "massal"))
    import crypto as _C
    _p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "eksperimen", "skill_snr_keluar_2026-12-03.py")
    _s = _iu.spec_from_file_location("skill_snr_keluar_c", _p); S = _iu.module_from_spec(_s); _s.loader.exec_module(S)
    S.DATA = _C.DATA_DIR
    rng = random.Random(getattr(M, "benih", 1) + 14)
    for _ in range(n):
        jen = rng.choice(("PD", "PW", "SW", "ALL")); mode = rng.choice(("K3", "A", "B", "AB", "C", "D"))
        kw = dict(jenis=None if mode == "K3" else jen, mode=mode, b=rng.choice((0.2, 0.3, 0.5)), k=rng.choice((0.1, 0.2)),
                  p=rng.choice((0.75, 1.0, 1.5, 99.0)), delta=rng.choice((0.0, 0.1, 0.25)), buf=rng.choice((0.1, 0.25)))
        jd = rng.choice((None, 3, 4))
        nm = (f"CM014 ACAK snr-keluar {mode}{'' if mode == 'K3' else ' ' + jen} b{kw['b']} k{kw['k']} p{kw['p']:g} "
              f"d{kw['delta']} buf{kw['buf']} jeda{jd}")
        yield nm, S.lapis(M.base, jeda=jd, **kw)


# ============================================================== #119 SELL tanpa bukti funding yang dilihat bot (26 Des 2026)
# Pra-daftar: eksperimen/m119_pradaftar_2026-12-26.md (ditulis SEBELUM saringan). Dipicu temuan 22 Des (k4_funding_hl_pradaftar.md):
# dengan funding Hyperliquid seperti bot, SELL sejak Mei 2023 = 1.011 trade +12,0R (±0,012R/trade < biaya stres 0,03R) -> PASCA-HOC,
# bukan klaim milestone. Pasca-proses cukup setara: SELL hanya saat tren turun (BUY tidak mungkin di koin itu), satu posisi per koin.
def CM015_sell_funding(M):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "massal"))
    import crypto as _C
    for w in (0.0, 0.25):
        yield f"CM015 #119 SELL w{w} (BUY tetap)", _C.bobot(M.base, dict(BUY=1.0, SELL=w))
    mulai = 1683849600   # 12 Mei 2023 (awal riwayat funding HL): SELL dipertahankan sebelum, dibuang sesudah
    yield "CM015 #119 SELL dibuang sejak HL (12 Mei 2023)", [x for x in M.base if x["strat"] == "BUY" or x["t0"] < mulai]


# ============================================================== #120 T6: risiko per trade turun saat banyak posisi searah terbuka (26 Des 2026)
# Ide lama #8 (antri sejak Okt, belum diuji). Pra-daftar eksperimen/m120_pradaftar_2026-12-26.md. Basis = MESIN K4 (K2 revenge + kunci
# b0.15 k0.1 frac0.25 cek, tanpa jeda), funding HL dulu seperti bot. Bobot hanya mengubah ukuran (R x w), tidak mengubah trade mana
# yang terjadi -> pasca-proses SETARA mesin. T7 (runtun) tidak berubah oleh bobot; dilaporkan sebagai pembanding.
_K4_TR = None


def _k4_trades():
    global _K4_TR
    if _K4_TR is not None: return _K4_TR
    t0 = _siap(); sb = t0.rp.sb
    eks = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "eksperimen"); sys.path.insert(0, eks)
    import revenge as RV, k4 as K4
    RV.pasang(sb, dict(rev=dict(arah="searah", lvl="72", k=8, W=3)))
    K4.pasang(sb, dict(b=0.15, k=0.1, frac=0.25, lock_at="cek", jeda=None))
    try:
        ff = getattr(t0, "funding_hl_dulu", None)
        df = t0.add_costs(t0.run_replay(fund_fn=ff)[0] if ff else t0.run_replay()[0])
    finally:
        K4.lepas(); RV.lepas()
    _s = lambda v: int(v) // (1000 if v > 1e11 else 1)
    _K4_TR = [dict(t0=_s(r.t_fill), t1=_s(r.t_exit), r=float(r.R_REAL), w=1.0, strat="BUY" if r.d == 1 else "SELL", koin=r.coin,
                   why=str(getattr(r, "why", "")), rev=bool(getattr(r, "rev", False)))
              for r in df.itertuples()]
    _K4_TR.sort(key=lambda x: x["t0"])
    return _K4_TR


def _bobot_searah(tr, a, m):
    """w = 1 / (1 + a * max(0, n - m)); n = posisi SEARAH yang masih terbuka saat trade ini terisi (diketahui saat isi = ex-ante)."""
    out = []
    for i, x in enumerate(tr):
        n = sum(1 for y in tr[:i] if y["strat"] == x["strat"] and y["t1"] > x["t0"])
        w = 1.0 / (1.0 + a * max(0, n - m))
        out.append(dict(x, r=x["r"] * w, w=w))
    return out


def CM016_k4_risiko_searah(M):
    tr = _k4_trades()
    yield "CM016 K4 dasar (mesin, funding HL)", tr
    for a, m in itertools.product((0.25, 0.5), (2, 4)):
        yield f"CM016 #120 K4 risiko searah a{a} m{m}", _bobot_searah(tr, a, m)


# ============================================================== #119 di MESIN K4 + rincian (26 Des 2026 sore)
# CM015 (26 Des, di atas juara v2) tidak tampil di laporan malam (bukan 20 teratas, bukan penantang) -> angka tidak tercatat.
# CM017 mengulang #119 di atas trade MESIN K4 (target sebenarnya) dan MENULIS rincian lengkap ke riset/crypto/massal/cm017-<TGL>.md
# (ikut tersimpan oleh langkah 'Simpan hasil'). Aturan putusan tetap = eksperimen/m119_pradaftar_2026-12-26.md (tidak diubah).
def _rinci(nama, tr, B=0.03):
    import time as _t
    th = {}
    for x in tr:
        y = _t.gmtime(x["t0"]).tm_year; a = th.setdefault(y, [0.0, 0.0, 0])
        a[0] += x["r"]; a[1] += x["r"] - B * x.get("w", 1.0); a[2] += 1
    def runtun(v):
        m = c = 0
        for z in v:
            c = c + 1 if z < 0 else 0; m = max(m, c)
        return m
    def dd(v):
        e = pk = m = 0.0
        for z in v:
            e += z; pk = max(pk, e); m = max(m, pk - e)
        return m
    rs = [x["r"] for x in tr]; rst = [x["r"] - B * x.get("w", 1.0) for x in tr]
    isr = sum(a[0] for y, a in th.items() if 2020 <= y <= 2023) / max(1, len([y for y in th if 2020 <= y <= 2023]))   # 29 Des: 2019 (sebagian) tidak dihitung
    oos_y = [y for y in th if y >= 2024]; t_akhir = max(x["t1"] for x in tr); thn_oos = max(0.1, (t_akhir - 1704067200) / 31557600)
    oosr = sum(th[y][0] for y in oos_y) / thn_oos
    mgg = len(tr) / max(1, (max(x["t0"] for x in tr) - min(x["t0"] for x in tr)) / 604800)
    per = " ".join(f"{y}:{a[0]:+.0f}/{a[1]:+.0f}" for y, a in sorted(th.items()))
    return (f"| {nama} | {len(tr)} | {mgg:.1f} | {runtun(rs)} / {runtun(rst)} | {dd(rs):.1f} / {dd(rst):.1f} | {isr:.1f} | {oosr:.1f} | "
            f"{oosr / isr if isr else 0:.2f} | {per} |")


def CM017_k4_sell_rinci(M):
    tr = _k4_trades(); hl = 1683849600
    var = [("CM017 K4 dasar", tr),
           ("CM017 #119 K4 SELL w0", [x for x in tr if x["strat"] == "BUY"]),
           ("CM017 #119 K4 SELL w0.25", [dict(x, r=x["r"] * 0.25, w=0.25) if x["strat"] == "SELL" else x for x in tr]),
           ("CM017 #119 K4 SELL dibuang sejak HL", [x for x in tr if x["strat"] == "BUY" or x["t0"] < hl]),
           ("CM017 #120 K4 risiko searah a0.5 m2", _bobot_searah(tr, 0.5, 2))]
    import time as _t
    baris = [f"# CM017 rincian MESIN K4 (daftar bot, funding HL) · {_t.strftime('%Y-%m-%d', _t.gmtime())}",
             "R dalam satuan R (bukan %). Stres = r − 0,03·w per trade. IS R/thn = rata-rata 2020-23; OOS R/thn = 2024+ per tahun berjalan.",
             "Per tahun: R normal/stres. Pra-daftar #119: eksperimen/m119_pradaftar_2026-12-26.md.", "",
             "| Varian | trade | /mgg | runtun (normal/stres) | DD R (normal/stres) | IS R/thn | OOS R/thn | OOS/IS | per tahun |",
             "|---|---|---|---|---|---|---|---|---|"]
    for n, t in var:
        try: baris.append(_rinci(n, t))
        except Exception as e: baris.append(f"| {n} | GAGAL {e} |")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"cm017-{_t.strftime('%Y-%m-%d', _t.gmtime())}.md")
    open(out, "w", encoding="utf-8").write("\n".join(baris) + "\n")
    for n, t in var[1:4]:
        yield n, t


# ============================================================== #121 bedah runtun kalah K4 (diagnosa T7, 27 Des 2026) — TIDAK memilih apa pun
# Menulis riset/crypto/massal/cm018-<TGL>.md: setiap runtun >= 8 kalah (definisi stres r − 0,03 < 0) di mesin K4 daftar bot:
# tanggal, panjang, hari, #koin, porsi SELL, porsi revenge, sebab keluar. Dipakai merumuskan ide T7 berikutnya (ditulis di ide.md sebelum diuji).
def CM018_bedah_runtun_k4(M):
    import time as _t, collections as _co
    tr = _k4_trades(); B = 0.03
    rr, cur = [], []
    for x in tr + [None]:
        if x is not None and x["r"] - B < 0: cur.append(x); continue
        if len(cur) >= 8: rr.append(cur)
        cur = []
    tgl = _t.strftime('%Y-%m-%d', _t.gmtime())
    b = [f"# CM018 bedah runtun kalah K4 (stres, >= 8) · {tgl}", f"Total trade {len(tr)}; runtun >= 8: {len(rr)}.", "",
         "| mulai | panjang | hari | koin unik | SELL | revenge | sebab keluar |", "|---|---|---|---|---|---|---|"]
    for c in rr:
        why = _co.Counter(x.get("why", "") for x in c).most_common(3)
        b.append(f"| {_t.strftime('%Y-%m-%d', _t.gmtime(c[0]['t0']))} | {len(c)} | {(c[-1]['t1'] - c[0]['t0']) / 86400:.1f} | "
                 f"{len({x['koin'] for x in c})} | {sum(x['strat'] == 'SELL' for x in c)} | {sum(bool(x.get('rev')) for x in c)} | "
                 + ", ".join(f"{w}:{n}" for w, n in why) + " |")
    semua = _co.Counter(x.get("why", "") for x in tr)
    b += ["", "Sebab keluar semua trade: " + ", ".join(f"{w}:{n}" for w, n in semua.most_common(6)),
          f"Porsi SELL semua: {sum(x['strat'] == 'SELL' for x in tr) / len(tr):.2f}; revenge: {sum(bool(x.get('rev')) for x in tr) / len(tr):.2f}"]
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"cm018-{tgl}.md"), "w", encoding="utf-8").write("\n".join(b) + "\n")
    return
    yield


# ============================================================== #122 T7: batasi SELL bergerombol (27 Des 2026)
# Pra-daftar ide.md #122 (= ide lama #12 'batas searah khusus SELL', antri sejak Okt) + jeda SELL setelah kalah SELL beruntun.
# Diagnosa #121 (cm018-2026-12-27.md): 7 runtun stres >= 8 di K4 daftar bot, 5/7 didominasi SELL (porsi SELL 70-100% vs 42% semua),
# 7-9 koin berbeda dalam 3-16 hari = squeeze searah. Runtun 11 (2023-02) ada di jendela resmi 2022+ -> T7 stres daftar bot GAGAL.
# Pasca-proses (trade SELL dilewati) = pendekatan: slot yang bebas tidak diisi (konservatif). Bila lolos -> mesin K4 di sesi project.
def _jalan_sell(tr, maks=None, k=None, jam=72):
    out, buka, kalah, jeda_s = [], [], 0, -1
    for x in tr:                                   # tr urut t0
        t = x["t0"]
        if x["strat"] == "SELL":
            buka = [y for y in buka if y["t1"] > t]
            selesai = [y for y in out if y["strat"] == "SELL" and y["t1"] <= t]
            if k is not None:
                kalah = 0
                for y in sorted(selesai, key=lambda z: z["t1"])[::-1]:
                    if y["r"] < 0: kalah += 1
                    else: break
                if kalah >= k:
                    last = max(y["t1"] for y in selesai)
                    if t < last + jam * 3600: continue
            if maks is not None and len(buka) >= maks: continue
            buka.append(x)
        out.append(x)
    return out


def _runtun_dari(tr, mulai, B):
    m = c = 0
    for x in tr:
        if x["t0"] < mulai: continue
        c = c + 1 if x["r"] - B * x.get("w", 1.0) < 0 else 0; m = max(m, c)
    return m


def CM019_k4_sell_gerombol(M):
    import time as _t
    tr = _k4_trades(); t22 = 1640995200
    var = [("CM019 K4 dasar", tr)]
    for n in (3, 5): var.append((f"CM019 #122 K4 SELL maks {n} terbuka", _jalan_sell(tr, maks=n)))
    for k in (2, 3): var.append((f"CM019 #122 K4 jeda SELL 72j setelah {k} SELL kalah", _jalan_sell(tr, k=k)))
    tgl = _t.strftime('%Y-%m-%d', _t.gmtime())
    b = [f"# CM019 #122 SELL bergerombol di MESIN K4 (daftar bot, HL) · {tgl}", "Runtun 2022+ = jendela resmi T7 (inti.nilai mulai 2022-01-01).", "",
         "| Varian | trade | /mgg | runtun (normal/stres) | DD R (normal/stres) | IS R/thn | OOS R/thn | OOS/IS | per tahun |", "|---|---|---|---|---|---|---|---|---|"]
    for n, t in var:
        try: b.append(_rinci(n, t) + f" runtun 2022+ normal/stres {_runtun_dari(t, t22, 0)}/{_runtun_dari(t, t22, 0.03)} |")
        except Exception as e: b.append(f"| {n} | GAGAL {e} |")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"cm019-{tgl}.md"), "w", encoding="utf-8").write("\n".join(b) + "\n")
    for n, t in var[1:]:
        yield n, t


# ============================================================== #123 WF bergulir untuk batas SELL terbuka (28 Des 2026)
# #122 gagal pra-daftar: maks 3 -> runtun stres 2022+ 8 tetapi 2022 stres -1R; maks 5 -> runtun 10. Memilih N lain dari hasil itu
# = pasca-hoc, jadi N dipilih WF: tiap tahun uji Y (2022..2026) dipilih dari {3,4,5,6,tanpa} pada latih 2020..Y-1:
# (1) 0 tahun minus stres di latih, (2) runtun stres latih terkecil, (3) R/thn latih terbesar. Hasil dijahit per tahun uji.
def CM020_k4_sell_wf(M):
    import time as _t
    tr = _k4_trades(); B = 0.03; yr = lambda t: _t.gmtime(t).tm_year
    cand = {n: _jalan_sell(tr, maks=n) for n in (3, 4, 5, 6, None)}
    def stat(t, y0, y1):
        th = {}
        for x in t:
            y = yr(x["t0"])
            if y0 <= y <= y1: th[y] = th.get(y, 0.0) + x["r"] - B
        m = c = 0
        for x in t:
            if y0 <= yr(x["t0"]) <= y1:
                c = c + 1 if x["r"] - B < 0 else 0; m = max(m, c)
        return sum(1 for v in th.values() if v < 0), m, sum(th.values()) / max(1, len(th))
    pilih, jahit = {}, []
    for Y in range(2022, 2027):
        n = min(cand, key=lambda k: (stat(cand[k], 2020, Y - 1)[0], stat(cand[k], 2020, Y - 1)[1], -stat(cand[k], 2020, Y - 1)[2]))
        pilih[Y] = n; jahit += [x for x in cand[n] if yr(x["t0"]) == Y]
    tgl = _t.strftime('%Y-%m-%d', _t.gmtime())
    b = [f"# CM020 #123 WF batas SELL terbuka di MESIN K4 (daftar bot, HL) · {tgl}", "N dipilih per tahun uji dari latih 2020..Y-1 (aturan di keluarga_usulan.py).",
         "Pilihan: " + ", ".join(f"{y}:{n}" for y, n in pilih.items()), "",
         "| Varian | trade | /mgg | runtun (normal/stres) | DD R (normal/stres) | IS R/thn | OOS R/thn | OOS/IS | per tahun |", "|---|---|---|---|---|---|---|---|---|"]
    for nm, t in (("CM020 #123 WF jahit 2022-26", jahit), ("CM020 K4 dasar 2022-26", [x for x in tr if yr(x["t0"]) >= 2022])):
        try: b.append(_rinci(nm, t) + f" runtun 2022+ normal/stres {_runtun_dari(t, 1640995200, 0)}/{_runtun_dari(t, 1640995200, B)} |")
        except Exception as e: b.append(f"| {nm} | GAGAL {e} |")
    b.append("Catatan: IS R/thn di tabel ini kosong/kecil karena hanya 2022+ (2022-23 dihitung sebagai IS oleh _rinci). Nilai = per tahun & runtun.")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"cm020-{tgl}.md"), "w", encoding="utf-8").write("\n".join(b) + "\n")
    yield "CM020 #123 WF batas SELL jahit 2022-26", jahit


# ============================================================== #124 batas SELL terbuka DI DALAM MESIN K4 + WF (28 Des 2026 sore)
# #123 (pasca-proses) lolos saringan: jahitan WF 2022-26 runtun stres 10, 0 tahun minus normal & stres, 9,9 trade/mgg.
# Pasca-proses tidak mengisi slot yang bebas -> diulang DI MESIN: order SELL baru tidak dipasang / order SELL pending dibatalkan
# bila posisi SELL terbuka >= N (seperti batas 10 slot bot). Revenge SELL ikut aturan mesin revenge (tidak dibatasi; dicatat).
# Aturan WF & lolos = #123 (ide.md), tidak diubah. Hasil -> massal/cm021-TGL.md.
def _k4_trades_cap(n):
    t0 = _siap(); sb = t0.rp.sb
    eks = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "eksperimen"); sys.path.insert(0, eks)
    import revenge as RV, k4 as K4
    RV.pasang(sb, dict(rev=dict(arah="searah", lvl="72", k=8, W=3)))
    if hasattr(RV, "REVSET"): RV.REVSET.clear()
    K4.pasang(sb, dict(b=0.15, k=0.1, frac=0.25, lock_at="cek", jeda=None))
    FE, CK = sb.Engine.step_fill_exit, sb.Engine.step_check
    def nsell(self): return sum(1 for c in self.s["coins"].values() if c.get("pos") is not None and c["pos"][0] == -1)
    def fe(self, coin, i, D):
        cs = self.s["coins"].get(coin) or {}
        if cs.get("pos") is None and cs.get("pend") and cs["pend"][0] == -1 and nsell(self) >= n: cs["pend"] = None
        return FE(self, coin, i, D)
    def ck(self, coin, i, D, allow):
        r = CK(self, coin, i, D, allow); cs = self.s["coins"].get(coin) or {}
        if cs.get("pos") is None and cs.get("pend") and cs["pend"][0] == -1 and nsell(self) >= n: cs["pend"] = None
        return r
    if n is not None: sb.Engine.step_fill_exit, sb.Engine.step_check = fe, ck
    try:
        ff = getattr(t0, "funding_hl_dulu", None)
        df = t0.add_costs(t0.run_replay(fund_fn=ff)[0] if ff else t0.run_replay()[0])
    finally:
        sb.Engine.step_fill_exit, sb.Engine.step_check = FE, CK
        K4.lepas(); RV.lepas()
    _s = lambda v: int(v) // (1000 if v > 1e11 else 1)
    return sorted([dict(t0=_s(r.t_fill), t1=_s(r.t_exit), r=float(r.R_REAL), w=1.0, strat="BUY" if r.d == 1 else "SELL", koin=r.coin)
                   for r in df.itertuples()], key=lambda x: x["t0"])


def CM021_k4_sell_mesin_wf(M):
    import time as _t
    B = 0.03; yr = lambda t: _t.gmtime(t).tm_year
    cand = {None: _k4_trades()}
    for n in (3, 4, 5, 6):
        try: cand[n] = _k4_trades_cap(n)
        except Exception as e: print("CM021 gagal N", n, e)
    def stat(t, y0, y1):
        th, m, c = {}, 0, 0
        for x in t:
            y = yr(x["t0"])
            if y0 <= y <= y1:
                th[y] = th.get(y, 0.0) + x["r"] - B; c = c + 1 if x["r"] - B < 0 else 0; m = max(m, c)
        return sum(1 for v in th.values() if v < 0), m, -sum(th.values()) / max(1, len(th))
    pilih, jahit = {}, []
    for Y in range(2022, 2027):
        k = min(cand, key=lambda q: stat(cand[q], 2020, Y - 1)); pilih[Y] = k
        jahit += [x for x in cand[k] if yr(x["t0"]) == Y]
    tgl = _t.strftime('%Y-%m-%d', _t.gmtime())
    b = [f"# CM021 #124 batas SELL DI MESIN K4 + WF (daftar bot, HL) · {tgl}", "Pilihan N per tahun uji: " + ", ".join(f"{y}:{n}" for y, n in pilih.items()), "",
         "| Varian | trade | /mgg | runtun (normal/stres) | DD R (normal/stres) | IS R/thn | OOS R/thn | OOS/IS | per tahun |", "|---|---|---|---|---|---|---|---|---|"]
    rows = [("CM021 #124 WF jahit 2022-26", jahit)] + [(f"CM021 mesin N{n} 2022-26", [x for x in t if yr(x["t0"]) >= 2022]) for n, t in cand.items()]
    for nm, t in rows:
        try: b.append(_rinci(nm, t) + f" runtun 2022+ normal/stres {_runtun_dari(t, 1640995200, 0)}/{_runtun_dari(t, 1640995200, B)} |")
        except Exception as e: b.append(f"| {nm} | GAGAL {e} |")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"cm021-{tgl}.md"), "w", encoding="utf-8").write("\n".join(b) + "\n")
    yield "CM021 #124 WF batas SELL mesin jahit 2022-26", jahit
