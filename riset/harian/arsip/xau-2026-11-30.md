# Rutinitas harian XAU · Mon 30 Nov 2026 05:54 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.2 mnt)
```
XAU candle: 8377 mulai 2025-01-22 s.d. 2026-11-27 19:00
```

### Unduh Dukascopy OK (24.6 mnt)
```
XAU Dukascopy candle: 70406 mulai 2015-01-01 s.d. 2026-11-27 19:00
```

### Gabung 2004-skrg OK (0.0 mnt)
```
136100 candle (lama 68237 + baru 67863)
```

### Replay kesetaraan (wajib IDENTIK) GAGAL (0.0 mnt)
```
xau_replay.json: bot 296 trade vs riset 335 (KOMBO 19 MR 183 K6 68 SUS 24 OCO 41) -> BEDA 333
  hanya bot  : [('2025-05-14 00:00', 'K6'), ('2025-07-23 07:00', 'K6'), ('2025-09-10 05:00', 'K6'), ('2026-01-14 00:00', 'K6'), ('2026-08-05 04:00', 'SUS')]
  hanya riset: [('2025-02-19 00:00', 'MR'), ('2025-02-26 00:00', 'MR'), ('2025-03-05 00:00', 'MR'), ('2025-03-12 00:00', 'MR'), ('2025-03-26 00:00', 'MR')]
  data: 8377 candle 2025-01-22 00:00 s.d. 2026-11-27 19:00 · duplikat 0 · tidak urut 0 · candle datar 0
xau_panjang.json: bot 2877 trade vs riset 2877 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 412) -> IDENTIK
KESIMPULAN: BEDA - jangan pasang
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 4 · SL: 4 · total -3.92R
- Mon 23 Nov 07:00 MR SELL entry 3584.20 SL Mon 23 Nov 21:00 -1.00R → CELAH: MR SELL searah tren H1, ATR rel 1.75, kena SL setelah 14 jam · historis MR searah tren: SL 25% dari 1175 trade
- Tue 24 Nov 07:00 MR BUY entry 3631.66 SL Tue 24 Nov 22:00 -0.92R → CELAH: MR BUY lawan tren H1, ATR rel 1.33, kena SL setelah 15 jam · historis MR lawan tren: SL 29% dari 1129 trade
- Wed 25 Nov 07:00 K6 SELL entry 3546.55 SL Wed 25 Nov 09:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 1.11, kena SL setelah 2 jam · historis K6 searah tren: SL 54% dari 1211 trade
- Fri 27 Nov 09:00 SUS SELL entry 3594.16 SL Fri 27 Nov 12:00 -1.00R → CELAH: SUS SELL searah tren H1, ATR rel 1.02, kena SL setelah 3 jam · historis SUS searah tren: SL 24% dari 673 trade
Ringkasan penyebab SL: CELAH 4
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  17 · win   35% · total  +4.24R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  17 · win   35% · total  +0.37R
  Tanpa susulan      trade  15 · win   33% · total  +0.74R
  Tanpa kombinasi (hibrida 6 Nov) trade  17 · win   35% · total  -0.60R
  Tanpa hibrida (#40 saja) trade  16 · win   38% · total  -4.35R
  MR SELL lama 71,22 (sblm #40) trade  17 · win   29% · total  -6.12R
  Connors MA200 (#42) trade  17 · win   35% · total  -0.60R
  Connors MA100 (#42) trade  17 · win   35% · total  -0.60R
  Hibrida MA200 (#42b) trade  17 · win   35% · total  -0.60R
  MR saja            trade  12 · win   25% · total  -4.93R
  K6 saja            trade   6 · win   67% · total  +4.61R
  Juara lama (OCO)   trade  20 · win   50% · total +13.83R
  KANDIDAT X010 rezim (27 Nov) trade  17 · win   35% · total  +4.84R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  17 · win   35% · total  +4.84R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  17 · win   35% · total  +4.24R
  KANDIDAT #93v2 + OCO adaptif trade  17 · win   35% · total  +4.24R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  16 · win   38% · total  +4.71R
  PENANTANG          trade  16 · win   38% · total  -4.07R
  LIVE (catatan bot) trade  17 · total kotor  +0.98R
```
