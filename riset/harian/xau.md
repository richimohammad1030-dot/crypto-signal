# Rutinitas harian XAU · Wed 23 Dec 2026 01:58 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Dukascopy OK (14.9 mnt)
```
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/00h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/02h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/02h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/22/06h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/22/07h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/10h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/10h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/11h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/12h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/12h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/12h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/13h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/14h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/14h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/15h_ticks.bi5
Dukascopy HTTP 503 .com/datafeed/XAUUSD/2026/11/22/16h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/22/16h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/22/16h_ticks.bi5
Dukascopy gagal: <urlopen error [Errno 104] Connection reset by peer> .com/datafeed/XAUUSD/2026/11/22/16h_ticks.bi5
Dukascopy gagal: <urlopen error timed out> .com/datafeed/XAUUSD/2026/11/22/17h_ticks.bi5
XAU (Dukascopy) candle: 70816 mulai 2015-01-01 s.d. 2026-12-22 17:00 · semua hari lengkap
```

### Susun data XAU OK
Dukascopy 12165 candle sejak 1 Des 2024 (Setra tidak dipakai lagi)

### Gabung 2004-skrg OK (0.0 mnt)
```
139053 candle (lama 68237 + baru 70816)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 566 trade vs riset 566 (KOMBO 66 MR 250 K6 106 SUS 68 OCO 0 REV 76) -> IDENTIK
xau_panjang.json: bot 3249 trade vs riset 3249 (KOMBO 423 MR 1278 K6 701 SUS 471 OCO 0 REV 376) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 3 · total +1.21R
- Fri 18 Dec 07:00 OCO SELL entry 3687.05 SL Fri 18 Dec 08:00 -1.00R → DATA: replay: BUY KOMBO
- Fri 18 Dec 09:00 REV BUY entry 3705.04 SL Fri 18 Dec 17:00 -1.00R → DATA: replay: tidak ada trade
- Mon 21 Dec 07:00 OCO BUY entry 3676.40 SL Mon 21 Dec 09:00 -1.00R → DATA: replay: SELL MR
Ringkasan penyebab SL: DATA 3
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.5 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  37 · win   43% · total  +6.00R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  31 · win   48% · total  +7.16R
  Tanpa susulan      trade  29 · win   48% · total  +7.53R
  Tanpa kombinasi (hibrida 6 Nov) trade  31 · win   48% · total  +4.80R
  Tanpa hibrida (#40 saja) trade  30 · win   50% · total  +1.05R
  MR SELL lama 71,22 (sblm #40) trade  31 · win   45% · total  -0.74R
  Connors MA200 (#42) trade  31 · win   48% · total  +4.80R
  Connors MA100 (#42) trade  31 · win   48% · total  +4.80R
  Hibrida MA200 (#42b) trade  31 · win   48% · total  +4.80R
  MR saja            trade  26 · win   46% · total  +0.41R
  K6 saja            trade  17 · win   35% · total  -1.15R
  Juara lama (OCO)   trade  37 · win   38% · total  +6.87R
  KANDIDAT X010 rezim (27 Nov) trade  31 · win   48% · total  +7.53R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  37 · win   38% · total  +6.87R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  31 · win   48% · total  +7.80R
  KANDIDAT #93v2 + OCO adaptif trade  37 · win   38% · total  +6.87R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  35 · win   43% · total  +6.28R
  PENANTANG          trade  30 · win   50% · total  +2.33R
  KANDIDAT #133c WF tahan-stres + monitor + risiko ex-ante (uji maju sejak 22 Des) trade  38 · win   45% · total  +4.33R
  KANDIDAT XAU-T8 (T1-T8 lolos di Dukascopy, sumber ke-2 gagal T7; uji maju sejak 23 Des) trade  38 · win   47% · total  +7.39R
  UJI MAJU sejak 22 Des · LIVE v2 (sejak 3 trade   1 · total  +0.84R
  UJI MAJU sejak 22 Des · KANDIDAT #133c W trade   1 · total  +0.50R
  UJI MAJU sejak 23 Des · KANDIDAT XAU-T8  trade   0 · total  +0.00R
  #133c pilihan & risiko per tahun: {2026: (('rez(1, 1) ID1.0', (0.75, 3, 0.25)), 0.8)}
  LIVE (catatan bot) trade  42 · total kotor  -5.39R
```
