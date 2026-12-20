# Rutinitas harian XAU · Mon 21 Dec 2026 03:18 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra GAGAL (4.5 mnt)
```
Traceback (most recent call last):
  File "/home/runner/work/crypto-signal/crypto-signal/riset/unduh_xau.py", line 28, in <module>
    print("XAU candle:", len(out), "mulai", time.strftime("%Y-%m-%d", time.gmtime(out[0][0])), "s.d.", time.strftime("%Y-%m-%d %H:%M", time.gmtime(out[-1][0])))
                                                                                  ~~~^^^
IndexError: list index out of range
```

### Unduh Dukascopy OK (16.7 mnt)
```
XAU Dukascopy candle: 70774 mulai 2015-01-01 s.d. 2026-12-18 21:00
```

### Susun data XAU (#97) OK
Dukascopy 11778 candle (s.d. 29 Nov) + Setra 0 candle 21 hari terakhir + 342 candle pengisi 15 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
139008 candle (lama 68237 + baru 70771)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 660 trade vs riset 660 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 411 REV 153) -> IDENTIK
xau_panjang.json: bot 3350 trade vs riset 3350 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 428 REV 457) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 3 · total +1.59R
- Mon 14 Dec 07:00 OCO BUY entry 3741.28 SL Mon 14 Dec 08:00 -1.00R → DATA: replay: tidak ada trade
- Fri 18 Dec 07:00 OCO SELL entry 3687.05 SL Fri 18 Dec 08:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 0.76, kena SL setelah 1 jam
- Fri 18 Dec 09:00 REV BUY entry 3705.04 SL Fri 18 Dec 17:00 -1.00R → CELAH: REV BUY searah tren H1, ATR rel 0.77, kena SL setelah 8 jam
Ringkasan penyebab SL: DATA 1, CELAH 2
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  42 · win   38% · total +10.46R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  26 · win   38% · total  +2.55R
  Tanpa susulan      trade  24 · win   38% · total  +2.92R
  Tanpa kombinasi (hibrida 6 Nov) trade  26 · win   38% · total  +0.46R
  Tanpa hibrida (#40 saja) trade  25 · win   40% · total  -3.28R
  MR SELL lama 71,22 (sblm #40) trade  26 · win   35% · total  -5.08R
  Connors MA200 (#42) trade  26 · win   38% · total  +0.46R
  Connors MA100 (#42) trade  26 · win   38% · total  +0.46R
  Hibrida MA200 (#42b) trade  26 · win   38% · total  +0.46R
  MR saja            trade  21 · win   33% · total  -3.92R
  K6 saja            trade  13 · win   38% · total  +1.43R
  Juara lama (OCO)   trade  32 · win   41% · total +10.46R
  KANDIDAT X010 rezim (27 Nov) trade  26 · win   38% · total  +4.04R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  32 · win   41% · total +10.46R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  26 · win   38% · total  +5.11R
  KANDIDAT #93v2 + OCO adaptif trade  32 · win   41% · total +10.46R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  42 · win   38% · total +10.46R
  PENANTANG          trade  25 · win   40% · total  -2.87R
  LIVE (catatan bot) trade  39 · total kotor  -5.72R
```
