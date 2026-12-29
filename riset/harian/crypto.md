# Rutinitas harian CRYPTO · Tue 29 Dec 2026 23:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh H1 + funding OK (1.4 mnt)
```
ETH     candle  63486 (mulai 2019-10) · funding  7578
BTC     candle  63486 (mulai 2019-10) · funding  7578
BNB     candle  63486 (mulai 2019-10) · funding  7457
XRP     candle  63486 (mulai 2019-10) · funding  7562
SOL     candle  55936 (mulai 2020-08) · funding  6883
TRX     candle  63486 (mulai 2019-10) · funding  7535
HYPE    candle   2310 (mulai 2026-09) · funding  3296
DOGE    candle  63486 (mulai 2019-10) · funding  7004
ZEC     candle  63486 (mulai 2019-10) · funding  7475
LINK    candle  63486 (mulai 2019-10) · funding  7529
ADA     candle  63486 (mulai 2019-10) · funding  7522
NEAR    candle  54401 (mulai 2020-10) · funding  6715
XLM     candle  63486 (mulai 2019-10) · funding  7522
LTC     candle  63486 (mulai 2019-10) · funding  7553
BCH     candle  62088 (mulai 2019-11) · funding  7578
UNI     candle  55051 (mulai 2020-09) · funding  6797
SUI     candle  32069 (mulai 2023-05) · funding  3922
AVAX    candle  54928 (mulai 2020-09) · funding  6781
GRAM    candle   4329 (mulai 2026-07) · funding   910
TAO     candle  23813 (mulai 2024-04) · funding  5779
HBAR    candle  63486 (mulai 2019-10) · funding  6254
SHIB    candle  49415 (mulai 2021-05) · funding  6091
QNT     candle  47500 (mulai 2021-07) · funding  4508
ENA     candle  24033 (mulai 2024-04) · funding  5833
AAVE    candle  54379 (mulai 2020-10) · funding  6710
PUMP    candle  11381 (mulai 2025-09) · funding  3458
ONDO    candle  15051 (mulai 2025-04) · funding  6271
ASTER   candle  10781 (mulai 2025-10) · funding  2624
DOT     candle  55751 (mulai 2020-08) · funding  6881
WLD     candle  30104 (mulai 2023-07) · funding  3676
WLFI    candle  11620 (mulai 2025-09) · funding  2786
SKY     candle  11241 (mulai 2025-09) · funding  2685
PEPE    candle  32015 (mulai 2023-05) · funding  3916
ICP     candle  49401 (mulai 2021-05) · funding  4656
MORPHO  candle  10850 (mulai 2025-10) · funding  4399
ETC     candle  63486 (mulai 2019-10) · funding  7532
JST     candle  55936 (mulai 2020-08) · funding  3488
ALGO    candle  63486 (mulai 2019-10) · funding  7122
POL     candle  20095 (mulai 2024-09) · funding  4849
JUP     candle  25513 (mulai 2024-01) · funding  6202
RENDER  candle  21273 (mulai 2024-07) · funding  5144
ARB     candle  33049 (mulai 2023-03) · funding  4046
ATOM    candle  63486 (mulai 2019-10) · funding  7468
FIL     candle  54365 (mulai 2020-10) · funding  6710
INJ     candle  54234 (mulai 2020-10) · funding  4702
AERO    candle   3961 (mulai 2026-07) · funding  4357
ZRO     candle  22132 (mulai 2024-06) · funding  5359
CAKE    candle  51334 (mulai 2021-02) · funding  6745
NIGHT   candle   7034 (mulai 2026-03) · funding  2132
APT     candle  36783 (mulai 2022-10) · funding  4513
```

