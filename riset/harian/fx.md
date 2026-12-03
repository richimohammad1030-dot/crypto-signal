# Rutinitas harian FX · Fri 04 Dec 2026 01:29 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (15.7 mnt)
```
Live sejak 20 Nov 2026 · 10 hari bursa selesai · trade live tercatat 6

## 1. Replay kesetaraan (wajib IDENTIK)
live 6 trade · replay 4 trade -> BEDA
  BEDA ('GBPUSD', 'SUS', -1, 1796137200) live -0.9 replay None
  BEDA ('USDCHF', 'SUS', 1, 1796130000) live 2.569 replay None
  BEDA ('NZDUSD', 'N3', -1, 1795737600) live -3.321 replay -3.254462241189136

## 2. Penyebab SL 7 hari terakhir
- Fri 27 Nov 07:00 WIB NZDUSD SELL [UTAMA] MFE +0.66R · 3 jam ke SL · Sempat untung >= 0,5R lalu berbalik

Ringkas: {'Sempat untung >= 0,5R lalu berbalik': 1}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 2 trade · -0.700R/trade (backtest +0.07) · WR 50% (backtest 22%) · total -1.40R
- SUSULAN: 3 trade · +0.788R/trade (backtest +0.12) · WR 67% (backtest 48%) · total +2.36R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.14) · WR 100% (backtest 66%) · total +0.69R
- Total: 6 trade · +1.66R · DD 3.5R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- LIVE (juara): 4 trade · +0.08R · WR 75%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 3 trade · -1.39R · WR 33%
- Dengan Senin: 4 trade · +0.08R · WR 75%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 5 trade · -1.19R · WR 60%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 4 trade · +0.08R · WR 75%
```
