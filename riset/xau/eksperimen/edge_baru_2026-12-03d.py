"""#112 MODUL KEDUA tak berkorelasi untuk T1 2019/2021 XAU (sesi dorong T1 d, 3 Des 2026, agen riset). DITULIS SEBELUM HASIL.
Latar (#111): PDR (close candle 07 UTC di luar rentang hari UTC kemarin -> ikut, SL 1 ATR, tutup 23:00 WIB, posisi kedua) positif
di semua era, tetapi 2019 −16R; v2 2021 −10R (MR −15,8R, K6 −16,6R). Butuh modul kedua yang edge-nya dari sumber LAIN (skala
multi-hari/mingguan, kontraksi volatilitas) daripada sesi intraday (LDN/NY/USD mati oleh biaya 0,40 USD/r0).

HIPOTESIS PRA-REGISTRASI (alasan ex-ante; SEMUA parameter default tetap, TIDAK dipilih dari hasil; satu varian per modul):
  Semua modul: keputusan di CLOSE candle 07 UTC (15:00 WIB, sesudah keputusan revenge terakhir -> tidak bentrok ATURAN J), market
  di open candle 08 UTC, arah IKUT tembusan, SL 1,0 x ATR14 H1 candle keputusan (= default PDR), tanpa TP, tutup 23:00 WIB,
  biaya 0,40 USD/r0, SL dicek dulu (ATURAN G.1). Hari Sabtu/Minggu dilewati. "Hari" = hari UTC (07:00-07:00 WIB) dengan >= 12 candle.
  PWR  Rentang PEKAN lalu (Senin-Jumat UTC pekan kalender sebelumnya): close 07 UTC > high pekan lalu -> BUY, < low -> SELL.
       Alasan: level mingguan diawasi pelaku besar (opsi/hedger mingguan); tembus rentang = trading-range-break Brock, Lakonishok &
       LeBaron 1992 pada skala 5 hari; jarang bentrok dengan PDR (rentang lebih lebar), menangkap tren besar.
  VCE  Kontraksi -> ekspansi volatilitas multi-hari (Crabel 1990): rata-rata rentang harian 5 hari terakhir / 20 hari terakhir < 0,8
       DAN close 07 UTC di luar high/low 5 hari terakhir -> ikut. Alasan: volatilitas berkelompok & mean-reverting -> setelah
       kompresi, tembusan rentang beberapa hari cenderung berlanjut (ekspansi).
  ID   Inside day: rentang kemarin di dalam rentang lusa (hari induk); close 07 UTC di luar rentang HARI INDUK -> ikut.
       Alasan: konsolidasi 2 hari = keseimbangan sementara; keluar dari rentang induk = informasi baru (pola klasik Crabel/Toby).
  GAP  Gerak semalam: (close 07 UTC − close hari UTC kemarin) / rata-rata rentang harian 14 hari >= 0,5 -> ikut arah gerak.
       Alasan: aliran Asia/awal London yang besar terhadap rata-rata harian berlanjut ke sesi AS (Gao dkk. 2018 pada skala harian).
  DON  Donchian 20 hari: close 07 UTC > high 20 hari UTC terakhir -> BUY, < low -> SELL (turtle; tembus rentang bulanan).
  PDR  default #111 (ikut, SL 1,0) sebagai pembanding & pasangan.
  Bobot modul {0,5 1,0}; PASANGAN = PDR w0,5 + modul baru w0,5 (dua daftar digabung; tetap maks 2 posisi/hari, PDR didahulukan
  bila jam sama).
BAGIAN 1 (skrip ini): kinerja MANDIRI per era 2005-14/2015-17/2018-21/2022-26 + per tahun 2015-26 + korelasi harian vs v2 =
  INFORMASI, tidak dipakai memilih (aturan: tidak boleh menyetel pada hasil 2019/2021). Pemilihan hanya di WF
  (edge_baru_wf_2026-12-03d.py; grid & skor dipra-registrasi di sana).
Pemakaian: python riset/xau/eksperimen/edge_baru_2026-12-03d.py [out.json]"""
import importlib.util as iu, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]


def _imp(nm, f):
    s = iu.spec_from_file_location(nm, os.path.join(HERE, f)); x = iu.module_from_spec(s); s.loader.exec_module(x); return x


EB = _imp("edge_baru_c", "edge_baru_2026-12-03c.py")
PDR = ("PDR", "ikut", 1.0, None)
BARU = [("PWR",), ("VCE",), ("ID",), ("GAP",), ("DON",)]
SEMUA = BARU + [PDR]
nama = EB.nama


