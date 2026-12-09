# Rutinitas harian XAU · Wed 09 Dec 2026 09:09 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.5 mnt)
```
XAU candle: 32159 mulai 2021-07-01 s.d. 2026-12-09 01:00
```

### Unduh Dukascopy OK (4.1 mnt)
```
XAU Dukascopy candle: 70591 mulai 2015-01-01 s.d. 2026-12-08 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11599 candle (s.d. 18 Nov) + Setra 343 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138830 candle (lama 68237 + baru 70593)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.1 mnt)
```
xau_replay.json: bot 654 trade vs riset 654 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 406 REV 152) -> IDENTIK
xau_panjang.json: bot 3338 trade vs riset 3338 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 420 REV 453) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 4 · total -2.82R
- Thu 03 Dec 07:00 OCO SELL entry 3641.72 SL Thu 03 Dec 08:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.86, kena SL setelah 1 jam
- Mon 07 Dec 07:00 OCO BUY entry 3818.41 SL Mon 07 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.21, kena SL setelah 1 jam
- Tue 08 Dec 07:00 OCO SELL entry 3768.70 SL Tue 08 Dec 21:00 -1.00R → CELAH: OCO SELL lawan tren H1, ATR rel 1.00, kena SL setelah 14 jam
- Wed 09 Dec 07:00 OCO BUY entry 3768.23 SL Wed 09 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 0.79, kena SL setelah 1 jam
Ringkasan penyebab SL: CELAH 4
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  37 · win   41% · total  +8.80R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  24 · win   42% · total  +4.77R
  Tanpa susulan      trade  22 · win   41% · total  +5.14R
  Tanpa kombinasi (hibrida 6 Nov) trade  24 · win   42% · total  +2.70R
  Tanpa hibrida (#40 saja) trade  23 · win   43% · total  -1.05R
  MR SELL lama 71,22 (sblm #40) trade  24 · win   38% · total  -2.84R
  Connors MA200 (#42) trade  24 · win   42% · total  +2.70R
  Connors MA100 (#42) trade  24 · win   42% · total  +2.70R
  Hibrida MA200 (#42b) trade  24 · win   42% · total  +2.70R
  MR saja            trade  19 · win   37% · total  -1.68R
  K6 saja            trade  12 · win   33% · total  -1.65R
  Juara lama (OCO)   trade  28 · win   36% · total  +6.30R
  KANDIDAT X010 rezim (27 Nov) trade  24 · win   42% · total  +5.95R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  28 · win   36% · total  +6.30R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  24 · win   42% · total  +6.76R
  KANDIDAT #93v2 + OCO adaptif trade  28 · win   36% · total  +6.30R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  37 · win   41% · total  +8.80R
  PENANTANG          trade  23 · win   43% · total  -0.57R
  LIVE (catatan bot) trade  28 · total kotor  -5.40R
```
