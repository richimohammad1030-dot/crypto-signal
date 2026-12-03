# Rutinitas harian XAU · Fri 04 Dec 2026 01:29 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.6 mnt)
```
XAU candle: 32085 mulai 2021-07-01 s.d. 2026-12-03 17:00
```

### Unduh Dukascopy OK (5.4 mnt)
```
XAU Dukascopy candle: 70499 mulai 2015-01-01 s.d. 2026-12-02 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11507 candle (s.d. 12 Nov) + Setra 359 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138754 candle (lama 68237 + baru 70517)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 650 trade vs riset 650 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 403 REV 151) -> IDENTIK
xau_panjang.json: bot 3332 trade vs riset 3332 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 416 REV 451) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 5 · total -4.28R
- Fri 27 Nov 09:00 SUS SELL entry 3594.16 SL Fri 27 Nov 12:00 -1.00R → CELAH: SUS SELL searah tren H1, ATR rel 1.02, kena SL setelah 3 jam · historis SUS searah tren: SL 24% dari 695 trade
- Mon 30 Nov 08:00 OCO BUY entry 3703.28 SL Mon 30 Nov 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.22, kena SL setelah 0 jam
- Tue 01 Dec 07:00 OCO SELL entry 3619.30 SL Tue 01 Dec 13:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.98, kena SL setelah 6 jam
- Wed 02 Dec 07:00 OCO SELL entry 3594.05 SL Wed 02 Dec 15:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.99, kena SL setelah 8 jam
- Thu 03 Dec 07:00 OCO SELL entry 3641.72 SL Thu 03 Dec 08:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.86, kena SL setelah 1 jam
Ringkasan penyebab SL: CELAH 5
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  32 · win   44% · total +12.21R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  21 · win   43% · total  +5.24R
  Tanpa susulan      trade  19 · win   42% · total  +5.62R
  Tanpa kombinasi (hibrida 6 Nov) trade  21 · win   43% · total  +3.16R
  Tanpa hibrida (#40 saja) trade  20 · win   45% · total  -0.59R
  MR SELL lama 71,22 (sblm #40) trade  21 · win   38% · total  -2.38R
  Connors MA200 (#42) trade  21 · win   43% · total  +3.16R
  Connors MA100 (#42) trade  21 · win   43% · total  +3.16R
  Hibrida MA200 (#42b) trade  21 · win   43% · total  +3.16R
  MR saja            trade  16 · win   38% · total  -1.21R
  K6 saja            trade  10 · win   40% · total  +0.61R
  Juara lama (OCO)   trade  24 · win   42% · total  +9.81R
  KANDIDAT X010 rezim (27 Nov) trade  21 · win   43% · total  +5.93R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  24 · win   42% · total  +9.81R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  21 · win   43% · total  +6.99R
  KANDIDAT #93v2 + OCO adaptif trade  24 · win   42% · total  +9.81R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  32 · win   44% · total +12.21R
  PENANTANG          trade  20 · win   45% · total  -0.22R
  LIVE (catatan bot) trade  23 · total kotor  -2.30R
```
