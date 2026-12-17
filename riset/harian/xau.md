# Rutinitas harian XAU · Fri 18 Dec 2026 03:48 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Setra GAGAL (4.5 mnt)
```
Traceback (most recent call last):
  File "/home/runner/work/crypto-signal/crypto-signal/riset/unduh_xau.py", line 28, in <module>
    print("XAU candle:", len(out), "mulai", time.strftime("%Y-%m-%d", time.gmtime(out[0][0])), "s.d.", time.strftime("%Y-%m-%d %H:%M", time.gmtime(out[-1][0])))
                                                                                  ~~~^^^
IndexError: list index out of range
```

### Unduh Dukascopy OK (25.6 mnt)
```
XAU Dukascopy candle: 70729 mulai 2015-01-01 s.d. 2026-12-16 23:00
```

### Susun data XAU (#97) OK
Dukascopy 11737 candle (s.d. 26 Nov) + Setra 0 candle 21 hari terakhir + 338 candle pengisi 15 hari bolong

### Gabung 2004-skrg OK (0.0 mnt)
```
138963 candle (lama 68237 + baru 70726)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 657 trade vs riset 657 (KOMBO 13 MR 40 K6 23 SUS 20 OCO 409 REV 152) -> IDENTIK
xau_panjang.json: bot 3347 trade vs riset 3347 (KOMBO 367 MR 1060 K6 617 SUS 421 OCO 426 REV 456) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 2 · total +2.52R
- Fri 11 Dec 07:00 OCO SELL entry 3664.18 SL Fri 11 Dec 14:00 -1.00R → CELAH: OCO SELL searah tren H1, ATR rel 1.29, kena SL setelah 7 jam
- Mon 14 Dec 07:00 OCO BUY entry 3741.28 SL Mon 14 Dec 08:00 -1.00R → DATA: replay: tidak ada trade
Ringkasan penyebab SL: CELAH 1, DATA 1
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) OK (0.1 mnt)
```
Sejak 02 Nov 2026 (biaya 0,40 USD/trade):
  LIVE v2 (sejak 30 Nov 2026) trade  39 · win   41% · total +12.70R
  Mesin dasar (KOMBO SL 2,0, tanpa lapisan v2) trade  24 · win   42% · total  +3.80R
  Tanpa susulan      trade  22 · win   41% · total  +4.17R
  Tanpa kombinasi (hibrida 6 Nov) trade  24 · win   42% · total  +1.71R
  Tanpa hibrida (#40 saja) trade  23 · win   43% · total  -2.04R
  MR SELL lama 71,22 (sblm #40) trade  24 · win   38% · total  -3.83R
  Connors MA200 (#42) trade  24 · win   42% · total  +1.71R
  Connors MA100 (#42) trade  24 · win   42% · total  +1.71R
  Hibrida MA200 (#42b) trade  24 · win   42% · total  +1.71R
  MR saja            trade  19 · win   37% · total  -2.67R
  K6 saja            trade  12 · win   42% · total  +2.45R
  Juara lama (OCO)   trade  30 · win   43% · total +11.70R
  KANDIDAT X010 rezim (27 Nov) trade  24 · win   42% · total  +5.17R
  KANDIDAT X010 + OCO adaptif (27 Nov) trade  30 · win   43% · total +11.70R
  KANDIDAT #93v2 tanpa OCO (P 0,93) trade  24 · win   42% · total  +6.24R
  KANDIDAT #93v2 + OCO adaptif trade  30 · win   43% · total +11.70R
  PERLU-DATA #90 v2 tanpa MR BUY lawan tren ATRrel 1-1,3 (30 Nov) trade  39 · win   41% · total +12.70R
  PENANTANG          trade  23 · win   43% · total  -1.58R
  LIVE (catatan bot) trade  37 · total kotor  -3.72R
```
