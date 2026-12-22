# Pra-daftar · Crypto Swing K4 dengan funding Hyperliquid (22 Des 2026, ditulis SEBELUM data HL swing diunduh & dihitung)
Diminta pemilik 22 Des 18:22 WIB. Lanjutan B9: bot live menyaring SELL dengan funding Hyperliquid (HL), backtest panjang memakai arsip Binance dulu.
Yang diuji: K4 tetap (b0.15_k0.1_f0.25_cek_none + revenge K2) @0,54%, mesin m117_mesin_2026-12-15.py. Satu-satunya yang diganti = sumber funding
syarat SELL. Biaya funding, aturan, dan risiko tidak disentuh. Data candle sama dengan hitungan 22 Des siang.

Definisi:
- C0 lama : Binance dulu, HL cadangan. Harus mereproduksi CSV 22 Des persis sebelum lanjut.
- C1 utama: HL bila >= 24 nilai dalam 72 jam; kalau tidak ada, Binance.
- C2 ketat: sejak 12 Mei 2023 (awal riwayat HL) persis live, tanpa HL = tidak SELL; sebelum itu Binance.

Aturan putusan (ditetapkan sekarang, tidak dilonggarkan):
- T1, T3-T8 dinilai seperti 22 Des: PIT 2022-26 @0,54%, T6 memakai DD mark-to-market <= 20%. Swing "lolos T1-T8" hanya bila C1 DAN C2 lolos nominal.
- Klaim "lolos juga di stres (-0,03R)" hanya dipertahankan bila C1 dan C2 lolos di stres.
- Target yang gagal di salah satu ditandai GAGAL di dashboard dan dilaporkan. Tidak ada penyetelan parameter, pemilihan definisi, atau perubahan risiko di sesi ini.
- T9 dihitung dengan aturan 4 Des yang sama (ambang 0,7 x R/thn 2020-23 daftar bot; OOS 2024-26 bot & PIT >= ambang, PF > 1,1).
  Angka T9 hanya dilaporkan; bila tiba-tiba lolos, TIDAK diklaim lolos (jalur T9 tetap uji maju 40 trade).
- Juara v2 live (tanpa revenge, b0) dihitung sebagai info.
Data HL: semua keputusan SELL (cek 4 jam, tren turun) koin semesta PIT + daftar bot sejak 12 Mei 2023.

# HASIL (22 Des 2026 malam, setelah pra-daftar cc58fbbb)
C0 mereproduksi CSV 22 Des persis (PIT & daftar bot identik byte). K4 @0,54%, 2022-26:
| | C0 lama (Binance dulu) | C1 HL dulu | C2 ketat = live |
|---|---|---|---|
| PIT normal | +22,8%/thn, PF 1,54, runtun 10, MTM 11,4% | +20,6%, 1,48, 10, 10,9% | +19,7%, 1,46, 10, 10,9% |
| PIT normal per tahun terlemah | 2025 +10,5% | 2025 +8,2% | 2025 +5,4% |
| PIT stres -0,03R | +13,2%, 0 tahun minus | +11,0%, 2025 -0,8% | +10,1%, 2025 -3,8% |
| Daftar bot normal / stres | +25,8 / +16,1% | +24,5 / +14,8% | +22,5 / +12,8% |
| T9 (ambang; PIT; bot) | 42,8; 39,2; 43,3 | 44,1; 32,4; 36,7 | 43,1; 31,7; 32,3 |
| SELL PIT sejak Mei 2023 | 992 trade +42,9R | 1.011 trade +12,0R | 940 trade +10,9R |

Putusan sesuai aturan: T1-T8 NORMAL tetap LOLOS (C1 & C2). Klaim "lolos juga di stres" DICABUT (T1 stres gagal di 2025). T9 tetap GAGAL dan
jaraknya melebar; jalurnya tetap uji maju 40 trade (15/40, +3,23R), aturan tidak berubah. Tidak ada penyetelan.
- Tanda funding HL vs Binance berbeda di 23% keputusan SELL (32.882 dari 143.601). Sebagian untung SELL K4 di backtest lama berasal dari funding yang tidak dilihat bot.
- Versi live v2 (tanpa revenge/kunci) @0,54% dengan HL: PIT +29,4% (C1) / +33,0% (C2) per tahun, 0 tahun minus normal & stres; T4 (WR 39-40%) & T7 (runtun 17-25) gagal seperti sebelumnya.
- Celah: HL mencatat funding per 8 jam sampai 8 Juni 2023 (< 24 nilai) -> C1 memakai Binance, C2 tidak SELL di masa itu.
- Dipasang di riset: funding_hl.py + data/funding_hl_swing.json.gz; dipakai pit.py, backtest_crypto.py, _replay.py (4.186 dari 4.188 trade = C1). Angka juara di saringan malam bergeser.
