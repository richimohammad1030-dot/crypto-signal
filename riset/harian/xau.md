# Rutinitas harian XAU · Tue 01 Dec 2026 14:18 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.2 mnt)
```
XAU candle: 10977 mulai 2025-01-23 s.d. 2026-12-01 06:00
```

### Unduh Dukascopy OK (2.3 mnt)
```
XAU Dukascopy candle: 70453 mulai 2015-01-01 s.d. 2026-11-30 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11461 candle (s.d. 10 Nov) + Setra 348 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138697 candle (lama 68237 + baru 70460)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 645 trade vs riset 645 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 400 REV 149) -> IDENTIK
xau_panjang.json: bot 3329 trade vs riset 3329 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 414 REV 450) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 3 · SL: 3 · total -3.00R
- Wed 25 Nov 07:00 K6 SELL entry 3546.55 SL Wed 25 Nov 09:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 1.11, kena SL setelah 2 jam · historis K6 searah tren: SL 55% dari 1232 trade
- Fri 27 Nov 09:00 SUS SELL entry 3594.16 SL Fri 27 Nov 12:00 -1.00R → CELAH: SUS SELL searah tren H1, ATR rel 1.02, kena SL setelah 3 jam · historis SUS searah tren: SL 24% dari 695 trade
- Mon 30 Nov 08:00 OCO BUY entry 3703.28 SL Mon 30 Nov 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.22, kena SL setelah 0 jam
Ringkasan penyebab SL: CELAH 3
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  28 · win   46% · total +13.51R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  19 · win   42% · total  +1.70R
  Tanpa susulan      trade  17 · win   41% · total  +2.08R
  Tanpa kombinasi (hibrida 6 Nov) trade  19 · win   42% · total  +0.73R
  Tanpa hibrida (#40 saja) trade  18 · win   44% · total  -3.02R
  MR SELL lama 71,22 (sblm #40) trade  19 · win   37% · total  -4.81R
  Connors MA200 (#42) trade  19 · win   42% · total  +0.73R
  Connors MA100 (#42) trade  19 · win   42% · total  +0.73R
  Hibrida MA200 (#42b) trade  19 · win   42% · total  +0.73R
  MR saja            trade  14 · win   36% · total  -3.64R
  K6 saja            trade   8 · win   50% · total  +2.64R
  Juara lama (OCO)   trade  22 · win   45% · total +11.84R
  KANDIDAT X010 rezim (27 Nov) trade  19 · win   42% · total  +4.21R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  22 · win   45% · total +11.84R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  19 · win   42% · total  +3.61R
  KANDIDAT #93v2 + OCO adaptif trade  22 · win   45% · total +11.84R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  28 · win   46% · total +13.51R
  PENANTANG          trade  18 · win   44% · total  -2.48R
  LIVE (catatan bot) trade  18 · total kotor  -0.02R
```
