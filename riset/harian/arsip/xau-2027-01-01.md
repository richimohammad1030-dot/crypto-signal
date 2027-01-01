# Rutinitas harian XAU · Fri 01 Jan 2027 23:46 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Dukascopy OK (2.2 mnt)
```
Dukascopy gagal: <urlopen error timed out> afeed/XAUUSD/2026/11/25/BID_candles_min_1.bi5
Dukascopy gagal: <urlopen error timed out> afeed/XAUUSD/2026/11/25/BID_candles_min_1.bi5
Dukascopy gagal: <urlopen error timed out> afeed/XAUUSD/2026/11/25/BID_candles_min_1.bi5
XAU (Dukascopy) candle: 70955 mulai 2015-01-01 s.d. 2026-12-31 21:00 · hari gagal 1
```

### Susun data XAU OK
Dukascopy 12304 candle sejak 1 Des 2024 (Setra tidak dipakai lagi)

### Gabung 2004-skrg OK (0.0 mnt)
```
139192 candle (lama 68237 + baru 70955)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau.json: bot 575 trade vs riset 575 (KOMBO 66 MR 253 K6 108 SUS 69 OCO 0 REV 79) -> IDENTIK
xau_panjang.json: bot 3258 trade vs riset 3258 (KOMBO 423 MR 1281 K6 703 SUS 472 OCO 0 REV 379) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 6 · SL: 2 · total -0.80R
- Mon 28 Dec 07:00 K6 SELL entry 3622.39 SL Mon 28 Dec 08:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 0.67, kena SL setelah 1 jam · historis K6 searah tren: SL 55% dari 1234 trade
- Thu 31 Dec 09:00 SUS SELL entry 3531.28 SL Thu 31 Dec 10:00 -0.50R → CELAH: SUS SELL searah tren H1, ATR rel 0.83, kena SL setelah 1 jam · historis SUS searah tren: SL 24% dari 696 trade
Ringkasan penyebab SL: CELAH 2
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.7 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  46 · win   41% · total  +4.77R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  37 · win   46% · total  +5.76R
  Tanpa susulan      trade  34 · win   47% · total  +7.14R
  Tanpa kombinasi (hibrida 6 Nov) trade  37 · win   46% · total  +3.40R
  Tanpa hibrida (#40 saja) trade  36 · win   53% · total  +3.38R
  MR SELL lama 71,22 (sblm #40) trade  37 · win   49% · total  +1.59R
  Connors MA200 (#42) trade  37 · win   46% · total  +3.40R
  Connors MA100 (#42) trade  37 · win   46% · total  +3.40R
  Hibrida MA200 (#42b) trade  37 · win   46% · total  +3.40R
  MR saja            trade  29 · win   48% · total  +2.07R
  K6 saja            trade  19 · win   32% · total  -3.19R
  Juara lama (OCO)   trade  43 · win   33% · total  +0.75R
  KANDIDAT X010 rezim (27 Nov) trade  37 · win   46% · total  +6.95R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  43 · win   33% · total  +0.75R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  37 · win   46% · total  +6.96R
  KANDIDAT #93v2 + OCO adaptif trade  43 · win   33% · total  +0.75R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  44 · win   41% · total  +5.05R
  PENANTANG          trade  36 · win   50% · total  +4.27R
  KANDIDAT #133c WF tahan-stres + monitor + risiko ex-ante (uji maju sejak 22 Des) trade  47 · win   43% · total  +3.59R
  KANDIDAT XAU-T8 (T1-T8 lolos di Dukascopy, sumber ke-2 gagal T7; uji maju sejak 23 Des) trade  47 · win   45% · total  +6.16R
  UJI MAJU sejak 22 Des · LIVE v2 (sejak 3 trade  10 · total  -0.39R
  UJI MAJU sejak 22 Des · KANDIDAT #133c W trade  10 · total  -0.24R
  UJI MAJU sejak 23 Des · KANDIDAT XAU-T8  trade   9 · total  -1.23R
  #133c pilihan & risiko per tahun: {2026: (('rez(1, 1) ID1.0', (0.75, 3, 0.25)), 0.8)}
  LIVE (catatan bot) trade  51 · total kotor  -6.51R
```

### Bibit XAU-T8 (ukuran sinyal besok) OK (0.2 mnt)
```
Bibit XAU-T8 s.d. 31 Dec 2026 23:00 WIB · set 2026, 2027 · ukuran besok 2.00 2.00 2.00 2.00 2.00 · rugi beruntun [0, 0, 0, 0, 0]
30 hari terakhir (mesin T8): 21 trade · +2.57R
```
