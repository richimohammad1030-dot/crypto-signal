# Rutinitas harian XAU · Mon 07 Dec 2026 05:57 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.7 mnt)
```
XAU candle: 32111 mulai 2021-07-01 s.d. 2026-12-04 21:00
```

### Unduh Dukascopy OK (9.3 mnt)
```
XAU Dukascopy candle: 70544 mulai 2015-01-01 s.d. 2026-12-04 21:00
```

### Susun data XAU (#97) OK
Dukascopy 11552 candle (s.d. 15 Nov) + Setra 341 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138781 candle (lama 68237 + baru 70544)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 651 trade vs riset 651 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 404 REV 151) -> IDENTIK
xau_panjang.json: bot 3335 trade vs riset 3335 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 418 REV 452) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 4 · total -3.48R
- Mon 30 Nov 08:00 OCO BUY entry 3703.28 SL Mon 30 Nov 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.22, kena SL setelah 0 jam
- Tue 01 Dec 07:00 OCO SELL entry 3619.30 SL Tue 01 Dec 13:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.98, kena SL setelah 6 jam
- Wed 02 Dec 07:00 OCO SELL entry 3594.05 SL Wed 02 Dec 15:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.99, kena SL setelah 8 jam
- Thu 03 Dec 07:00 OCO SELL entry 3641.72 SL Thu 03 Dec 08:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.86, kena SL setelah 1 jam
Ringkasan penyebab SL: CELAH 4
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  33 · win   42% · total +11.99R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  22 · win   41% · total  +4.24R
  Tanpa susulan      trade  20 · win   40% · total  +4.61R
  Tanpa kombinasi (hibrida 6 Nov) trade  22 · win   41% · total  +2.17R
  Tanpa hibrida (#40 saja) trade  21 · win   43% · total  -1.58R
  MR SELL lama 71,22 (sblm #40) trade  22 · win   36% · total  -3.37R
  Connors MA200 (#42) trade  22 · win   41% · total  +2.17R
  Connors MA100 (#42) trade  22 · win   41% · total  +2.17R
  Hibrida MA200 (#42b) trade  22 · win   41% · total  +2.17R
  MR saja            trade  17 · win   35% · total  -2.21R
  K6 saja            trade  10 · win   40% · total  +0.61R
  Juara lama (OCO)   trade  25 · win   40% · total  +9.58R
  KANDIDAT X010 rezim (27 Nov) trade  22 · win   41% · total  +5.69R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  25 · win   40% · total  +9.58R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  22 · win   41% · total  +6.49R
  KANDIDAT #93v2 + OCO adaptif trade  25 · win   40% · total  +9.58R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  33 · win   42% · total +11.99R
  PENANTANG          trade  21 · win   43% · total  -1.21R
  LIVE (catatan bot) trade  24 · total kotor  -2.50R
```
