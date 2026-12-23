# Rutinitas harian FX · Wed 23 Dec 2026 23:47 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (9.9 mnt)
```
Live sejak 20 Nov 2026 · 24 hari bursa selesai · trade live tercatat 13

## 1. Replay kesetaraan (wajib IDENTIK)
live 13 trade · replay 13 trade -> IDENTIK (di luar 2 selisih yang sudah dijelaskan)
  DIKETAHUI NZDUSD 27 Nov: mesin lama membiarkan posisi tanpa SL setelah SL pindah ke entry (R -3,3; seharusnya -1,1); diperbaiki 22 Des
  DIKETAHUI NZDUSD 22 Dec: harga tutup 23:00 beda 0.9 pip (candle terakhir dari sumber cadangan)

## 2. Penyebab SL 7 hari terakhir
- Tue 22 Dec 20:00 WIB NZDUSD BUY [SUSULAN] MFE +0.21R · 2 jam ke SL · Breakout palsu (SL <= 2 jam, MFE < 0,3R)

Ringkas: {'Breakout palsu (SL <= 2 jam, MFE < 0,3R)': 1}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 3 trade · -0.826R/trade (backtest +0.06) · WR 33% (backtest 22%) · total -2.48R
- SUSULAN: 9 trade · -0.157R/trade (backtest +0.18) · WR 33% (backtest 52%) · total -1.41R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.10) · WR 100% (backtest 63%) · total +0.69R
- Total: 13 trade · -3.20R · DD 5.8R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- Aturan kirim lama (semua order 07:00/15:00): 13 trade · -0.91R · WR 38%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 12 trade · -2.43R · WR 25%
- Dengan Senin: 13 trade · -0.91R · WR 38%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 16 trade · -4.49R · WR 31%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 10 trade · +0.64R · WR 40%
```

### Bayangan kandidat M4 (uji maju sejak 23 Des) OK (0.6 mnt)
```
Uji maju sejak 23 Des 2026 · data s.d. 23 Dec 2026 06:55 WIB · harga & spread akun Exness Cent
M4 : 0 trade · +0.00% · WR 0% · DD 0.00% · runtun rugi 0 · terbuka 0
LIVE: 0 trade · +0.00% (0,75%/trade, catatan bot)
```
