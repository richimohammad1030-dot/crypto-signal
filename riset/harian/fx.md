# Rutinitas harian FX · Sun 06 Dec 2026 05:51 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (12.7 mnt)
```
Live sejak 20 Nov 2026 · 11 hari bursa selesai · trade live tercatat 8

## 1. Replay kesetaraan (wajib IDENTIK)
live 8 trade · replay 5 trade -> BEDA
  BEDA ('AUDUSD', 'SUS', -1, 1796374800) live -1.076 replay None
  BEDA ('USDCAD', 'SUS', -1, 1796389200) live -1.11 replay None
  BEDA ('USDCHF', 'SUS', 1, 1796130000) live 2.569 replay None
  BEDA ('NZDUSD', 'N3', -1, 1795737600) live -3.321 replay -3.2544622411976656

## 2. Penyebab SL 7 hari terakhir
- Tue 01 Dec 22:00 WIB GBPUSD SELL [SUSULAN] MFE +0.02R · 0 jam ke SL · Breakout palsu (SL <= 2 jam, MFE < 0,3R)

Ringkas: {'Breakout palsu (SL <= 2 jam, MFE < 0,3R)': 1}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 2 trade · -0.700R/trade (backtest +0.07) · WR 50% (backtest 22%) · total -1.40R
- SUSULAN: 5 trade · +0.036R/trade (backtest +0.12) · WR 40% (backtest 48%) · total +0.18R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.14) · WR 100% (backtest 66%) · total +0.69R
- Total: 8 trade · -0.53R · DD 3.5R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- LIVE (juara): 5 trade · -0.82R · WR 60%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 4 trade · -2.29R · WR 25%
- Dengan Senin: 5 trade · -0.82R · WR 60%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 6 trade · -2.09R · WR 50%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 4 trade · +0.08R · WR 75%
```
