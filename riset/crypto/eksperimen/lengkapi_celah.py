"""Tambal CELAH candle H1 di data riset (sesi 4 Des 2026).
Bug ditemukan 4 Des: riset/unduh_crypto.py mengambil arsip bulanan data.binance.vision lalu API hanya SEJAK AWAL BULAN BERJALAN.
Arsip bulanan bulan lalu baru terbit beberapa hari setelah bulan berganti -> di awal bulan, SELURUH bulan lalu hilang
(4 Des 2026: 31 Okt 23:00 -> 1 Des 00:00 UTC, 721 jam, semua koin). Akibat: replay/kesehatan/bayangan harian & saringan malam
sejak 1 Des kehilangan November 2026 (kesehatan "replay 9 trade vs live 46", SL live dianggap DATA).
Perbaikan yang diusulkan untuk unduh_crypto.klines_recent: mulai dari candle terakhir arsip (bukan awal bulan).
Skrip ini (wilayah riset crypto) menambal data lokal: untuk tiap file <data>/klines/*.json, celah > 3 jam setelah 2026-01-01
(dan ekor yang tertinggal) diisi dari data-api.binance.vision. Argumen: <data> [koin ...]."""
import json, os, sys, time, glob, urllib.request
from concurrent.futures import ThreadPoolExecutor
SEJAK = 1767225600            # 2026-01-01 UTC: hanya celah baru (celah lama = libur bursa asli)


def get(url):
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r:
                return json.loads(r.read())
        except Exception:
            time.sleep(2 * (t + 1))
    return None


def isi(fn):
    """Tambal satu file klines; return jumlah candle ditambah."""
    a = json.load(open(fn))
    if not a: return 0
    coin = os.path.basename(fn)[:-5]
    gaps = [(a[i][0], a[i + 1][0]) for i in range(len(a) - 1) if a[i + 1][0] - a[i][0] > 3 * 3600 and a[i][0] >= SEJAK]
    add = []
    for t_a, t_b in gaps:
        s = (t_a + 3600) * 1000
        while s < t_b * 1000:
            d = get(f"https://data-api.binance.vision/api/v3/klines?symbol={coin}USDT&interval=1h&limit=1000&startTime={s}&endTime={t_b*1000-1}")
            if not d: break
            add += [[k[0] // 1000, float(k[1]), float(k[2]), float(k[3]), float(k[4]), k[6]] for k in d]
            if len(d) < 1000: break
            s = d[-1][0] + 1
    if add:
        now = time.time() * 1000
        m = {r[0]: r for r in a}
        for r in add:
            if r[5] < now: m.setdefault(r[0], r)
        json.dump([m[k] for k in sorted(m)], open(fn, "w"))
    return len(add)


def tambal(data, coins=None):
    fs = [f"{data}/klines/{c}.json" for c in coins if os.path.exists(f"{data}/klines/{c}.json")] if coins else sorted(glob.glob(f"{data}/klines/*.json"))
    with ThreadPoolExecutor(6) as ex:
        n = list(ex.map(isi, fs))
    print(f"lengkapi_celah: file {len(fs)} · ditambal {sum(1 for x in n if x)} · candle ditambah {sum(n)}", flush=True)
    return sum(n)


if __name__ == "__main__":
    tambal(sys.argv[1], sys.argv[2:] or None)
