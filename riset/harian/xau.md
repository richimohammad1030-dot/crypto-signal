# Rutinitas harian XAU · Thu 31 Dec 2026 23:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Dukascopy OK (3.9 mnt)
```
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/04h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/04h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/05h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/05h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/02h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/31/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/00h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/31/04h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/04h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/06h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/31/05h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/04h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/31/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/04h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/31/07h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/31/06h_ticks.bi5
XAU (Dukascopy) candle: 70935 mulai 2015-01-01 s.d. 2026-12-31 01:00 · semua hari lengkap
```

### Susun data XAU OK
Dukascopy 12284 candle sejak 1 Des 2024 (Setra tidak dipakai lagi)

### Gabung 2004-skrg OK (0.0 mnt)
```
139172 candle (lama 68237 + baru 70935)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau.json: bot 573 trade vs riset 573 (KOMBO 66 MR 253 K6 108 SUS 68 OCO 0 REV 78) -> IDENTIK
xau_panjang.json: bot 3256 trade vs riset 3256 (KOMBO 423 MR 1281 K6 703 SUS 471 OCO 0 REV 378) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 6 · SL: 2 · total -0.80R
- Mon 28 Dec 07:00 K6 SELL entry 3622.39 SL Mon 28 Dec 08:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 0.67, kena SL setelah 1 jam · historis K6 searah tren: SL 55% dari 1234 trade
- Thu 31 Dec 09:00 SUS SELL entry 3531.28 SL Thu 31 Dec 10:00 -0.50R → DATA: replay: tidak ada trade
Ringkasan penyebab SL: CELAH 1, DATA 1
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.9 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  44 · win   41% · total  +5.27R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  36 · win   47% · total  +6.77R
  Tanpa susulan      trade  34 · win   47% · total  +7.14R
  Tanpa kombinasi (hibrida 6 Nov) trade  36 · win   47% · total  +4.41R
  Tanpa hibrida (#40 saja) trade  36 · win   53% · total  +2.37R
  MR SELL lama 71,22 (sblm #40) trade  37 · win   49% · total  +0.58R
  Connors MA200 (#42) trade  36 · win   47% · total  +4.41R
  Connors MA100 (#42) trade  36 · win   47% · total  +4.41R
  Hibrida MA200 (#42b) trade  36 · win   47% · total  +4.41R
  MR saja            trade  29 · win   48% · total  +2.07R
  K6 saja            trade  19 · win   32% · total  -3.19R
  Juara lama (OCO)   trade  43 · win   33% · total  +0.75R
  KANDIDAT X010 rezim (27 Nov) trade  36 · win   47% · total  +7.20R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  43 · win   33% · total  +0.75R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  36 · win   47% · total  +7.47R
  KANDIDAT #93v2 + OCO adaptif trade  43 · win   33% · total  +0.75R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  42 · win   40% · total  +5.55R
  PENANTANG          trade  36 · win   50% · total  +2.58R
  KANDIDAT #133c WF tahan-stres + monitor + risiko ex-ante (uji maju sejak 22 Des) trade  45 · win   42% · total  +3.89R
  KANDIDAT XAU-T8 (T1-T8 lolos di Dukascopy, sumber ke-2 gagal T7; uji maju sejak 23 Des) trade  45 · win   44% · total  +6.65R
  UJI MAJU sejak 22 Des · LIVE v2 (sejak 3 trade   8 · total  +0.11R
  UJI MAJU sejak 22 Des · KANDIDAT #133c W trade   8 · total  +0.06R
  UJI MAJU sejak 23 Des · KANDIDAT XAU-T8  trade   7 · total  -0.73R
  #133c pilihan & risiko per tahun: {2026: (('rez(1, 1) ID1.0', (0.75, 3, 0.25)), 0.8)}
  LIVE (catatan bot) trade  51 · total kotor  -6.51R
```

### Bibit XAU-T8 (ukuran sinyal besok) OK (0.3 mnt)
```
Bibit XAU-T8 s.d. 30 Dec 2026 23:00 WIB · set 2026, 2027 · ukuran besok 1.00 1.00 1.00 1.00 1.00 · rugi beruntun [1, 1, 1, 1, 1]
30 hari terakhir (mesin T8): 20 trade · +3.31R
```
