"""Uji data halaman Saham: jam bursa, penahan harga melompat, laba 12 bulan, penggabungan laporan, dan keutuhan berkas."""
import re, datetime as dt, json, os, subprocess, sys, tempfile, unittest
from unittest import mock
AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(AKAR, "saham"))
import harga, laporan, rinci, umum, sec
UTC = dt.timezone.utc


class Harga(unittest.TestCase):
    def test_jam_bursa(self):
        t = lambda *a: dt.datetime(*a, tzinfo=UTC)
        self.assertFalse(harga.tutup("id", t(2026, 12, 29, 5)))          # Selasa 12:00 WIB
        self.assertTrue(harga.tutup("id", t(2026, 12, 29, 9, 45)))       # 16:45 WIB
        self.assertFalse(harga.tutup("us", t(2026, 12, 29, 16)))         # 11:00 New York
        self.assertTrue(harga.tutup("us", t(2026, 12, 29, 22, 30)))      # 05:30 WIB
        self.assertTrue(harga.tutup("us", t(2026, 7, 1, 22, 30)))        # musim panas
        self.assertTrue(harga.tutup("id", t(2026, 12, 27, 5)))           # Minggu

    def test_harga_melompat_ditahan(self):
        B = [["IDX:AAAA", "500", "-1", "12/29/2026 16:00:00", "505"], ["IDX:BBBB", "1010", "1", "12/29/2026 16:00:00", "1000"], ["IDX:CCCC", "#N/A", "", "", ""], ["MSFT", "10", "1", "12/29/2026 16:00:00", "9"]]
        tgl, h, tahan = harga.susun_saham(B, {"AAAA": [2500, 0], "BBBB": [1000, 0]}, {"AAAA": 2500, "BBBB": 990}, "id")
        self.assertEqual((tgl, h, tahan), ("2026-12-29", {"BBBB": [1010.0, 1.0]}, ["AAAA"]))
        self.assertEqual(harga.susun_saham(B, {"AAAA": [2500, 0]}, {"AAAA": 500}, "id")[2], [])      # laporan sudah menyesuaikan: dilepas


