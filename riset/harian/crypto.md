# Rutinitas harian CRYPTO · Tue 08 Dec 2026 12:27 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh H1 + funding OK (1.5 mnt)
```
BNB     candle  62251 (mulai 2019-10) · funding  7457
BTC     candle  62251 (mulai 2019-10) · funding  7578
ETH     candle  62251 (mulai 2019-10) · funding  7578
XRP     candle  62251 (mulai 2019-10) · funding  7562
SOL     candle  54701 (mulai 2020-08) · funding  6883
TRX     candle  62251 (mulai 2019-10) · funding  7535
HYPE    candle   1075 (mulai 2026-09) · funding  3296
ZEC     candle  62251 (mulai 2019-10) · funding  7475
DOGE    candle  62251 (mulai 2019-10) · funding  7004
LINK    candle  62251 (mulai 2019-10) · funding  7529
ADA     candle  62251 (mulai 2019-10) · funding  7522
NEAR    candle  53166 (mulai 2020-10) · funding  6715
XLM     candle  62251 (mulai 2019-10) · funding  7522
LTC     candle  62251 (mulai 2019-10) · funding  7553
BCH     candle  60853 (mulai 2019-11) · funding  7578
UNI     candle  53816 (mulai 2020-09) · funding  6797
AVAX    candle  53693 (mulai 2020-09) · funding  6781
SUI     candle  30834 (mulai 2023-05) · funding  3922
GRAM    candle   3094 (mulai 2026-07) · funding   910
TAO     candle  22578 (mulai 2024-04) · funding  5779
HBAR    candle  62251 (mulai 2019-10) · funding  6254
SHIB    candle  48180 (mulai 2021-05) · funding  6091
ENA     candle  22798 (mulai 2024-04) · funding  5833
AAVE    candle  53144 (mulai 2020-10) · funding  6710
QNT     candle  46265 (mulai 2021-07) · funding  4508
ONDO    candle  13816 (mulai 2025-04) · funding  6271
PUMP    candle  10146 (mulai 2025-09) · funding  3458
ASTER   candle   9546 (mulai 2025-10) · funding  2624
DOT     candle  54516 (mulai 2020-08) · funding  6881
WLD     candle  28869 (mulai 2023-07) · funding  3676
WLFI    candle  10385 (mulai 2025-09) · funding  2786
SKY     candle  10006 (mulai 2025-09) · funding  2685
PEPE    candle  30780 (mulai 2023-05) · funding  3916
ICP     candle  48166 (mulai 2021-05) · funding  4656
ARB     candle  31814 (mulai 2023-03) · funding  4046
MORPHO  candle   9615 (mulai 2025-10) · funding  4399
ETC     candle  62251 (mulai 2019-10) · funding  7532
JST     candle  54701 (mulai 2020-08) · funding  3488
ALGO    candle  62251 (mulai 2019-10) · funding  7122
POL     candle  18860 (mulai 2024-09) · funding  4849
JUP     candle  24278 (mulai 2024-01) · funding  6202
RENDER  candle  20038 (mulai 2024-07) · funding  5144
ATOM    candle  62251 (mulai 2019-10) · funding  7468
FIL     candle  53130 (mulai 2020-10) · funding  6710
INJ     candle  52999 (mulai 2020-10) · funding  4702
AERO    candle   2726 (mulai 2026-07) · funding  4357
ZRO     candle  20897 (mulai 2024-06) · funding  5359
CAKE    candle  50099 (mulai 2021-02) · funding  6745
NIGHT   candle   5799 (mulai 2026-03) · funding  2132
APT     candle  35548 (mulai 2022-10) · funding  4513
```

