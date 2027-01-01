"""PENJADWAL & PENJAGA mesin (23 Des 2026). Dipanggil di akhir workflow Sinyal Crypto Intraday tiap 15 menit (penyala utama cron-job.org).

Sebab dibuat: jadwal bawaan GitHub terlambat 4-7 jam (rutinitas 23:47 WIB baru jalan 03:00-07:00) dan run bot yang gagal baru
diulang 2 jam kemudian.
1. JADWAL  : menyalakan rutinitas malam, saringan, dan laporan bulanan tepat waktu; satu kali per slot (dilihat dari daftar run).
2. PENJAGA : bot yang run terakhirnya GAGAL atau terlalu lama tidak jalan dinyalakan lagi (maks 2 percobaan per 3 jam).
             Aman diulang: semua bot melewati candle yang sudah diproses.
             Run yang kena batas waktu dicatat GitHub sebagai "cancelled" -> ikut dihitung gagal (26 Des 2026).
3. DASHBOARD: dibangun ulang bila run terakhir sudah >= 28 menit (jadwal bawaan GitHub terlambat 4-8 jam; 26 Des 2026).
Pakai: python alat/penjadwal.py [--uji]      env GH_TOKEN, GITHUB_REPOSITORY"""
import datetime as dt, json, os, sys, urllib.request
WIB = dt.timezone(dt.timedelta(hours=7))
REPO = os.environ.get("GITHUB_REPOSITORY", "richimohammad1030-dot/crypto-signal")
UJI = "--uji" in sys.argv
# workflow, jam, menit WIB, syarat tanggal, batas terlambat (jam)
JADWAL = [("riset-harian.yml", 23, 40, lambda d: True, 5),
          ("saringan-malam.yml", 1, 20, lambda d: True, 5),
          ("saringan-malam.yml", 12, 20, lambda d: True, 5),
          ("laporan-bulanan.yml", 8, 0, lambda d: d.day == 1, 12),
          ("saham.yml", 16, 45, lambda d: d.weekday() < 5, 5),                 # sesudah bursa Indonesia tutup
          ("saham.yml", 5, 30, lambda d: 1 <= d.weekday() <= 5, 5),            # sesudah bursa Amerika tutup
          *[("kalender.yml", j, m, lambda d: True, 3) for j, m in ((5, 10), (11, 10), (17, 10), (22, 40))],   # jadwal dan perkiraan ekonomi
          ("saham-laporan.yml", 9, 0, lambda d: d.weekday() == 6, 12)]
# bot: (jeda maks menit antar run, aktif?)
kerja = lambda t: t.weekday() < 5 and (t.hour, t.minute) >= (7, 0) and (t.hour, t.minute) <= (23, 35)
BOT = {"signal.yml": (150, lambda t: True),
       "gold.yml": (150, lambda t: kerja(t) and t.hour >= 9),
       "fx.yml": (80, lambda t: kerja(t) and t.hour >= 8)}


SEGAR = [("dashboard.yml", 28)]
GAGAL = ("failure", "timed_out", "cancelled")      # run TERBARU yang cancelled = kena batas waktu (yang tergusur antrean selalu punya run lebih baru)


def api(path, data=None):
    r = urllib.request.Request(f"https://api.github.com/repos/{REPO}/{path}", method="POST" if data is not None else "GET",
                               data=json.dumps(data).encode() if data is not None else None,
                               headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {os.environ['GH_TOKEN']}",
                                        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "penjadwal"})
    with urllib.request.urlopen(r, timeout=30) as f:
        b = f.read()
    return json.loads(b) if b else {}


def runs(wf, n=12):
    out = []
    for x in api(f"actions/workflows/{wf}/runs?per_page={n}&branch=main").get("workflow_runs", []):
        out.append(dict(t=dt.datetime.fromisoformat(x["created_at"].replace("Z", "+00:00")).astimezone(WIB),
                        status=x["status"], hasil=x["conclusion"]))
    return sorted(out, key=lambda x: x["t"], reverse=True)


def slot_terakhir(now, jam, menit, syarat):
    for mundur in (0, 1):
        s = (now - dt.timedelta(days=mundur)).replace(hour=jam, minute=menit, second=0, microsecond=0)
        if s <= now and syarat(s): return s
    return None


def perlu_jadwal(now, jam, menit, syarat, batas_jam, rr):
    """True bila slot sudah lewat, belum kedaluwarsa, dan belum ada run (yang tidak dibatalkan) sejak slot itu."""
    s = slot_terakhir(now, jam, menit, syarat)
    if s is None or now - s > dt.timedelta(hours=batas_jam): return False
    sejak = [r for r in rr if r["t"] >= s - dt.timedelta(minutes=5) and r["hasil"] != "cancelled"]
    if not sejak: return True
    return len(sejak) == 1 and sejak[0]["hasil"] in ("failure", "timed_out")       # gagal sekali -> coba sekali lagi


def perlu_jaga(now, maks_menit, rr):
    """Alasan menyalakan ulang bot, atau None."""
    if not rr: return "belum pernah jalan"
    if any(r["status"] != "completed" for r in rr[:3]): return None                # masih ada yang berjalan / antre
    dekat = [r for r in rr if now - r["t"] < dt.timedelta(hours=3) and r["hasil"] in GAGAL]
    if rr[0]["hasil"] in GAGAL:
        return "run terakhir gagal" if len(dekat) <= 2 else None
    umur = (now - rr[0]["t"]).total_seconds() / 60
    return f"tidak jalan {umur:.0f} menit" if umur > maks_menit else None


def perlu_segar(now, menit, rr):
    """Alasan membangun ulang dashboard, atau None (masih berjalan / masih baru)."""
    if any(r["status"] != "completed" for r in rr[:3]): return None
    umur = (now - rr[0]["t"]).total_seconds() / 60 if rr else 1e9
    return f"data berumur {umur:.0f} menit" if umur >= menit else None


def nyalakan(wf, sebab):
    print(f"NYALAKAN {wf}: {sebab}" + (" (uji, tidak dijalankan)" if UJI else ""))
    if not UJI: api(f"actions/workflows/{wf}/dispatches", {"ref": "main"})


def main():
    now = dt.datetime.now(WIB); cache = {}
    ambil = lambda w: cache.setdefault(w, runs(w))
    for wf, jam, menit, syarat, batas in JADWAL:
        try:
            if perlu_jadwal(now, jam, menit, syarat, batas, ambil(wf)): nyalakan(wf, f"slot {jam:02d}:{menit:02d} WIB")
        except Exception as e: print("jadwal", wf, "dilewati:", e)
    for wf, (maks, aktif) in BOT.items():
        try:
            if aktif(now):
                a = perlu_jaga(now, maks, ambil(wf))
                if a: nyalakan(wf, a)
        except Exception as e: print("penjaga", wf, "dilewati:", e)
    for wf, menit in SEGAR:
        try:
            a = perlu_segar(now, menit, ambil(wf))
            if a: nyalakan(wf, a)
        except Exception as e: print("segar", wf, "dilewati:", e)
    print("penjadwal selesai", now.strftime("%d %b %H:%M WIB"))


if __name__ == "__main__":
    main()
