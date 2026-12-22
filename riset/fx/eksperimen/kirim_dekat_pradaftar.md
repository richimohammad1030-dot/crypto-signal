# Pra-daftar · aturan KIRIM bot FX (diminta pemilik 22 Des 2026 22:40 WIB) · ditulis sebelum hasil dihitung
Permintaan: (1) order yang masih jauh dari harga tidak dikirim; (2) sinyal yang dikirim terjemput di hari itu; (3) tidak ada hapus 14:00 lalu pasang
lagi 15:00 untuk level yang sama; (4) tiap hari ada sinyal. Strategi (level, SL, TP) tidak dicari ulang; yang diuji hanya KAPAN dikirim.
Data: level & ATR dari Dukascopy H1 (sama dengan bot), eksekusi di candle 5 menit akun Exness Cent 2019 - Nov 2026, 7 pair. Bot jalan tiap jam;
keputusan memakai harga tepat di jam itu, order baru dianggap terpasang 15 menit kemudian (kenyataan live: pesan tiba menit ke 9-19).
Pembanding:
- P0 = aturan backtest (UTAMA aktif sejak 07:00, seolah pesan seketika).   - P1 = kenyataan sekarang (UTAMA 08:20-14:00, SUSULAN mulai 15:15).
Rancangan:
- N(x) = STOP DEKAT: tiap jam 07:00-21:00, kirim order STOP hanya bila jarak harga ke level <= x ATR harian, x di {0,05; 0,1; 0,15; 0,2; 0,3}. Sekali kirim berlaku s.d. 23:00,
  tidak dihapus/diganti jam 14:00-15:00. Level yang sudah tertembus sebelum order terpasang tidak dikirim lagi. SL/TP mengikuti jam kirim: sebelum 14:00 = UTAMA, sesudahnya = SUSULAN.
- M(y) = SUDAH TEMBUS: kirim BUY/SELL MARKET setelah level tertembus di candle jam terakhir dan harga masih <= y ATR dari level, y di {0,05; 0,1; 0,2}. Terisi 100%.
- Kuota sama: maks 2 posisi searah USD, 1 per pair per hari, maks 4/hari.
Pilihan: x/y dipilih di 2019-2022, diperiksa di 2023-2026. Dipasang live hanya bila di KEDUA paruh: R/thn >= P1 dan PF >= P1 - 0,02, dan peluang terisi >= 80%.
Bila M dan N lolos, dipilih peluang terisi tertinggi. Hari tanpa sinyal dihitung; pengisi hari kosong F (15:15, pair terdekat ke level, MARKET searah level, SL 0,3/TP 0,8 ATR)
dan kebalikannya diuji dengan syarat sendiri: PF > 1,05 di kedua paruh. Bila gagal, TIDAK dipasang dan pemilik diberi tahu apa adanya.

## Hasil tahap 1 (22 Des) dan AMANDEMEN tahap 2 (ditulis sebelum tahap 2 dihitung; jujur: tahap 1 sudah terlihat)
Tahap 1: N(0,2) dipilih di 2019-22 dan lolos syarat R & PF di kedua paruh, tetapi peluang terisi 64-66% < 80%. M dan F gagal di 2023-26 -> tidak dipasang.
Tahap 2 hanya menaikkan peluang terisi, bukan mencari untung: (a) cek tiap 15 menit, jeda pasang 5 atau 10 menit; (b) x {0,05; 0,1; 0,15; 0,2};
(c) jam kirim terakhir {15:00, 18:00, 21:00}; (d) bila level sudah tertembus saat pesan tiba dan harga masih <= 0,1 ATR dari level -> masuk MARKET (dihitung terisi).
Syarat sama. Bila tidak ada yang >= 80% dan lolos R/PF, dipilih yang lolos R/PF di kedua paruh dengan peluang terisi tertinggi, dan angkanya disampaikan ke pemilik.

## HASIL & KEPUTUSAN (22 Des 2026 malam)
| Aturan | Sinyal/hari | Terjemput | R/thn 2019-22 / 2023-26 | PF | Hari ada sinyal (Sel-Jum) |
|---|---|---|---|---|---|
| Sekarang (P1) | 13,5 | 5% | +6,3 / -10,7 | 1,10 / 0,86 | 100% |
| **DIPASANG: x 0,1 ATR, cek 15 menit, jeda 10 menit, s.d. 21:00** | 0,44-0,51 | 81% / 83% | +7,5 / +4,3 | 1,25 / 1,12 | 33% / 39% |
| x 0,15 (tidak dipasang: terisi 75-80% < 80%) | 0,66-0,70 | 75% / 80% | +14,2 / +11,9 | 1,38 / 1,27 | 45% / 49% |
- Dengan LANJUT @0,75%: +4,8%/thn, DD 17,7%, minus 2019, 2023, 2024; runtun 23. T1, T5, T7 tetap gagal: ini perbaikan pengiriman, bukan kelulusan bot.
- Pengisi hari kosong (MARKET 15:15, dua arah) GAGAL: PF 0,90 di 2023-26 -> tidak dipasang. Sinyal setiap hari = memaksa trade rugi.
- MARKET setelah tembus (terisi 100%) GAGAL di 2023-26 (PF 0,91-1,00).
- Paritas fx_live.putuskan = riset: 547 hari, 0 beda. Gladi 1-22 Des dengan harga Yahoo: 2 sinyal sama dengan Exness, 1 beda 0,2 pip.
- Temuan: sinyal "07:00" selama ini baru tiba +-08:15 (bot butuh candle pertama hari itu).

## PERUBAHAN 23 Des 2026 01:39 WIB (keputusan pemilik: "pasang yang hasil ujinya paling besar")
x diubah 0,1 -> **0,15 ATR** sebelum sinyal pertama aturan baru. Total 2019-26 terbesar dari semua jarak yang diuji (+103R; x 0,2 +93R; x 0,1 +47R). Syarat terisi >= 80% di pra-daftar
dilepas pemilik dengan sadar (75% / 80%). Dengan LANJUT @0,75%: +10,5%/thn, PF 1,32, DD 15,8%, runtun 16; per tahun R: 2019 -15,7; 2020 +38,1; 2021 +18,4; 2022 +16,7; 2023 -4,8; 2024 +0,5; 2025 +16,0; 2026 +41,9.
T1 (2019, 2023 minus) dan T7 tetap gagal. Angka ini dipilih setelah hasil terlihat, jadi harapan nyata lebih rendah; bukti = uji maju sejak 23 Des.
Perbaikan teknis: pengecekan 07:00 memakai harga terakhir sebelum 07:00 (candle hari itu belum ada).
