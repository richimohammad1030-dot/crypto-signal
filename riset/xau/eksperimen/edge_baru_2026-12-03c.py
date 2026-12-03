"""#111 SUMBER EDGE BARU XAU untuk rezim 2018-2021 (sesi dorong T1 c, 3 Des 2026, agen riset). Ditulis SEBELUM melihat hasil.
Latar: v2 (+revenge) tanpa edge di 2018-21 (PF ±1,0); lapisan/filter/monitor dari data lama overfit (#108/#110). Arahan direktur:
cari MODUL TAMBAHAN di jendela 07:00-23:00 WIB yang TIDAK berkorelasi dengan MR/K6/KOMBO (semua diputuskan 07:00 WIB dari kondisi
malam/Asia). Semua modul di bawah diputuskan SETELAH sesi Asia (London/NY), jadi informasi & waktu pegangnya berbeda dari v2.

HIPOTESIS PRA-REGISTRASI (alasan ekonomi ex-ante; jam UTC = WIB - 7; candle H1 dicap jam BUKA):
  LDN  Rentang Asia vs pembukaan London. Rentang = high/low candle 00-06 UTC (07:00-14:00 WIB, sesi Tokyo/Singapura yang tipis).
       Keputusan di candle PERTAMA 07-12 UTC (14:00-20:00 WIB) yang CLOSE di luar rentang -> market di open berikutnya.
       ikut  = searah tembusan (London membawa informasi/aliran besar -> perluasan rentang; Ito & Hashimoto 2006 aktivitas sesi;
               literatur "Asian range breakout" FX/emas).
       balik = lawan tembusan (tembusan palsu oleh likuiditas tipis lalu kembali; "London fade").
       Grid: mode {ikut, balik} x SL {1,0 1,5} ATR x TP {tanpa, 2R} = 8.
  NY   Momentum sesi London ke pembukaan New York. m = (close candle 12 UTC - open candle 07 UTC)/ATR (London 14:00-20:00 WIB).
       |m| >= th -> market di open candle 13 UTC (20:00 WIB) arah sign(m) (ikut; momentum intraday Gao, Han, Li & Zhou 2018 JFE
       "Market intraday momentum": arus pagi memprediksi arus akhir) atau lawan (balik; pembalikan saat likuiditas AS masuk).
       Grid: mode {ikut, balik} x th {0,5 1,0} x SL {1,0 1,5} ATR (tanpa TP) = 8.
  USD  Arah dolar (proksi DXY = EURUSD, forex_major/data, ada 2015+). re = (close 07 UTC - open 00 UTC)/ATR14 EURUSD,
       rg = sama untuk emas. Emas dihargai dalam USD -> faktor dolar bersama.
       ikut = |re| >= th -> emas searah EURUSD (pelemahan USD Asia/London awal merambat ke emas; lead-lag likuiditas).
       div  = |re| >= th DAN sign(rg) != sign(re) -> emas searah EURUSD (emas tertinggal faktor dolar -> mengejar).
       Market di open candle 08 UTC (15:00 WIB). Grid: jenis {ikut, div} x th {0,5 1,0} x SL {1,0 1,5} ATR (tanpa TP) = 8.
       Sebelum 2015 modul ini tidak aktif (data EURUSD tidak ada) -> jendela pilih <=2017 hanya punya 3 tahun data USD.
  Semua: SL = SL x ATR14 H1 candle keputusan (lewati bila <= 0,5 USD), SL dicek dulu (ambigu = terburuk, ATURAN G.1), tutup 23:00 WIB
  (candle 15 UTC close), biaya 0,40 USD/r0 (+ stres -0,03 R/trade di WF). Hari Sabtu/Minggu dilewati.
INTEGRASI KE BOT (aturan pemilik: maks 2 posisi XAU/hari, revenge wajib): modul = POSISI KEDUA. Diambil hanya bila jumlah posisi
  hari itu (v2 utama + revenge yang sudah masuk, entry <= entry modul) < 2; revenge v2 (entry <= 15:00 WIB) selalu didahulukan
  (urutan seri: modul terakhir). Trade modul ikut menghitung runtun kalah bot (kunci #109b berlaku juga). Modul masuk >= 15:00 WIB
  sehingga tidak pernah memicu revenge (aturan revenge keputusan <= 15:00 WIB); susulan/revenge bot tetap dari v2 (ATURAN J: aturan
  baku bot, bukan per modul).
Bagian 1 (skrip ini): kinerja MANDIRI tiap varian per periode 2005-14 / 2015-17 / 2018-21 / 2022-26 + korelasi harian dengan v2
  2018-21 = INFORMASI; tidak dipakai memilih. Pemilihan hanya lewat WF (edge_baru_wf_2026-12-03c.py, grid tetap di sana).
BAGIAN 2 (pra-registrasi ditulis SETELAH bagian 1 gagal total — semua 24 varian negatif di 2005-17 dan/atau 2018-21 — SEBELUM
  melihat hasil bagian 2). Hipotesis: edge sesi intraday XAU habis oleh biaya 0,40 USD/r0; sumber edge yang lebih besar dari biaya
  adalah TREN MULTI-HARI (time-series momentum, Moskowitz, Ooi & Pedersen 2012 JFE; emas 2018-20 punya tren panjang) yang ditangkap
  di jendela London-NY. Masuk di open candle 08 UTC (15:00 WIB, sesudah keputusan revenge terakhir -> tidak bentrok ATURAN J):
  TREN  arah = sign(close candle 07 UTC - close candle 07 UTC N hari bursa lalu), N {20, 60}; SL {1,5 2,0} ATR; tanpa TP = 4.
  PDR   posisi terhadap rentang hari UTC sebelumnya: close candle 07 UTC > high kemarin -> BUY, < low kemarin -> SELL (ikut,
        momentum tembus 1 hari) atau sebaliknya (balik); SL {1,0 1,5} ATR = 4.
  Masuk ke WF yang sama (edge_baru_wf --bagian2: grid modul = bagian 1 + bagian 2).
Pemakaian: python riset/xau/eksperimen/edge_baru_2026-12-03c.py [out.json]"""
import gzip, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]
import strat_mesin as sm

