"""Uji asap mesin: tanpa jaringan, tanpa Telegram, tanpa mengubah berkas. Jalankan: python -m unittest discover -s tes"""
import datetime as dt
import glob
import importlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [AKAR, os.path.join(AKAR, "alat"), os.path.join(AKAR, "forex_major")]
os.chdir(AKAR)
WIB = dt.timezone(dt.timedelta(hours=7))


class Impor(unittest.TestCase):
    def test_semua_bot_bisa_dimuat(self):
        for m in ("signal_bot", "gold_bot", "fx_bot", "fx_pantau", "intraday_bot", "commands", "cadangan", "jurnal", "kesehatan", "libur", "web",
                  "templates", "gold_templates", "fx_templates", "penjadwal"):
            with self.subTest(m): importlib.import_module(m)

    def test_kode_riset_yang_dijalankan_agen_bisa_dikompilasi(self):
        for f in glob.glob("riset/*.py") + glob.glob("riset/*/*.py") + glob.glob("forex_major/*.py") + glob.glob("alat/*.py"):
            with self.subTest(f): compile(open(f, encoding="utf-8").read(), f, "exec")


class Berkas(unittest.TestCase):
    def test_catatan_json_utuh(self):
        for f in ["state.json", "gold_state.json", "fx_state.json", "intraday_state.json", "baseline.json", "gold_v2.json", "fx_cache.json", "gold_cache.json", "gold_jam.json"] \
                + glob.glob("jurnal/*.json") + glob.glob("riset/*/status.json") + glob.glob("riset/*.json"):
            with self.subTest(f): json.load(open(f, encoding="utf-8"))

    def test_ambang_xau_ada_untuk_tahun_ini_dan_depan(self):
        t = json.load(open("gold_v2.json"))["tabel"]; y = dt.datetime.now(WIB).year
        self.assertIn(str(y), t)
        if dt.datetime.now(WIB).month == 12: self.assertIn(str(y + 1), t)

    def test_berkas_yang_dipanggil_workflow_ada(self):
        import re
        for f in glob.glob(".github/workflows/*.yml"):
            for m in re.findall(r"(?:python3?(?: -u)?|bash) ((?:[\w-]+/)*[\w-]+\.(?:py|sh))", open(f).read()):
                with self.subTest(f"{f}: {m}"): self.assertTrue(os.path.exists(m))


class Rencana(unittest.TestCase):
    """Rencana 2027: id unik, induk ada, bulan/kuartal/semester menutup setahun penuh tanpa celah."""
    def test_rencana_utuh(self):
        P = json.load(open("riset/rencana_2027.json", encoding="utf-8"))["periode"]; ids = [x["id"] for p in P for x in p["target"] + p["cara"]]
        self.assertEqual(len(ids), len(set(ids))); ada = {p["id"] for p in P}
        for p in P: self.assertTrue(p["induk"] is None or p["induk"] in ada)
        for j, n in (("semester", 2), ("kuartal", 4), ("bulan", 12)):
            q = [p for p in P if p["jenis"] == j]; self.assertEqual(len(q), n); self.assertEqual((q[0]["mulai"], q[-1]["selesai"]), ("2027-01-01", "2027-12-31"))
            for a, b in zip(q, q[1:]): self.assertEqual(dt.date.fromisoformat(a["selesai"]) + dt.timedelta(days=1), dt.date.fromisoformat(b["mulai"]))


