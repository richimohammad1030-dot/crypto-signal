"""Uji data halaman Saham: jam bursa, penahan harga melompat, laba 12 bulan, penggabungan laporan, dan keutuhan berkas."""
import datetime as dt, os, sys, unittest
AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(AKAR, "saham"))
import harga, laporan, umum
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
        self.assertEqual(laporan.gabung(L, L[:18], "us")[0].__len__(), 20)

    def test_pembulatan_bukan_laporan_baru(self):
        o = ["AAAA", "", "", 0, 100, 10, 50.0, 2, .0300] + [0] * 9 + ["September 2026", 0]; o[15] = 200.0
        r = o[:6] + [50.6, 2, .0304] + o[9:]; r[4] = 105; g, lap, _ = laporan.gabung([o], [r], "id")
        self.assertEqual((laporan.intisari(g, "id") == laporan.intisari([o], "id"), lap), (True, []))
        self.assertEqual(g[0][15], 210.0)        # harga naik 5%, jumlah saham tetap
        r = o[:5] + [12, 53.0, 2, .0400] + o[9:18] + ["Desember 2026", 0]; g, lap, _ = laporan.gabung([o], [r], "id")
        self.assertEqual((g[0][5], g[0][8], lap), (12, .0400, ["AAAA"]))

    def test_nama_dibersihkan(self):
        self.assertNotIn("<", umum.bersih("<img src=x onerror=1> PT A & B"))


class Berkas(unittest.TestCase):
    def test_utuh(self):
        h, l = umum.baca(umum.F_HARGA, ""), umum.baca(umum.F_LAPORAN, "")
        for m, n in (("id", 20), ("us", 20)):
            self.assertGreaterEqual(len(l[m]), 75); self.assertTrue(all(len(r) == n for r in l[m]))
            self.assertGreaterEqual(len([r for r in l[m] if r[0] in h[m]["h"]]), .9 * len(l[m]))
        self.assertGreaterEqual(len(h["pasar"]), 6)

    def test_halaman_memuat_datanya(self):
        t = open(os.path.join(AKAR, "web/saham.html"), encoding="utf8").read()
        for f in ("data/saham-laporan.js", "data/saham-harga.js", "situs.js", "situs.css"): self.assertIn(f, t)


if __name__ == "__main__":
    unittest.main()
