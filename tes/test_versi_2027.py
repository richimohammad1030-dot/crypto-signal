"""Uji versi live Januari 2027 (swing_k4.py, gold_t8.py, versi_2027.py): saklar tanggal, kunci, revenge, ukuran, dan pesan."""
import copy, json, os, random, sys, unittest
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); sys.path.insert(0, ".")
import signal_bot as sb, swing_k4 as K, versi_2027 as V, gold_bot as g, gold_t8 as G, gold_templates as gt


def candle(n, seed, h0=100.0, t0=1700000400 // 3600 * 3600, sd=0.006):
    r = random.Random(seed); c = h0; out = []
    for i in range(n):
        o = c; c = o * (1 + r.gauss(0, sd)); out.append([t0 + i * 3600, o, max(o, c) * (1 + abs(r.gauss(0, sd / 2))), min(o, c) * (1 - abs(r.gauss(0, sd / 2))), c])
    return out


class Saklar(unittest.TestCase):
    def test_tanggal(self):
        import datetime as dt
        self.assertEqual(dt.datetime.fromtimestamp(V.MULAI, dt.timezone(dt.timedelta(hours=7))).isoformat(), "2027-01-01T00:00:00+07:00")
        self.assertFalse(V.swing_k4(V.MULAI - 1) or V.xau_t8(V.MULAI - 1))


class Swing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.D = {c: sb.prep(candle(2600, i)) for i, c in enumerate(("BTC", "ETH", "BNB", "XRP"))}

    def jalan(self, buat):
        s = {"coins": {}, "last_ts": 0}; ev = []; e = buat(s, lambda c, t: 0.01, lambda kind, c, **k: ev.append((kind, c, k))); e.run(self.D, 0); return s, ev

    def test_sebelum_mulai_sama_dengan_mesin_lama(self):
        a, ea = self.jalan(sb.Engine); b, eb = self.jalan(lambda *x: K.EngineK4(*x, mulai=10 ** 12))
        self.assertGreater(len(a["hist"]), 5); self.assertEqual(a["hist"], b["hist"]); self.assertEqual(ea, eb)

    def test_kunci_dan_revenge_terjadi(self):
        s, ev = self.jalan(K.EngineK4); why = [k["why"] for kind, _, k in ev if kind == "exit"]
        self.assertIn("untung dikunci", why); json.dumps(s)
        for kind, _, k in ev:
            if kind == "trail": self.assertGreater((k["sl"] - k["old"]) * k["d"], 0)


class Emas(unittest.TestCase):
    CF = json.load(open("riset/xau/eksperimen/kandidat_xau_t8.json"))["2027"]

    def rows(self, seed=5): return [r for r in candle(9000, seed, 3600.0, 1766966400, .002) if (r[0] // 86400 + 3) % 7 < 5]

    def jalan(self, kelas, **kw):
        s = {"last_ts": 0, "replay": True}; ev = []; kelas(s, lambda kind, **k: ev.append((kind, k)), None, **kw).run(self.rows(), 0); return s, ev

    def test_sebelum_mulai_sama_dengan_mesin_lama(self):
        a, ea = self.jalan(g.GoldV2); b, eb = self.jalan(G.GoldT8, mulai=10 ** 12, bibit=None)
        self.assertGreater(len(a["hist"]), 50); self.assertEqual(a["hist"], b["hist"]); self.assertEqual(len(ea), len(eb))

    def test_batas_ukuran_dan_posisi(self):
        s = {"last_ts": 0, "replay": True, "t8": {"cf": G.awal(self.CF)}}; ev = []
        G.GoldT8(s, lambda kind, **k: ev.append((kind, k)), None, 0, None).run(self.rows(), 0); w = [h[8] for h in s["hist"]]; hari = {}
        self.assertGreaterEqual(min(w), 0.0499); self.assertLessEqual(max(w), 2.0001)                # 2,0 x 0,5% = 1,0% modal
        for h in s["hist"]: hari[h[2] // 86400] = hari.get(h[2] // 86400, 0) + 1; self.assertEqual(h[2] // 86400, h[3] // 86400)    # tutup di hari yang sama
        self.assertLessEqual(max(hari.values()), 3)

    def test_tanpa_bibit_ukuran_biasa(self):
        s, _ = self.jalan(G.GoldT8, mulai=0, bibit=None); self.assertTrue(all(h[8] <= 1 for h in s["hist"]))

    def test_pesan_tanpa_nama_strategi(self):
        ev = gt.new_events(); n = gt.make_notifier(ev)
        n("order", pend=dict(mode="ID", d=1, dist=14.0, t=V.MULAI, px=3650.0, w=.6, w8=.6), t=V.MULAI)
        t = gt.signal_bubble(dict(ev, order=ev["order2"]), V.MULAI, .5); self.assertIn("SINYAL TAMBAHAN", t); self.assertIn("0.3% modal", t)
        for kata in ("inside", "T8", "Alligator", "RSI"): self.assertNotIn(kata, t)


if __name__ == "__main__":
    unittest.main()
