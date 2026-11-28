# Rutinitas harian FX · Sun 29 Nov 2026 05:36 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (0.9 mnt)
```
Live sejak 20 Nov 2026 · 6 hari bursa selesai · trade live tercatat 4

## 1. Replay kesetaraan (wajib IDENTIK)
live 4 trade · replay 7 trade -> BEDA
  BEDA ('AUDUSD', 'B3', -1, 1795590000) live 0.692 replay None
  BEDA ('AUDUSD', 'N3', -1, 1795575600) live 1.922 replay None
  BEDA ('EURUSD', 'B3', -1, 1795503600) live None replay 0.6995511913432392
  BEDA ('EURUSD', 'N3', -1, 1795496400) live None replay 1.9327349217910204
  BEDA ('EURUSD', 'SUS', -1, 1795784400) live 0.695 replay None
  BEDA ('GBPUSD', 'B3', -1, 1795521600) live None replay -0.779119838910645
  BEDA ('GBPUSD', 'SUS', -1, 1795507200) live None replay 2.596633422719558
  BEDA ('NZDUSD', 'B3', -1, 1795496400) live None replay 0.6449903726586557
  BEDA ('NZDUSD', 'N3', -1, 1795485600) live None replay 1.8599871635447771
  BEDA ('NZDUSD', 'N3', -1, 1795737600) live -3.321 replay None
  BEDA ('USDCAD', 'SUS', -1, 1795604400) live None replay -0.23678088784714013

## 2. Penyebab SL 7 hari terakhir
- Tue 24 Nov 19:00 WIB GBPUSD SELL [LANJUT] MFE +0.34R · 3 jam ke SL · Berbalik perlahan

Ringkas: {'Berbalik perlahan': 1}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 2 trade · -0.700R/trade (backtest +0.07) · WR 50% (backtest 22%) · total -1.40R
- SUSULAN: 1 trade · +0.695R/trade (backtest +0.12) · WR 100% (backtest 48%) · total +0.69R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.14) · WR 100% (backtest 66%) · total +0.69R
- Total: 4 trade · -0.01R · DD 3.3R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- LIVE (juara): 7 trade · +6.72R · WR 71%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 3 trade · +3.56R · WR 67%
- Dengan Senin: 7 trade · +6.72R · WR 71%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 7 trade · +6.72R · WR 71%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 7 trade · +6.72R · WR 71%
```