class Modul2(EB.Modul):
    def __init__(s, D, A):
        super().__init__(D, A)
        H, L, C = D[2], D[3], D[4]
        s.hh = sorted(k for k, v in s.hari.items() if len(v) >= 12)           # hari lengkap (untuk rentang harian)
        s.dH = {k: max(H[i] for i in s.hari[k].values()) for k in s.hh}
        s.dL = {k: min(L[i] for i in s.hari[k].values()) for k in s.hh}
        s.dC = {k: C[s.hari[k][max(s.hari[k])]] for k in s.hh}

    def jalan(s, v):
        if v[0] not in ("PWR", "VCE", "ID", "GAP", "DON"): return super().jalan(v)
        C = s.D[4]; out = []; import bisect
        for dd, h in sorted(s.hari.items()):
            if time.gmtime(dd * 86400).tm_wday >= 5 or 7 not in h: continue
            j = bisect.bisect_left(s.hh, dd); lalu = s.hh[max(0, j - 25):j]           # hari lengkap SEBELUM hari ini
            if len(lalu) < 21: continue
            q = h[7]; c = C[q]; d = 0
            if v[0] == "PWR":
                wd = time.gmtime(dd * 86400).tm_wday; senin = dd - wd
                pk = [k for k in lalu if senin - 7 <= k < senin - 2]
                if len(pk) < 3: continue
                hi, lo = max(s.dH[k] for k in pk), min(s.dL[k] for k in pk)
                d = 1 if c > hi else (-1 if c < lo else 0)
            elif v[0] == "VCE":
                rg = [s.dH[k] - s.dL[k] for k in lalu[-20:]]
                if np.mean(rg[-5:]) / np.mean(rg) >= 0.8: continue
                hi, lo = max(s.dH[k] for k in lalu[-5:]), min(s.dL[k] for k in lalu[-5:])
                d = 1 if c > hi else (-1 if c < lo else 0)
            elif v[0] == "ID":
                y, m_ = lalu[-1], lalu[-2]
                if not (s.dH[y] <= s.dH[m_] and s.dL[y] >= s.dL[m_]): continue
                d = 1 if c > s.dH[m_] else (-1 if c < s.dL[m_] else 0)
            elif v[0] == "GAP":
                ar = np.mean([s.dH[k] - s.dL[k] for k in lalu[-14:]])
                g = (c - s.dC[lalu[-1]]) / ar
                d = 1 if g >= 0.5 else (-1 if g <= -0.5 else 0)
            elif v[0] == "DON":
                hi, lo = max(s.dH[k] for k in lalu[-20:]), min(s.dL[k] for k in lalu[-20:])
                d = 1 if c > hi else (-1 if c < lo else 0)
            if d:
                x = s._trade(q, d, 1.0, None, v[0])
                if x: out.append(x)
        return out


r_bersih = EB.r_bersih

if __name__ == "__main__":
    import xau as B, mesin_v2 as V2
    D, A, F = B.muat(None); M = Modul2(D, A)
    J = B.ke_inti(V2.trades(D, A, F)); jd = {}
    for x in J: jd[int(x["t1"]) // 86400] = jd.get(int(x["t1"]) // 86400, 0) + x["r"]
    PER = (("2005-14", 2005, 2014), ("2015-17", 2015, 2017), ("2018-21", 2018, 2021), ("2022-26", 2022, 2026))
    hasil = {}; md_all = {}
    print(f"{'varian':<18}" + "".join(f"{p:>22}" for p, _, _ in PER) + "   korel v2 18-21  korel PDR")
    for v in SEMUA:
        tr = M.jalan(v); row = {}
        for p, a, b in PER:
            r = [r_bersih(x) for x in tr if a <= time.gmtime(int(x["t1"])).tm_year <= b]
            row[p] = (len(r), round(float(np.mean(r)), 3) if r else None, round(float(np.sum(r)), 1))
        th = {y: round(sum(r_bersih(x) for x in tr if time.gmtime(int(x["t1"])).tm_year == y), 1) for y in range(2005, 2027)}
        md = {}
        for x in tr: md[int(x["t1"]) // 86400] = md.get(int(x["t1"]) // 86400, 0) + r_bersih(x)
        md_all[nama(v)] = md
        ks = [k for k in md if 2018 <= time.gmtime(k * 86400).tm_year <= 2021]
        kor = float(np.corrcoef([md[k] for k in ks], [jd.get(k, 0) for k in ks])[0, 1]) if len(ks) > 20 else None
        hasil[nama(v)] = dict(periode=row, tahun=th, korelasi_v2_2018_21=kor)
    pd = md_all[nama(PDR)]
    for v in SEMUA:
        md = md_all[nama(v)]; ks = sorted(set(md) | set(pd))
        kp = float(np.corrcoef([md.get(k, 0) for k in ks], [pd.get(k, 0) for k in ks])[0, 1])
        row = hasil[nama(v)]["periode"]; th = hasil[nama(v)]["tahun"]
        print(f"{nama(v):<18}" + "".join(f"{n:>6} {m if m is not None else '-':>7} {s_:>+7}" for n, m, s_ in row.values())
              + f"   {hasil[nama(v)]['korelasi_v2_2018_21']:.3f}  {kp:.3f}")
        print(f"{'':<18}tahun 2015-26: " + " ".join(f"{y % 100:02d}:{th[y]:+.1f}" for y in range(2015, 2027)))
        hasil[nama(v)]["korelasi_pdr"] = kp
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    if arg: json.dump(hasil, open(arg[0], "w"), indent=1, default=float)
