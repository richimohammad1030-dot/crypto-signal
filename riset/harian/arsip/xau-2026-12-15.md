# Rutinitas harian XAU · Tue 15 Dec 2026 20:02 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.7 mnt)
```
XAU candle: 32263 mulai 2021-07-01 s.d. 2026-12-15 12:00
```

### Unduh Dukascopy OK (13.3 mnt)
```
XAU Dukascopy candle: 70683 mulai 2015-01-01 s.d. 2026-12-14 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11691 candle (s.d. 24 Nov) + Setra 354 candle 21 hari terakhir + 0 candle pengisi 0 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138933 candle (lama 68237 + baru 70696)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.1 mnt)
```
xau_replay.json: bot 661 trade vs riset 661 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 410 REV 155) -> IDENTIK
xau_panjang.json: bot 3345 trade vs riset 3345 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 424 REV 456) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 4 · total -3.42R
- Wed 09 Dec 07:00 OCO BUY entry 3768.23 SL Wed 09 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 0.79, kena SL setelah 1 jam
- Wed 09 Dec 09:00 REV SELL entry 3745.79 SL Wed 09 Dec 22:00 -1.00R → CELAH: REV SELL lawan tren H1, ATR rel 0.88, kena SL setelah 13 jam
- Fri 11 Dec 07:00 OCO SELL entry 3664.18 SL Fri 11 Dec 14:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 1.29, kena SL setelah 7 jam
- Mon 14 Dec 07:00 OCO BUY entry 3741.28 SL Mon 14 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.00, kena SL setelah 1 jam
Ringkasan penyebab SL: CELAH 4
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.2 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  43 · win   40% · total  +6.34R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  26 · win   50% · total  +7.43R
  Tanpa susulan      trade  24 · win   50% · total  +7.80R
  Tanpa kombinasi (hibrida 6 Nov) trade  26 · win   50% · total  +5.35R
  Tanpa hibrida (#40 saja) trade  26 · win   54% · total  +2.45R
  MR SELL lama 71,22 (sblm #40) trade  27 · win   48% · total  +0.66R
  Connors MA200 (#42) trade  26 · win   50% · total  +5.35R
  Connors MA100 (#42) trade  26 · win   50% · total  +5.35R
  Hibrida MA200 (#42b) trade  26 · win   50% · total  +5.35R
  MR saja            trade  21 · win   48% · total  +0.97R
  K6 saja            trade  14 · win   29% · total  -3.68R
  Juara lama (OCO)   trade  31 · win   35% · total  +4.42R
  KANDIDAT X010 rezim (27 Nov) trade  26 · win   50% · total  +7.85R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  31 · win   35% · total  +4.42R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  26 · win   50% · total  +8.09R
  KANDIDAT #93v2 + OCO adaptif trade  31 · win   35% · total  +4.42R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  43 · win   40% · total  +6.34R
  PENANTANG          trade  25 · win   52% · total  +2.62R
  LIVE (catatan bot) trade  34 · total kotor  -7.81R
```
