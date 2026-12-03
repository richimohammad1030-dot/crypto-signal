"""FX MILESTONE 3 Des 2026 (d) — PAIR TAMBAHAN untuk T8 sambil membuang SUSULAN berbiaya tinggi demi T1 (keputusan pemilik 3 Des:
riset boleh menambah pair di luar 7 major; struktur UTAMA 07:00 / SUSULAN 15:00 / LANJUT / tutup 23:00 / risiko 0,75% TETAP).

=== PRA-REGISTRASI (ditulis SEBELUM data pair baru tiba dan sebelum skrip ini dijalankan; grid tidak diubah setelah hasil) ===
Latar (diketahui dari 3 Des a-c): (1) lapisan keluar #27 = lapisan terbaik (T6/T7); (2) SUSULAN dilewati bila spread/R > 0,08
   membuat 2019 positif di WF untuk pertama kali, tetapi T8 turun ke ±2/mgg → konflik T1 vs T8 dengan 7 pair; (3) H1 jalur
   mesin ±20-30% optimis PF untuk order stop intraday dibanding M5.
H1 (FREKUENSI): menambah pair cross likuid (EURJPY, GBPJPY, EURGBP, AUDJPY, EURCHF) dengan mesin yang SAMA menambah trade
   UTAMA/SUSULAN/LANJUT sehingga T8 >= 3/mgg tetap lolos walau SUSULAN berbiaya tinggi dilewati. Mekanisme edge sama (breakout level
   minggu lalu = level likuiditas/stop klaster, Osler 2003) — tidak ada alasan a priori cross lebih buruk, KECUALI biaya: cross
   ber-spread lebih lebar dan EURGBP/EURCHF ber-ATR kecil → spread/R tinggi → saklar biaya menyaring mereka secara otomatis.
H2 (BIAYA, saklar SUSULAN ex-ante): biaya = spread / (0,3·ATR14 D1 kemarin) dihitung SAAT keputusan 15:00 WIB. Bila > C:
   "lewat" (SUSULAN tidak dipasang) atau "lebar" (SL SUSULAN dilebarkan ke s·ATR, TP tetap 0,8 ATR → biaya/R turun, frekuensi tetap).
   LANJUT dihitung ulang dari daftar SUSULAN yang sudah disaring (konsisten).
H3 (T2): monitor edge per pair PF 365 h < 1 → risiko 0,5× (BUKAN 0×, frekuensi tetap) SELALU dipasang (syarat T2).
Pair & biaya: H1 Dukascopy BID 2015+. Spread cross = spread ritel tipikal KONSERVATIF (repo belum punya spread asli cross), sudah
   termasuk cadangan: EURJPY 2,0 · GBPJPY 3,2 · EURGBP 1,6 · AUDJPY 2,0 · EURCHF 2,2 pip (major: spread asli Exness +0,2 = 1,0-1,8).
   Batas portofolio pemilik tetap: UTAMA maks 2 posisi/hari, 1/pair; "maks 2 searah USD" hanya untuk pair ber-USD (cross tidak punya
   kaki USD → tidak dihitung; dicetak sebagai catatan). Stres +0,05R/trade untuk semua pair.

GRID TERDAFTAR:
  HIMPUNAN PAIR (10): 7 major saja · +5 semua · +JPY3 (EURJPY GBPJPY AUDJPY) · +EUR3 (EURJPY EURGBP EURCHF) · +1 tiap cross (5) ·
     PILIH-WF: cross dimasukkan bila PF stres trade cross itu sendiri (di run "+5", lapisan O0) di jendela PILIH > 1,0 (dipilih
     hanya dari data jendela pilih; tidak pernah dari data uji).
  LAPISAN KELUAR (3): O0 tanpa · K1 kunci 1,0→0,4 + 50% @1,5R (pilihan WF-2 koreksi) · K2 kunci 0,75→0,4 + 50% @1,5R (#27).
  SAKLAR BIAYA SUSULAN (7): tanpa · lewat C0,08 · lewat C0,10 · lebar s0,45 C0,08 · lebar s0,6 C0,08 · lebar s0,45 C0,10 · lebar s0,6 C0,10.
  rng5 SUSULAN (2): tanpa · dilewati bila rng5 > q80 WF (#27).
  MONITOR: pair 365 h PF<1 → 0,5× (tetap).          → 10 × 3 × 7 × 2 = 420 varian.
SELEKSI WF berjangkar (sama dengan 3 Des b/c): pilih 2015..a1 / uji: ≤2018→2019-20, ≤2020→2021-22, ≤2022→2023-24, ≤2024→2025-26.
  SKOR (r − 0,05R stres, jendela pilih): (−tahun minus, target lolos T1,T3-T8 dengan T8 >= 3/mgg, −runtun, rasio).
  Laporan: uji gabungan per target T1-T9 (normal & stres), per tahun, per pair; P_rasio (signifikansi.banding) vs juara live (7 major,
  tanpa lapisan) 2019+ dan 2023+ (normal & stres). T9 lolos bila P_rasio 2019+ >= 0,90 (gerbang ATURAN_BERSAMA).
  Validasi M5 (ATURAN G.1): konfigurasi pilihan terakhir diulang di M5 Dukascopy 2020-26 — HANYA 4 major (cross tidak punya M5).
  Kepekaan (BUKAN pilihan): skor tanpa stres.
Jalankan: python riset/fx/eksperimen/pair_tambah_fx_2026-12-03d.py [--m5]"""
import os, sys, time, itertools, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import t7_keluar_fx as T                 # memasang sys.path (massal, forex_major, fx/massal)
import backtest as B
from backtest import atr, prev_daily
import riset_putaran6 as P6, riset_putaran7 as P7, fx_live as FL
import inti

