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
