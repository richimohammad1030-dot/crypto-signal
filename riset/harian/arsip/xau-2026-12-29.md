# Rutinitas harian XAU · Tue 29 Dec 2026 23:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Dukascopy OK (3.2 mnt)
```
Dukascopy HTTP 503 afeed/XAUUSD/2026/11/25/BID_candles_min_1.bi5
Dukascopy HTTP 503 afeed/XAUUSD/2026/11/25/BID_candles_min_1.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/29/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/29/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/29/03h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/29/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/29/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/29/03h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/29/01h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/29/01h_ticks.bi5
XAU (Dukascopy) candle: 70903 mulai 2015-01-01 s.d. 2026-12-29 15:00 · semua hari lengkap
```

### Susun data XAU OK
Dukascopy 12252 candle sejak 1 Des 2024 (Setra tidak dipakai lagi)

### Gabung 2004-skrg OK (0.0 mnt)
```
139140 candle (lama 68237 + baru 70903)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.1 mnt)
```
xau.json: bot 572 trade vs riset 572 (KOMBO 66 MR 252 K6 108 SUS 68 OCO 0 REV 78) -> IDENTIK
xau_panjang.json: bot 3255 trade vs riset 3255 (KOMBO 423 MR 1280 K6 703 SUS 471 OCO 0 REV 378) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 6 · SL: 2 · total -0.58R
- Thu 24 Dec 08:00 K6 SELL entry 3609.65 SL Thu 24 Dec 09:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 0.70, kena SL setelah 1 jam · historis K6 searah tren: SL 55% dari 1234 trade
- Mon 28 Dec 07:00 K6 SELL entry 3622.39 SL Mon 28 Dec 08:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 0.67, kena SL setelah 1 jam · historis K6 searah tren: SL 55% dari 1234 trade
Ringkasan penyebab SL: CELAH 2
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (1.0 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  43 · win   42% · total  +5.32R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  35 · win   49% · total  +6.88R
  Tanpa susulan      trade  33 · win   48% · total  +7.25R
  Tanpa kombinasi (hibrida 6 Nov) trade  35 · win   49% · total  +4.52R
  Tanpa hibrida (#40 saja) trade  34 · win   53% · total  +2.23R
  MR SELL lama 71,22 (sblm #40) trade  35 · win   49% · total  +0.43R
  Connors MA200 (#42) trade  35 · win   49% · total  +4.52R
  Connors MA100 (#42) trade  35 · win   49% · total  +4.52R
  Hibrida MA200 (#42b) trade  35 · win   49% · total  +4.52R
  MR saja            trade  28 · win   50% · total  +2.18R
  K6 saja            trade  19 · win   32% · total  -3.19R
  Juara lama (OCO)   trade  41 · win   34% · total  +2.79R
  KANDIDAT X010 rezim (27 Nov) trade  35 · win   49% · total  +7.25R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  41 · win   34% · total  +2.79R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  35 · win   49% · total  +7.52R
  KANDIDAT #93v2 + OCO adaptif trade  41 · win   34% · total  +2.79R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  41 · win   41% · total  +5.60R
  PENANTANG          trade  34 · win   50% · total  +2.41R
  KANDIDAT #133c WF tahan-stres + monitor + risiko ex-ante (uji maju sejak 22 Des) trade  44 · win   43% · total  +3.92R
  KANDIDAT XAU-T8 (T1-T8 lolos di Dukascopy, sumber ke-2 gagal T7; uji maju sejak 23 Des) trade  44 · win   45% · total  +6.71R
  UJI MAJU sejak 22 Des · LIVE v2 (sejak 3 trade   7 · total  +0.16R
  UJI MAJU sejak 22 Des · KANDIDAT #133c W trade   7 · total  +0.09R
  UJI MAJU sejak 23 Des · KANDIDAT XAU-T8  trade   6 · total  -0.68R
  #133c pilihan & risiko per tahun: {2026: (('rez(1, 1) ID1.0', (0.75, 3, 0.25)), 0.8)}
  LIVE (catatan bot) trade  48 · total kotor  -5.98R
```

### Bibit XAU-T8 (ukuran sinyal besok) OK (0.3 mnt)
```
Bibit XAU-T8 s.d. 29 Dec 2026 23:00 WIB · set 2026, 2027 · ukuran besok 1.00 1.00 1.00 1.00 1.00 · rugi beruntun [0, 0, 0, 0, 0]
30 hari terakhir (mesin T8): 21 trade · +3.50R
```
