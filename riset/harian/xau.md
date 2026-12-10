# Rutinitas harian XAU · Thu 10 Dec 2026 13:28 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.6 mnt)
```
XAU candle: 32187 mulai 2021-07-01 s.d. 2026-12-10 05:00
```

### Unduh Dukascopy OK (3.6 mnt)
```
XAU Dukascopy candle: 70614 mulai 2015-01-01 s.d. 2026-12-09 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11622 candle (s.d. 19 Nov) + Setra 347 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138857 candle (lama 68237 + baru 70620)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.1 mnt)
```
xau_replay.json: bot 656 trade vs riset 656 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 407 REV 153) -> IDENTIK
xau_panjang.json: bot 3340 trade vs riset 3340 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 421 REV 454) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 6 · SL: 4 · total -4.10R
- Mon 07 Dec 07:00 OCO BUY entry 3818.41 SL Mon 07 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.21, kena SL setelah 1 jam
- Tue 08 Dec 07:00 OCO SELL entry 3768.70 SL Tue 08 Dec 21:00 -1.00R → CELAH: OCO SELL lawan tren H1, ATR rel 1.00, kena SL setelah 14 jam
- Wed 09 Dec 07:00 OCO BUY entry 3768.23 SL Wed 09 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 0.79, kena SL setelah 1 jam
- Wed 09 Dec 09:00 REV SELL entry 3745.79 SL Wed 09 Dec 22:00 -1.00R → CELAH: REV SELL lawan tren H1, ATR rel 0.88, kena SL setelah 13 jam
Ringkasan penyebab SL: CELAH 4
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.2 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  38 · win   39% · total  +7.80R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  24 · win   46% · total  +5.96R
  Tanpa susulan      trade  22 · win   45% · total  +6.33R
  Tanpa kombinasi (hibrida 6 Nov) trade  24 · win   46% · total  +3.88R
  Tanpa hibrida (#40 saja) trade  23 · win   48% · total  +0.13R
  MR SELL lama 71,22 (sblm #40) trade  24 · win   42% · total  -1.66R
  Connors MA200 (#42) trade  24 · win   46% · total  +3.88R
  Connors MA100 (#42) trade  24 · win   46% · total  +3.88R
  Hibrida MA200 (#42b) trade  24 · win   46% · total  +3.88R
  MR saja            trade  19 · win   42% · total  -0.50R
  K6 saja            trade  12 · win   33% · total  -1.65R
  Juara lama (OCO)   trade  28 · win   36% · total  +6.30R
  KANDIDAT X010 rezim (27 Nov) trade  24 · win   46% · total  +6.55R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  28 · win   36% · total  +6.30R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  24 · win   46% · total  +7.36R
  KANDIDAT #93v2 + OCO adaptif trade  28 · win   36% · total  +6.30R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  38 · win   39% · total  +7.80R
  PENANTANG          trade  23 · win   48% · total  +0.85R
  LIVE (catatan bot) trade  29 · total kotor  -6.40R
```