BIAYA = 0.40
LDN = [("LDN", mo, s, tp) for mo in ("ikut", "balik") for s in (1.0, 1.5) for tp in (None, 2.0)]
NY = [("NY", mo, th, s) for mo in ("ikut", "balik") for th in (0.5, 1.0) for s in (1.0, 1.5)]
USD = [("USD", je, th, s) for je in ("ikut", "div") for th in (0.5, 1.0) for s in (1.0, 1.5)]
VARIAN = LDN + NY + USD
TREN = [("TREN", n, s, None) for n in (20, 60) for s in (1.5, 2.0)]
PDR = [("PDR", mo, s, None) for mo in ("ikut", "balik") for s in (1.0, 1.5)]
VARIAN2 = TREN + PDR


def nama(v):
    return "-".join(str(a) for a in v)


def muat_eur():
    rows = []
    d = os.path.join(REPO, "forex_major", "data")
    for f in sorted(os.listdir(d)):
        if f.startswith("EURUSD_h1_"): rows += json.load(gzip.open(os.path.join(d, f), "rt"))
    rows = sorted({int(r[0]): r for r in rows}.values())
    T, O, H, L, C = [np.array([r[k] for r in rows], float) for k in range(5)]
    tr = np.maximum(H[1:] - L[1:], np.maximum(abs(H[1:] - C[:-1]), abs(L[1:] - C[:-1])))
    A = np.full(len(T), np.nan); a = None
    for i, v in enumerate(tr, 1):                     # Wilder ATR14
        a = v if a is None else (a * 13 + v) / 14; A[i] = a
    return {int(t): (o, c, x) for t, o, c, x in zip(T, O, C, A)}


