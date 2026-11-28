# Rutinitas harian XAU · Sun 29 Nov 2026 05:36 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.2 mnt)
```
XAU candle: 9427 mulai 2025-01-20 s.d. 2026-11-27 21:00
```

### Unduh Dukascopy OK (16.4 mnt)
```
XAU Dukascopy candle: 70429 mulai 2015-01-01 s.d. 2026-11-27 19:00
```

### Gabung 2004-skrg OK (0.0 mnt)
```
137105 candle (lama 68237 + baru 68868)
```

### Replay kesetaraan (wajib IDENTIK) GAGAL (0.0 mnt)
```
xau_replay.json: bot 359 trade vs riset 363 (KOMBO 12 MR 150 K6 37 SUS 19 OCO 145) -> BEDA 186
xau_panjang.json: bot 2878 trade vs riset 2878 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 413) -> IDENTIK
KESIMPULAN: BEDA - jangan pasang
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 4 · SL: 4 · total -3.92R
- Mon 23 Nov 07:00 MR SELL entry 3584.20 SL Mon 23 Nov 21:00 -1.00R → DATA: replay: tidak ada trade
- Tue 24 Nov 07:00 MR BUY entry 3631.66 SL Tue 24 Nov 22:00 -0.92R → DATA: replay: SELL MR
- Wed 25 Nov 07:00 K6 SELL entry 3546.55 SL Wed 25 Nov 09:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 1.42, kena SL setelah 2 jam · historis K6 searah tren: SL 55% dari 1204 trade
- Fri 27 Nov 09:00 SUS SELL entry 3594.16 SL Fri 27 Nov 12:00 -1.00R → DATA: replay: tidak ada trade
Ringkasan penyebab SL: DATA 3, CELAH 1
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  16 · win   62% · total +12.11R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  19 · win   63% · total +11.01R
  Tanpa susulan      trade  19 · win   63% · total +11.01R
  Tanpa kombinasi (hibrida 6 Nov) trade  19 · win   68% · total +12.14R
  Tanpa hibrida (#40 saja) trade  19 · win   53% · total  +4.55R
  MR SELL lama 71,22 (sblm #40) trade  19 · win   58% · total  +6.81R
  Connors MA200 (#42) trade  19 · win   68% · total +12.14R
  Connors MA100 (#42) trade  19 · win   68% · total +12.14R
  Hibrida MA200 (#42b) trade  19 · win   68% · total +12.14R
  MR saja            trade  13 · win   54% · total  +2.66R
  K6 saja            trade  12 · win   50% · total  +6.00R
  Juara lama (OCO)   trade  16 · win   62% · total +12.11R
  KANDIDAT X010 rezim (27 Nov) trade  19 · win   63% · total +12.67R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  19 · win   63% · total +12.63R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  19 · win   63% · total +11.66R
  KANDIDAT #93v2 + OCO adaptif trade  19 · win   63% · total +12.63R
  PENANTANG          trade  19 · win   53% · total  +6.79R
  LIVE (catatan bot) trade  17 · total kotor  +0.98R
```