class Rinci(unittest.TestCase):
    TEKS = ("|Ringkasan laporan keuangan tahunan X (T = triliun)|Pos|2023|2024|2025|2026 |Anlz|Laporan Laba Rugi|Pendapatan|10,0 T|12,0 T|11,0 T|9,0 T|EBITDA|2,0 T|2,4 T|2,2 T|1,0 T|Laba bersih|1,0 T|1,2 T|1,1 T|500 M|"
            "Net Profit Margin (NPM)|10,0%|10,0%|10,0%|5,0%|Earning per Share (EPS)|100,00|120,00|110,00|50,00|Neraca Keuangan|Aset|20,0 T|21,0 T|22.000 T|22,0 T|Modal (Equity)|9,0 T|9,5 T|10,0 T|10,0 T|Utang|3,0 T|-|2,0 T|2,0 T|"
            "Laporan Arus Kas|Operating Cashflow|1,5 T|1,6 T|1,4 T|-|Capital Expenditure (CAPEX)|500 M|600 M|400 M|-|Free Cashflow (FCF)|1,0 T|1,0 T|300 M|-|Dividen per saham (DPS)|40|50|55|-|Penjelasan istilah|"
            "Jadwal dividen|Cum date|Ex date|Pembayaran|Dividen|-|6 Nov 2026|23 Nov 2026|Rp30|Pemegang saham X|Pemegang saham dengan kepemilikan 1% atau lebih|Nama|Jumlah saham|Persentase|PT Induk <b>|6.000|60,00%|Masyarakat Non Warkat|3.500|35,00%|Masyarakat Warkat|500|5,00%|Profil X|"
            "Papan pencatatan|Utama|Tanggal pencatatan|19 Sep 1989|Anak|Nama|Lokasi|Kepemilikan|PT Anak|Tambang|Indonesia|99,90%|Manajemen X|Direksi|Andi|Direktur|Budi|Presiden Direktur|Dewan Komisaris|Citra|Komisaris|Komite Audit|Facebook|")
    D = {"marketCap": 5e12, "prevPrice": 500, "sector": "Industri", "mostRecentQuarter": {"pricePerSales": 45, "netIncomeMargin": 1000}, "summary": {"returnVal": {"1m": 125}, "avgThreeMonthsVolume": 1000}, "earningsPerShare": [{"year": 2026, "quarter": 1, "data": {"eps": 2500}}]}

    def test_baca_indonesia(self):
        r = rinci.id_(self.TEKS, self.D, 2025)
        self.assertEqual((r["th"], r["rev"], r["ni"]), ([2023, 2024, 2025], [10000, 12000, 11000], [1000, 1200, 1100]))
        self.assertEqual(r["aset"], [20000, 21000, None])                                     # 22.000 T = salah satuan
        self.assertEqual((r["fcf"], r["capex"]), ([1000, 1000, None], [500, 600, None]))      # 2025 tidak cocok dengan operasi dikurangi belanja
        self.assertEqual(r["pm"], [["PT Induk b", 60.0], ["Masyarakat", 40.0]]); self.assertEqual(r["di"][0], ["Budi", "Presiden Direktur"])
        self.assertEqual((r["dv"], r["ak"], r["kw"], r["hr"]), ([["6 Nov 2026", "23 Nov 2026", "Rp30"]], [["PT Anak", "Tambang", 99.9]], [["K1 2026", 25]], {"1m": 1.2}))

    def test_satuan_salah_dikosongkan(self):
        r = rinci.id_(self.TEKS, {**self.D, "mostRecentQuarter": {"pricePerSales": 0.4}}, 2025)   # penjualan tersirat 1.000 kali lebih besar
        self.assertFalse(any(v is not None for k in rinci.BARIS_ID for v in r[k])); self.assertEqual(r["eps"], [100, 120, 110])

    def test_pecah_saham(self):
        T = [2020, 2021, 2022, 2023, 2024]; M = [900, 920, 950, 980, 1000]
        p = rinci.pecah(T, [500, 520, 540, 560, 110], [100, 104, 108, 112, 110], M, 100 / 100, 1000)      # pecah 1:5 sesudah 2023, riwayat belum disesuaikan
        self.assertEqual({k: round(v, 2) for k, v in p.items()}, {2020: 5, 2021: 5, 2022: 5, 2023: 5})
        p = rinci.pecah(T, [100, 104, 540, 112, 110], [100, 104, 108, 112, 110], M, 1.0, 1000)              # satu tahun menyimpang sendirian
        self.assertEqual({k: round(v, 2) for k, v in p.items()}, {2022: 5})
        self.assertEqual(rinci.pecah(T, [500, 520, 108, 112, 110], [100, 104, 108, 112, 110], [200, 210, 950, 980, 1000], 1.0, 1000), {})   # modal ikut melonjak: penerbitan saham baru
        self.assertEqual((sec.tahun("2023-01-01"), sec.tahun("2023-01-31"), sec.tahun("2022-12-31")), (2022, 2023, 2022))

    def test_berkas_semua_saham(self):
        L = umum.baca(umum.F_LAPORAN, "SAHAM_LAPORAN")
        for m, folder in (("id", rinci.F_ID), ("us", rinci.F_AS)):
            kode = {r[0] for r in L[m]}; self.assertEqual(kode - {f[:-5] for f in os.listdir(folder)}, set())
            for k in kode:
                t = open(os.path.join(folder, k + ".json"), encoding="utf8").read(); j = json.loads(t); self.assertNotRegex(t, "[<>]|NaN")
                for n in ("rev", "ni", "aset", "modal", "utang", "ocf", "capex", "fcf", "eps", "dps"): self.assertEqual(len(j[n]), len(j["th"]), k)


