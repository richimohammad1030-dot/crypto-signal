# Rutinitas harian XAU · Tue 08 Dec 2026 12:27 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.6 mnt)
```
XAU candle: 32140 mulai 2021-07-01 s.d. 2026-12-08 04:00
```

### Unduh Dukascopy OK (3.4 mnt)
```
XAU Dukascopy candle: 70568 mulai 2015-01-01 s.d. 2026-12-07 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11576 candle (s.d. 17 Nov) + Setra 346 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138810 candle (lama 68237 + baru 70573)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 653 trade vs riset 653 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 405 REV 152) -> IDENTIK
xau_panjang.json: bot 3337 trade vs riset 3337 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 419 REV 453) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 3 · total -2.38R
- Wed 02 Dec 07:00 OCO SELL entry 3594.05 SL Wed 02 Dec 15:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.99, kena SL setelah 8 jam
- Thu 03 Dec 07:00 OCO SELL entry 3641.72 SL Thu 03 Dec 08:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.86, kena SL setelah 1 jam
- Mon 07 Dec 07:00 OCO BUY entry 3818.41 SL Mon 07 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.21, kena SL setelah 1 jam
Ringkasan penyebab SL: CELAH 3
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  35 · win   43% · total +10.83R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  23 · win   43% · total  +4.94R
  Tanpa susulan      trade  21 · win   43% · total  +5.31R
  Tanpa kombinasi (hibrida 6 Nov) trade  23 · win   43% · total  +2.87R
  Tanpa hibrida (#40 saja) trade  22 · win   45% · total  -0.88R
  MR SELL lama 71,22 (sblm #40) trade  23 · win   39% · total  -2.67R
  Connors MA200 (#42) trade  23 · win   43% · total  +2.87R
  Connors MA100 (#42) trade  23 · win   43% · total  +2.87R
  Hibrida MA200 (#42b) trade  23 · win   43% · total  +2.87R
  MR saja            trade  18 · win   39% · total  -1.51R
  K6 saja            trade  11 · win   36% · total  -0.64R
  Juara lama (OCO)   trade  26 · win   38% · total  +8.33R
  KANDIDAT X010 rezim (27 Nov) trade  23 · win   43% · total  +6.04R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  26 · win   38% · total  +8.33R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  23 · win   43% · total  +6.84R
  KANDIDAT #93v2 + OCO adaptif trade  26 · win   38% · total  +8.33R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  35 · win   43% · total +10.83R
  PENANTANG          trade  22 · win   45% · total  -0.37R
  LIVE (catatan bot) trade  26 · total kotor  -3.40R
```
