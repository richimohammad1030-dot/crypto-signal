# Rutinitas harian INTRADAY · Fri 01 Jan 2027 23:46 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh 15 menit OK (1.5 mnt)
```
BTC     candle 15m  245388
BNB     candle 15m  245388
ETH     candle 15m  245388
XRP     candle 15m  245388
SOL     candle 15m  224015
TRX     candle 15m  245388
HYPE    candle 15m    9528
ZEC     candle 15m  245388
DOGE    candle 15m  245388
LINK    candle 15m  245388
ADA     candle 15m  245388
NEAR    candle 15m  217875
XLM     candle 15m  245388
BCH     candle 15m  245388
LTC     candle 15m  245388
UNI     candle 15m  220475
AVAX    candle 15m  219981
SUI     candle 15m  128564
GRAM    candle 15m   17604
TAO     candle 15m   95540
HBAR    candle 15m  245388
SHIB    candle 15m  197945
ENA     candle 15m   96420
AAVE    candle 15m  217787
QNT     candle 15m  190285
ONDO    candle 15m   60492
PUMP    candle 15m   45810
ASTER   candle 15m   43412
DOT     candle 15m  223275
WLD     candle 15m  120704
WLFI    candle 15m   46768
SKY     candle 15m   45252
PEPE    candle 15m  128348
ICP     candle 15m  197889
ARB     candle 15m  132483
MORPHO  candle 15m   43688
ETC     candle 15m  245388
JST     candle 15m  224015
ALGO    candle 15m  245388
POL     candle 15m   80668
JUP     candle 15m  102340
RENDER  candle 15m   85380
ATOM    candle 15m  245388
FIL     candle 15m  217731
INJ     candle 15m  217207
AERO    candle 15m   16132
ZRO     candle 15m   88816
CAKE    candle 15m  205611
APT     candle 15m  147419
NIGHT   candle 15m   28422
```

### Penyebab SL 7 hari + kesetaraan OK (1.3 mnt)
```
Trade live tutup 7 hari terakhir: 9 · SL: 4 · total -2.55R
Kesetaraan sejak 2026-10-30T09:00 UTC: live 35 trade (+0.15R) · replay 36 trade (+0.79R) · beda 0 · hanya replay 1
  HANYA REPLAY ATOM B-short isi Thu 26 Nov 14:15 TP +0.65R
- PUMP B-long isi Sat 26 Dec 10:15 @ 0.00312911 SL Sat 26 Dec 23:15 -1.04R → LONJAKAN: candle SL 3.5 ATR · khusus koin
- PUMP B-long isi Mon 28 Dec 08:30 @ 0.00328033 SL Mon 28 Dec 13:00 -1.03R → LONJAKAN: candle SL 2.5 ATR · khusus koin
- UNI B-long isi Mon 28 Dec 09:45 @ 4.4919 SL Mon 28 Dec 14:15 -1.04R → CELAH: B-long, BTC searah, ATR rel normal, SL setelah 4.5 jam · historis kondisi sama: SL 34% dari 899 (modul 32%) → NORMAL
- TAO B-long isi Mon 28 Dec 11:15 @ 179.168 SL Mon 28 Dec 14:15 -1.04R → LONJAKAN: candle SL 3.1 ATR · BTC ikut (pasar)
Ringkasan penyebab SL: LONJAKAN 3, CELAH 1
CELAH berulang 28 hari: ('B-short', 'searah', 'normal') · 4 SL dari 4 trade (100%) vs historis 32% (n 292) → BUKA IDE BARU
CELAH berulang 28 hari: ('B-long', 'searah', 'normal') · 3 SL dari 5 trade (60%) vs historis 34% (n 899) → BUKA IDE BARU
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan OK (1.3 mnt)
```
Sejak 30 Oct 2026 16:00 WIB · normalisasi bobot I-25 = 1.426
minggu    live n  live R replay n replay R  I-25 R  I35a R  I35b R   I36 R   I51 R
2026-W44       1   +0.65        1    +0.65   +0.00   +0.00   +0.00   +0.00   +0.00
2026-W45       5   +2.06        5    +2.08   +1.06   +0.00   +0.00   +0.00   +0.00
2026-W46       7   +1.19        7    +1.20   +1.51   +0.00   +0.00   +0.00   +0.00
2026-W47       2   +0.02        2    +0.02   -0.08   +0.65   +0.65   +0.65   +0.00
2026-W48       3   +1.94        4    +2.60   +1.63   +1.95   +1.95   +2.60   +0.00
2026-W49       4   -2.41        4    -2.40   -3.37   -1.75   -1.75   -2.40   +0.00
2026-W50       4   -0.76        4    -0.76   -1.31   -0.76   +1.30   -0.76   +0.00
2026-W52       5   -0.09        5    -0.13   +0.51   -0.78   -0.78   +0.25   +0.00
2026-W53       4   -2.45        4    -2.46   -0.58   -1.42   -0.37   -1.42   +0.00
total         35   +0.15       36    +0.79   -0.63   -2.11   +1.00   -1.09   +0.00
Uji maju I-25 sejak 6 Nov: 34 trade · juara -0.51R · I-25 -0.63R · bobot rata-rata 0.86 · syarat usulan: >= 6 minggu & >= 60 trade
Kandidat I-35 sejak 20 Nov (data baru saja): juara 22 trade -2.50R · I35a 20 trade -2.11R · I35b 17 trade +1.00R
Kandidat I-36 sejak 21 Nov (data baru saja): juara 22 trade -2.50R · I36 19 trade -1.09R
Kandidat I-51 revenge A sejak 3 Des (ATURAN J): 0 trade +0.00R (tambahan di atas juara, slot sendiri)
Kandidat SZ1.5 bersyarat (I-56) sejak 4 Des: milestone 17 trade -5.75R · SZ1.5 -3.61R (9 trade 0,5x) · menunggu auditor independen
Kandidat: naik uji-maju bila >= 6 minggu & lebih baik dari juara; gagal bila 8 minggu tidak lebih baik
```
