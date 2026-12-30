# Rutinitas harian FX · Tue 29 Dec 2026 23:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (12.9 mnt)
```
Live sejak 20 Nov 2026 · 28 hari bursa selesai · trade live tercatat 14

## 1. Replay kesetaraan (wajib IDENTIK)
live 14 trade · replay 14 trade -> IDENTIK (di luar 2 selisih yang sudah dijelaskan)
  DIKETAHUI NZDUSD 27 Nov: mesin lama membiarkan posisi tanpa SL setelah SL pindah ke entry (R -3,3; seharusnya -1,1); diperbaiki 22 Des
  DIKETAHUI NZDUSD 22 Dec: harga tutup 23:00 beda 0.9 pip (candle terakhir dari sumber cadangan)

## 2. Penyebab SL 7 hari terakhir
- Tue 29 Dec 14:00 WIB EURUSD SELL [UTAMA] MFE +0.13R · 1 jam ke SL · Breakout palsu (SL <= 2 jam, MFE < 0,3R)

Ringkas: {'Breakout palsu (SL <= 2 jam, MFE < 0,3R)': 1}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 4 trade · -0.886R/trade (backtest +0.06) · WR 25% (backtest 22%) · total -3.54R
- SUSULAN: 9 trade · -0.157R/trade (backtest +0.18) · WR 33% (backtest 52%) · total -1.41R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.10) · WR 100% (backtest 63%) · total +0.69R
- Total: 14 trade · -4.27R · DD 6.9R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- Aturan kirim lama (semua order 07:00/15:00): 15 trade · -2.39R · WR 33%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 15 trade · -4.99R · WR 20%
- Dengan Senin: 16 trade · -2.46R · WR 31%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 18 trade · -5.97R · WR 28%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 12 trade · -0.85R · WR 33%
```

### Bayangan kandidat M4 (uji maju sejak 23 Des) OK (0.6 mnt)
```
Uji maju sejak 23 Des 2026 · data s.d. 24 Dec 2026 19:45 WIB · harga & spread akun Exness Cent
M4 : 3 trade · +0.09% · WR 67% · DD 0.12% · runtun rugi 1 · terbuka 1
LIVE: 1 trade · -0.80% (0,75%/trade, catatan bot)
  N7     2 trade · +0.21%
  K1     1 trade · -0.12%
  - 25 Dec 01:00 WIB K1   BUY USDJPYc @ 161.87 SL 161.5 · tutup -0.34R x 0.36% = -0.12%
  - 24 Dec 03:55 WIB N7   BUY US500c @ 7385 SL 7238.3 · tutup +0.37R x 0.38% = +0.14%
  - 24 Dec 03:55 WIB N7   BUY USTECc @ 27879 SL 27097 · tutup +0.19R x 0.38% = +0.07%
  - 28 Dec 08:00 WIB K6   BUY EURUSDc @ 1.0708 SL 1.0502 · TERBUKA -0.18R x 0.27% = -0.05%
TRIO (sejak 24 Des): 1 trade · -0.13% · WR 0% · PF 0.00 · DD 0.13% · terbuka 0 · syarat 30 trade & 8 minggu
MASALAH DATA: data terakhir lebih tua dari 5 hari: 24 Dec 19:45
```
