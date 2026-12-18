# Rutinitas harian XAU · Sat 19 Dec 2026 03:49 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.6 mnt)
```
XAU candle: 32340 mulai 2021-07-01 s.d. 2026-12-18 19:00
```

### Unduh Dukascopy OK (21.0 mnt)
```
XAU Dukascopy candle: 70752 mulai 2015-01-01 s.d. 2026-12-17 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11758 candle (s.d. 27 Nov) + Setra 363 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
139009 candle (lama 68237 + baru 70772)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 666 trade vs riset 666 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 414 REV 156) -> IDENTIK
xau_panjang.json: bot 3348 trade vs riset 3348 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 427 REV 456) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 3 · total +1.59R
- Mon 14 Dec 07:00 OCO BUY entry 3741.28 SL Mon 14 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.00, kena SL setelah 1 jam
- Fri 18 Dec 07:00 OCO SELL entry 3687.05 SL Fri 18 Dec 08:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.76, kena SL setelah 1 jam
- Fri 18 Dec 09:00 REV BUY entry 3705.04 SL Fri 18 Dec 17:00 -1.00R → CELAH: REV BUY searah tren H1, ATR rel 0.78, kena SL setelah 8 jam
Ringkasan penyebab SL: CELAH 3
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  48 · win   40% · total  +8.32R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  29 · win   45% · total  +5.16R
  Tanpa susulan      trade  27 · win   44% · total  +5.53R
  Tanpa kombinasi (hibrida 6 Nov) trade  29 · win   45% · total  +3.09R
  Tanpa hibrida (#40 saja) trade  29 · win   48% · total  +0.04R
  MR SELL lama 71,22 (sblm #40) trade  30 · win   43% · total  -1.76R
  Connors MA200 (#42) trade  29 · win   45% · total  +3.09R
  Connors MA100 (#42) trade  29 · win   45% · total  +3.09R
  Hibrida MA200 (#42b) trade  29 · win   45% · total  +3.09R
  MR saja            trade  24 · win   42% · total  -1.29R
  K6 saja            trade  16 · win   31% · total  -1.63R
  Juara lama (OCO)   trade  35 · win   37% · total  +7.41R
  KANDIDAT X010 rezim (27 Nov) trade  29 · win   45% · total  +5.58R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  35 · win   37% · total  +7.41R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  29 · win   45% · total  +5.83R
  KANDIDAT #93v2 + OCO adaptif trade  35 · win   37% · total  +7.41R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  48 · win   40% · total  +8.32R
  PENANTANG          trade  28 · win   46% · total  +0.32R
  LIVE (catatan bot) trade  39 · total kotor  -5.72R
```