BARU = ["EURJPY", "GBPJPY", "EURGBP", "AUDJPY", "EURCHF"]
B.PIP.update(EURJPY=1e-2, GBPJPY=1e-2, AUDJPY=1e-2, EURGBP=1e-4, EURCHF=1e-4)
B.SPREAD.update(EURJPY=2.0, GBPJPY=3.2, EURGBP=1.6, AUDJPY=2.0, EURCHF=2.2)
STRES = 0.05
JENDELA = ((2018, 2019, 2020), (2020, 2021, 2022), (2022, 2023, 2024), (2024, 2025, 2026))


def portfolio(trades):
    """Sama dengan backtest.portfolio, tetapi batas 'searah USD' hanya untuk pair ber-USD (cross tidak punya kaki USD).
    Untuk 7 major hasilnya identik dengan mesin live (dicek di __main__)."""
    out = []; byday = {}
    for tr in sorted(trades, key=lambda x: x["t"]):
        d = tr["t"] // 86400; st = byday.setdefault(d, dict(n=0, pairs=set(), usd={1: 0, -1: 0}))
        usd = "USD" in tr["pair"]; u = B.usd_dir(tr["pair"], tr["side"]) if usd else None
        if st["n"] >= B.MAX_DAY or tr["pair"] in st["pairs"] or (usd and st["usd"][u] >= B.MAX_USD_SAME): continue
        st["n"] += 1; st["pairs"].add(tr["pair"])
        if usd: st["usd"][u] += 1
        out.append(tr)
    return out



def sus_saklar(SK, filled, exp, aturan):
    """Generator SUSULAN dengan saklar biaya ex-ante. aturan None | ("lewat", C) | ("lebar", C, s)."""
    g_n = P7.sus_gen(SK, filled, exp)
    if aturan is None: return g_n
    g_w = P7.sus_gen(dict(SK, sl=aturan[2]), filled, exp) if aturan[0] == "lebar" else None
    def gen(P):
        idx, D = prev_daily(P); A = atr(D); out = g_n(P); ow = g_w(P) if g_w else {}
        res = {}
        for d, lst in out.items():
            biaya = P.spread / (SK["sl"] * A[idx[d]])
            if biaya <= aturan[1]: res[d] = lst
            elif g_w and d in ow: res[d] = ow[d]
        return res
    return gen


