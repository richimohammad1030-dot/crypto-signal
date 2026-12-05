# Rutinitas harian XAU · Sat 05 Dec 2026 06:32 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.7 mnt)
```
XAU candle: 32110 mulai 2021-07-01 s.d. 2026-12-04 21:00
```

### Unduh Dukascopy OK (6.9 mnt)
```
XAU Dukascopy candle: 70522 mulai 2015-01-01 s.d. 2026-12-03 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11530 candle (s.d. 13 Nov) + Setra 362 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138780 candle (lama 68237 + baru 70543)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 651 trade vs riset 651 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 404 REV 151) -> IDENTIK
xau_panjang.json: bot 3334 trade vs riset 3334 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 417 REV 452) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 4 · total -3.48R
- Mon 30 Nov 08:00 OCO BUY entry 3703.28 SL Mon 30 Nov 08:00 -1.00R → DATA: replay: tidak ada trade
- Tue 01 Dec 07:00 OCO SELL entry 3619.30 SL Tue 01 Dec 13:00 -1.00R → DATA: replay: tidak ada trade
- Wed 02 Dec 07:00 OCO SELL entry 3594.05 SL Wed 02 Dec 15:00 -1.00R → DATA: replay: tidak ada trade
- Thu 03 Dec 07:00 OCO SELL entry 3641.72 SL Thu 03 Dec 08:00 -1.00R → DATA: replay: tidak ada trade
Ringkasan penyebab SL: DATA 4
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  33 · win   48% · total +12.12R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  23 · win   52% · total  +6.40R
  Tanpa susulan      trade  20 · win   50% · total  +5.51R
  Tanpa kombinasi (hibrida 6 Nov) trade  23 · win   52% · total  +4.53R
  Tanpa hibrida (#40 saja) trade  23 · win   52% · total  +0.66R
  MR SELL lama 71,22 (sblm #40) trade  23 · win   48% · total  -1.01R
  Connors MA200 (#42) trade  23 · win   52% · total  +4.53R
  Connors MA100 (#42) trade  23 · win   52% · total  +4.53R
  Hibrida MA200 (#42b) trade  23 · win   52% · total  +4.53R
  MR saja            trade  17 · win   47% · total  -1.11R
  K6 saja            trade  10 · win   30% · total  -0.21R
  Juara lama (OCO)   trade  25 · win   44% · total  +9.96R
  KANDIDAT X010 rezim (27 Nov) trade  23 · win   52% · total  +5.50R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  25 · win   44% · total  +9.96R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  23 · win   52% · total  +7.06R
  KANDIDAT #93v2 + OCO adaptif trade  25 · win   44% · total  +9.96R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  33 · win   48% · total +12.12R
  PENANTANG          trade  23 · win   52% · total  +0.76R
  LIVE (catatan bot) trade  24 · total kotor  -2.50R
```
