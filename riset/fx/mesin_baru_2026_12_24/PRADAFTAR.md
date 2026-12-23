# PRA-DAFTAR · mesin baru FX (24 Des 2026, perintah pemilik 05:53 WIB) — ditulis & di-push SEBELUM hasil apa pun dilihat

Alasan: M4 tidak bisa lolos T1 (2023 & 2025 minus). ±35 rancangan + ±4.200 varian lama memakai 7 mayor; hampir semuanya breakout/arus dana. Babak ini
hanya keluarga yang BELUM pernah diuji di proyek (dicek ke ide.md, log.md, PRADAFTAR push 22 Des), di semesta yang lebih luas.

## Data
- HistData M1 -> M5 UTC, 28 pasangan dari 8 mata uang (+ XAG, WTI untuk R5), 2005 s.d. Nov 2026. Lubang 20 Feb-Jul 2023 ditandai: hari dengan < 70% candle dibuang, bukan ditebak.
- PILIH = 2006-2016. UJI = 2017-Nov 2026, dibuka SEKALI per keluarga dan hanya bila gerbang PILIH lolos. Jujur: 2017-26 sudah pernah dilihat untuk mesin LAIN, belum untuk keluarga di sini.
- Biaya = spread asli akun Cent Exness per pasangan per jam (tick Nov 2024, 2025, 2026) + 0,2 pip. Stres = biaya x 1,5. Bebas swap.

## Keluarga (UTAMA dulu; dalam kurung = tetangga untuk cek dataran, tidak dipilih)
 R1 SEPI: 10 pasangan tanpa mata uang Asia (EURGBP EURCHF GBPCHF EURCAD GBPCAD CADCHF USDCHF USDCAD EURUSD GBPUSD), 22:00-05:00 UTC. z = (tutup M5 - rata 36 candle)/sd 36; |z| >= 2,5 (2,0; 3,0)
    dan jarak ke rata >= 3x biaya -> lawan arah di open berikutnya. TP = rata saat masuk, SL = 2x jarak, tutup paksa 07:00 UTC. Rata 36 (24; 72).
 R2 ANGKA BULAT [Osler 2003, 2005]: 7 mayor, 07:00-17:00 UTC, level xx00 (yen: xxx.00 & xxx.50 -> kelipatan 0,5; lainnya 0,01), belum disentuh 24 jam.
    a) TEMBUS: stop 0,03 ATR14 D1 di balik level searah gerak, SL = TP = 0,25 ATR (0,15; 0,35), keluar 4 jam. b) PANTUL: limit 0,02 ATR sebelum level lawan gerak, SL 0,15 ATR, TP 0,20 ATR (0,15; 0,30), keluar 4 jam.
 R3 KEKUATAN MATA UANG: 8 mata uang diperingkat dari 28 pasangan. a) MOMENTUM [skripsi Massey; Menkhoff dkk 2012]: rata peringkat return 5, 10, 20 hari; beli 2 teratas lawan 2 terbawah (4 pasangan), tiap Senin 00:00 UTC, tahan 5 hari (3; 10).
    b) NILAI: lawan return 3 tahun, ganti tiap 20 hari (2 thn; 5 thn).
 R4 GAP AKHIR PEKAN [Dao dkk]: 28 pasangan, |buka Minggu - tutup Jumat| >= 0,15 ATR (0,10; 0,25), masuk 60 menit setelah buka ke arah tutup Jumat, TP tutup Jumat, SL 1,5x sisa jarak, keluar Selasa 00:00 UTC. Biaya x2.
 R5 TREN MINGGUAN: 28 pasangan + XAG + WTI, rata tanda return 20/60/120 hari (10/30/60; 60/120/250), bobot 1/ATR, ganti tiap Senin.
 R6 KEJUTAN HARIAN: |gerak hari| >= 2,0 ATR14 (1,5; 2,5) -> lawan arah 00:00 UTC, tahan 24 jam (48), SL 1 ATR.
 R7 MESIN BELAJAR (jenis mesin baru): satu model LightGBM untuk semua 28 pasangan. Tiga keputusan per hari: 00->07, 07->13, 13->20 UTC. Sasaran = return/ATR. Fitur: return 1j, 3j, sesi lalu, 1/2/5/20/60/250 hari (skala vol),
    posisi di rentang 5/20/60 hari, rasio vol, jarak angka bulat, hari, tanggal, tanda gotobi, kekuatan mata uang dasar & lawan 1/5/20 hari, id mata uang. Data dicerminkan (beli/jual simetris).
    Setelan TETAP, tidak disetel: 400 pohon, laju 0,02, 15 daun, min 2000 baris, fitur 0,5, L2 10. Latih ulang tiap 1 Jan memakai semua data sebelumnya; prediksi mulai 2010.
    Trade bila |prediksi| > 1,5x biaya/ATR (1,0; 2,0), maks 4 posisi terkuat per keputusan, SL 1 ATR. Gerbang PILIH = prediksi 2010-2016.

