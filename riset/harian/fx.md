# Rutinitas harian FX · Thu 10 Dec 2026 13:28 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (13.9 mnt)
```
Live sejak 20 Nov 2026 · 13 hari bursa selesai · trade live tercatat 11

## 1. Replay kesetaraan (wajib IDENTIK)
live 10 trade · replay 5 trade -> BEDA
  BEDA ('AUDUSD', 'N3', -1, 1796698800) live -1.079 replay None
  BEDA ('AUDUSD', 'SUS', -1, 1796374800) live -1.076 replay None
  BEDA ('USDCAD', 'SUS', -1, 1796389200) live -1.11 replay None
  BEDA ('USDCHF', 'SUS', 1, 1796130000) live 2.569 replay None
  BEDA ('USDCHF', 'SUS', 1, 1796716800) live -0.278 replay None
  BEDA ('NZDUSD', 'N3', -1, 1795737600) live -3.321 replay -3.2544622411790827

## 2. Penyebab SL 7 hari terakhir
Tidak ada SL penuh.

Ringkas: -
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 3 trade · -0.826R/trade (backtest +0.07) · WR 33% (backtest 22%) · total -2.48R
- SUSULAN: 7 trade · -0.173R/trade (backtest +0.12) · WR 29% (backtest 48%) · total -1.21R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.14) · WR 100% (backtest 66%) · total +0.69R
- Total: 11 trade · -2.99R · DD 5.6R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- LIVE (juara): 5 trade · -0.82R · WR 60%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 4 trade · -2.29R · WR 25%
- Dengan Senin: 5 trade · -0.82R · WR 60%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 6 trade · -2.09R · WR 50%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 4 trade · +0.08R · WR 75%
```