### Penyebab SL 7 hari + kesehatan OK (4.5 mnt)
```
lengkapi_celah: file 50 · ditambal 50 · candle ditambah 36000
KESEHATAN sejak Sat 24 Oct 00:00: live 48 trade +12.28R kotor · replay 49 trade +11.78R kotor (+11.00R bersih) · live tanpa pasangan/beda R: 8
  - ZRO SELL tutup Thu 29 Oct 19:00 R live -0.18 → tidak ada di replay
  - NEAR SELL tutup Sun 01 Nov 06:00 R live -0.25 → tidak ada di replay
  - XLM SELL tutup Wed 04 Nov 22:00 R live -1.00 → tidak ada di replay
  - HYPE SELL tutup Fri 13 Nov 19:00 R live +0.26 → tidak ada di replay (HYPE: data replay kurang)
  - SOL SELL tutup Wed 18 Nov 06:00 R live +0.61 → tidak ada di replay
  - HYPE SELL tutup Mon 23 Nov 02:00 R live -0.24 → tidak ada di replay (HYPE: data replay kurang)
  - PUMP SELL tutup Mon 23 Nov 12:00 R live +1.88 → tidak ada di replay
  - ENA SELL tutup Mon 23 Nov 20:00 R live +2.17 → tidak ada di replay
  replay tanpa pasangan live: JUP SELL Wed 28 Oct 10:00 -0.28, FIL SELL Thu 29 Oct 03:00 -0.68, SUI SELL Wed 04 Nov 15:00 -0.11, TAO SELL Wed 04 Nov 22:00 -0.97, DOGE SELL Wed 18 Nov 06:00 +1.38, ETC SELL Wed 18 Nov 14:00 +0.97, LINK SELL Sun 22 Nov 22:00 -0.28, UNI SELL Mon 23 Nov 10:00 -0.26, ENA SELL Mon 23 Nov 20:00 +3.00

PENYEBAB SL 7 hari terakhir: trade 4 (+0.16R) · SL 0 · cut-loss stagnan 1
Ringkasan: tidak ada SL

Kelompok 28 hari (arah, label, BTC): SL/trade live vs historis · P binomial (≥ k SL bila normal)
  SELL MEDIUM BTC searah 2/11 vs    7% · P 0.16
  SELL LOW    BTC searah 1/5 vs    6% · P 0.26
  BUY LOW    BTC lawan  1/3 vs    2% · P 0.06
  SELL HIGH   BTC searah 0/4 vs    8% · P 1.00
  SELL LOW    BTC netral 0/1 vs    3% · P 1.00
  BUY MEDIUM BTC lawan  0/1 vs   23% · P 1.00
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = analisa di laporan; CELAH berulang → ide baru di ide.md.
```

### Bayangan OK (4.8 mnt)
```
lengkapi_celah: file 50 · ditambal 0 · candle ditambah 0
Sejak 24 Oct 2026 (data s.d. 08 Dec 2026), R per 1R risiko:
  BASELINE (v2 live)   trade  49 · win  45% · kotor +11.78R · bersih +11.00R
  Tanpa stagnan        trade  47 · win  47% · kotor +10.13R · bersih  +9.38R
  Tanpa TP 25%         trade  49 · win  43% · kotor +13.39R · bersih +12.57R
  v1 (tanpa keduanya)  trade  47 · win  47% · kotor +10.94R · bersih +10.15R
  #19 SELL 0,5%        trade  49 · win  45% · kotor  +4.27R · bersih  +3.77R
  LOW risiko 1/2       trade  49 · win  45% · kotor +11.12R · bersih +10.46R
  LIVE (jurnal bot)    trade  48 · win  48% · kotor +12.28R
  KANDIDAT K1 T7 TP67%@0,4R sejak 2026-11-27: trade 7 · win  43% · bersih  -2.01R · juara pada periode sama: trade 7 · bersih  -1.87R
  KANDIDAT K2 revenge searah 72 W3 sejak 2026-12-01: trade 2 · win  50% · bersih  -0.14R · juara pada periode sama: trade 2 · bersih  -0.14R
  KANDIDAT K4 K2 + kunci 0,15/0,1 di mesin (live-konsisten) sejak 2026-12-04: trade 6 · win  83% · bersih  +0.90R · juara pada periode sama: trade 2 · bersih  -0.14R
```
