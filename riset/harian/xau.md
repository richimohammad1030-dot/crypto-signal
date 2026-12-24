# Rutinitas harian XAU · Thu 24 Dec 2026 23:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Dukascopy OK (10.1 mnt)
```
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/08h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/24/08h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/24/10h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/24/11h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/24/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/15h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/24/15h_ticks.bi5
XAU (Dukascopy) candle: 70860 mulai 2015-01-01 s.d. 2026-12-24 15:00 · semua hari lengkap
```

### Susun data XAU OK
Dukascopy 12209 candle sejak 1 Des 2024 (Setra tidak dipakai lagi)

### Gabung 2004-skrg OK (0.0 mnt)
```
139097 candle (lama 68237 + baru 70860)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.1 mnt)
```
xau.json: bot 569 trade vs riset 569 (KOMBO 66 MR 251 K6 107 SUS 68 OCO 0 REV 77) -> IDENTIK
xau_panjang.json: bot 3252 trade vs riset 3252 (KOMBO 423 MR 1279 K6 702 SUS 471 OCO 0 REV 377) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 8 · SL: 4 · total -1.99R
- Fri 18 Dec 07:00 OCO SELL entry 3687.05 SL Fri 18 Dec 08:00 -1.00R → DATA: replay: BUY KOMBO
- Fri 18 Dec 09:00 REV BUY entry 3705.04 SL Fri 18 Dec 17:00 -1.00R → DATA: replay: tidak ada trade
- Mon 21 Dec 07:00 OCO BUY entry 3676.40 SL Mon 21 Dec 09:00 -1.00R → DATA: replay: SELL MR
- Thu 24 Dec 08:00 K6 SELL entry 3609.65 SL Thu 24 Dec 09:00 -1.00R → CELAH: K6 SELL searah tren H1, ATR rel 0.70, kena SL setelah 1 jam · historis K6 searah tren: SL 55% dari 1233 trade
Ringkasan penyebab SL: DATA 3, CELAH 1
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (1.0 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  40 · win   42% · total  +5.64R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  33 · win   48% · total  +6.82R
  Tanpa susulan      trade  31 · win   48% · total  +7.19R
  Tanpa kombinasi (hibrida 6 Nov) trade  33 · win   48% · total  +4.46R
  Tanpa hibrida (#40 saja) trade  32 · win   53% · total  +2.16R
  MR SELL lama 71,22 (sblm #40) trade  33 · win   48% · total  +0.37R
  Connors MA200 (#42) trade  33 · win   48% · total  +4.46R
  Connors MA100 (#42) trade  33 · win   48% · total  +4.46R
  Hibrida MA200 (#42b) trade  33 · win   48% · total  +4.46R
  MR saja            trade  27 · win   48% · total  +1.10R
  K6 saja            trade  18 · win   33% · total  -2.17R
  Juara lama (OCO)   trade  39 · win   36% · total  +4.83R
  KANDIDAT X010 rezim (27 Nov) trade  33 · win   48% · total  +7.20R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  39 · win   36% · total  +4.83R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  33 · win   48% · total  +7.46R
  KANDIDAT #93v2 + OCO adaptif trade  39 · win   36% · total  +4.83R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  38 · win   42% · total  +5.93R
  PENANTANG          trade  32 · win   50% · total  +2.13R
  KANDIDAT #133c WF tahan-stres + monitor + risiko ex-ante (uji maju sejak 22 Des) trade  41 · win   44% · total  +4.12R
  KANDIDAT XAU-T8 (T1-T8 lolos di Dukascopy, sumber ke-2 gagal T7; uji maju sejak 23 Des) trade  41 · win   46% · total  +7.03R
  UJI MAJU sejak 22 Des · LIVE v2 (sejak 3 trade   4 · total  +0.48R
  UJI MAJU sejak 22 Des · KANDIDAT #133c W trade   4 · total  +0.29R
  UJI MAJU sejak 23 Des · KANDIDAT XAU-T8  trade   3 · total  -0.35R
  #133c pilihan & risiko per tahun: {2026: (('rez(1, 1) ID1.0', (0.75, 3, 0.25)), 0.8)}
  LIVE (catatan bot) trade  45 · total kotor  -5.71R
```