def mesin(data, aturan=None):
    """Trade UTAMA + SUSULAN(saklar) + LANJUT (dihitung ulang) dengan e/d/r0/sp untuk lapisan keluar (format t7_keluar_fx.mentah)."""
    UK, SK, B3K = dict(FL.UK), dict(FL.SK), dict(FL.B3K)
    B.MAX_DAY = 2
    try: main = portfolio(P6.run_gen(data, P6.utama_gen(UK)))      # batas USD hanya pair ber-USD (tanpa mengubah modul global)
    finally: B.MAX_DAY = 4
    filled = {(t["pair"], t["t"] // 86400) for t in main}
    sus = P6.run_gen(data, sus_saklar(dict(SK, um=UK["dow"]), filled, UK["exp"], aturan))
    b3 = P6.run_gen(data, P7.bot3_gen(B3K, main + sus))
    Pm = {P.name: P for P in data}; out = []
    for tr, k in ((main, "N3"), (sus, "SUS"), (b3, "B3")):
        for t in tr:
            r0 = abs(t["entry"] - t["sl"])
            out.append(dict(t0=t["t"], t1=t["t_exit"], r=t["R"], w=1.0, strat=k, pair=t["pair"], e=t["entry"], d=int(t["side"]),
                            r0=r0, sp=Pm[t["pair"]].spread / r0 if r0 > 0 else 0.0))
    return sorted(out, key=lambda x: x["t1"])


LAPIS = {"O0": None, "K1": (1.0, 0.4, 1.5, 0.5), "K2": (0.75, 0.4, 1.5, 0.5)}
SAKLAR = {"-": None, "lewat.08": ("lewat", 0.08), "lewat.10": ("lewat", 0.10), "lebar.45@.08": ("lebar", 0.08, 0.45),
          "lebar.6@.08": ("lebar", 0.08, 0.6), "lebar.45@.10": ("lebar", 0.10, 0.45), "lebar.6@.10": ("lebar", 0.10, 0.6)}
RNG5 = (0, 1)
HIMPUNAN = {"7": (), "+5": tuple(BARU), "+JPY3": ("EURJPY", "GBPJPY", "AUDJPY"), "+EUR3": ("EURJPY", "EURGBP", "EURCHF")}
HIMPUNAN.update({"+" + p: (p,) for p in BARU})


class Ruang:
    def __init__(self, semua):
        import keluarga_usulan as KU
        self.semua = {P.name: P for P in semua}; self.KU = KU
        lama = KU._C.pop("fe", None); self.FE = KU._fitur(type("M", (), {"data": semua})()); KU._C.pop("fe", None)
        if lama is not None: KU._C["fe"] = lama          # cache fitur keluarga lain (7 major) tidak diubah
        self._eng, self._var = {}, {}

    def data(self, crosses):
        return [self.semua[p] for p in FL.PAIRS + [c for c in BARU if c in crosses] if p in self.semua]

    def eng(self, crosses, sak):
        k = (tuple(sorted(crosses)), sak)
        if k not in self._eng:
            d = self.data(crosses); self._eng[k] = (mesin(d, SAKLAR[sak]), T.pembuat_jalur(d))
        return self._eng[k]

    def varian(self, crosses, lap, sak, rg, monitor=True):
        k = (tuple(sorted(crosses)), lap, sak, rg, monitor)
        if k in self._var: return self._var[k]
        base, jal = self.eng(crosses, sak)
        tr = base if LAPIS[lap] is None else T.lapis(base, jal, *LAPIS[lap])
        if rg:
            keep = {(x["pair"], x["t0"], x["strat"]) for x in self.KU._wf(base, self.FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
            tr = [x for x in tr if x["strat"] != "SUS" or (x["pair"], x["t0"], x["strat"]) in keep]
        if monitor: tr = inti.monitor_pf(tr, 365, 1.0, 0.5, 20, "pair")
        self._var[k] = tr; return tr


def skor(tr, y0, y1, stres=STRES):
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], FL.RISK_PCT, f"{y0}-01-01", f"{y1 + 1}-01-01", 3.0)
    if s is None: return (-99, 0, -99, 0)
    return (-len(s["minus"]), s["n_lolos"], -s["beruntun"], round(s["rasio"], 4))


def ring(nm, tr, a=None, b=None, stres=0.0):
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], FL.RISK_PCT, a, b, 3.0)
    if s is None: return f"{nm}: <10 trade"
    return (f"{nm:<44} n{s['n']} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:+.1f} DD {s['dd']:.1f}% runtun {s['beruntun']} "
            f"mgg {s['mgg']:.2f} minus {s['minus']} lolos {s['n_lolos']}/7 thn {s['thn']}")


def per(tr, kunci):
    th = {}
    for x in tr: th.setdefault(x[kunci], {}).setdefault(inti.tahun(x["t1"]), 0.0); th[x[kunci]][inti.tahun(x["t1"])] += x["r"]
    return {k: {y: round(v, 1) for y, v in sorted(d.items())} for k, d in sorted(th.items())}


def pilih_pf(RU, a1):
    """PILIH-WF: cross dengan PF stres > 1,0 di run '+5' (O0, tanpa saklar) dalam jendela 2015..a1."""
    base, _ = RU.eng(HIMPUNAN["+5"], "-"); ok = []
    for c in BARU:
        if c not in RU.semua: continue
        s = inti.nilai([dict(x, r=x["r"] - STRES) for x in base if x["pair"] == c], FL.RISK_PCT, "2015-01-01", f"{a1 + 1}-01-01")
        if s and s["pf"] > 1.0: ok.append(c)
    return tuple(ok)