class Penjadwal(unittest.TestCase):
    def setUp(self):
        import penjadwal as p
        self.p = p; self.T = lambda _: True
        self.r = lambda t, h="success", s="completed": dict(t=t, status=s, hasil=h)
        self.D = lambda d, h, m, b=12, y=2026: dt.datetime(y, b, d, h, m, tzinfo=WIB)

    def test_jadwal_sekali_per_slot(self):
        p, r, D, T = self.p, self.r, self.D, self.T
        self.assertTrue(p.perlu_jadwal(D(22, 23, 46), 23, 40, T, 5, [r(D(22, 3, 0))]))
        self.assertFalse(p.perlu_jadwal(D(22, 23, 46), 23, 40, T, 5, [r(D(22, 23, 41), None, "queued")]))
        self.assertTrue(p.perlu_jadwal(D(23, 0, 46), 23, 40, T, 5, [r(D(22, 23, 41), "failure")]))
        self.assertFalse(p.perlu_jadwal(D(23, 7, 0), 23, 40, T, 5, []))
        self.assertTrue(p.perlu_jadwal(D(1, 8, 1, 1, 2027), 8, 0, lambda d: d.day == 1, 12, []))

    def test_penjaga_menyalakan_ulang_dengan_batas(self):
        p, r, D = self.p, self.r, self.D
        self.assertTrue(p.perlu_jaga(D(22, 23, 16), 150, [r(D(22, 23, 7), "failure")]))
        self.assertIsNone(p.perlu_jaga(D(22, 23, 16), 150, [r(D(22, 23, 8), None, "in_progress"), r(D(22, 23, 7), "failure")]))
        self.assertIsNone(p.perlu_jaga(D(22, 23, 16), 150, [r(D(22, 23, x), "failure") for x in (10, 8, 7)]))
        self.assertTrue(p.perlu_jaga(D(22, 23, 45), 150, [r(D(22, 21, 7))]))

    def test_run_kena_batas_waktu_dihitung_gagal(self):
        p, r, D = self.p, self.r, self.D
        self.assertTrue(p.perlu_jaga(D(25, 23, 16), 150, [r(D(25, 23, 5), "cancelled"), r(D(25, 22, 57))]))
        self.assertIsNone(p.perlu_jaga(D(25, 23, 16), 150, [r(D(25, 23, 8)), r(D(25, 23, 5), "cancelled")]))
        self.assertIsNone(p.perlu_jaga(D(25, 23, 16), 150, [r(D(25, 23, x), "cancelled") for x in (10, 8, 7)]))

    def test_dashboard_segar(self):
        p, r, D = self.p, self.r, self.D
        self.assertTrue(p.perlu_segar(D(25, 10, 31), 28, [r(D(25, 10, 1))]))
        self.assertIsNone(p.perlu_segar(D(25, 10, 16), 28, [r(D(25, 10, 1))]))
        self.assertIsNone(p.perlu_segar(D(25, 10, 31), 28, [r(D(25, 10, 1), None, "in_progress")]))


