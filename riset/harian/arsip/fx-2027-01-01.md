# Rutinitas harian FX · Fri 01 Jan 2027 23:46 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (16.2 mnt)
```
Live sejak 20 Nov 2026 · 30 hari bursa selesai · trade live tercatat 18

## 1. Replay kesetaraan (wajib IDENTIK)
live 18 trade · replay 18 trade -> IDENTIK (di luar 2 selisih yang sudah dijelaskan)
  DIKETAHUI NZDUSD 27 Nov: mesin lama membiarkan posisi tanpa SL setelah SL pindah ke entry (R -3,3; seharusnya -1,1); diperbaiki 22 Des
  DIKETAHUI NZDUSD 22 Dec: harga tutup 23:00 beda 0.9 pip (candle terakhir dari sumber cadangan)

## 2. Penyebab SL 7 hari terakhir
- Tue 29 Dec 14:00 WIB EURUSD SELL [UTAMA] MFE +0.13R · 1 jam ke SL · Breakout palsu (SL <= 2 jam, MFE < 0,3R)
- Wed 30 Dec 20:00 WIB NZDUSD SELL [SUSULAN] MFE +0.32R · 1 jam ke SL · Berbalik perlahan
- Thu 31 Dec 16:00 WIB USDCHF BUY [LANJUT] MFE +0.31R · 3 jam ke SL · Berbalik perlahan

Ringkas: {'Breakout palsu (SL <= 2 jam, MFE < 0,3R)': 1, 'Berbalik perlahan': 2}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 6 trade · -0.293R/trade (backtest +0.06) · WR 33% (backtest 22%) · total -1.76R
- SUSULAN: 10 trade · -0.257R/trade (backtest +0.18) · WR 30% (backtest 52%) · total -2.57R
- LANJUT: 2 trade · -0.193R/trade (backtest +0.10) · WR 50% (backtest 63%) · total -0.39R
- Total: 18 trade · -4.71R · DD 8.1R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- Aturan kirim lama (semua order 07:00/15:00): 18 trade · -2.73R · WR 33%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 18 trade · -4.36R · WR 22%
- Dengan Senin: 19 trade · -2.80R · WR 32%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 21 trade · -6.31R · WR 29%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 15 trade · -1.19R · WR 33%
```

### Bayangan kandidat M4 (uji maju sejak 23 Des) OK (0.5 mnt)
```
Uji maju sejak 23 Des 2026 · data s.d. 31 Dec 2026 03:55 WIB · harga & spread akun Exness Cent
M4 : 7 trade · -0.76% · WR 43% · DD 0.87% · runtun rugi 3 · terbuka 3
LIVE: 5 trade · -1.14% (0,75%/trade, catatan bot)
  N7     4 trade · -0.19%
  K1     2 trade · -0.10%
  SUS    1 trade · -0.47%
  - 25 Dec 01:00 WIB K1   BUY USDJPYc @ 161.87 SL 161.5 · tutup -0.34R x 0.36% = -0.12%
  - 24 Dec 03:55 WIB N7   BUY US500c @ 7385 SL 7238.3 · tutup +0.37R x 0.38% = +0.14%
  - 24 Dec 03:55 WIB N7   BUY USTECc @ 27879 SL 27097 · tutup +0.19R x 0.38% = +0.07%
  - 30 Dec 01:00 WIB K1   BUY USDJPYc @ 162.69 SL 162.32 · tutup +0.06R x 0.36% = +0.02%
  - 31 Dec 16:00 WIB SUS  BUY USDCHFc @ 0.87168 SL 0.86969 · tutup -1.08R x 0.43% = -0.47%
  - 31 Dec 03:55 WIB N7   BUY US500c @ 7340.1 SL 7205.1 · tutup -0.57R x 0.38% = -0.21%
  - 31 Dec 03:55 WIB N7   BUY USTECc @ 27594 SL 26892 · tutup -0.50R x 0.38% = -0.19%
  - 28 Dec 08:00 WIB K6   BUY EURUSDc @ 1.0708 SL 1.0502 · TERBUKA -0.82R x 0.27% = -0.22%
  - 01 Jan 03:55 WIB N2   BUY US500c @ 7263.5 SL 7001.2 · TERBUKA -0.04R x 0.49% = -0.02%
  - 01 Jan 03:55 WIB N2   BUY USTECc @ 27247 SL 25861 · TERBUKA -0.00R x 0.49% = -0.00%
TRIO (sejak 24 Des): 4 trade · -0.95% · WR 25% · PF 0.02 · DD 0.95% · terbuka 0 · syarat 30 trade & 8 minggu
```