## Gerbang (tidak dilonggarkan)
 PILIH: Sharpe harian bersih >= 0,6, positif di kedua paruh, dan >= separuh tetangga Sharpe > 0,3. Lolos -> UJI dibuka sekali.
 UJI: Sharpe >= 0,5, >= 7 dari 10 tahun positif, stres tetap positif. Lolos -> KOMPONEN SAH.
 Mesin FX baru = semua KOMPONEN SAH + gaya lama yang sudah terbukti di 2001-2010 (SUSULAN TP1 dan gotobi), risiko sama per trade, dinilai T1-T8 di 2015-26. Tidak ada pemilihan subset setelah melihat hasil.
 Bila tidak ada komponen yang sah: dilaporkan GAGAL apa adanya; tidak ada penyetelan ulang di data yang sama.
 Hitungan percobaan: 9 aturan utama + 17 tetangga. Dengan 9 percobaan acak, peluang ada satu yang kebetulan Sharpe >= 0,6 di 11 tahun PILIH +-20%; karena itu UJI wajib.

---
# HASIL babak 1 di PILIH (2006-2016): SEMUA 9 aturan utama GAGAL gerbang (Sharpe >= 0,6). UJI tidak dibuka untuk satu pun.
 R1 -0,57 · R2a -2,25 · R2b -2,08 · R3a -0,29 · R3b -0,23 · R4 -4,34 · R5 +0,10 · R6 -0,31 · R7 mesin belajar +0,46 (stres +0,02; korelasi prediksi-hasil 0,031, positif 7 dari 7 tahun).
 Amandemen jujur: pasangan yang ada di akun Cent = 25 (NZDCAD, NZDCHF, CADCHF tidak ada); tiga itu hanya dipakai menghitung kekuatan mata uang.
# BABAK 2 (ditulis setelah bedah R7 di PILIH saja; UJI 2017-26 tetap tersegel)
 Temuan bedah PILIH: sinyal R7 ada di sesi 00-07 (korelasi 0,043) dan 07-13 UTC (0,046), positif di setiap tahun 2010-16; sesi 13-20 nyaris nol (0,009). Biaya masuk memakan hampir semua sinyal 00-07.
 R8 MESIN BELAJAR TAHAN LEBIH LAMA: model, fitur, setelan R7 tetap; keputusan 00->13 dan 07->13 UTC (sesi 13-20 dibuang; pilihan ini dibuat di PILIH). Rata 5 benih acak. Ambang 1,5x biaya (1,0; 2,0), maks 4.
 R9 = R8 + fitur makro harian berjeda 2 hari (FRED: VIX, yield AS 2 & 10 thn, WTI; perubahan 1 & 5 hari + tingkat z 250 hari). Tidak ada penyetelan.
 Gerbang sama persis. Bila R8 DAN R9 lolos, yang dibuka hanya R8 (lebih sederhana). Setelah babak ini tidak ada babak 3 untuk mesin belajar di data ini.
# HASIL babak 2 di PILIH: R8 LOLOS gerbang (Sharpe +1,01; stres +0,56; paruh +0,71/+1,08; tetangga +1,04/+1,11). R9 makro +0,93 (tidak menambah). UJI dibuka SEKALI untuk R8 x1,5.
