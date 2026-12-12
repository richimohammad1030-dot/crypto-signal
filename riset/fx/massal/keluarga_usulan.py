"""Keluarga BARU untuk bank saringan massal FX (sesi 27 Nov 2026). Dimuat otomatis oleh riset/massal/jalan.py
(fungsi bernama <KODE><3 digit>_...). Format: fungsi(M) -> yield (nama, trade inti dict(t0,t1,r,w,strat,pair)).
Semua ambang rezim dihitung WALK-FORWARD (kuantil trade tahun-tahun SEBELUMNYA saja) -> tanpa lihat masa depan.
Uji lokal: python riset/fx/massal/keluarga_usulan.py

F008 rezim range 5 hari (rng5 = (maks high - min low 5 hari D1 terakhir yang close) / ATR14 D1): SUSULAN lemah bila rng5
     tinggi (sesi 27 Nov: P_rasio 0,92 di 2017+, OOS TERKONTAMINASI karena fitur dipilih setelah melihat 2023).
F009 bobot SNR (skill 1 tahap 2): zona pantul (tahap 1) di jalur TP saat fill -> risiko × w; jalur bersih + angka bulat
     100 pip di jalur (tembus) -> × wb.
F010 gabungan F008 × F009 (+ monitor PF per pair).
F011 saringan fitur rezim lain (ER20, ER5, vol ATR14/100, momentum 20h) per bot, arah atas/bawah kuantil, WF.

Sesi 29 Nov 2026:
F012 SKILL SNR tahap 2 putaran 3 (definisi baru, KURIKULUM T10): JARAK ke zona pantul terdekat di arah TP (dalam R) sebagai
     bobot risiko — zona dekat (< d R) -> × wa; jalur bersih s.d. TP -> × wb. (Putaran 1 = ada/tidak di jalur; putaran 2 =
     konfluensi di level entry -> IS bagus, OOS lebih buruk, P_rasio OOS 0,17: gagal.)
F013 MITIGASI SL (ATURAN G b): kategori SL terbesar backtest = "sempat untung >= 0,5R lalu berbalik" 238/749, 222 di
     antaranya SUSULAN (SUSULAN tanpa BE; MFE median SL 0,84R vs menang 1,73R) -> SL SUSULAN ke entry di +be R.
F014 MITIGASI SL: "breakout palsu <= 2 jam" 252/749 (194 SUSULAN, jam isi median 19 WIB; R/trade isi 19-23 WIB +0,07 vs
     16-19 WIB +0,22) -> order SUSULAN kadaluarsa lebih awal (jam WIB), dengan/tanpa BE F013. Tutup 23:00 tetap.
F015 SUMBER EDGE BARU (nilai relatif, korelasi rendah dengan breakout): spread 2 pair berkorelasi (AUD/NZD, EUR/GBP,
     EUR/CHF) — z-skor return n hari log-rasio (sd dari 250 hari SEBELUMNYA) > q -> 07:00 WIB beli yang tertinggal & jual
     yang memimpin (rev) atau sebaliknya (mom), tutup 23:00 WIB. R = rata-rata 2 kaki dalam satuan 0,5 ATR14 D1, spread
     asli per kaki. Mandiri dan juara + RV × 0,5. [lit] Gatev, Goetzmann & Rouwenhorst 2006 (pairs trading).

Sesi 3 Des 2026 (T7 lewat manajemen keluar, riset/fx/eksperimen/t7_keluar_fx.py):
F016 ACAK lapisan KELUAR di atas trade juara (sinyal tetap, SUSULAN/LANJUT tetap): KUNCI +b R -> SL +k R (candle berikutnya),
     PARSIAL f di +p R, biaya spread asli + 0,02R per keluar baru, candle isi & candle keluar diabaikan (konservatif);
     + SUSULAN rng5 > q80 WF (opsional) + monitor PF per pair 365 h (w0 / w0,5, opsional) + jeda beruntun (opsional).
     Benih = tanggal -> 60 varian baru tiap malam. Kandidat WF-2: b0,75 k0,4 p1,5 f0,5 + rng5 + monPF w0,5.
Sesi 3 Des 2026 bagian b (riset/fx/eksperimen/*_2026-12-03b.py):
F017 ACAK kunci KETAT/sedang + saringan BIAYA SUSULAN (spread/R > kuantil 75% trade SUS tahun sebelumnya -> bobot 0,5 /
     dilewati) + rng5 SUSULAN (dilewati / bobot 0,5 = frekuensi T8 tetap) + monitor PF pair / MODUL (pair x strat). Celah:
     T1 2019 (tahun spread/R tertinggi) & T7 di WF; kunci b0,3-0,5 k0,1-0,2 kalah setelah spread FX (putaran 1).
Sesi 3 Des 2026 bagian c (riset/fx/eksperimen/*_2026-12-03c.py): modul edge baru TENANG (fade) & MOS (momentum sesi) GAGAL
     (M5: PF 0,78-0,96) → tidak masuk keluarga. Yang tersisa untuk malam:
F018 ACAK SAKLAR REZIM ex-ante dengan ambang ANGKA TETAP (bukan kuantil): biaya per trade spread/R > C (0,08/0,10/0,12) dan/atau
     rezim vol ATR14/ATR100 D1 < V (0,7/0,8/0,9) → risiko × w (0 / 0,5 / 0,75) untuk modul terpilih (SUS / N3+SUS / semua), di atas
     lapisan O0-O3 (O1 monitor pair w0,5 · O2 #27 koreksi kunci 1,0→0,4 + 50%@1,5R + rng5 + monitor w0 · O3 kunci 0,75→0,4 +
     50%@1,5R + rng5 + monitor w0,5). Celah: T1 2019/2023 tanpa membuang frekuensi T8 (w > 0).
Sesi 3 Des 2026 bagian d (riset/fx/eksperimen/pair_tambah_fx_2026-12-03d.py; keputusan pemilik 3 Des: pair tambahan boleh):
F019 ACAK PAIR TAMBAHAN: 7 major + himpunan acak cross (EURJPY GBPJPY EURGBP AUDJPY EURCHF; data H1 fx-data, spread ritel konservatif
     2,0/3,2/1,6/2,0/2,2 pip) dengan mesin SAMA (UTAMA maks 2/hari; batas searah USD hanya pair ber-USD) × saklar biaya SUSULAN
     ex-ante (spread/(0,3 ATR) > C → lewat / SL dilebarkan ke s ATR; LANJUT dihitung ulang) × lapisan keluar (#27) × rng5 SUSULAN ×
     monitor PF pair 365 h → 0,5× (T2). Celah: T8 >= 3/mgg sambil membuang SUSULAN mahal demi T1. Pair tidak ada → dilewati.
Sesi 6 Des 2026 (riset/fx/eksperimen/wf_ansambel_fx_2026-12-06.py, wf_f012_siap_fx_2026-12-06.py):
F020 FIX-USD (bank ide CAPEX 4 Des prio 1; Krohn-Mueller-Whelan 2024, J. Finance): USD menguat menjelang fix London 16:00 London
     (22:00/23:00 WIB, DST Inggris ex-ante). Dipakai DI DALAM struktur (bukan bot baru): trade SUSULAN/LANJUT yang terisi di jendela
     [fix-3 j, fix) dan berlawanan arah USD-menguat -> bobot w (0/0,5); kontrol terbalik (searah USD dibobot) untuk uji arah.
     Di atas trade juara dan lapisan #27 (K1). 8 varian tetap. Cek cepat 6 Des (info): IS SUS-jendela long USD +0,02R/trade vs
     short USD +0,16 (BERLAWANAN teori), OOS +0,10 vs +0,04 -> arah tidak konsisten; dimasukkan agar saringan malam memvonis resmi.
F026 ACAK ANSAMBEL (kode F021-F025 dipakai bank ide CAPEX): rata-rata K (5/10/20) varian acak ruang F017 dengan monitor WAJIB (T2) = posisi dibagi K irisan dengan aturan
     keluar masing-masing. WF 6 Des (ansambel top-10 terpilih jendela): T8 lolos 3,17/mgg & T3-T6 lolos, sisa T1 2019 -2,1%, T7 11, T9 0,78.
Sesi 9 Des 2026 (riset/fx/eksperimen/wf_f026_fx / wf_f026_jeda_fx / wf_lintas_fx _2026-12-09.py):
F027 ACAK LINTAS KELUARGA: R = wa x rata-rata m varian F012 (bobot SNR/rezim, uji WF 2019 +3,9% tetapi 2023 -7,2%) + (1-wa) x
     satu ansambel F026 (lapisan keluar #27 + monitor wajib, uji WF 2019 -0,3% tetapi 2023 +3,4%), wa 0,33/0,5/0,67, m 1/3/5,
     opsional jeda beruntun k 6/7/8 (T7). WF 9 Des (0,5/0,5 terdaftar): 2019 +1,8% (pertama kali positif di WF dengan T8 >= 3),
     sisa 2023 -1,9%, runtun 12, P 2019+ 0,84 · 2023+ 0,95; stres minus 2019/2021/2023.
Sesi 13 Des 2026 (riset/fx/eksperimen/wf_f027_fx / wf_nfp_fx / audit_susulan_fx _2026-12-13.py):
F028 ACAK SUSULAN-NFP: SUSULAN (15:00-23:00 WIB) dan LANJUT >= 15:00 di hari Non-Farm Payrolls AS (Jumat tanggal <= 7, kalender ex-ante;
     rilis 19:30/20:30 WIB di tengah jendela SUSULAN) dibobot w 0/0,5, di atas ansambel F026 (lapisan #27 + monitor wajib) atau lintas
     F027. Pemicu: 2 SL SUSULAN live Jum 4 Des 2026 (hari NFP). Diagnosis juara: SUS hari NFP R/trade -0,19/-0,11/-0,02 (<=2018/2019-22/
     2023+) vs +0,14/+0,17/+0,09 hari lain (sampel kecil 23/22/45; mekanisme: lonjakan berita, Andersen-Bollerslev-Diebold-Vega 2003).
     WF 13 Des (w0 di atas F026/F027 ANSAMBEL5): PF +0,01-0,02 & DD -1 poin, tetapi 2019/2023 tidak membaik, T8 3,23 -> n kecil (20/malam)
     agar saringan memvonis di kombinasi lain; bukan kandidat."""
