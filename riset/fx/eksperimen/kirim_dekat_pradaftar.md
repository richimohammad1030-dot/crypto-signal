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
