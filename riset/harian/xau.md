# Rutinitas harian XAU · Wed 02 Dec 2026 21:08 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.2 mnt)
```
XAU candle: 10977 mulai 2025-01-24 s.d. 2026-12-02 13:00
```

### Unduh Dukascopy OK (7.9 mnt)
```
XAU Dukascopy candle: 70476 mulai 2015-01-01 s.d. 2026-12-01 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11484 candle (s.d. 11 Nov) + Setra 355 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138727 candle (lama 68237 + baru 70490)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 647 trade vs riset 647 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 401 REV 150) -> IDENTIK
xau_panjang.json: bot 3331 trade vs riset 3331 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 415 REV 451) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 5 · SL: 4 · total -4.56R
- Fri 27 Nov 09:00 SUS SELL entry 3594.16 SL Fri 27 Nov 12:00 -1.00R → CELAH: SUS SELL searah tren H1, ATR rel 1.02, kena SL setelah 3 jam · historis SUS searah tren: SL 24% dari 695 trade
- Mon 30 Nov 08:00 OCO BUY entry 3703.28 SL Mon 30 Nov 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.22, kena SL setelah 0 jam
- Tue 01 Dec 07:00 OCO SELL entry 3619.30 SL Tue 01 Dec 13:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.98, kena SL setelah 6 jam
- Wed 02 Dec 07:00 OCO SELL entry 3594.05 SL Wed 02 Dec 15:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.99, kena SL setelah 8 jam
Ringkasan penyebab SL: CELAH 4
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  30 · win   43% · total +11.93R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  20 · win   40% · total  +2.11R
  Tanpa susulan      trade  18 · win   39% · total  +2.49R
  Tanpa kombinasi (hibrida 6 Nov) trade  20 · win   40% · total  +1.14R
  Tanpa hibrida (#40 saja) trade  19 · win   42% · total  -2.61R
  MR SELL lama 71,22 (sblm #40) trade  20 · win   35% · total  -4.40R
  Connors MA200 (#42) trade  20 · win   40% · total  +1.14R
  Connors MA100 (#42) trade  20 · win   40% · total  +1.14R
  Hibrida MA200 (#42b) trade  20 · win   40% · total  +1.14R
  MR saja            trade  15 · win   33% · total  -3.23R
  K6 saja            trade   9 · win   44% · total  +1.63R
  Juara lama (OCO)   trade  23 · win   43% · total +10.82R
  KANDIDAT X010 rezim (27 Nov) trade  20 · win   40% · total  +4.33R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  23 · win   43% · total +10.82R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  20 · win   40% · total  +3.73R
  KANDIDAT #93v2 + OCO adaptif trade  23 · win   43% · total +10.82R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  30 · win   43% · total +11.93R
  PENANTANG          trade  19 · win   42% · total  -1.98R
  LIVE (catatan bot) trade  21 · total kotor  -2.58R
```
