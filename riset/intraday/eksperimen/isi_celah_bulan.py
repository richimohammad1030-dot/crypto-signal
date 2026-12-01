"""Tambal celah data awal bulan (DATA, ditemukan sesi 2 Des 2026): riset/unduh_crypto.py & riset/unduh_intraday.py mengambil arsip bulanan
data.binance.vision s.d. bulan lengkap terakhir lalu API hanya sejak tanggal 1 bulan berjalan. Arsip bulanan baru terbit beberapa hari setelah
bulan berakhir -> pada hari-hari pertama bulan baru bulan lalu HILANG (Nov 2026: 404 pada 1-2 Des -> celah 31 Okt 23:00 s.d. 1 Des 00:00 UTC,
replay harian 1 Des: 1 dari 18 trade live).
Skrip ini mencari celah > 6 jam di 60 hari terakhir tiap file klines (H1) & k15m lalu mengisinya dari API klines (data-api.binance.vision).
Pemakaian: python riset/intraday/eksperimen/isi_celah_bulan.py <data_dir>"""
import json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
DATA = sys.argv[1]

def get(url, tries=4):
    for t in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r:
                return json.loads(r.read())
        except Exception:
            time.sleep(2 * (t + 1))
    return []

def isi(path, iv, step):
    try: rows = json.load(open(path))
    except Exception: return None
    if len(rows) < 100: return None
    c = os.path.basename(path)[:-5]; batas = time.time() - 60 * 86400; tambah = []
    for a, b in zip(rows[:-1], rows[1:]):
        if a[0] < batas or b[0] - a[0] <= 6 * 3600: continue
        start = (a[0] + step) * 1000
        while start < b[0] * 1000:
            d = get(f"https://data-api.binance.vision/api/v3/klines?symbol={c}USDT&interval={iv}&limit=1000&startTime={start}&endTime={b[0] * 1000 - 1}")
            if not d: break
            tambah += [[k[0] // 1000, float(k[1]), float(k[2]), float(k[3]), float(k[4]), k[6]] for k in d]
            start = d[-1][0] + 1
            if len(d) < 1000: break
    if not tambah: return (c, 0)
    ada = {r[0] for r in rows}
    rows = sorted(rows + [r for r in tambah if r[0] not in ada], key=lambda r: r[0])
    json.dump(rows, open(path, "w")); return (c, len(tambah))

for sub, iv, step in (("klines", "1h", 3600), ("k15m", "15m", 900)):
    fs = sorted(os.path.join(DATA, sub, f) for f in os.listdir(os.path.join(DATA, sub)) if f.endswith(".json"))
    with ThreadPoolExecutor(8) as ex: res = [r for r in ex.map(lambda f: isi(f, iv, step), fs) if r]
    n = [r for r in res if r[1]]
    print(f"{sub}: {len(fs)} file, {len(n)} ditambal, {sum(r[1] for r in n)} candle ditambah")