class Laporan(unittest.TestCase):
    def test_laba_12_bulan(self):
        Q = {(2025, 1): 10, (2025, 2): 10, (2025, 3): 10, (2026, 1): 12, (2026, 2): 12, (2026, 3): 12}
        self.assertEqual(laporan.laba_12_bulan(Q, 36, {2025: 45}), 51)    # kuartal IV 2025 = 45 - 30
        Q[(2025, 4)] = 15; self.assertEqual(laporan.laba_12_bulan(Q, 51, {2025: 45}), 51)
        with self.assertRaises(ValueError): laporan.laba_12_bulan({(2026, 3): 1}, 1, {})

    def test_tumbuh(self):
        self.assertAlmostEqual(laporan.tumbuh(20, 100, 10, 20, .06), .06)
        self.assertAlmostEqual(laporan.tumbuh(10, 100, 9, 10, .06), .01)
        self.assertEqual(laporan.tumbuh(-5, 100, 0, 10, .06), 0)

    def test_gabung_menolak_data_rusak(self):
        L = [[f"K{i}", "", "", 100, 0, 10, 50] + [0] * 10 + ["September 2026"] for i in range(20)]
        self.assertTrue(laporan.gabung(L, L[:5], "us")[2])                 # terlalu sedikit terbaca
        B = [r[:5] + [30] + r[6:] for r in L]; self.assertTrue(laporan.gabung(L, B, "us")[2])   # laba melompat tanpa laporan baru
        with mock.patch.object(laporan, "AS", {r[0]: {} for r in L}): self.assertEqual(len(laporan.gabung(L, L[:18], "us")[0]), 20)   # gagal terbaca: baris lama dipakai
        with mock.patch.object(laporan, "AS", {r[0]: {} for r in L[:19]}): self.assertEqual(len(laporan.gabung(L, L[:18], "us")[0]), 19)   # dikeluarkan dari daftar: ikut hilang

    def test_pembulatan_bukan_laporan_baru(self):
        o = ["AAAA", "", "", 0, 100, 10, 50.0, 2, .0300] + [0] * 9 + ["September 2026", 0]; o[15] = 200.0
        r = o[:6] + [50.6, 2, .0304] + o[9:]; r[4] = 105; g, lap, _ = laporan.gabung([o], [r], "id")
        self.assertEqual((laporan.intisari(g, "id") == laporan.intisari([o], "id"), lap), (True, []))
        self.assertEqual(g[0][15], 210.0)        # harga naik 5%, jumlah saham tetap
        r = o[:5] + [12, 53.0, 2, .0400] + o[9:18] + ["Desember 2026", 0]; g, lap, _ = laporan.gabung([o], [r], "id")
        self.assertEqual((g[0][5], g[0][8], lap), (12, .0400, ["AAAA"]))

    def test_satuan_salah_dikosongkan(self):
        T = lambda kali: "|Pendapatan|%s T|%s T|Laba bersih|%s T|%s T|Earning per Share (EPS)|90|100|Aset|%s T|%s T|Utang|2,0 T|3,0 T|Operating Cashflow|1,0 T|2,0 T|Capital Expenditure (CAPEX)|0,5 T|0,5 T|Free Cashflow (FCF)|0,5 T|1,5 T|EBITDA|1,5 T|2,0 T|" % tuple(str(x * kali) for x in (9, 10, 0.9, 1.0, 18, 19)).__class__(str(x * kali).replace(".", ",") for x in (9, 10, 0.9, 1.0, 18, 19))
        kol = [("2024", ""), ("2025", "")]; q = {"pricePerSales": 1.0, "grossProfitMargin": 30}; saham = (10e12, 1000)
        F, tb = laporan.tambahan_id(T(1), kol, 2, q, False, 2025, saham)
        self.assertEqual(tb, [round(.3 * 10 / 19, 4), 2.0, 3.0, 1.5]); self.assertEqual(F[5], None); self.assertEqual(F[0], 1)
        self.assertEqual(laporan.tambahan_id(T(1000), kol, 2, q, False, 2025, saham), (None, [None] * 4))   # juta terbaca miliar
        self.assertEqual(laporan.tambahan_id(T(1), kol, 2, q, True, 2025, saham), (None, None))             # lembaga keuangan

    def test_nama_dibersihkan(self):
        self.assertNotIn("<", umum.bersih("<img src=x onerror=1> PT A & B"))


