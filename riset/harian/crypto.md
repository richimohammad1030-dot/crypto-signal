# Rutinitas harian CRYPTO · Tue 22 Dec 2026 06:16 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh H1 + funding OK (1.7 mnt)
```
BTC     candle  63301 (mulai 2019-10) · funding  7578
BNB     candle  63301 (mulai 2019-10) · funding  7457
ETH     candle  63301 (mulai 2019-10) · funding  7578
SOL     candle  55751 (mulai 2020-08) · funding  6883
XRP     candle  63301 (mulai 2019-10) · funding  7562
TRX     candle  63301 (mulai 2019-10) · funding  7535
HYPE    candle   2125 (mulai 2026-09) · funding  3296
ZEC     candle  63301 (mulai 2019-10) · funding  7475
DOGE    candle  63301 (mulai 2019-10) · funding  7004
LINK    candle  63301 (mulai 2019-10) · funding  7529
NEAR    candle  54216 (mulai 2020-10) · funding  6715
ADA     candle  63301 (mulai 2019-10) · funding  7522
XLM     candle  63301 (mulai 2019-10) · funding  7522
BCH     candle  61903 (mulai 2019-11) · funding  7578
LTC     candle  63301 (mulai 2019-10) · funding  7553
UNI     candle  54866 (mulai 2020-09) · funding  6797
SUI     candle  31884 (mulai 2023-05) · funding  3922
AVAX    candle  54743 (mulai 2020-09) · funding  6781
GRAM    candle   4144 (mulai 2026-07) · funding   910
TAO     candle  23628 (mulai 2024-04) · funding  5779
HBAR    candle  63301 (mulai 2019-10) · funding  6254
ENA     candle  23848 (mulai 2024-04) · funding  5833
SHIB    candle  49230 (mulai 2021-05) · funding  6091
AAVE    candle  54194 (mulai 2020-10) · funding  6710
QNT     candle  47315 (mulai 2021-07) · funding  4508
ONDO    candle  14866 (mulai 2025-04) · funding  6271
PUMP    candle  11196 (mulai 2025-09) · funding  3458
ASTER   candle  10596 (mulai 2025-10) · funding  2624
DOT     candle  55566 (mulai 2020-08) · funding  6881
WLD     candle  29919 (mulai 2023-07) · funding  3676
WLFI    candle  11435 (mulai 2025-09) · funding  2786
SKY     candle  11056 (mulai 2025-09) · funding  2685
PEPE    candle  31830 (mulai 2023-05) · funding  3916
ICP     candle  49216 (mulai 2021-05) · funding  4656
ARB     candle  32864 (mulai 2023-03) · funding  4046
MORPHO  candle  10665 (mulai 2025-10) · funding  4399
ETC     candle  63301 (mulai 2019-10) · funding  7532
JST     candle  55751 (mulai 2020-08) · funding  3488
ALGO    candle  63301 (mulai 2019-10) · funding  7122
POL     candle  19910 (mulai 2024-09) · funding  4849
JUP     candle  25328 (mulai 2024-01) · funding  6202
RENDER  candle  21088 (mulai 2024-07) · funding  5144
ATOM    candle  63301 (mulai 2019-10) · funding  7468
FIL     candle  54180 (mulai 2020-10) · funding  6710
INJ     candle  54049 (mulai 2020-10) · funding  4702
AERO    candle   3776 (mulai 2026-07) · funding  4357
ZRO     candle  21947 (mulai 2024-06) · funding  5359
CAKE    candle  51149 (mulai 2021-02) · funding  6745
NIGHT   candle   6849 (mulai 2026-03) · funding  2132
APT     candle  36598 (mulai 2022-10) · funding  4513
```