class UnduhXau(unittest.TestCase):
    """Unduhan Dukascopy XAU (26 Des 2026): hasil benar, jam tersimpan tidak diunduh ulang, batas waktu ditaati, tanpa lubang."""
    def setUp(self):
        import calendar, lzma, struct, gold_bot as g
        self.g = g; self.asli = (g._duka_get, g.JAM_FILE, g._BATAS, g.time)
        self.dir = tempfile.TemporaryDirectory(); g.JAM_FILE = os.path.join(self.dir.name, "jam.json")
        self.utc = lambda *a: calendar.timegm(a + (0, 0))
        self.minta = []; self.rusak = set()
        def isi(url, *a, **k):
            y, b, d, f = url.split("/")[-4:]; self.minta.append(f"{d}/{f[:3]}")
            if f"{d}/{f[:3]}" in self.rusak: return None
            if f.startswith("BID"): return b""
            h = int(f[:2]); n = 1000 * (3000 + int(d) + h)
            return lzma.compress(b"".join(struct.pack(">3i2f", i, n + 100 + x, n + x, 1.0, 1.0) for i, x in enumerate((0, 500, -500, 200))))
        g._duka_get = isi

    def tearDown(self):
        self.g._duka_get, self.g.JAM_FILE, self.g._BATAS, self.g.time = self.asli; self.dir.cleanup()

    def jalan(self, now, sejak, hidup=True):
        import types, time as T
        self.g.time = types.SimpleNamespace(**{**vars(T), "time": lambda: now}); self.g._BATAS = now + 240 if hidup else None; self.minta.clear()
        return self.g.fetch_dukascopy(sejak)

    def test_jam_tersimpan_dan_nilai(self):
        U = self.utc; sejak = U(2026, 12, 22, 23)
        a = self.jalan(U(2026, 12, 23, 10) + 300, sejak); self.assertEqual([r[0] for r in a], [U(2026, 12, 23, h) for h in range(10)])
        self.assertEqual(a[5][1:], [3028.0, 3028.5, 3027.5, 3028.2]); self.assertEqual(len(self.minta), 10)
        b = self.jalan(U(2026, 12, 23, 12) + 300, sejak); self.assertEqual(b[:10], a); self.assertEqual(sorted(self.minta), ["23/09h", "23/10h", "23/11h"])

    def test_riset_berhenti_di_kegagalan_pertama(self):
        U = self.utc; self.rusak = {"23/04h"}
        self.assertEqual(len(self.jalan(U(2026, 12, 23, 10) + 300, U(2026, 12, 22, 23), hidup=False)), 4); self.assertFalse(os.path.exists(self.g.JAM_FILE))

    def test_riset_jam_awal_yang_lambat_tetap_dipakai(self):
        import time as T
        U = self.utc; self.rusak = {"23/04h"}; asal = self.g._duka_get                       # jam 03 selesai jauh sesudah jam 04 gagal, jam 02 baru mulai sesudahnya
        def lambat(url, *a, **k):
            if url.endswith(("/00h_ticks.bi5", "/01h_ticks.bi5", "/03h_ticks.bi5")): T.sleep(.1)
            return asal(url, *a, **k)
        self.g._duka_get = lambat
        self.assertEqual([r[0] for r in self.jalan(U(2026, 12, 23, 10) + 300, U(2026, 12, 22, 23), hidup=False)], [U(2026, 12, 23, h) for h in range(4)])

    def test_bot_jam_gagal_diisi_cadangan_atau_dipotong(self):
        import types, time as T
        U = self.utc; g = self.g; now = U(2026, 12, 23, 10) + 300; self.rusak = {"23/04h"}
        g.time = types.SimpleNamespace(**{**vars(T), "time": lambda: now})
        dasar = [[k, 3000.0, 3001.0, 2999.0, 3000.5] for k in range(U(2026, 12, 1, 0), U(2026, 12, 23, 0), 3600) if g._pasar_buka(k)]
        lama = g.isi_lubang, g.isi_cadangan
        try:
            g.isi_lubang = lambda *a, **k: (dasar, [], [])
            g.isi_cadangan = lambda rows, now: (sorted(rows + [[U(2026, 12, 23, 4), 3027.0, 3028.0, 3026.0, 3027.5]]), {"uji": 1})
            rows, info = g.fetch_xau(now); D = {r[0]: r for r in rows}
            self.assertEqual(sum(k >= U(2026, 12, 23, 0) for k in D), 10); self.assertEqual(D[U(2026, 12, 23, 4)][4], round(3027.5 + g.EXNESS_OFF, 3))
            self.assertEqual(D[U(2026, 12, 23, 9)][4], round(3032.2 + g.EXNESS_OFF, 3)); self.assertIsNone(g._BATAS)
            g.isi_cadangan = lambda rows, now: (rows, {})
            self.assertEqual(g.fetch_xau(now)[0][-1][0], U(2026, 12, 23, 3))
            self.rusak = set(); self.minta.clear()
            self.assertEqual(g.fetch_xau(now)[0][-1][0], U(2026, 12, 23, 9)); self.assertEqual(sorted(self.minta), ["23/04h", "23/09h"])
        finally: g.isi_lubang, g.isi_cadangan = lama

    def test_libur_tidak_diunduh(self):
        U = self.utc; self.jalan(U(2026, 12, 25, 16) + 300, U(2026, 12, 24, 18)); self.assertFalse([m for m in self.minta if m.startswith("25/")])

    def test_senin_setelah_natal(self):
        U = self.utc; a = self.jalan(U(2026, 12, 28, 0) + 300, U(2026, 12, 24, 18))
        self.assertEqual([r[0] for r in a], [U(2026, 12, 27, 23)]); self.assertEqual(self.minta, ["27/23h"])

    def test_batas_waktu_ditaati(self):
        import http.server, threading, time as T
        g = self.g; g._duka_get, g.time = self.asli[0], self.asli[3]
        class Lambat(http.server.BaseHTTPRequestHandler):
            def do_GET(s):
                if s.path == "/503": s.send_response(503); s.end_headers(); return
                s.send_response(200); s.send_header("Content-Length", "1000"); s.end_headers()
                try:
                    for _ in range(1000): s.wfile.write(b"x"); s.wfile.flush(); T.sleep(0.2)
                except OSError: pass
            def log_message(s, *a): pass
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Lambat); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            for jalur in ("503", "menetes"):
                t = T.time(); g._BATAS = t + 3; self.assertIsNone(g._duka_get(f"http://127.0.0.1:{srv.server_port}/{jalur}")); self.assertLess(T.time() - t, 5)
        finally: srv.shutdown(); srv.server_close()