class Berkas(unittest.TestCase):
    def test_utuh(self):
        h, l = umum.baca(umum.F_HARGA, ""), umum.baca(umum.F_LAPORAN, "")
        for m, n in (("id", 22), ("us", 22)):
            self.assertGreaterEqual(len(l[m]), 500); self.assertTrue(all(len(r) == n for r in l[m]))
            self.assertGreaterEqual(len([r for r in l[m] if r[0] in h[m]["h"]]), .9 * len(l[m]))
        self.assertGreaterEqual(len(h["pasar"]), 6)

    def test_halaman_memuat_datanya(self):
        t = open(os.path.join(AKAR, "web/saham.html"), encoding="utf8").read()
        for f in ("data/saham-laporan.js", "data/saham-harga.js", "situs.js", "situs.css"): self.assertIn(f, t)

    def test_kode_inti_dimuat_dan_aplikasi_ringan(self):
        a = lambda f: open(os.path.join(AKAR, "web", f), encoding="utf8").read()
        for f in ("saham-inti.js", "saham.js", "saham.css"): self.assertIn(f, a("saham.html"))
        self.assertIn("mtp-app-VERSI", a("app/sw.js"))                     # diisi saat situs dibangun; bila hilang, versi baru aplikasi tidak terpasang
        self.assertNotIn("saham.js", a("app/index.html"))                  # bagian saham dimuat hanya bila dibuka
        for f in ("data/saham-laporan.js", "fonts.googleapis"): self.assertNotIn(f, a("app/index.html"))

    def test_daftar_amerika(self):
        L = json.load(open(os.path.join(AKAR, "saham/daftar_as.json"), encoding="utf8")); L = L.get("saham", L) if isinstance(L, dict) else L
        k = [x["k"] for x in L]; self.assertEqual(len(k), len(set(k))); self.assertEqual(len(k), 1000)

    def test_kalender_tetap(self):
        k = json.load(open(os.path.join(AKAR, "saham/kalender.json"), encoding="utf8")); T = dt.date.fromisoformat
        libur = {T(x[0]) for x in k["libur_id"]}; d, n = dt.date(2027, 1, 1), 0
        while d.year == 2027: n += d.weekday() < 5 and d not in libur; d += dt.timedelta(1)
        self.assertEqual(n, 241)                                            # jumlah hari bursa 2027 menurut pengumuman BEI
        self.assertEqual([len(k[x]) for x in ("fomc", "cpi", "nfp", "pce", "rdg")], [7, 12, 12, 12, 12])
        for x in ("fomc", "cpi", "nfp", "pce", "rdg"): self.assertTrue(all(T(y).weekday() < 5 for y in k[x]) and k[x] == sorted(k[x]))
        self.assertFalse({T(x) for x in k["rdg"]} & libur)

    def test_kalender_forex_kripto(self):
        k = json.load(open(os.path.join(AKAR, "saham/kalender.json"), encoding="utf8")); T = dt.date.fromisoformat
        self.assertEqual({x: len(v) for x, v in k["bank"].items()}, dict(ecb=8, boe=8, boj=8, rba=8, boc=8, rbnz=8, snb=4))
        for v in [*k["bank"].values(), *k["data"].values()]: self.assertTrue(all(T(y).weekday() < 5 and T(y).year == 2027 for y in v) and v == sorted(set(v)))
        for x, h in dict(ecb=3, boe=3, rba=1, boc=2, rbnz=2, snb=3).items(): self.assertEqual({T(y).weekday() for y in k["bank"][x]}, {h}, x)   # hari tetap tiap bank sentral
        d = tempfile.mkdtemp(); subprocess.run(["cp", "-r", *[os.path.join(AKAR, x) for x in ("web", "alat", "saham")], d], check=True); S = os.path.join(d, "web")
        for x in ("bahan_model.js", "bangun_web.js"): subprocess.run(["node", os.path.join(d, "alat", x), S], check=True, capture_output=True)
        j = json.load(open(os.path.join(S, "data/kalender.json"), encoding="utf8")); hp = json.load(open(os.path.join(S, "data/hp-kalender.json"), encoding="utf8"))["a"]
        cari = lambda t, mu, sub: [x[6] for x in j["a"] if x[0] == t and mu in x[8:9] and sub in x[9:10]] if T(t) >= dt.date.today() else None
        for t, mu, sub, jam in (("2027-03-18", "EUR", "bunga", "20:15"), ("2027-04-29", "EUR", "bunga", "19:15"), ("2027-02-09", "AUD", "bunga", "10:30"), ("2027-06-22", "AUD", "bunga", "11:30"), ("2027-06-16", "NZD", "bunga", "09:00"), ("2027-12-16", "CHF", "bunga", "15:30"), ("2027-03-18", "USD", "bunga", "01:00"), ("2027-07-16", "x", "x", None)):
            a = cari(t, mu, sub)
            if a is not None and jam: self.assertEqual(a, [jam], (t, mu))   # jam WIB, termasuk jam musim panas tiap negara
        for x in j["a"]: self.assertTrue(x[7] and set(x[7]) <= set("sfk"), x); self.assertNotIn("..", x[4])
        opsi = [x for x in j["a"] if x[1] == "opsi"]; self.assertTrue(all(T(x[0]).weekday() == 4 and x[6] == "15:00" and (T(x[0]) + dt.timedelta(7)).month != T(x[0]).month for x in opsi))
        self.assertEqual(hp, sorted(hp, key=lambda x: x[0] + x[1])); self.assertEqual(len(hp), len(j["a"]) + len(j["lapor"]))

    def test_kalender_ekonomi(self):
        sys.path.insert(0, os.path.join(AKAR, "alat")); import kalender_ekonomi as ke
        j = json.load(open(os.path.join(AKAR, "web/data/hp-ekonomi.json"), encoding="utf8")); self.assertGreater(len(j["a"]), 800)
        self.assertEqual(j["a"], sorted(j["a"], key=lambda x: x[0])); self.assertTrue({x[2] for x in j["a"]} <= {"USD", "EUR", "GBP", "JPY", "AUD", "CAD", "NZD", "CHF"}); self.assertTrue({x[3] for x in j["a"]} <= {0, 1, 2, 3})
        for k, v in j["j"].items(): self.assertIn(v[2], (-1, 0, 1)); self.assertLess(v[3], len(j["k"])); self.assertFalse(re.search(r"Speech|Index|Rate |Change| m/m| y/y", v[0]), v[0])   # nama harus sudah Indonesia
        arah = lambda cc, n: ke.arti(cc, n)[2]
        for cc, n, a in (("US", "Nonfarm Payrolls", 1), ("US", "Unemployment Rate", -1), ("US", "Initial Jobless Claims", -1), ("DE", "Unemployment Change", -1), ("GB", "Claimant Count Change", -1), ("US", "CPI y/y", 1), ("EU", "ECB Deposit Facility Rate Decision", 1), ("US", "EIA Crude Oil Stocks Change", 0), ("JP", "Imports y/y", 0)): self.assertEqual(arah(cc, n), a, n)
        self.assertIsNone(ke.arti("US", "10-Year Note Auction")); self.assertIsNone(ke.arti("GB", "BoE MPC Vote Hike"))
        for cc, n, d in (("US", "Core CPI y/y", 3), ("AU", "Employment Change", 3), ("US", "EIA Crude Oil Stocks Change", 2), ("EU", "Consumer Price Expectations", 1)): self.assertEqual(ke.dampak(cc, n, "high" if d != 3 else "medium"), d, n)
        js = subprocess.run(["node", "--input-type=module", "-e", f"import {{ kode }} from '{AKAR}/functions/api/rilis.js'; console.log(kode('US','Nonfarm Payrolls'), kode('GB','GDP MoM'))"], capture_output=True, text=True, check=True).stdout.split()
        self.assertEqual(js, [ke.kode("US", "Nonfarm Payrolls"), ke.kode("GB", "GDP MoM")])                # kode harus sama di Python dan di server situs

    def test_pantauan_bersama_aplikasi(self):
        a = lambda f: open(os.path.join(AKAR, "web", f), encoding="utf8").read()
        for f in ("situs.js", "app/saham.js"): self.assertIn('ambil("pantau", [])', a(f))   # kunci simpanan harus sama supaya daftarnya tersambung
        for f in ("404.html", "privasi.html", "kalender.html", "ikon.svg"): self.assertTrue(a(f))



