# Rutinitas harian FX · Sat 05 Dec 2026 06:32 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (13.4 mnt)
```
Live sejak 20 Nov 2026 · 11 hari bursa selesai · trade live tercatat 8

## 1. Replay kesetaraan (wajib IDENTIK)
live 8 trade · replay 7 trade -> BEDA
  BEDA ('USDCHF', 'SUS', 1, 1796130000) live 2.569 replay None
  BEDA ('NZDUSD', 'N3', -1, 1795737600) live -3.321 replay -3.254462241172076

## 2. Penyebab SL 7 hari terakhir
- Tue 01 Dec 22:00 WIB GBPUSD SELL [SUSULAN] MFE +0.02R · 0 jam ke SL · Breakout palsu (SL <= 2 jam, MFE < 0,3R)
- Fri 04 Dec 16:00 WIB AUDUSD SELL [SUSULAN] MFE +0.34R · 3 jam ke SL · Berbalik perlahan
- Fri 04 Dec 20:00 WIB USDCAD SELL [SUSULAN] MFE +0.85R · 1 jam ke SL · Sempat untung >= 0,5R lalu berbalik

Ringkas: {'Breakout palsu (SL <= 2 jam, MFE < 0,3R)': 1, 'Berbalik perlahan': 1, 'Sempat untung >= 0,5R lalu berbalik': 1}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 2 trade · -0.700R/trade (backtest +0.07) · WR 50% (backtest 22%) · total -1.40R
- SUSULAN: 5 trade · +0.036R/trade (backtest +0.12) · WR 40% (backtest 48%) · total +0.18R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.14) · WR 100% (backtest 66%) · total +0.69R
- Total: 8 trade · -0.53R · DD 3.5R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- LIVE (juara): 7 trade · -3.01R · WR 43%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 6 trade · -3.47R · WR 17%
- Dengan Senin: 7 trade · -3.01R · WR 43%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 9 trade · -5.43R · WR 33%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 6 trade · -2.11R · WR 50%
```
