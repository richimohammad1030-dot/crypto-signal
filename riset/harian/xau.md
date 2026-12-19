# Rutinitas harian XAU · Sun 20 Dec 2026 02:57 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra OK (0.7 mnt)
```
XAU candle: 32194 mulai 2021-07-01 s.d. 2026-12-18 20:00
```

### Unduh Dukascopy OK (26.7 mnt)
```
XAU Dukascopy candle: 70774 mulai 2015-01-01 s.d. 2026-12-18 21:00
```

### Susun data XAU (#97) OK
Dukascopy 11778 candle (s.d. 28 Nov) + Setra 281 candle 21 hari terakhir + 66 candle pengisi 3 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
139013 candle (lama 68237 + baru 70776)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 665 trade vs riset 665 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 414 REV 155) -> IDENTIK
xau_panjang.json: bot 3350 trade vs riset 3350 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 428 REV 457) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 3 · total +1.59R
- Mon 14 Dec 07:00 OCO BUY entry 3741.28 SL Mon 14 Dec 08:00 -1.00R → CELAH: OCO BUY searah tren H1, ATR rel 1.37, kena SL setelah 1 jam
- Fri 18 Dec 07:00 OCO SELL entry 3687.05 SL Fri 18 Dec 08:00 -1.00R → DATA: replay: BUY OCO
- Fri 18 Dec 09:00 REV BUY entry 3705.04 SL Fri 18 Dec 17:00 -1.00R → DATA: replay: tidak ada trade
Ringkasan penyebab SL: CELAH 1, DATA 2
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  47 · win   47% · total +15.69R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  32 · win   44% · total  +4.19R
  Tanpa susulan      trade  26 · win   46% · total  +4.92R
  Tanpa kombinasi (hibrida 6 Nov) trade  32 · win   44% · total  +2.80R
  Tanpa hibrida (#40 saja) trade  31 · win   45% · total  +1.23R
  MR SELL lama 71,22 (sblm #40) trade  32 · win   41% · total  -5.25R
  Connors MA200 (#42) trade  32 · win   44% · total  +2.80R
  Connors MA100 (#42) trade  32 · win   44% · total  +2.80R
  Hibrida MA200 (#42b) trade  32 · win   44% · total  +2.80R
  MR saja            trade  21 · win   43% · total  -3.16R
  K6 saja            trade  14 · win   43% · total  +5.30R
  Juara lama (OCO)   trade  35 · win   43% · total +13.60R
  KANDIDAT X010 rezim (27 Nov) trade  32 · win   44% · total  +7.17R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  35 · win   43% · total +13.60R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  32 · win   44% · total  +6.48R
  KANDIDAT #93v2 + OCO adaptif trade  35 · win   43% · total +13.60R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  47 · win   47% · total +15.69R
  PENANTANG          trade  31 · win   42% · total  -2.45R
  LIVE (catatan bot) trade  39 · total kotor  -5.72R
```