class Asisten(unittest.TestCase):
    """Pertanyaan istilah harus selalu terjawab (31 Des 2026: "modal bersih itu apa" pernah ditolak)."""
    def test_kamus(self):
        import json, pathlib, subprocess
        akar = pathlib.Path(__file__).resolve().parent.parent
        T = ["modal bersih itu apa", "Apa arti PER, PBV, dan ROE?", "rsi itu apa", "apa itu right issue", "jelaskan fundamental ELTY", "apakah ELTY bagus"]
        o = json.loads(subprocess.run(["node", "-e", f"globalThis.window=globalThis;require('{akar}/web/kamus.js');console.log(JSON.stringify([{json.dumps(T)}.map(t=>KAMUS.cari(t).map(x=>x.n)),KAMUS.sebut('dividen per tahun berapa').map(x=>x.n)]))"], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(o, [[["Modal bersih"], ["PER", "PBV", "ROE"], ["RSI"], ["Right issue"], [], []], ["Dividen"]])

    def test_aturan_tidak_menolak_istilah(self):
        import pathlib
        a = (pathlib.Path(__file__).resolve().parent.parent / "functions/api/tanya.js").read_text()
        self.assertIn("modal bersih itu apa", a); self.assertNotIn("Hanya bahas saham", a)


class Kalimat(unittest.TestCase):
    """Kalimat dan angka untuk semua saham harus masuk akal, apa pun datanya."""
    def test_semua_saham(self):
        import pathlib, subprocess
        akar = pathlib.Path(__file__).resolve().parent.parent
        js = r"""const fs=require('fs');globalThis.window=globalThis;for(const f of['data/saham-laporan.js','data/saham-harga.js','saham-inti.js'])(0,eval)(fs.readFileSync(A+'/web/'+f,'utf8'));
const{D,M,KM,kuat,risiko,ringkas,GK,roe,rpk}=MESIN_SAHAM(SAHAM_HARGA,SAHAM_LAPORAN),B=[],P=/(Rp|\$|[\s(])-\d|Rp−|\$−|NaN|undefined|Infinity|\bnull\b|\s,|,,|\.\.|\b[1-9]\d{2,}% di bawah|−0(,0+)?%/;
for(const s of D){const T=[...kuat(s),...risiko(s),...GK(s).map(String),...(s.o?ringkas(s,kuat(s),risiko(s)):[]),...KM.flatMap(k=>{const o=M[k].x(s);return[String(o.a),String(o.b)]})];for(const t of T)if(P.test(t))B.push(s.k+': '+t);
 if(s.e<0&&M.wajar.x(s).v!==null)B.push(s.k+': rugi tetapi punya nilai wajar');if(M.wajar.x(s).v===1&&roe(s)>60)B.push(s.k+': lolos dengan ROE '+roe(s));if(new Set(risiko(s)).size!==risiko(s).length)B.push(s.k+': risiko ganda')}
if(rpk(-.5,{})!=='−Rp0,5'||rpk(-.01,{})!=='Rp0,0')B.push('tanda minus '+rpk(-.5,{})+' '+rpk(-.01,{}));console.log(B.slice(0,12).join('\n'))"""
        o = subprocess.run(["node", "-e", f"const A='{akar}';" + js], capture_output=True, text=True, check=True).stdout.strip()
        self.assertEqual(o, "")

class Model20(unittest.TestCase):
    """Dua puluh model: susunan, sumber, dan bahan hitungannya."""
    @classmethod
    def setUpClass(c):
        c.d = tempfile.mkdtemp(); subprocess.run(["cp", "-r", os.path.join(AKAR, "web", "data"), c.d], check=True)
        subprocess.run(["node", os.path.join(AKAR, "alat", "bahan_model.js"), c.d], check=True, capture_output=True)
        kode = """const fs=require('fs');globalThis.window=globalThis;for(const f of [%r+'/data/saham-laporan.js',%r+'/data/saham-harga.js',%r+'/data/saham-model.js',%r+'/web/saham-inti.js'])(0,eval)(fs.readFileSync(f,'utf8'));
const Q=MESIN_SAHAM(SAHAM_HARGA,SAHAM_LAPORAN),{D,M,KM,KEL,USK,kata}=Q,h={};for(const k of KM)for(const u of [0,1]){const A=D.filter(s=>!!s.us===!!u).map(s=>M[k].x(s));h[k+u]=[1,0,-1,null].map(v=>A.filter(o=>o.v===v).length).concat(A.filter(o=>o.v!==null&&(/NaN|undefined|Infinity/.test(o.a+o.b+kata(k,o)))).length)}
console.log(JSON.stringify({km:KM,kel:KEL.flatMap(x=>x[1]),usk:[...USK],h,l:Object.fromEntries(KM.map(k=>[k,[M[k].k.length,M[k].c.length,M[k].l]]))}))""" % (c.d, c.d, c.d, AKAR)
        c.o = json.loads(subprocess.run(["node", "-e", kode], capture_output=True, text=True, check=True).stdout)

    def test_susunan_dan_sumber(self):
        o = self.o; self.assertEqual(len(o["km"]), 20); self.assertEqual(sorted(o["km"]), sorted(o["kel"]))
        for k, (a, b, l) in o["l"].items():
            self.assertGreaterEqual(min(a, b), 2, k); self.assertGreaterEqual(len(l), 1, k)
            for x in l: self.assertRegex(x[3], r"^https?://", k)

    def test_hasil_wajar(self):
        for k in self.o["km"]:
            for u in "01":
                lolos, tengah, tidak, kosong, rusak = self.o["h"][k + u]; self.assertEqual(rusak, 0, k)
                if u == "0" and k in self.o["usk"]: self.assertEqual(lolos + tengah + tidak, 0, k)
                else: self.assertGreater(lolos + tengah + tidak, 150, k); self.assertGreater(lolos, 0, k)

    def test_hitungan_bahan(self):
        kw = [["2024-03-31", 10, 100], ["2024-06-30", 11, 100], ["2024-09-30", 12, 100], ["2024-12-31", 13, 100], ["2025-03-31", 11, 110], ["2025-06-30", 13, 110], ["2025-09-30", 13, 110], ["2025-12-31", 15, 110], ["2026-03-31", 21, 120]]
        j = dict(th=[2024, 2025], rev=[400, 440], ni=[46, 52], ocf=[50, 72], aset=[500, 600], al=[200, 210], kl=[100, 110], rl=[90, 120], op=[60, 70], liab=[300, 300], divb=[None, 20], beli=[None, 30], kw=kw)
        kode = "console.log(JSON.stringify(require(%r).hitung({us:1,bank:0,sek:'Industri',mc:1000,d:1,lb:10},%s)))" % (os.path.join(AKAR, "alat", "bahan_model.js"), json.dumps(j))
        a = json.loads(subprocess.run(["node", "-e", kode], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(a[0], 450); self.assertAlmostEqual(a[1], -20 / 600, 4); self.assertAlmostEqual(a[2], .2, 4); self.assertAlmostEqual(a[3], round(10 / .57735, 1), 1)
        self.assertAlmostEqual(a[4], (1.2 * 100 + 1.4 * 120 + 3.3 * 70 + 440) / 600, 3); self.assertEqual(a[5:], [300, 50])


class Satuan(unittest.TestCase):
    """Angka yang satuannya salah di sumber dikosongkan; rugi besar yang nyata tetap ada."""
    def test_laba(self):
        f = rinci.laba_wajar
        self.assertEqual(f([7.5, 11, 107010, 13.8, 21.7, 39], 2840), [7.5, 11, None, 13.8, 21.7, 39])
        self.assertEqual(f([-97962, 13560, 6216, 115408, 9.6], 77), [None] * 4 + [9.6])
        self.assertEqual(f([.01, .05, .1, .16, 241.4], 2280), [None] * 4 + [241.4])
        for tetap in ([30.75, 21.4, -45.56, -136.4, -32.86, 1.1, 410.3, 6.62], [-5.26, -139.32, 29.26, -49.97, -998.26, None, 33.36, 7.57], [20.9, 19.6, 28, -.87, -335.9, 20.1]): self.assertEqual(f(tetap, 44), tetap)

    def test_data_tersimpan(self):
        T = umum.baca(umum.F_LAPORAN, "SAHAM_LAPORAN")
        for m, ip in (("id", 4), ("us", 3)):
            for r in T[m]:
                for v in r[10]: self.assertFalse(v and abs(v) > 100 * r[ip], (r[0], v))


if __name__ == "__main__":
    unittest.main()
