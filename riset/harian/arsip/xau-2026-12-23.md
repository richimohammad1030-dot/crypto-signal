# Rutinitas harian XAU · Wed 23 Dec 2026 23:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Dukascopy OK (16.5 mnt)
```
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/00h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/23/01h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/23/01h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/23/06h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/08h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/08h_ticks.bi5
Dukascopy gagal: The read operation timed out .com/datafeed/XAUUSD/2026/11/23/08h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/08h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/08h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/23/09h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/23/11h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/23/11h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/23/11h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/23/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/23/13h_ticks.bi5
XAU (Dukascopy) candle: 70834 mulai 2015-01-01 s.d. 2026-12-23 12:00 · semua hari lengkap
```

### Susun data XAU OK
Dukascopy 12183 candle sejak 1 Des 2024 (Setra tidak dipakai lagi)

### Gabung 2004-skrg OK (0.0 mnt)
```
139071 candle (lama 68237 + baru 70834)
```

### Replay kesetaraan (wajib IDENTIK) GAGAL (0.1 mnt)
```
xau.json: bot 566 trade vs riset 567 (KOMBO 66 MR 251 K6 106 SUS 68 OCO 0 REV 76) -> BEDA 1
  hanya bot  : []
  hanya riset: [('2026-12-23 00:00', 'MR')]
  data: 12183 candle 2024-12-01 23:00 s.d. 2026-12-23 12:00 · duplikat 0 · tidak urut 0 · candle datar 0
xau_panjang.json: bot 3249 trade vs riset 3250 (KOMBO 423 MR 1279 K6 701 SUS 471 OCO 0 REV 376) -> BEDA 1
  hanya bot  : []
  hanya riset: [('2026-12-23 00:00', 'MR')]
  data: 70834 candle 2015-01-01 23:00 s.d. 2026-12-23 12:00 · duplikat 0 · tidak urut 0 · candle datar 0
KESIMPULAN: BEDA - jangan pasang
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 3 · total -1.20R
- Fri 18 Dec 07:00 OCO SELL entry 3687.05 SL Fri 18 Dec 08:00 -1.00R → DATA: replay: BUY KOMBO
- Fri 18 Dec 09:00 REV BUY entry 3705.04 SL Fri 18 Dec 17:00 -1.00R → DATA: replay: tidak ada trade
- Mon 21 Dec 07:00 OCO BUY entry 3676.40 SL Mon 21 Dec 09:00 -1.00R → DATA: replay: SELL MR
Ringkasan penyebab SL: DATA 3
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.9 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  38 · win   45% · total  +6.13R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  32 · win   50% · total  +7.29R
  Tanpa susulan      trade  30 · win   50% · total  +7.66R
  Tanpa kombinasi (hibrida 6 Nov) trade  32 · win   50% · total  +4.93R
  Tanpa hibrida (#40 saja) trade  31 · win   52% · total  +1.18R
  MR SELL lama 71,22 (sblm #40) trade  32 · win   47% · total  -0.61R
  Connors MA200 (#42) trade  32 · win   50% · total  +4.93R
  Connors MA100 (#42) trade  32 · win   50% · total  +4.93R
  Hibrida MA200 (#42b) trade  32 · win   50% · total  +4.93R
  MR saja            trade  27 · win   48% · total  +0.55R
  K6 saja            trade  17 · win   35% · total  -1.15R
  Juara lama (OCO)   trade  38 · win   37% · total  +5.85R
  KANDIDAT X010 rezim (27 Nov) trade  32 · win   50% · total  +7.67R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  38 · win   37% · total  +5.85R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  32 · win   50% · total  +7.93R
  KANDIDAT #93v2 + OCO adaptif trade  38 · win   37% · total  +5.85R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  36 · win   44% · total  +6.42R
  PENANTANG          trade  31 · win   52% · total  +2.49R
  KANDIDAT #133c WF tahan-stres + monitor + risiko ex-ante (uji maju sejak 22 Des) trade  39 · win   46% · total  +4.41R
  KANDIDAT XAU-T8 (T1-T8 lolos di Dukascopy, sumber ke-2 gagal T7; uji maju sejak 23 Des) trade  39 · win   49% · total  +7.52R
  UJI MAJU sejak 22 Des · LIVE v2 (sejak 3 trade   2 · total  +0.97R
  UJI MAJU sejak 22 Des · KANDIDAT #133c W trade   2 · total  +0.58R
  UJI MAJU sejak 23 Des · KANDIDAT XAU-T8  trade   1 · total  +0.13R
  #133c pilihan & risiko per tahun: {2026: (('rez(1, 1) ID1.0', (0.75, 3, 0.25)), 0.8)}
  LIVE (catatan bot) trade  43 · total kotor  -4.72R
```