class Modul:
    def __init__(s, D, A):
        s.D, s.A = D, A; T = np.asarray(D[0]); s.T = T
        s.HR = ((T // 3600) % 24).astype(int); s.idx = {int(t): i for i, t in enumerate(T)}
        s.eur = muat_eur()
        day = (T // 86400).astype(int); s.hari = {}
        for i, dd in enumerate(day): s.hari.setdefault(int(dd), {})[int(s.HR[i])] = i

    def _trade(s, q, d, sl, tp, strat):
        """Market di open candle q+1 (q = candle keputusan); format mentah mesin_v2."""
        D, A, T = s.D, s.A, s.T; O = D[1]
        dist = sl * A[q]
        if dist <= 0.5 or q + 1 >= len(T): return None
        k = q + 1
        if (int(T[k]) // 3600) % 24 > sm.CLOSE or int(T[k]) // 86400 != int(T[q]) // 86400: return None
        e = O[k]
        ex, t1, why = sm._kelola(D, k, d, e, e - d * dist, (e + d * tp * dist) if tp else None)
        if why == "TUTUP" and (int(t1) // 3600) % 24 != sm.CLOSE: return None
        return dict(d=d, e=e, ex=ex, r0=dist, t0=T[k], t1=t1, why=why, w=1.0, ip=q, i0=k, R=(ex - e) * d / dist, strat=strat)

    def jalan(s, v):
        D = s.D; T, O, H, L, C = D; out = []
        for dd, h in sorted(s.hari.items()):
            if time.gmtime(dd * 86400).tm_wday >= 5: continue
            if v[0] == "LDN":
                _, mo, sl, tp = v
                if not all(k in h for k in range(0, 7)): continue
                rh = max(H[h[k]] for k in range(7)); rl = min(L[h[k]] for k in range(7))
                for k in range(7, 13):
                    if k not in h: break
                    q = h[k]; c = C[q]
                    if c > rh or c < rl:
                        d = 1 if c > rh else -1
                        x = s._trade(q, d if mo == "ikut" else -d, sl, tp, "LDN")
                        if x: out.append(x)
                        break
            elif v[0] == "NY":
                _, mo, th, sl = v
                if 7 not in h or 12 not in h: continue
                q = h[12]; mv = (C[q] - O[h[7]]) / s.A[q]
                if abs(mv) >= th:
                    d = 1 if mv > 0 else -1
                    x = s._trade(q, d if mo == "ikut" else -d, sl, None, "NY")
                    if x: out.append(x)
            elif v[0] == "TREN":
                _, n, sl, _ = v
                if 7 not in h: continue
                q = h[7]; s._c07 = getattr(s, "_c07", {}); s._c07[dd] = C[q]
                ks = sorted(k for k in s._c07 if k < dd)
                if len(ks) < n: continue
                c0 = s._c07[ks[-n]]
                if C[q] == c0: continue
                x = s._trade(q, 1 if C[q] > c0 else -1, sl, None, "TREN")
                if x: out.append(x)
            elif v[0] == "PDR":
                _, mo, sl, tp = v[:4]
                jam, buf = (v[4], v[5]) if len(v) > 5 else (7, 0.0)     # perluasan keluarga acak X020 (jam keputusan UTC, buffer ATR)
                if jam not in h: continue
                kem = [k for k in (dd - 1, dd - 2, dd - 3) if k in s.hari and len(s.hari[k]) >= 12]
                if not kem: continue
                hk = s.hari[kem[0]]; ph = max(H[i] for i in hk.values()); pl = min(L[i] for i in hk.values())
                q = h[jam]; c = C[q]; bq = buf * s.A[q]
                if pl - bq <= c <= ph + bq: continue
                d = 1 if c > ph else -1
                x = s._trade(q, d if mo == "ikut" else -d, sl, tp, "PDR")
                if x: out.append(x)
            else:
                _, je, th, sl = v
                if 0 not in h or 7 not in h: continue
                t00, t07 = int(T[h[0]]), int(T[h[7]])
                if t00 not in s.eur or t07 not in s.eur: continue
                eo, ec, ea = s.eur[t00][0], s.eur[t07][1], s.eur[t07][2]
                if not ea or np.isnan(ea): continue
                re = (ec - eo) / ea; q = h[7]; rg = (C[q] - O[h[0]]) / s.A[q]
                if abs(re) < th: continue
                if je == "div" and np.sign(rg) == np.sign(re): continue
                x = s._trade(q, 1 if re > 0 else -1, sl, None, "USD")
                if x: out.append(x)
        return out


def r_bersih(x):
    return (x["R"] - BIAYA / x["r0"]) * x.get("w", 1.0)


if __name__ == "__main__":
    import xau as B, inti, mesin_v2 as V2
    D, A, F = B.muat(None); M = Modul(D, A)
    J = B.ke_inti(V2.trades(D, A, F)); jd = {}
    for x in J: jd[int(x["t1"]) // 86400] = jd.get(int(x["t1"]) // 86400, 0) + x["r"]
    PER = (("2005-14", 2005, 2014), ("2015-17", 2015, 2017), ("2018-21", 2018, 2021), ("2022-26", 2022, 2026))
    hasil = {}
    print(f"{'varian':<22}" + "".join(f"{p:>22}" for p, _, _ in PER) + "   thn 2018/19/20/21    korel v2 18-21")
    for v in (VARIAN2 if "--bagian2" in sys.argv else VARIAN):
        tr = M.jalan(v); row = {}
        for p, a, b in PER:
            r = [r_bersih(x) for x in tr if a <= time.gmtime(int(x["t1"])).tm_year <= b]
            row[p] = (len(r), round(float(np.mean(r)), 3) if r else None, round(float(np.sum(r)), 1))
        th = {y: round(sum(r_bersih(x) for x in tr if time.gmtime(int(x["t1"])).tm_year == y), 1) for y in range(2005, 2027)}
        md = {}
        for x in tr: md[int(x["t1"]) // 86400] = md.get(int(x["t1"]) // 86400, 0) + r_bersih(x)
        ks = [k for k in md if 2018 <= time.gmtime(k * 86400).tm_year <= 2021]
        kor = float(np.corrcoef([md[k] for k in ks], [jd.get(k, 0) for k in ks])[0, 1]) if len(ks) > 20 else None
        print(f"{nama(v):<22}" + "".join(f"{n:>6} {m if m is not None else '-':>7} {s_:>+7}" for n, m, s_ in row.values())
              + f"   {th[2018]:+.1f}/{th[2019]:+.1f}/{th[2020]:+.1f}/{th[2021]:+.1f}   {kor if kor is None else round(kor, 3)}")
        hasil[nama(v)] = dict(periode=row, tahun=th, korelasi_v2_2018_21=kor)
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    if arg: json.dump(hasil, open(arg[0], "w"), indent=1, default=float)