### Penyebab SL 7 hari + kesehatan OK (5.0 mnt)
```
lengkapi_celah: file 50 · ditambal 0 · candle ditambah 0
KESEHATAN sejak Sat 24 Oct 00:00: live 58 trade +16.88R kotor · replay 59 trade +16.39R kotor (+15.52R bersih) · live tanpa pasangan/beda R: 7
  - ZRO SELL tutup Thu 29 Oct 19:00 R live -0.18 → tidak ada di replay
  - NEAR SELL tutup Sun 01 Nov 06:00 R live -0.25 → tidak ada di replay
  - XLM SELL tutup Wed 04 Nov 22:00 R live -1.00 → tidak ada di replay
  - HYPE SELL tutup Fri 13 Nov 19:00 R live +0.26 → tidak ada di replay (HYPE: data replay kurang)
  - SOL SELL tutup Wed 18 Nov 06:00 R live +0.61 → tidak ada di replay
  - PUMP SELL tutup Mon 23 Nov 12:00 R live +1.88 → tidak ada di replay
  - ENA SELL tutup Mon 23 Nov 20:00 R live +2.17 → tidak ada di replay
  replay tanpa pasangan live: JUP SELL Wed 28 Oct 10:00 -0.28, FIL SELL Thu 29 Oct 03:00 -0.68, SUI SELL Wed 04 Nov 15:00 -0.11, TAO SELL Wed 04 Nov 22:00 -0.97, DOGE SELL Wed 18 Nov 06:00 +1.38, ETC SELL Wed 18 Nov 14:00 +0.97, LINK SELL Sun 22 Nov 22:00 -0.28, ENA SELL Mon 23 Nov 20:00 +3.00

PENYEBAB SL 7 hari terakhir: trade 3 (+1.14R) · SL 0 · cut-loss stagnan 0
Ringkasan: tidak ada SL

Kelompok 28 hari (arah, label, BTC): SL/trade live vs historis · P binomial (≥ k SL bila normal)
  SELL MEDIUM BTC searah 2/8 vs    7% · P 0.09  ← CELAH BERULANG: buka ide
  SELL LOW    BTC searah 1/7 vs    6% · P 0.35
  BUY LOW    BTC lawan  1/3 vs    2% · P 0.06
  BUY MEDIUM BTC lawan  0/1 vs   23% · P 1.00
  SELL HIGH   BTC searah 0/1 vs    8% · P 1.00
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = analisa di laporan; CELAH berulang → ide baru di ide.md.
```

### Bayangan OK (5.7 mnt)
```
lengkapi_celah: file 50 · ditambal 0 · candle ditambah 0
Sejak 24 Oct 2026 (data s.d. 19 Dec 2026), R per 1R risiko:
  BASELINE (v2 live)   trade  59 · win  53% · kotor +16.39R · bersih +15.52R
  Tanpa stagnan        trade  57 · win  53% · kotor +15.12R · bersih +14.29R
  Tanpa TP 25%         trade  59 · win  49% · kotor +16.64R · bersih +15.72R
  v1 (tanpa keduanya)  trade  57 · win  53% · kotor +15.19R · bersih +14.31R
  #19 SELL 0,5%        trade  59 · win  53% · kotor  +6.58R · bersih  +6.03R
  LOW risiko 1/2       trade  59 · win  53% · kotor +15.37R · bersih +14.63R
  LIVE (jurnal bot)    trade  58 · win  55% · kotor +16.88R
  KANDIDAT K1 T7 TP67%@0,4R sejak 2026-11-27: trade 17 · win  76% · bersih  +1.71R · juara pada periode sama: trade 17 · bersih  +2.64R
  KANDIDAT K2 revenge searah 72 W3 sejak 2026-12-01: trade 12 · win  83% · bersih  +4.64R · juara pada periode sama: trade 12 · bersih  +4.36R
  KANDIDAT K4 K2 + kunci 0,15/0,1 di mesin (live-konsisten) sejak 2026-12-04: trade 15 · win  87% · bersih  +3.23R · juara pada periode sama: trade 7 · bersih  +1.97R
```
