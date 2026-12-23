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
        for f in ["state.json", "gold_state.json", "fx_state.json", "intraday_state.json", "baseline.json", "gold_v2.json", "fx_cache.json", "gold_cache.json"] \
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


class Simpan(unittest.TestCase):
    """alat/simpan.sh: run lama yang bentrok tidak boleh gagal atau menghapus pekerjaan run lain."""
    def test_bentrok(self):
        with tempfile.TemporaryDirectory() as T:
            def sh(c, d): return subprocess.run(["bash", "-c", c], cwd=d, capture_output=True, text=True, env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"})
            sh(f"git init -q --bare p.git; git clone -q p.git a; cd a; git checkout -q -b main; mkdir alat; cp {AKAR}/alat/simpan.sh alat/; echo 1 > s.json; echo a > lain; git add -A; git commit -qm x; git push -q origin main; cd ..; git clone -q -b main p.git b; git clone -q -b main p.git c", T)
            self.assertEqual(sh("echo 2 > s.json; echo b > lain; bash alat/simpan.sh b s.json lain", T + "/b").returncode, 0)
            h = sh("echo 3 > s.json; bash alat/simpan.sh c s.json", T + "/c"); self.assertEqual(h.returncode, 0, h.stdout + h.stderr)
            self.assertEqual(sh("git show main:s.json main:lain", T + "/p.git").stdout.split(), ["3", "b"])


if __name__ == "__main__":
    unittest.main()
