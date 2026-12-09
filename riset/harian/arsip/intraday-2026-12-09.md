# Rutinitas harian INTRADAY · Wed 09 Dec 2026 09:09 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh 15 menit OK (1.7 mnt)
```
BNB     candle 15m  243121
ETH     candle 15m  243121
BTC     candle 15m  243121
SOL     candle 15m  221748
XRP     candle 15m  243121
TRX     candle 15m  243121
HYPE    candle 15m    7261
ZEC     candle 15m  243121
DOGE    candle 15m  243121
LINK    candle 15m  243121
NEAR    candle 15m  215608
ADA     candle 15m  243121
XLM     candle 15m  243121
LTC     candle 15m  243121
BCH     candle 15m  243121
UNI     candle 15m  218208
SUI     candle 15m  126297
AVAX    candle 15m  217714
GRAM    candle 15m   15337
TAO     candle 15m   93273
SHIB    candle 15m  195678
HBAR    candle 15m  243121
ENA     candle 15m   94153
AAVE    candle 15m  215520
QNT     candle 15m  188018
ONDO    candle 15m   58225
PUMP    candle 15m   43543
ASTER   candle 15m   41145
DOT     candle 15m  221008
WLFI    candle 15m   44501
WLD     candle 15m  118437
SKY     candle 15m   42985
PEPE    candle 15m  126081
ICP     candle 15m  195622
ARB     candle 15m  130216
MORPHO  candle 15m   41421
ETC     candle 15m  243121
JST     candle 15m  221748
ALGO    candle 15m  243121
POL     candle 15m   78401
JUP     candle 15m  100073
RENDER  candle 15m   83113
ATOM    candle 15m  243121
FIL     candle 15m  215464
INJ     candle 15m  214940
AERO    candle 15m   13865
ZRO     candle 15m   86549
CAKE    candle 15m  203344
APT     candle 15m  145152
NIGHT   candle 15m   26155
```

### Penyebab SL 7 hari + kesetaraan OK (1.3 mnt)
```
Trade live tutup 7 hari terakhir: 8 · SL: 5 · total -3.17R
Kesetaraan sejak 2026-10-30T09:00 UTC: live 26 trade (+2.69R) · replay 29 trade (+3.00R) · beda 0 · hanya replay 3
  HANYA REPLAY SKY B-short isi Tue 17 Nov 18:30 SL -1.03R
  HANYA REPLAY MORPHO B-short isi Tue 24 Nov 11:30 TP +0.65R
  HANYA REPLAY ATOM B-short isi Thu 26 Nov 14:15 TP +0.65R
- BTC B-short isi Sun 06 Dec 10:15 @ 44397 SL Sun 06 Dec 19:45 -1.02R → LONJAKAN: candle SL 4.7 ATR · BTC ikut (pasar)
- ETH B-short isi Sun 06 Dec 09:45 @ 1370 SL Sun 06 Dec 19:45 -1.02R → LONJAKAN: candle SL 4.0 ATR · BTC ikut (pasar)
- BNB B-short isi Sun 06 Dec 09:00 @ 436.092 SL Sun 06 Dec 19:45 -1.02R → LONJAKAN: candle SL 5.0 ATR · BTC ikut (pasar)
- ETH B-short isi Mon 07 Dec 09:00 @ 1456.37 SL Mon 07 Dec 12:15 -1.04R → CELAH: B-short, BTC searah, ATR rel rendah, SL setelah 3.2 jam · historis kondisi sama: SL 41% dari 17 (modul 32%) → PERLU DICEK
- BTC B-short isi Mon 07 Dec 09:00 @ 47294.3 SL Mon 07 Dec 15:45 -1.03R → CELAH: B-short, BTC searah, ATR rel rendah, SL setelah 6.8 jam · historis kondisi sama: SL 41% dari 17 (modul 32%) → PERLU DICEK
Ringkasan penyebab SL: LONJAKAN 3, CELAH 2
CELAH berulang 28 hari: ('B-short', 'searah', 'normal') · 4 SL dari 10 trade (40%) vs historis 31% (n 282) → BUKA IDE BARU
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan OK (1.3 mnt)
```
Sejak 30 Oct 2026 16:00 WIB · normalisasi bobot I-25 = 1.425
minggu    live n  live R replay n replay R  I-25 R  I35a R  I35b R   I36 R   I51 R
2026-W44       1   +0.65        1    +0.65   +0.00   +0.00   +0.00   +0.00   +0.00
2026-W45       5   +2.06        5    +2.08   +1.06   +0.00   +0.00   +0.00   +0.00
2026-W46       7   +1.19        7    +1.20   +1.51   +0.00   +0.00   +0.00   +0.00
2026-W47       2   +0.02        3    -1.01   -0.56   +0.65   +0.65   +0.65   +0.00
2026-W48       3   +1.94        5    +3.25   +2.06   +2.60   +2.60   +3.25   +0.00
2026-W49       4   -2.41        4    -2.40   -3.37   -1.75   -1.75   -2.40   +0.00
2026-W50       4   -0.76        4    -0.75   -1.30   -0.76   +1.30   -0.75   +0.00
total         26   +2.69       29    +3.00   -0.60   +0.74   +2.80   +0.74   +0.00
Uji maju I-25 sejak 6 Nov: 27 trade · juara +1.70R · I-25 -0.60R · bobot rata-rata 0.96 · syarat usulan: >= 6 minggu & >= 60 trade
Kandidat I-35 sejak 20 Nov (data baru saja): juara 14 trade +0.74R · I35a 14 trade +0.74R · I35b 12 trade +2.80R
Kandidat I-36 sejak 21 Nov (data baru saja): juara 14 trade +0.74R · I36 14 trade +0.74R
Kandidat I-51 revenge A sejak 3 Des (ATURAN J): 0 trade +0.00R (tambahan di atas juara, slot sendiri)
Kandidat SZ1.5 bersyarat (I-56) sejak 4 Des: milestone 8 trade -3.16R · SZ1.5 -2.45R (3 trade 0,5x) · menunggu auditor independen
Kandidat: naik uji-maju bila >= 6 minggu & lebih baik dari juara; gagal bila 8 minggu tidak lebih baik
```