### Penyebab SL 7 hari + kesehatan OK (4.8 mnt)
```
lengkapi_celah: file 50 · ditambal 0 · candle ditambah 0
KESEHATAN sejak Sat 24 Oct 00:00: live 69 trade +12.48R kotor · replay 70 trade +11.99R kotor (+10.85R bersih) · live tanpa pasangan/beda R: 7 (replay sejak 2019 = jalur slot berbeda, info saja; bukti kesetaraan = KESETARAAN LANGKAH)
  - ZRO SELL tutup Thu 29 Oct 19:00 R live -0.18 → tidak ada di replay
  - NEAR SELL tutup Sun 01 Nov 06:00 R live -0.25 → tidak ada di replay
  - XLM SELL tutup Wed 04 Nov 22:00 R live -1.00 → tidak ada di replay
  - HYPE SELL tutup Fri 13 Nov 19:00 R live +0.26 → tidak ada di replay (HYPE: data replay kurang)
  - SOL SELL tutup Wed 18 Nov 06:00 R live +0.61 → tidak ada di replay
  - PUMP SELL tutup Mon 23 Nov 12:00 R live +1.88 → tidak ada di replay
  - ENA SELL tutup Mon 23 Nov 20:00 R live +2.17 → tidak ada di replay
  replay tanpa pasangan live: JUP SELL Wed 28 Oct 10:00 -0.28, FIL SELL Thu 29 Oct 03:00 -0.68, SUI SELL Wed 04 Nov 15:00 -0.11, TAO SELL Wed 04 Nov 22:00 -0.97, DOGE SELL Wed 18 Nov 06:00 +1.38, ETC SELL Wed 18 Nov 14:00 +0.97, LINK SELL Sun 22 Nov 22:00 -0.28, ENA SELL Mon 23 Nov 20:00 +3.00

PENYEBAB SL 7 hari terakhir: trade 8 (-2.77R) · SL 1 · cut-loss stagnan 4
- ZEC SELL entry 593.6 SL Wed 23 Dec 03:00 -1.00R → LONJAKAN: candle SL 5.3 ATR, BTC 4.2 ATR (pasar)
Ringkasan: LONJAKAN 1

Kelompok 28 hari (arah, label, BTC): SL/trade live vs historis · P binomial (≥ k SL bila normal)
  SELL MEDIUM BTC searah 1/8 vs    7% · P 0.42
  BUY LOW    BTC netral 1/2 vs    3% · P 0.06
  BUY MEDIUM BTC lawan  0/1 vs   23% · P 1.00
  BUY LOW    BTC lawan  0/3 vs    2% · P 1.00
  SELL LOW    BTC searah 0/5 vs    6% · P 1.00
  SELL HIGH   BTC searah 0/1 vs    8% · P 1.00
  BUY HIGH   BTC searah 0/4 vs    9% · P 1.00
  BUY MEDIUM BTC searah 0/1 vs    5% · P 1.00
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = analisa di laporan; CELAH berulang → ide baru di ide.md.
```

### Kesetaraan langkah live = mesin OK (1.0 mnt)
```
KESETARAAN LANGKAH: 916 langkah live dicek sejak Thu 22 Oct 20:00 · trade tutup 69 · beda 0 · diketahui 1 (run ini: 14 langkah baru dari 46)
  DIKETAHUI 12 Des 15:00 PUMP: permintaan funding Hyperliquid gagal di run live -> dianggap 'tidak positif' -> order dibatalkan, slot ke SKY
```

### Bayangan OK (5.7 mnt)
```
lengkapi_celah: file 50 · ditambal 0 · candle ditambah 0
Sejak 24 Oct 2026 (data s.d. 29 Dec 2026), R per 1R risiko:
  BASELINE (v2 live)   trade  70 · win  47% · kotor +11.99R · bersih +10.85R
  Tanpa stagnan        trade  66 · win  48% · kotor +11.28R · bersih +10.20R
  Tanpa TP 25%         trade  70 · win  43% · kotor +11.99R · bersih +10.80R
  v1 (tanpa keduanya)  trade  66 · win  47% · kotor +11.09R · bersih  +9.97R
  #19 SELL 0,5%        trade  70 · win  47% · kotor  +2.96R · bersih  +2.15R
  LOW risiko 1/2       trade  70 · win  47% · kotor +11.83R · bersih +10.84R
  LIVE (jurnal bot)    trade  69 · win  49% · kotor +12.48R
  KANDIDAT K1 T7 TP67%@0,4R sejak 2026-11-27: trade 28 · win  57% · bersih  -1.97R · juara pada periode sama: trade 28 · bersih  -2.04R
  KANDIDAT K2 revenge searah 72 W3 sejak 2026-12-01: trade 23 · win  48% · bersih  -0.03R · juara pada periode sama: trade 23 · bersih  -0.31R
  KANDIDAT K4 K2 + kunci 0,15/0,1 di mesin (live-konsisten) sejak 2026-12-04: trade 27 · win  70% · bersih  +0.31R · juara pada periode sama: trade 18 · bersih  -2.70R
```
