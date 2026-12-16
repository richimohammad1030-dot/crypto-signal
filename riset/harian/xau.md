# Rutinitas harian XAU · Wed 16 Dec 2026 14:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.6 mnt)
```
XAU candle: 32279 mulai 2021-07-01 s.d. 2026-12-16 06:00
```

### Unduh Dukascopy OK (11.8 mnt)
```
XAU Dukascopy candle: 70706 mulai 2015-01-01 s.d. 2026-12-15 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11714 candle (s.d. 25 Nov) + Setra 348 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138950 candle (lama 68237 + baru 70713)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 662 trade vs riset 662 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 411 REV 155) -> IDENTIK
xau_panjang.json: bot 3346 trade vs riset 3346 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 425 REV 456) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 6 · SL: 2 · total -0.21R
- Fri 11 Dec 07:00 OCO SELL entry 3664.18 SL Fri 11 Dec 14:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 1.29, kena SL setelah 7 jam
- Mon 14 Dec 07:00 OCO BUY entry 3741.28 SL Mon 14 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.00, kena SL setelah 1 jam
Ringkasan penyebab SL: CELAH 2
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  44 · win   41% · total  +7.53R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  27 · win   48% · total  +7.04R
  Tanpa susulan      trade  25 · win   48% · total  +7.41R
  Tanpa kombinasi (hibrida 6 Nov) trade  27 · win   48% · total  +5.09R
  Tanpa hibrida (#40 saja) trade  27 · win   52% · total  +2.03R
  MR SELL lama 71,22 (sblm #40) trade  28 · win   46% · total  +0.24R
  Connors MA200 (#42) trade  27 · win   48% · total  +5.09R
  Connors MA100 (#42) trade  27 · win   48% · total  +5.09R
  Hibrida MA200 (#42b) trade  27 · win   48% · total  +5.09R
  MR saja            trade  22 · win   45% · total  +0.71R
  K6 saja            trade  14 · win   29% · total  -3.68R
  Juara lama (OCO)   trade  32 · win   38% · total  +5.60R
  KANDIDAT X010 rezim (27 Nov) trade  27 · win   48% · total  +7.46R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  33 · win   36% · total  +5.22R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  27 · win   48% · total  +7.70R
  KANDIDAT #93v2 + OCO adaptif trade  33 · win   36% · total  +5.22R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  44 · win   41% · total  +7.53R
  PENANTANG          trade  26 · win   50% · total  +2.31R
  LIVE (catatan bot) trade  35 · total kotor  -6.61R
```
