# Rutinitas harian XAU · Sun 13 Dec 2026 13:38 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.6 mnt)
```
XAU candle: 32067 mulai 2021-07-01 s.d. 2026-12-11 21:00
```

### Unduh Dukascopy OK (6.8 mnt)
```
XAU Dukascopy candle: 70659 mulai 2015-01-01 s.d. 2026-12-11 21:00
```

### Susun data XAU (#97) OK
Dukascopy 11667 candle (s.d. 22 Nov) + Setra 275 candle 21 hari terakhir + 69 candle pengisi 3 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138899 candle (lama 68237 + baru 70662)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.1 mnt)
```
xau_replay.json: bot 659 trade vs riset 659 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 408 REV 155) -> IDENTIK
xau_panjang.json: bot 3343 trade vs riset 3343 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 423 REV 455) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 8 · SL: 5 · total -4.82R
- Mon 07 Dec 07:00 OCO BUY entry 3818.41 SL Mon 07 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.35, kena SL setelah 1 jam
- Tue 08 Dec 07:00 OCO SELL entry 3768.70 SL Tue 08 Dec 21:00 -1.00R → DATA: replay: tidak ada trade
- Wed 09 Dec 07:00 OCO BUY entry 3768.23 SL Wed 09 Dec 08:00 -1.00R → DATA: replay: tidak ada trade
- Wed 09 Dec 09:00 REV SELL entry 3745.79 SL Wed 09 Dec 22:00 -1.00R → DATA: replay: tidak ada trade
- Fri 11 Dec 07:00 OCO SELL entry 3664.18 SL Fri 11 Dec 14:00 -1.00R → DATA: replay: tidak ada trade
Ringkasan penyebab SL: CELAH 1, DATA 4
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.2 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  41 · win   39% · total  +2.55R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  27 · win   56% · total  +9.53R
  Tanpa susulan      trade  24 · win   50% · total  +8.41R
  Tanpa kombinasi (hibrida 6 Nov) trade  27 · win   56% · total  +7.32R
  Tanpa hibrida (#40 saja) trade  26 · win   58% · total  +3.58R
  MR SELL lama 71,22 (sblm #40) trade  27 · win   52% · total  +1.78R
  Connors MA200 (#42) trade  27 · win   56% · total  +7.32R
  Connors MA100 (#42) trade  27 · win   56% · total  +7.32R
  Hibrida MA200 (#42b) trade  27 · win   56% · total  +7.32R
  MR saja            trade  20 · win   50% · total  +2.46R
  K6 saja            trade  14 · win   29% · total  -3.67R
  Juara lama (OCO)   trade  29 · win   31% · total  +0.24R
  KANDIDAT X010 rezim (27 Nov) trade  27 · win   56% · total  +8.01R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  29 · win   31% · total  +0.24R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  27 · win   56% · total  +9.30R
  KANDIDAT #93v2 + OCO adaptif trade  29 · win   31% · total  +0.24R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  41 · win   39% · total  +2.55R
  PENANTANG          trade  26 · win   58% · total  +4.46R
  LIVE (catatan bot) trade  32 · total kotor  -7.31R
```
