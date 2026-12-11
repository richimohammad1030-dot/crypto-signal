# Rutinitas harian XAU · Fri 11 Dec 2026 15:14 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.6 mnt)
```
XAU candle: 32212 mulai 2021-07-01 s.d. 2026-12-11 07:00
```

### Unduh Dukascopy OK (23.4 mnt)
```
XAU Dukascopy candle: 70592 mulai 2015-01-01 s.d. 2026-12-10 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11645 candle (s.d. 20 Nov) + Setra 349 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138882 candle (lama 68237 + baru 70645)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 657 trade vs riset 657 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 408 REV 153) -> IDENTIK
xau_panjang.json: bot 3337 trade vs riset 3337 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 420 REV 452) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 5 · total -4.75R
- Mon 07 Dec 07:00 OCO BUY entry 3818.41 SL Mon 07 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.21, kena SL setelah 1 jam
- Tue 08 Dec 07:00 OCO SELL entry 3768.70 SL Tue 08 Dec 21:00 -1.00R → CELAH: OCO SELL lawan tren H1, ATR rel 1.00, kena SL setelah 14 jam
- Wed 09 Dec 07:00 OCO BUY entry 3768.23 SL Wed 09 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 0.79, kena SL setelah 1 jam
- Wed 09 Dec 09:00 REV SELL entry 3745.79 SL Wed 09 Dec 22:00 -1.00R → CELAH: REV SELL lawan tren H1, ATR rel 0.88, kena SL setelah 13 jam
- Fri 11 Dec 07:00 OCO SELL entry 3664.18 SL Fri 11 Dec 14:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 1.29, kena SL setelah 7 jam
Ringkasan penyebab SL: CELAH 5
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  40 · win   40% · total  +6.94R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  25 · win   48% · total  +6.41R
  Tanpa susulan      trade  23 · win   48% · total  +6.78R
  Tanpa kombinasi (hibrida 6 Nov) trade  25 · win   48% · total  +4.33R
  Tanpa hibrida (#40 saja) trade  24 · win   50% · total  +0.58R
  MR SELL lama 71,22 (sblm #40) trade  25 · win   44% · total  -1.21R
  Connors MA200 (#42) trade  25 · win   48% · total  +4.33R
  Connors MA100 (#42) trade  25 · win   48% · total  +4.33R
  Hibrida MA200 (#42b) trade  25 · win   48% · total  +4.33R
  MR saja            trade  20 · win   45% · total  -0.05R
  K6 saja            trade  13 · win   31% · total  -2.66R
  Juara lama (OCO)   trade  30 · win   37% · total  +5.44R
  KANDIDAT X010 rezim (27 Nov) trade  25 · win   48% · total  +6.78R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  30 · win   37% · total  +5.44R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  25 · win   48% · total  +7.58R
  KANDIDAT #93v2 + OCO adaptif trade  30 · win   37% · total  +5.44R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  40 · win   40% · total  +6.94R
  PENANTANG          trade  24 · win   50% · total  +1.39R
  LIVE (catatan bot) trade  31 · total kotor  -7.24R
```
