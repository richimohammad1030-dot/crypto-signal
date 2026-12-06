"""#116 DATA (7 Des 2026): deteksi GESER WAKTU riwayat Setra vs Dukascopy per hari bursa.
Temuan 7 Des: sejak Senin 19 Okt 2026 riwayat API Setra (unduh_xau.py, &start=) pada hari kerja = harga Dukascopy 17 JAM LEBIH AWAL
(median |selisih| 0,1-0,3 USD pada geser -17 j vs $5-30 pada geser 0); candle Minggu tetap geser 0. Akibatnya candle Senin
00-16 UTC "hilang" (#97) dan riwayat 21 hari terakhir yang dipakai riset/harian.py, sebab_sl.py, bayangan.py dan alarm pengawas
SALAH. Harga acuan berita: spot 3.756 USD pukul 18:57 UTC 3 Des 2026 (Nation Thailand) -> Dukascopy 3.755,8 (benar), Setra 3.663.
Bot live TIDAK terdampak: entry & r0 live 1-4 Des = replay Dukascopy (selisih 0,2-0,3 USD), artinya candle real-time benar dan
riwayat baru bergeser kemudian.
Pemakaian: python cek_setra_geser.py <xau_setra_mentah.json> <xau_panjang.json> [hari=60]"""
import json, sys, datetime as dt
import numpy as np

s = {r[0]: r[4] for r in json.load(open(sys.argv[1]))}
k = {r[0]: r[4] for r in json.load(open(sys.argv[2]))}
n = int(sys.argv[3]) if len(sys.argv) > 3 else 60
akhir = max(s); hari = {}
for t in s:
    if t >= akhir - n * 86400: hari.setdefault(t // 86400, []).append(t)
for d in sorted(hari):
    r = []
    for lag in range(-24, 25):
        p = [abs(s[t] - k[t + lag * 3600]) for t in hari[d] if t + lag * 3600 in k]
        if len(p) >= max(1, len(hari[d]) // 2): r.append((float(np.median(p)), lag))
    r.sort()
    tg = dt.date(1970, 1, 1) + dt.timedelta(days=d)
    print(f"{tg} {tg:%a} candle {len(hari[d]):>2} geser terbaik {r[0][1]:+3d} j (median ${r[0][0]:.2f})"
          + (f" · geser 0: ${[x for x in r if x[1] == 0][0][0]:.2f}" if any(x[1] == 0 for x in r) else "")
          + ("  <- GESER" if r and r[0][1] != 0 else ""))
