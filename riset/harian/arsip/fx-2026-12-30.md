# Rutinitas harian FX · Wed 30 Dec 2026 23:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (9.6 mnt)
```
Live sejak 20 Nov 2026 · 29 hari bursa selesai · trade live tercatat 16

## 1. Replay kesetaraan (wajib IDENTIK)
live 16 trade · replay 16 trade -> IDENTIK (di luar 2 selisih yang sudah dijelaskan)
  DIKETAHUI NZDUSD 22 Dec: harga tutup 23:00 beda 0.9 pip (candle terakhir dari sumber cadangan)
  DIKETAHUI NZDUSD 27 Nov: mesin lama membiarkan posisi tanpa SL setelah SL pindah ke entry (R -3,3; seharusnya -1,1); diperbaiki 22 Des

## 2. Penyebab SL 7 hari terakhir
- Tue 29 Dec 14:00 WIB EURUSD SELL [UTAMA] MFE +0.13R · 1 jam ke SL · Breakout palsu (SL <= 2 jam, MFE < 0,3R)
- Wed 30 Dec 20:00 WIB NZDUSD SELL [SUSULAN] MFE +0.32R · 1 jam ke SL · Berbalik perlahan

Ringkas: {'Breakout palsu (SL <= 2 jam, MFE < 0,3R)': 1, 'Berbalik perlahan': 1}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 5 trade · -0.731R/trade (backtest +0.06) · WR 20% (backtest 22%) · total -3.66R
- SUSULAN: 10 trade · -0.257R/trade (backtest +0.18) · WR 30% (backtest 52%) · total -2.57R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.10) · WR 100% (backtest 63%) · total +0.69R
- Total: 16 trade · -5.53R · DD 8.1R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- Aturan kirim lama (semua order 07:00/15:00): 16 trade · -3.55R · WR 31%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 17 trade · -6.25R · WR 18%
- Dengan Senin: 17 trade · -3.62R · WR 29%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 19 trade · -7.13R · WR 26%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 13 trade · -2.01R · WR 31%
```

### Bayangan kandidat M4 (uji maju sejak 23 Des) OK (0.6 mnt)
```
Uji maju sejak 23 Des 2026 · data s.d. 30 Dec 2026 06:55 WIB · harga & spread akun Exness Cent
M4 : 3 trade · +0.09% · WR 67% · DD 0.12% · runtun rugi 1 · terbuka 2
LIVE: 3 trade · -1.75% (0,75%/trade, catatan bot)
  N7     2 trade · +0.21%
  K1     1 trade · -0.12%
  - 25 Dec 01:00 WIB K1   BUY USDJPYc @ 161.87 SL 161.5 · tutup -0.34R x 0.36% = -0.12%
  - 24 Dec 03:55 WIB N7   BUY US500c @ 7385 SL 7238.3 · tutup +0.37R x 0.38% = +0.14%
  - 24 Dec 03:55 WIB N7   BUY USTECc @ 27879 SL 27097 · tutup +0.19R x 0.38% = +0.07%
  - 28 Dec 08:00 WIB K6   BUY EURUSDc @ 1.0708 SL 1.0502 · TERBUKA -0.40R x 0.27% = -0.11%
  - 30 Dec 01:00 WIB K1   BUY USDJPYc @ 162.69 SL 162.32 · TERBUKA +0.05R x 0.36% = +0.02%
TRIO (sejak 24 Des): 1 trade · -0.13% · WR 0% · PF 0.00 · DD 0.13% · terbuka 1 · syarat 30 trade & 8 minggu
```