import os, sys, time, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset", "fx", "eksperimen"),
                os.path.join(REPO, "riset", "xau", "eksperimen"), os.path.join(REPO, "forex_major")]
import backtest as B
from backtest import atr, prev_daily

_C = {}


def _fitur(M):
    if "fe" in _C: return _C["fe"]
    FE = {}
    for P in M.data:
        idx, D = prev_daily(P); A = atr(D); A100 = atr(D, 100); c = D["c"]
        for d, j in idx.items():
            if j < 110 or not (A[j] > 0): continue
            er = lambda n: abs(c[j] - c[j - n]) / max(np.sum(np.abs(np.diff(c[j - n:j + 1]))), 1e-12)
            FE[(P.name, d)] = dict(rng5=(D["h"][j - 4:j + 1].max() - D["l"][j - 4:j + 1].min()) / A[j], er20=er(20), er5=er(5),
                                   vol=A[j] / A100[j], mom20=(c[j] - c[j - 20]) / A[j])
    _C["fe"] = FE; return FE


def _raw(M):
    """Trade mentah juara (dengan entry/sl/tp/side) + zona SNR per pair; strat N3/SUS/B3."""
    if "raw" in _C: return _C["raw"]
    import skill_snr_fx_t2 as T2
    ZP = {P.name: T2.zona_pair(P) for P in M.data}
    raw = T2.juara_snr(M.data, ZP)
    _C["raw"] = (raw, ZP, T2); return _C["raw"]


