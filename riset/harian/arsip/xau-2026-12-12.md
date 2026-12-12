# Rutinitas harian XAU · Sat 12 Dec 2026 15:27 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.7 mnt)
```
XAU candle: 32163 mulai 2021-07-01 s.d. 2026-12-11 21:00
```

### Unduh Dukascopy OK (12.0 mnt)
```
XAU Dukascopy candle: 70659 mulai 2015-01-01 s.d. 2026-12-11 21:00
```

### Susun data XAU (#97) OK
Dukascopy 11667 candle (s.d. 21 Nov) + Setra 315 candle 21 hari terakhir + 33 candle pengisi 4 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138903 candle (lama 68237 + baru 70666)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 657 trade vs riset 657 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 408 REV 153) -> IDENTIK
xau_panjang.json: bot 3343 trade vs riset 3343 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 423 REV 455) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 8 · SL: 5 · total -4.82R
- Mon 07 Dec 07:00 OCO BUY entry 3818.41 SL Mon 07 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.47, kena SL setelah 1 jam
- Tue 08 Dec 07:00 OCO SELL entry 3768.70 SL Tue 08 Dec 21:00 -1.00R → DATA: replay: BUY OCO
- Wed 09 Dec 07:00 OCO BUY entry 3768.23 SL Wed 09 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 0.89, kena SL setelah 1 jam
- Wed 09 Dec 09:00 REV SELL entry 3745.79 SL Wed 09 Dec 22:00 -1.00R → DATA: replay: tidak ada trade
- Fri 11 Dec 07:00 OCO SELL entry 3664.18 SL Fri 11 Dec 14:00 -1.00R → CELAH: OCO SELL lawan tren H1, ATR rel 1.36, kena SL setelah 7 jam
Ringkasan penyebab SL: CELAH 3, DATA 2
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  39 · win   56% · total +17.98R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  28 · win   57% · total +10.66R
  Tanpa susulan      trade  27 · win   56% · total +10.02R
  Tanpa kombinasi (hibrida 6 Nov) trade  28 · win   57% · total  +8.90R
  Tanpa hibrida (#40 saja) trade  26 · win   50% · total  -2.46R
  MR SELL lama 71,22 (sblm #40) trade  28 · win   50% · total  -0.60R
  Connors MA200 (#42) trade  28 · win   57% · total  +8.90R
  Connors MA100 (#42) trade  28 · win   57% · total  +8.90R
  Hibrida MA200 (#42b) trade  28 · win   57% · total  +8.90R
  MR saja            trade  21 · win   52% · total  +0.19R
  K6 saja            trade  14 · win   50% · total  +3.76R
  Juara lama (OCO)   trade  29 · win   52% · total +14.90R
  KANDIDAT X010 rezim (27 Nov) trade  28 · win   57% · total +11.88R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  30 · win   53% · total +14.94R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  28 · win   57% · total +10.82R
  KANDIDAT #93v2 + OCO adaptif trade  30 · win   53% · total +14.94R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  39 · win   56% · total +17.98R
  PENANTANG          trade  26 · win   54% · total  +1.10R
  LIVE (catatan bot) trade  32 · total kotor  -7.31R
```
