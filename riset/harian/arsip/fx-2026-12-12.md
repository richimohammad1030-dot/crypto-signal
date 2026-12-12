# Rutinitas harian FX · Sat 12 Dec 2026 15:27 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Replay · penyebab SL · kesehatan · bayangan OK (13.8 mnt)
```
Live sejak 20 Nov 2026 · 16 hari bursa selesai · trade live tercatat 12

## 1. Replay kesetaraan (wajib IDENTIK)
live 12 trade · replay 6 trade -> BEDA
  BEDA ('EURUSD', 'SUS', -1, 1796914800) live 0.462 replay None
  BEDA ('GBPUSD', 'SUS', -1, 1796137200) live -0.9 replay None
  BEDA ('USDCAD', 'SUS', -1, 1796389200) live -1.11 replay None
  BEDA ('USDCAD', 'SUS', 1, 1796828400) live -1.108 replay None
  BEDA ('USDCHF', 'SUS', 1, 1796130000) live 2.569 replay None
  BEDA ('USDCHF', 'SUS', 1, 1796716800) live -0.278 replay None
  BEDA ('NZDUSD', 'N3', -1, 1795737600) live -3.321 replay -3.2544622411912685

## 2. Penyebab SL 7 hari terakhir
- Tue 08 Dec 10:00 WIB AUDUSD SELL [UTAMA] MFE +0.32R · 0 jam ke SL · Berbalik perlahan

Ringkas: {'Berbalik perlahan': 1}
Celah berulang (>= 3 kali kategori sama dalam 7 hari) = kandidat ide riset mingguan.

### Kesehatan live vs ekspektasi backtest
- UTAMA: 3 trade · -0.826R/trade (backtest +0.07) · WR 33% (backtest 22%) · total -2.48R
- SUSULAN: 8 trade · -0.093R/trade (backtest +0.12) · WR 38% (backtest 48%) · total -0.75R
- LANJUT: 1 trade · +0.692R/trade (backtest +0.14) · WR 100% (backtest 66%) · total +0.69R
- Total: 12 trade · -2.53R · DD 5.6R (backtest DD maks 36R = batas peringatan)

## 3. Live vs bayangan (sejak live, hari yang sama)
- LIVE (juara): 6 trade · -2.08R · WR 50%
- Tanpa pecah (UTAMA s/d 23:00, tanpa susulan): 5 trade · -3.54R · WR 20%
- Dengan Senin: 6 trade · -2.08R · WR 50%
- LIVE + BALAS (balik, SL/TP 0,15/0,3 ATR): 9 trade · -5.66R · WR 33%
- SUSULAN s/d 22:00 WIB (kandidat 29 Nov): 6 trade · -2.08R · WR 50%
```