def targets(tr, stres=0.0, a=None, b=None):
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], FL.RISK_PCT, a, b, 3.0)
    return s


if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time()
    maj = [B.load(p) for p in FL.PAIRS]
    cek_lama = T.mentah(maj)
    cek_baru = mesin(maj)
    print("cek portofolio (7 major identik?):", len(cek_lama), len(cek_baru), round(sum(x["r"] for x in cek_lama), 3), round(sum(x["r"] for x in cek_baru), 3))
    cr = []
    for p in BARU:
        P = B.load(p)
        if P is None: print("PAIR TIDAK ADA:", p); continue
        yrs = sorted({time.gmtime(int(t)).tm_year for t in P.t[::500]})
        print(f"{p}: {len(P.t)} candle H1 {time.strftime('%Y-%m-%d', time.gmtime(int(P.t[0])))}..{time.strftime('%Y-%m-%d', time.gmtime(int(P.t[-1])))} spread {B.SPREAD[p]} pip")
        cr.append(P)
    global_ada = [P.name for P in cr]
    for k in list(HIMPUNAN):
        if any(c not in global_ada for c in HIMPUNAN[k]):
            HIMPUNAN[k] = tuple(c for c in HIMPUNAN[k] if c in global_ada)
    RU = Ruang(maj + cr); juara = cek_lama
    print("\n== juara (live 7 major) =="); print(ring("juara semua", juara, "2015-06-01")); print(ring("juara stres", juara, "2015-06-01", None, STRES))
    # info: tiap cross mandiri (O0, tanpa saklar, run +5)
    b5, _ = RU.eng(HIMPUNAN["+5"], "-")
    print("\n== info: trade per pair di run +5 (O0 tanpa saklar, tanpa monitor) ==")
    for p in FL.PAIRS + global_ada:
        x = [y for y in b5 if y["pair"] == p]
        if len(x) >= 10:
            print(ring(p, x, "2015-06-01"), "| spread/R median", round(float(np.median([y["sp"] for y in x])), 3))
    print("per modul +5:", per(b5, "strat"))
    K = []
    for h, lap, sak, rg in itertools.product(HIMPUNAN, LAPIS, SAKLAR, RNG5):
        if h != "7" and not HIMPUNAN[h]: continue
        K.append((h, lap, sak, rg))
    print(len(K), "varian himpunan tetap (+ PILIH-WF per jendela × 42)", flush=True)
    SK = {}
    for i, key in enumerate(K):
        tr = RU.varian(HIMPUNAN[key[0]], *key[1:]); SK[key] = [skor(tr, 2015, a1) for a1, _, _ in JENDELA] + [skor(tr, 2015, 2026)]
        if i % 50 == 0: print(i, f"{time.time() - t_:.0f} dtk", flush=True)
    PIL = {}
    for w, (a1, _, _) in enumerate(JENDELA):
        PIL[w] = pilih_pf(RU, a1); print(f"PILIH-WF ≤{a1}: {PIL[w]}")
    print("\n== 10 teratas data penuh (skor stres; info, BUKAN pilihan) ==")
    for k in sorted(K, key=lambda k: SK[k][-1], reverse=True)[:10]: print(k, SK[k][-1])
    import json
    hasil = {}
    for mode, ST in (("stres", STRES), ("tanpa-stres (kepekaan)", 0.0)):
        print(f"\n== walk-forward berjangkar, skor {mode} ==")
        uji, uj, pilih = [], [], []
        for w, (a1, b0, b1) in enumerate(JENDELA):
            kand = {k: (SK[k][w] if ST == STRES else skor(RU.varian(HIMPUNAN[k[0]], *k[1:]), 2015, a1, 0.0)) for k in K}
            for lap, sak, rg in itertools.product(LAPIS, SAKLAR, RNG5):
                tr = RU.varian(PIL[w], lap, sak, rg); kand[("PILIH", lap, sak, rg)] = skor(tr, 2015, a1, ST)
            best = max(kand, key=lambda k: kand[k]); pilih.append(best)
            cro = PIL[w] if best[0] == "PILIH" else HIMPUNAN[best[0]]
            tr = RU.varian(cro, *best[1:])
            print(f"pilih 2015-{a1}: {best} pair+{cro} skor {kand[best]} | juara {skor(juara, 2015, a1, ST)}")
            print("   uji", ring(str(best), tr, f"{b0}-01-01", f"{b1 + 1}-01-01"))
            print("   uji stres", ring("", tr, f"{b0}-01-01", f"{b1 + 1}-01-01", STRES))
            print("   jr ", ring("juara", juara, f"{b0}-01-01", f"{b1 + 1}-01-01"))
            uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in juara if b0 <= inti.tahun(x["t0"]) <= b1]
        print("\nSTITCH uji 2019-2026:"); print(ring("WF penantang", uji)); print(ring("juara", uj))
        print(ring("WF penantang stres", uji, None, None, STRES)); print(ring("juara stres", uj, None, None, STRES))
        print("per modul WF:", per(uji, "strat")); print("per pair WF:", per(uji, "pair"))
        t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); P = {}
        for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, STRES)):
            g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None)
            P[nm] = g["P_rasio_lebih_baik"]
            print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']}")
        sN, sS = targets(uji), targets(uji, STRES)
        lol = dict(sN["lolos"]); lol["T2"] = bool(lol["T1"] and all(sN["lolos"].values()))  # WF lolos + monitor ada (selalu dipasang)
        lol["T9"] = P["2019+"] >= 0.90
        print("TARGET uji gabungan (normal):", {k: lol[k] for k in sorted(lol)}, "| stres:", sS["lolos"])
        hasil[mode] = dict(pilih=[str(p) for p in pilih], lolos=lol, P=P, thn=sN["thn"], thn_stres=sS["thn"], wr=sN["wr"], pf=sN["pf"],
                           persen=sN["persen"], dd=sN["dd"], runtun=sN["beruntun"], mgg=sN["mgg"], pf_stres=sS["pf"], runtun_stres=sS["beruntun"])
        if mode == "stres":
            akhir = pilih[-1]; cro = PIL[3] if akhir[0] == "PILIH" else HIMPUNAN[akhir[0]]; tra = RU.varian(cro, *akhir[1:])
            print("\nPILIHAN TERAKHIR (<=2024) di data penuh:", akhir, cro)
            print(ring("semua", tra, "2015-06-01")); print(ring("semua stres", tra, "2015-06-01", None, STRES)); print(ring("OOS 2023+", tra, "2023-01-01"))
            print("per pair:", per(tra, "pair"))
            hasil["akhir"] = dict(kunci=str(akhir), pair=list(FL.PAIRS) + list(cro))
            AKHIR = (cro, akhir)
    json.dump(hasil, open(os.path.join(HERE, "hasil_pair_tambah_fx_2026-12-03d.json"), "w"), indent=1, default=str)
    if "--m5" in sys.argv:
        cro, akhir = AKHIR
        print("\n== validasi M5 (4 major 2020-26, konfigurasi pilihan terakhir TETAP; cross tidak punya M5) ==")
        PAIR4 = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD"]
        h1 = [B.load(p) for p in PAIR4]; os.environ["FX_DATA"] = "data_m5/{pair}_m5_*.json.gz"; m5 = [B.load(p) for p in PAIR4]
        os.environ.pop("FX_DATA"); t0 = calendar.timegm((2020, 2, 1, 0, 0, 0))
        _pairs = FL.PAIRS
        for lbl, dat in (("H1", h1), ("M5", m5)):
            R4 = Ruang(dat); FL.PAIRS = PAIR4
            try:
                jr = mesin(dat); kd = R4.varian((), *akhir[1:])
            finally: FL.PAIRS = _pairs
            for nm, tr, s in (("juara", jr, 0), ("kandidat", kd, 0), ("juara stres", jr, STRES), ("kandidat stres", kd, STRES)):
                v = inti.nilai([dict(x, r=x["r"] - s) for x in tr], FL.RISK_PCT, "2020-02-01", None, 0)
                print(f"{lbl} {nm:<15} n{v['n']} WR {v['wr']*100:.0f}% PF {v['pf']:.2f} R/thn {v['rthn']:+.1f} DD {v['ddR']:.1f}R runtun {v['beruntun']} minus {v['minus']}")
            for s in (0, STRES):
                g = SG.banding([(x["t1"], x["r"] - s) for x in jr], [(x["t1"], x["r"] - s) for x in kd], t0, None)
                print(f"{lbl} P_rasio kandidat vs juara (stres {s}): {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']}")
    print(f"selesai {time.time() - t_:.0f} dtk")
