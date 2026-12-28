# Rutinitas harian XAU · Mon 28 Dec 2026 23:46 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Dukascopy OK (3.6 mnt)
```
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/03h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/01h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/03h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/01h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/03h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/04h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/28/01h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/01h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/07h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/07h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/07h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/08h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/01h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/08h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/09h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/09h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/09h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/09h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/10h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/09h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/10h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/12h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/10h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/09h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/10h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/10h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/28/11h_ticks.bi5
XAU (Dukascopy) candle: 70873 mulai 2015-01-01 s.d. 2026-12-28 08:00 · semua hari lengkap
```

### Susun data XAU OK
Dukascopy 12222 candle sejak 1 Des 2024 (Setra tidak dipakai lagi)

### Gabung 2004-skrg OK (0.0 mnt)
```
139110 candle (lama 68237 + baru 70873)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau.json: bot 570 trade vs riset 570 (KOMBO 66 MR 251 K6 108 SUS 68 OCO 0 REV 77) -> IDENTIK
xau_panjang.json: bot 3253 trade vs riset 3253 (KOMBO 423 MR 1279 K6 703 SUS 471 OCO 0 REV 377) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 6 · SL: 2 · total -0.81R
- Thu 24 Dec 08:00 K6 SELL entry 3609.65 SL Thu 24 Dec 09:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 0.70, kena SL setelah 1 jam · historis K6 searah tren: SL 55% dari 1234 trade
- Mon 28 Dec 07:00 K6 SELL entry 3622.39 SL Mon 28 Dec 08:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 0.67, kena SL setelah 1 jam · historis K6 searah tren: SL 55% dari 1234 trade
Ringkasan penyebab SL: CELAH 2
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.6 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  41 · win   41% · total  +4.62R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  34 · win   47% · total  +5.80R
  Tanpa susulan      trade  32 · win   47% · total  +6.17R
  Tanpa kombinasi (hibrida 6 Nov) trade  34 · win   47% · total  +3.44R
  Tanpa hibrida (#40 saja) trade  33 · win   52% · total  +1.15R
  MR SELL lama 71,22 (sblm #40) trade  34 · win   47% · total  -0.64R
  Connors MA200 (#42) trade  34 · win   47% · total  +3.44R
  Connors MA100 (#42) trade  34 · win   47% · total  +3.44R
  Hibrida MA200 (#42b) trade  34 · win   47% · total  +3.44R
  MR saja            trade  27 · win   48% · total  +1.10R
  K6 saja            trade  19 · win   32% · total  -3.19R
  Juara lama (OCO)   trade  40 · win   35% · total  +3.81R
  KANDIDAT X010 rezim (27 Nov) trade  34 · win   47% · total  +6.18R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  40 · win   35% · total  +3.81R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  34 · win   47% · total  +6.44R
  KANDIDAT #93v2 + OCO adaptif trade  40 · win   35% · total  +3.81R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  39 · win   41% · total  +4.91R
  PENANTANG          trade  33 · win   48% · total  +1.12R
  KANDIDAT #133c WF tahan-stres + monitor + risiko ex-ante (uji maju sejak 22 Des) trade  42 · win   43% · total  +3.50R
  KANDIDAT XAU-T8 (T1-T8 lolos di Dukascopy, sumber ke-2 gagal T7; uji maju sejak 23 Des) trade  42 · win   45% · total  +6.01R
  UJI MAJU sejak 22 Des · LIVE v2 (sejak 3 trade   5 · total  -0.54R
  UJI MAJU sejak 22 Des · KANDIDAT #133c W trade   5 · total  -0.32R
  UJI MAJU sejak 23 Des · KANDIDAT XAU-T8  trade   4 · total  -1.38R
  #133c pilihan & risiko per tahun: {2026: (('rez(1, 1) ID1.0', (0.75, 3, 0.25)), 0.8)}
  LIVE (catatan bot) trade  47 · total kotor  -7.08R
```

### Bibit XAU-T8 (ukuran sinyal besok) OK (0.2 mnt)
```
Bibit XAU-T8 s.d. 24 Dec 2026 23:00 WIB · set 2026, 2027 · ukuran besok 1.00 1.00 1.00 1.00 1.00 · rugi beruntun [2, 2, 2, 2, 2]
30 hari terakhir (mesin T8): 18 trade · +3.78R
```