class Pengawas(unittest.TestCase):
    def test_libur_bukan_bot_berhenti(self):
        kode = "import sys,calendar as c; sys.argv=['x','.','/tmp/tidak-ada']; sys.path.insert(0,'riset'); import pengawas as p; u=lambda *a:c.timegm(a+(0,0)); " \
               "assert p.candle_terakhir('xau',u(2026,12,25,17))==u(2026,12,24,15); assert p.candle_terakhir('fx',u(2027,1,1,17))==u(2026,12,31,15); " \
               "assert p.candle_terakhir('xau',u(2026,12,28,17))==u(2026,12,28,15); assert not p.hari_bursa(u(2026,12,25,0)//86400,'fx')"
        h = subprocess.run([sys.executable, "-c", kode], capture_output=True, text=True); self.assertEqual(h.returncode, 0, h.stderr)


class Simpan(unittest.TestCase):
    """alat/simpan.sh: run lama yang bentrok tidak boleh gagal atau menghapus pekerjaan run lain."""
    def test_bentrok(self):
        with tempfile.TemporaryDirectory() as T:
            def sh(c, d): return subprocess.run(["bash", "-c", c], cwd=d, capture_output=True, text=True, env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"})
            sh(f"git init -q --bare p.git; git clone -q p.git a; cd a; git checkout -q -b main; mkdir alat; cp {AKAR}/alat/simpan.sh alat/; echo 1 > s.json; echo a > lain; git add -A; git commit -qm x; git push -q origin main; cd ..; git clone -q -b main p.git b; git clone -q -b main p.git c", T)
            self.assertEqual(sh("echo 2 > s.json; echo b > lain; bash alat/simpan.sh b s.json lain", T + "/b").returncode, 0)
            h = sh("echo 3 > s.json; bash alat/simpan.sh c s.json", T + "/c"); self.assertEqual(h.returncode, 0, h.stdout + h.stderr)
            self.assertEqual(sh("git show main:s.json main:lain", T + "/p.git").stdout.split(), ["3", "b"])


class AplikasiSamaDenganTelegram(unittest.TestCase):
    """Data ke aplikasi/situs harus berisi order yang sama dengan pesan Telegram (28 Des 2026)."""
    BAR = [[1798300000 + i * 3600, 100 + i % 5, 103 + i % 5, 98 + i % 5, 101 + i % 5] for i in range(260)]

    def setUp(self):
        import web
        self.web, self.kirim, self.asli = web, [], web.push
        web.push = lambda rows: self.kirim.append(rows) or len(rows)

    def tearDown(self): self.web.push = self.asli

    def pend(self, main): return {"pend": {"buy": [110, 105, 130], "sell": [100, 105, 80], "t": 1798412400, "main": main, "w": 1.0, "strat": "K6"}}

    def test_xau_satu_arah_hanya_satu_order(self):
        import gold_templates as G
        for main, sisi, batal in ((-1, "SELL STOP", 110), (1, "BUY STOP", 100)):
            st = self.pend(main); it = list(self.web.items_xau(st, self.BAR).values())
            self.assertEqual([(x["side"], x["meta"]["batal"]) for x in it], [(sisi, batal)])
            ev = {"order": {"pend": st["pend"], "t": 1798412400}, "expire": False, "late": None}
            self.assertIn(f"ORDER HARI INI · {sisi}", G.signal_bubble(ev, 1798416000, 1.0))
        self.assertEqual(it[0]["meta"]["berlaku"], int(dt.datetime(2026, 12, 28, 23, tzinfo=WIB).timestamp()))

    def test_xau_dua_arah_tetap_dua_order(self):
        self.assertEqual(sorted(x["side"] for x in self.web.items_xau(self.pend(None), self.BAR).values()), ["BUY STOP", "SELL STOP"])

    def test_fx_sl_digeser_ke_entry_seperti_di_telegram(self):
        import types
        import fx_bot
        t0 = 1798329600; h = dict(t=[t0 + 3600 * i for i in range(5)], o=[1.07] * 5, h=[1.066] * 5, l=[1.0655] * 4 + [1.064], c=[1.065] * 5); P = types.SimpleNamespace(h1=h)
        r = dict(kirim=True, orders={"N3": {"EURUSD": [dict(side=-1, kind="stop", price=1.066, sl=1.068, tp=1.06)]}}, trades={"N3": []}); S = [dict(pair="EURUSD", side=-1, price=1.066, a=0.005)]
        f = lambda n: list(self.web.items_fx(r, {"EURUSD": P}, {}, {}, h["t"][n], 20814, False, S, 0.1, fx_bot.be_aktif).values())
        self.assertAlmostEqual(f(4)[0]["meta"]["lewat"], 1.0655)
        r["trades"]["N3"] = [dict(pair="EURUSD", side=-1, entry=1.066, sl=1.068, tp=1.06, why="close", t=t0)]
        self.assertEqual([(x["side"], x["sl"]) for x in f(3)], [("SELL", 1.068)]); self.assertEqual([(x["side"], x["sl"]) for x in f(4)], [("SELL", 1.066)])

    def swing(self, st, pend=None, pos=None, hist=()):
        T, O, H, L, C = zip(*self.BAR); st["coins"] = {"ZEC": {"pend": pend, "pos": pos}}
        self.web.sync(st, "swing", self.web.items_swing(st, {"ZEC": dict(T=T, O=O, H=H, L=L, C=C)}), hist=list(hist), sym_hist=lambda s: s[:-4], ulang=True)
        return self.kirim[-1]

    def test_swing_order_baru_dapat_id_dan_waktu_sendiri(self):
        import time
        st, asli, jam = {}, time.time, [1798000000]
        time.time = lambda: jam[0]
        try:
            a = self.swing(st, pend=[1, 100, 90])[0]["id"]
            self.assertEqual(self.swing(st, pend=[1, 101, 91])[0]["id"], a)                     # update harga: sinyal yang sama
            self.assertEqual(self.swing(st, pos=[1, 101, 91, 1798003600, 10])[0]["id"], a)      # terisi: sinyal yang sama
            jam[0] += 90000; x = self.swing(st, pend=[1, 120, 110], hist=[["ZEC", 1, 1798003600, 1798080000, 101, 91, -1.0]])
            self.assertEqual((x[0]["id"], x[0]["status"], x[0]["meta"]["R"]), (a, "sl", -1.0)); self.assertNotEqual(x[1]["id"], a)
            jam[0] += 90000; y = self.swing(st, pend=[-1, 80, 90])
            self.assertEqual((y[0]["id"], y[0]["status"], y[1]["side"]), (x[1]["id"], "kadaluarsa", "SELL STOP")); self.assertNotEqual(y[1]["id"], y[0]["id"])
            self.assertEqual(len(self.swing(st, pend=[-1, 80, 90])), 1)
        finally: time.time = asli


if __name__ == "__main__":
    unittest.main()