def _inti(tr):
    return sorted([dict(t0=t["t"], t1=t["t_exit"], r=t["R"], w=1.0, strat=t["strat"], pair=t["pair"]) for t in tr], key=lambda x: x["t1"])


def _yr(t): return time.gmtime(t).tm_year


def _wf(trades, FE, strats, f, q, w, arah="atas", jendela=None, mulai=2017):
    """Bobot w untuk trade strat di `strats` bila fitur f di atas (arah='atas') / di bawah kuantil q dari trade tahun < Y."""
    th = {}
    for Y in range(2015, 2028):
        v = [FE[(x["pair"], x["t0"] // 86400)][f] for x in trades if x["strat"] in strats and (x["pair"], x["t0"] // 86400) in FE
             and _yr(x["t0"]) < Y and (jendela is None or _yr(x["t0"]) >= Y - jendela)]
        th[Y] = float(np.quantile(v, q)) if len(v) > 100 else None
    out = []
    for x in trades:
        k = 1.0; fe = FE.get((x["pair"], x["t0"] // 86400)); Y = _yr(x["t0"])
        if x["strat"] in strats and fe and Y >= mulai and th[Y] is not None:
            hit = fe[f] > th[Y] if arah == "atas" else fe[f] < th[Y]
            if hit: k = w
        if k > 0: out.append(dict(x, r=x["r"] * k, w=x.get("w", 1.0) * k))
    return out


def _snr(raw, ZP, T2, data, cats, wh, wb):
    return _inti(T2.bobot(raw, ZP, cats, wh, wb, data))


def F008_rezim_rng5(M):
    FE = _fitur(M); base = M.tiga()
    for strats, q, w, jd in itertools.product((("SUS",), ("SUS", "N3"), ("SUS", "N3", "B3")), (0.7, 0.8, 0.85, 0.9),
                                              (0.0, 0.5), (None, 4)):
        yield f"F008 rng5 >q{q} {'+'.join(strats)} w{w} {'eksp' if jd is None else f'{jd}th'}", _wf(base, FE, strats, "rng5", q, w, "atas", jd)


def F009_bobot_snr(M):
    raw, ZP, T2 = _raw(M)
    for cats, wh, wb in itertools.product((("SUPDEM",), ("SUPDEM", "SWING")), (0.25, 0.5, 0.75), (1.0, 1.25, 1.5)):
        yield f"F009 SNR {'+'.join(cats)} jalur w{wh} bulat{wb}", _snr(raw, ZP, T2, M.data, cats, wh, wb)


def F010_rng5_x_snr(M):
    import inti
    FE = _fitur(M); raw, ZP, T2 = _raw(M)
    for wh, wb, q, w, mon in itertools.product((0.5, 0.75), (1.0, 1.25, 1.5), (0.8, 0.9), (0.0, 0.5), (False, True)):
        tr = _wf(_snr(raw, ZP, T2, M.data, ("SUPDEM",), wh, wb), FE, ("SUS",), "rng5", q, w)
        if mon: tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "pair")
        yield f"F010 SNR w{wh} bulat{wb} + rng5>q{q} SUS w{w}{' + monitorPF pair' if mon else ''}", tr


def F011_rezim_lain(M):
    FE = _fitur(M); base = M.tiga()
    for strats, f, arah, q, w in itertools.product((("SUS",), ("N3",)), ("er20", "er5", "vol", "mom20"), ("atas", "bawah"),
                                                   (0.2, 0.8), (0.0, 0.5)):
        if (arah == "atas") != (q == 0.8): continue          # atas kuantil 80% / bawah kuantil 20%
        yield f"F011 {strats[0]} {f} {arah} q{q} w{w}", _wf(base, FE, strats, f, q, w, arah)


def _tiga_sus(M, be=None, tp=None, off_wib=None):
    """Juara dengan SUSULAN dimodifikasi: BE di +be R, TP tp × ATR, order kadaluarsa pada jam off_wib WIB."""
    import riset_putaran6 as P6, riset_putaran7 as P7, fx_live as FL, fx as BANK
    UK, SK, B3K = dict(FL.UK), dict(FL.SK, **({"tp": tp} if tp else {})), dict(FL.B3K)
    B.MAX_DAY = 2
    try: main = B.portfolio(P6.run_gen(M.data, P6.utama_gen(UK)))
    finally: B.MAX_DAY = 4
    filled = {(t["pair"], t["t"] // 86400) for t in main}
    g0 = P7.sus_gen(dict(SK, um=UK["dow"]), filled, UK["exp"])
    def g(P):
        out = g0(P)
        for d, lst in out.items():
            for o in lst:
                if be: o["be"] = be
                if off_wib: o["t_off"] = d * 86400 + (off_wib - 7) * 3600
        return out
    sus = P6.run_gen(M.data, g)
    b3 = P6.run_gen(M.data, P7.bot3_gen(B3K, main + sus))
    return sorted(BANK.ke_inti(main, "N3") + BANK.ke_inti(sus, "SUS") + BANK.ke_inti(b3, "B3"), key=lambda x: x["t1"])


def F012_snr_jarak(M):
    raw, ZP, T2 = _raw(M); Pm = {P.name: P for P in M.data}
    for cats, d, wa, wb in itertools.product((("SUPDEM",), ("SUPDEM", "SWING")), (0.75, 1.0, 1.5), (0.25, 0.5, 0.75), (1.0, 1.25, 1.5)):
        out = []
        for t in raw:
            w = 1.0
            if t["strat"] in ("N3", "SUS") and abs(t["tp"] - t["entry"]) > 0:
                o = dict(side=t["side"], price=t["entry"], sl=t["sl"], tp=t["tp"], t_on=t["t"]); r0 = abs(t["entry"] - t["sl"])
                z = T2.di_jalur(ZP[t["pair"]], o, cats, 1, 0.15, 1.0)
                if z is not None and abs(z - t["entry"]) < d * r0: w = wa
                elif z is None: w = wb
            out.append(dict(t, R=t["R"] * w))
        yield f"F012 SNR jarak {'+'.join(cats)} <{d}R w{wa} bersih{wb}", _inti(out)


def F013_sus_be(M):
    for be, tp in itertools.product((0.3, 0.5, 0.75, 1.0, 1.5), (0.8, 1.0)):
        yield f"F013 SUSULAN BE {be}R tp{tp}", _tiga_sus(M, be=be, tp=tp)


def F014_sus_kadaluarsa(M):
    for off, be in itertools.product((19, 20, 21, 22), (None, 0.5, 1.0)):
        yield f"F014 SUSULAN s/d {off}:00 WIB BE {be}", _tiga_sus(M, be=be, off_wib=off)


def _rv(M, pasangan, n, q, arah):
    from backtest import atr, prev_daily
    Pm = {P.name: P for P in M.data}; out = []
    for a, b in pasangan:
        A, Bp = Pm[a], Pm[b]; inv = b == "USDCHF"            # EURUSD vs 1/USDCHF
        ia, Da = prev_daily(A); ib, Db = prev_daily(Bp); Aa, Ab = atr(Da), atr(Db)
        ca = dict(zip(Da["t"] // 86400, np.log(Da["c"]))); cb = dict(zip(Db["t"] // 86400, (-1 if inv else 1) * np.log(Db["c"])))
        hari = sorted(set(ca) & set(cb)); x = np.array([ca[h] - cb[h] for h in hari]); pos = {h: i for i, h in enumerate(hari)}
        pa = {int(t): i for i, t in enumerate(A.h1["t"])}; pb = {int(t): i for i, t in enumerate(Bp.h1["t"])}
        for d in sorted(set(ia) & set(ib)):
            if (d + 3) % 7 >= 5: continue
            ja, jb = ia[d], ib[d]; hk = int(Da["t"][ja] // 86400)
            k = pos.get(hk)
            if k is None or k < 260 or hk != int(Db["t"][jb] // 86400): continue
            r = x[k - 255:k + 1]; rr = r[n:] - r[:-n]; sd = rr[:-1].std()
            if not sd > 0: continue
            z = rr[-1] / sd
            if abs(z) < q: continue
            s = (-1 if z > 0 else 1) * (1 if arah == "rev" else -1)       # s=+1: beli A, jual B(sintetis)
            i0a, i1a = pa.get(d * 86400), pa.get(d * 86400 + 15 * 3600); i0b, i1b = pb.get(d * 86400), pb.get(d * 86400 + 15 * 3600)
            if None in (i0a, i1a, i0b, i1b): continue
            ua, ub = 0.5 * Aa[ja], 0.5 * Ab[jb]
            if not (ua > 0 and ub > 0): continue
            sb = -s * (-1 if inv else 1)
            ra = s * (A.h1["c"][i1a] - A.h1["o"][i0a]) / ua - A.spread / ua
            rb = sb * (Bp.h1["c"][i1b] - Bp.h1["o"][i0b]) / ub - Bp.spread / ub
            out.append(dict(t0=d * 86400, t1=d * 86400 + 16 * 3600, r=0.5 * (ra + rb), w=1.0, strat="RV", pair=f"{a}/{b}"))
    return sorted(out, key=lambda x: x["t1"])


def F015_nilai_relatif(M):
    PS = {"AUDNZD": [("AUDUSD", "NZDUSD")], "EURGBP": [("EURUSD", "GBPUSD")], "EURCHF": [("EURUSD", "USDCHF")],
          "3pasang": [("AUDUSD", "NZDUSD"), ("EURUSD", "GBPUSD"), ("EURUSD", "USDCHF")]}
    base = M.tiga()
    for (nm, ps), n, q, arah in itertools.product(PS.items(), (1, 3, 5, 10), (1.0, 1.5, 2.0), ("rev", "mom")):
        rv = _rv(M, ps, n, q, arah)
        yield f"F015 RV {nm} n{n} z>{q} {arah}", rv
        if nm == "3pasang" and q >= 1.5:
            yield f"F015 juara + RV {nm} n{n} z>{q} {arah} x0.5", sorted(base + [dict(x, r=x["r"] * 0.5, w=0.5) for x in rv], key=lambda x: x["t1"])


def F012_ACAK(M, n=250):
    """29 Nov 2026: pencarian acak tiap malam (benih = tanggal) atas kombinasi rezim (rng5/er20/vol) per bot, bobot SNR,
    monitor PF per pair/strategi dan jeda beruntun. Celah: 2023 minus (T1), DD (T6), runtun (T7)."""
    import random, inti
    rng = random.Random(getattr(M, "benih", 1)); FE = _fitur(M); raw, ZP, T2 = _raw(M)
    for _ in range(n):
        wh = rng.choice((0.25, 0.5, 0.75, 1.0)); wb = rng.choice((1.0, 1.25, 1.5))
        tr = _snr(raw, ZP, T2, M.data, ("SUPDEM",) if rng.random() < 0.7 else ("SUPDEM", "SWING"), wh, wb) if wh < 1 or wb > 1 else M.tiga()
        aturan = []
        for _k in range(rng.choice((1, 2))):
            aturan.append((rng.choice((("SUS",), ("N3",), ("B3",), ("SUS", "N3"))), rng.choice(("rng5", "er20", "er5", "vol", "mom20")),
                           rng.choice(("atas", "bawah")), rng.choice((0.7, 0.8, 0.85, 0.9)), rng.choice((0.0, 0.5))))
        nm = f"F012 ACAK snr{wh:g}/{wb:g}"
        for strats, f, arah, q, w in aturan:
            qq = q if arah == "atas" else round(1 - q, 2)
            tr = _wf(tr, FE, strats, f, qq, w, arah); nm += f" {'+'.join(strats)} {f} {arah} q{qq:g} w{w:g}"
        if rng.random() < 0.5:
            hari, amb, kun = rng.choice((180, 365, 730)), rng.choice((0.9, 1.0, 1.1)), rng.choice(("pair", "strat"))
            tr = inti.monitor_pf(tr, hari, amb, rng.choice((0.0, 0.5)), 20, kun); nm += f" monPF {kun} {hari}h<{amb}"
        if rng.random() < 0.3:
            k = rng.choice((5, 6, 7, 8)); tr = inti.jeda_beruntun(tr, k); nm += f" jeda{k}"
        yield nm, tr


def F016_ACAK_t7_keluar(M, n=60):
    import random, inti, t7_keluar_fx as T7F
    rng = random.Random(getattr(M, "benih", 1) + 16)
    if "t7" not in _C: _C["t7"] = (T7F.mentah(M.data), T7F.pembuat_jalur(M.data))
    base, jalur = _C["t7"]; FE = _fitur(M)
    keep = {(x["pair"], x["t0"], x["strat"]) for x in _wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
    for _ in range(n):
        b, k = rng.choice((None, 0.5, 0.75, 1.0, 1.25)), rng.choice((0.05, 0.2, 0.3, 0.4))
        p, f = rng.choice(((None, 0.0), (0.5, 0.33), (0.75, 0.5), (1.0, 0.33), (1.0, 0.5), (1.25, 0.5), (1.5, 0.5), (1.5, 0.33)))
        rg, mp, jd = rng.random() < 0.6, rng.choice((None, 0.0, 0.5)), rng.choice((None, None, 4, 5, 6))
        if b is None and p is None: continue
        tr = T7F.lapis(base, jalur, b, k, p, f)
        if rg: tr = [x for x in tr if (x["pair"], x["t0"], x["strat"]) in keep]
        if mp is not None: tr = inti.monitor_pf(tr, 365, 1.0, mp, 20, "pair")
        if jd: tr = inti.jeda_beruntun(tr, jd)
        yield f"F016 ACAK t7-keluar b{b} k{k} p{p} f{f} rng5{int(rg)} monPF{mp} jeda{jd}", tr


def F017_ACAK_kunci_biaya(M, n=60):
    import random, inti, t7_keluar_fx as T7F
    K2 = __import__("t1_biaya_sus_fx_2026-12-03b")
    rng = random.Random(getattr(M, "benih", 1) + 17)
    if "t7" not in _C: _C["t7"] = (T7F.mentah(M.data), T7F.pembuat_jalur(M.data))
    base, jalur = _C["t7"]; FE = _fitur(M)
    if "t17" not in _C:
        semua = {(x["pair"], x["t0"], x["strat"]) for x in base}
        kena_rng5 = semua - {(x["pair"], x["t0"], x["strat"]) for x in _wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
        th = K2.ambang_biaya(base)
        kena_b = {(x["pair"], x["t0"], x["strat"]) for x in base if x["strat"] == "SUS" and th.get(_yr(x["t0"])) and x["sp"] > th[_yr(x["t0"])]}
        _C["t17"] = (kena_rng5, kena_b)
    kena_rng5, kena_b = _C["t17"]
    for _ in range(n):
        b, k = rng.choice(((0.3, 0.2), (0.4, 0.2), (0.5, 0.2), (0.5, 0.3), (0.6, 0.3), (0.75, 0.3), (0.75, 0.4), (1.0, 0.4), (1.0, 0.5), (1.25, 0.5)))
        p, f = rng.choice(((None, 0.0), (1.0, 0.5), (1.25, 0.5), (1.5, 0.5), (1.5, 0.33), (2.0, 0.5)))
        rg, bi, mo = rng.choice(("-", "lewat", "w0.5")), rng.choice(("-", "w0.5", "lewat")), rng.choice(("-", "pair", "modul", "pair+modul"))
        tr = T7F.lapis(base, jalur, b, k, p, f)
        if rg != "-": tr = K2.bobot(tr, kena_rng5, 0.0 if rg == "lewat" else 0.5)
        if bi != "-": tr = K2.bobot(tr, kena_b, 0.0 if bi == "lewat" else 0.5)
        tr = K2.monitor(tr, mo)
        yield f"F017 ACAK kunci-biaya b{b} k{k} p{p} f{f} rng5:{rg} biaya:{bi} mon:{mo}", tr


def F018_ACAK_saklar_rezim(M, n=60):
    import random
    E1 = __import__("edge_tenang_fx_2026-12-03c")
    rng = random.Random(getattr(M, "benih", 1) + 18)
    if "ru18" not in _C: _C["ru18"] = E1.Ruang(M.data, M)
    RU = _C["ru18"]
    for _ in range(n):
        o = rng.choice(("O0", "O1", "O2", "O3"))
        c, wc = rng.choice((None, 0.08, 0.10, 0.12)), rng.choice((0.0, 0.5, 0.75))
        v, wv = rng.choice((None, 0.7, 0.8, 0.9)), rng.choice((0.0, 0.5, 0.75))
        mod = rng.choice((("SUS",), ("N3", "SUS"), ("N3", "SUS", "B3")))
        if c is None and v is None: continue
        tr = RU.varian(None, None, o)
        hari = RU.tenang_vol(v) if v else set(); out = []
        for x in tr:
            k = 1.0
            if x["strat"] in mod:
                if c is not None and x.get("sp", 0) > c: k *= wc
                if v is not None and (x["pair"], x["t0"] // 86400) in hari: k *= wv
            if k > 0: out.append(dict(x, r=x["r"] * k, w=x.get("w", 1.0) * k) if k != 1.0 else x)
        yield f"F018 ACAK saklar {o} biaya>{c} w{wc} vol<{v} w{wv} {'+'.join(mod)}", out


def F019_ACAK_pair_tambah(M, n=60):
    import random
    PT = __import__("pair_tambah_fx_2026-12-03d")
    rng = random.Random(getattr(M, "benih", 1) + 19)
    if "ru19" not in _C:
        cr = [P for P in (B.load(p) for p in PT.BARU) if P is not None]
        _C["ru19"] = PT.Ruang(list(M.data) + cr) if cr else None
    RU = _C["ru19"]
    if RU is None: return
    ada = [c for c in PT.BARU if c in RU.semua]
    for _ in range(n):
        cro = tuple(c for c in ada if rng.random() < 0.5) or (rng.choice(ada),)
        lap, sak, rg = rng.choice(list(PT.LAPIS)), rng.choice(list(PT.SAKLAR)), rng.choice(PT.RNG5)
        yield f"F019 ACAK pair+{'+'.join(cro)} {lap} sus:{sak} rng5{rg} monPF0.5", RU.varian(cro, lap, sak, rg)


def _fix_utc(t):
    import calendar as _c
    y = time.gmtime(t).tm_year
    def ls(m):
        d = _c.monthrange(y, m)[1]
        while _c.weekday(y, m, d) != 6: d -= 1
        return _c.timegm((y, m, d, 1, 0, 0))
    return (t // 86400) * 86400 + (15 if ls(3) <= t < ls(10) else 16) * 3600


def F020_fix_usd(M):
    import t7_keluar_fx as T7F
    if "t7" not in _C: _C["t7"] = (T7F.mentah(M.data), T7F.pembuat_jalur(M.data))
    base, jalur = _C["t7"]
    if "k1" not in _C: _C["k1"] = T7F.lapis(base, jalur, 1.0, 0.4, 1.5, 0.5)
    for lap, src in (("O0", base), ("K1", _C["k1"])):
        for arah, w in (("lawanUSD", 0.0), ("lawanUSD", 0.5), ("searahUSD", 0.5), ("lawanUSD+N3", 0.5)):
            strats = ("SUS", "B3", "N3") if arah.endswith("N3") else ("SUS", "B3"); out = []
            for x in src:
                k = 1.0
                if x["strat"] in strats and x.get("d"):
                    f = _fix_utc(x["t0"])
                    if f - 3 * 3600 <= x["t0"] < f:
                        u = B.usd_dir(x["pair"], x["d"])
                        if (u < 0 and arah.startswith("lawan")) or (u > 0 and arah == "searahUSD"): k = w
                if k > 0: out.append(dict(x, r=x["r"] * k, w=x.get("w", 1.0) * k) if k != 1.0 else x)
            yield f"F020 FIX-USD {lap} {arah} w{w}", out


def F026_ACAK_ansambel(M, n=40):
    import random, t7_keluar_fx as T7F
    K2 = __import__("t1_biaya_sus_fx_2026-12-03b"); K1 = __import__("t7_kunci_ketat_fx_2026-12-03b")
    rng = random.Random(getattr(M, "benih", 1) + 21)
    if "t7" not in _C: _C["t7"] = (T7F.mentah(M.data), T7F.pembuat_jalur(M.data))
    base, jalur = _C["t7"]
    if "t17" not in _C: list(F017_ACAK_kunci_biaya(M, 1))
    kena_rng5, kena_b = _C["t17"]; lapc = {}
    def satu():
        b, k = rng.choice(((None, None), (0.5, 0.3), (0.75, 0.4), (1.0, 0.4), (1.0, 0.5), (1.25, 0.5)))
        p, f = rng.choice(((None, 0.0), (1.0, 0.5), (1.5, 0.5), (1.5, 0.33), (2.0, 0.5)))
        rg, bi, mo = rng.choice(("-", "lewat", "w0.5")), rng.choice(("-", "w0.5", "lewat")), rng.choice(("pair", "modul", "pair+modul"))
        key = (b, k, p, f)
        if key not in lapc: lapc[key] = base if (b is None and p is None) else T7F.lapis(base, jalur, b, k, p, f)
        tr = lapc[key]
        if rg != "-": tr = K2.bobot(tr, kena_rng5, 0.0 if rg == "lewat" else 0.5)
        if bi != "-": tr = K2.bobot(tr, kena_b, 0.0 if bi == "lewat" else 0.5)
        return K1.monitor(tr, mo)
    for i in range(n):
        K = rng.choice((5, 10, 20)); acc = {}
        for _ in range(K):
            for x in satu():
                kk = (x["pair"], x["t0"], x["strat"]); a = acc.setdefault(kk, dict(x, r=0.0))
                a["r"] += x["r"] / K; a["t1"] = max(a["t1"], x["t1"])
        yield f"F026 ACAK ansambel K{K} #{getattr(M, 'benih', 1)}-{i}", sorted(acc.values(), key=lambda z: z["t1"])


def F027_ACAK_lintas(M, n=40):
    import random, inti as _I
    rng = random.Random(getattr(M, "benih", 1) + 27)
    A = list(F012_ACAK(M, 30)); Bv = list(F026_ACAK_ansambel(M, 10))
    def campur(parts):
        acc = {}
        for tr, w in parts:
            for x in tr:
                kk = (x["pair"], x["t0"], x["strat"]); a = acc.setdefault(kk, dict(x, r=0.0))
                a["r"] += x["r"] * w; a["t1"] = max(a["t1"], x["t1"])
        return sorted(acc.values(), key=lambda z: z["t1"])
    for i in range(n):
        wa, m, jk = rng.choice((0.33, 0.5, 0.67)), rng.choice((1, 3, 5)), rng.choice((None, None, 6, 7, 8))
        pa = rng.sample(range(len(A)), m); pb = rng.randrange(len(Bv))
        tr = campur([(A[j][1], wa / m) for j in pa] + [(Bv[pb][1], 1 - wa)])
        if jk: tr = _I.jeda_beruntun(tr, jk)
        yield f"F027 ACAK lintas F012x{m} w{wa} + F026 jeda{jk or '-'} #{getattr(M, 'benih', 1)}-{i}", tr


def _nfp_hari(t):
    g = time.gmtime(t + 7 * 3600); return g.tm_wday == 4 and g.tm_mday <= 7


def _lapis_nfp(tr, w):
    out = []
    for x in tr:
        kena = _nfp_hari(x["t0"]) and (x["strat"] == "SUS" or (x["strat"] == "B3" and time.gmtime(x["t0"] + 7 * 3600).tm_hour >= 15))
        if not kena: out.append(x)
        elif w > 0: out.append(dict(x, r=x["r"] * w))
    return out


def F028_ACAK_nfp(M, n=20):
    import random
    rng = random.Random(getattr(M, "benih", 1) + 28)
    Bv = list(F026_ACAK_ansambel(M, n // 4)); Cv = list(F027_ACAK_lintas(M, n // 4))
    for i in range(n):
        w = rng.choice((0.0, 0.5)); nm, tr = rng.choice(Bv + Cv)
        yield f"F028 ACAK NFP w{w} atas {nm.split(' #')[0][5:]} #{getattr(M, 'benih', 1)}-{i}", _lapis_nfp(tr, w)


if __name__ == "__main__":
    import fx as BANK
    M = BANK.Mesin(*BANK.muat(None)); t0 = time.time()
    for kel in ([globals()[a] for a in sys.argv[1:]] or (F008_rezim_rng5, F009_bobot_snr, F010_rng5_x_snr, F011_rezim_lain, F012_snr_jarak, F013_sus_be, F014_sus_kadaluarsa, F015_nilai_relatif)):
        n = 0
        for nm, tr in kel(M):
            n += 1
            if n <= 2: print(nm, len(tr), round(sum(x["r"] for x in tr), 1))
        print(kel.__name__, n, "varian", f"{time.time() - t0:.0f} dtk")
