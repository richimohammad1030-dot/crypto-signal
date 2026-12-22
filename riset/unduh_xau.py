"""Data XAU/USD H1 untuk riset: <data_dir>/xau.json ([[open_s, o, h, l, c], ...]).
21 Des 2026: Setra tidak gratis lagi -> sumber = Dukascopy BID (sama dengan bot gold_bot.py, yang menambah selisih konstan
EXNESS_OFF agar sama dengan harga Exness; indikator & R tidak berubah oleh geseran konstan).
Susunan: bibit repo riset/data/xau_dukascopy_h1.json.gz (2015 s.d. akhir bulan lalu) + hari setelahnya dari file M1 harian Dukascopy
(cache <data_dir>/xau_duka_hari.json) + jam hari ini dari file tick per jam. File xau.json lama (era Setra) selalu DITIMPA.
Pemakaian: python unduh_xau.py <data_dir>"""
import gzip, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, REPO)
import gold_bot as g

DATA = sys.argv[1]; os.makedirs(DATA, exist_ok=True)
seed = json.load(gzip.open(os.path.join(HERE, "data", "xau_dukascopy_h1.json.gz"), "rt"))
rows = {r[0]: r[:5] for r in seed}
cpath = f"{DATA}/xau_duka_hari.json"
cache = json.load(open(cpath)) if os.path.exists(cpath) else {}
# 23 Des 2026: hari yang sudah diunduh bot live (gold_cache.json, Dukascopy BID juga) dipakai dulu -> tidak mengunduh ulang, dan
# malam saat server Dukascopy lambat data tetap lengkap.
isi_bot = os.path.join(REPO, "gold_cache.json")
for k, v in (json.load(open(isi_bot)) if os.path.exists(isi_bot) else {}).items():
    if k not in cache and (len(v) >= 20 or time.gmtime(int(k) * 86400).tm_wday == 6): cache[k] = v
d0 = max(rows) // 86400 + 1; d1 = int(time.time() // 86400); gagal = []
for d in range(d0, d1):
    if time.gmtime(d * 86400).tm_wday == 5: continue                 # Sabtu: pasar tutup
    isi = cache.get(str(d))
    if isi is None:
        isi = g._duka_hari_xau(d)
        if isi is None: gagal.append(d); continue
        if isi: cache[str(d)] = isi
    for r in isi: rows[r[0]] = r
json.dump(cache, open(cpath, "w"))
akhir = max(rows)
for r in g.fetch_dukascopy(akhir): rows[r[0]] = r                  # jam hari ini (file tick per jam)
now = time.time()
out = [rows[k] for k in sorted(rows) if k + 3600 <= now and not (rows[k][1] == rows[k][2] == rows[k][3] == rows[k][4])]
if not out:
    sys.exit("Data Dukascopy XAU kosong; xau.json tidak ditulis")
json.dump(out, open(f"{DATA}/xau.json", "w"))
json.dump(out, open(f"{DATA}/xau_panjang.json", "w"))              # nama lama; dibaca rutinitas harian & pengawas
print("XAU (Dukascopy) candle:", len(out), "mulai", time.strftime("%Y-%m-%d", time.gmtime(out[0][0])), "s.d.",
      time.strftime("%Y-%m-%d %H:%M", time.gmtime(out[-1][0])), f"· hari gagal {len(gagal)}" if gagal else "· semua hari lengkap")
if len(gagal) > 2: sys.exit(f"Dukascopy: {len(gagal)} hari gagal diunduh")
