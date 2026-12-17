# Rutinitas harian XAU · Thu 17 Dec 2026 06:15 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.5 mnt)
```
XAU candle: 32294 mulai 2021-07-01 s.d. 2026-12-16 21:00
```

### Unduh Dukascopy OK (12.0 mnt)
```
XAU Dukascopy candle: 70706 mulai 2015-01-01 s.d. 2026-12-15 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11714 candle (s.d. 25 Nov) + Setra 363 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138965 candle (lama 68237 + baru 70728)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.1 mnt)
```
xau_replay.json: bot 663 trade vs riset 663 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 412 REV 155) -> IDENTIK
xau_panjang.json: bot 3346 trade vs riset 3346 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 425 REV 456) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 2 · total +2.88R
- Fri 11 Dec 07:00 OCO SELL entry 3664.18 SL Fri 11 Dec 14:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 1.29, kena SL setelah 7 jam
- Mon 14 Dec 07:00 OCO BUY entry 3741.28 SL Mon 14 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.00, kena SL setelah 1 jam
Ringkasan penyebab SL: CELAH 2
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.2 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  45 · win   42% · total +10.60R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  27 · win   48% · total  +6.41R
  Tanpa susulan      trade  25 · win   48% · total  +6.78R
  Tanpa kombinasi (hibrida 6 Nov) trade  27 · win   48% · total  +4.34R
  Tanpa hibrida (#40 saja) trade  27 · win   52% · total  +1.28R
  MR SELL lama 71,22 (sblm #40) trade  28 · win   46% · total  -0.51R
  Connors MA200 (#42) trade  27 · win   48% · total  +4.34R
  Connors MA100 (#42) trade  27 · win   48% · total  +4.34R
  Hibrida MA200 (#42b) trade  27 · win   48% · total  +4.34R
  MR saja            trade  22 · win   45% · total  -0.04R
  K6 saja            trade  15 · win   33% · total  -0.61R
  Juara lama (OCO)   trade  33 · win   39% · total  +8.67R
  KANDIDAT X010 rezim (27 Nov) trade  27 · win   48% · total  +6.83R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  33 · win   39% · total  +8.67R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  27 · win   48% · total  +7.08R
  KANDIDAT #93v2 + OCO adaptif trade  33 · win   39% · total  +8.67R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  45 · win   42% · total +10.60R
  PENANTANG          trade  26 · win   50% · total  +1.61R
  LIVE (catatan bot) trade  36 · total kotor  -3.52R
```
