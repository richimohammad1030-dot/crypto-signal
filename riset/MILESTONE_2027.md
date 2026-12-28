# MILESTONE 2027

Status: **terkunci** · diperbarui 2026-12-28. Berkas ini DIBUAT OTOMATIS dari `rencana_2027.json` (`python riset/rencana.py --md`); jangan diubah tangan.

Definisi T1-T9 ada di `MILESTONE_2026.md`. Sesi riset cukup menjalankan `python riset/rencana.py <bot>`.

## Standar semester 1
Pemilik, 28 Des 2026. Menggantikan T1-T8 yang sudah terpenuhi; berlaku kuartal 1 dan 2.

- S1 · Profit factor ≥ 1,5 (Sesudah biaya, sejak 2022, pada versi live)
- S2 · Win rate ≥ 45% (Sesudah biaya, sejak 2022)
- S3 · Pertumbuhan ≥ 11% per tahun (Per bot, pada risiko live)
- S4 · Intraday: tiap hari ada order yang terisi (Diukur sebagai persen hari dengan minimal satu order terisi)
- S5 · Otomatisasi trading (Kode eksekusi, uji demo, lalu akun asli)
- S6 · Skill bot (Kurikulum yang disepakati, satu skill tuntas sebelum skill berikutnya)

Sisa 2026 yang masih dikejar: T9 (data baru): Swing, XAU, Forex; T1 (tanpa tahun minus): Forex.

Pagar: T1, T2, T6 (drawdown ≤ 20%), T7 (kalah beruntun ≤ 10), dan T8 tidak lagi dihitung sebagai milestone, tetapi tetap menjadi pagar: versi baru yang melanggarnya tidak dipasang.

## 2027 · Standar lebih tinggi, lalu otomatis
2027-01-01 s.d. 2027-12-31. Semester 1 mengejar standar baru dan menjalankan trading otomatis. Semester 2 ditahan: targetnya dibahas bersama paling lambat Juni.

Target:
- Semua: Keempat bot memenuhi profit factor ≥ 1,5, win rate ≥ 45%, dan pertumbuhan ≥ 11% per tahun paling lambat 30 Juni (Kini (sejak 2022): Swing 1,59 · 68% · 25%. XAU 1,39 · 49% · 20%. Intraday 1,33 · 64% · 26% (dengan pemulihan dan ukuran setengah). FX 1,19 · 40% · 12% (2023–26))
- Semua: Automation mulai April, semua bot yang lolos otomatis paling lambat 30 Juni
- Intraday: Setiap hari ada order Intraday yang terisi paling lambat 30 Juni (Kini 45% hari di backtest 2026 dan 22 dari 61 hari di live)
- Semua: Skill SNR dipakai live di ≥ 1 bot, dan skill ke-2 berjalan (Kini semua bot masih di tahap 2 SNR)
- Semua: Drawdown gabungan tidak pernah melewati 30% (Rem: risiko separuh di 15%, semua berhenti di 25%)
- Semua: Target semester 2 disepakati paling lambat 30 Juni (Kuartal 3 dan 4 sengaja dikosongkan (keputusan Anda 28 Des))

Cara:
- Semua: Tiap bot punya versi cadangan yang diuji bersamaan sejak Januari (mulai Januari)
- Semua: Target kerja yang meleset 7 hari dilaporkan ke Anda beserta gantinya (sepanjang semester 1)
- Semua: Versi baru hanya menggantikan versi live bila menang di data baru (sepanjang tahun)

Keputusan pemilik: 31 Mar: bot yang belum lolos T1–T9 dihentikan. 30 Jun: target semester 2.
Bila gagal: Bila profit factor 1,5 tidak tercapai tanpa membuang terlalu banyak trade, angkanya dilaporkan apa adanya dan Anda yang memutuskan.

## S1 · Naik standar, lalu otomatis
2027-01-01 s.d. 2027-06-30. Kuartal 1 membereskan sisa 2026 dan menyiapkan eksekusi. Kuartal 2 mengejar standar baru sambil menjalankan bot otomatis.

Target:
- Semua: 22 milestone kuartal 1 dan 21 milestone kuartal 2 punya hasil tertulis: tercapai atau gagal
- Semua: Standar baru (S1–S3) terpenuhi di semua bot yang masih aktif
- Semua: Automation berjalan ≥ 8 minggu tanpa salah order
- Semua: Drawdown gabungan ≤ 20% selama semester 1

Cara:
- Semua: Kuartal 1: uji maju versi live baru, cadangan, dan uji eksekusi berjalan bersamaan (Jan–Mar)
- Semua: Kuartal 2: ukuran minimum dulu, risiko normal setelah 4 minggu bersih (Apr–Jun)

Keputusan pemilik: 30 Jun: target semester 2, dan tambah modal atau tahan.
Bila gagal: Bila hanya 2 bot yang lolos, automation tetap mulai April dengan 2 bot itu.

## S2 · Ditahan: menunggu diskusi
2027-07-01 s.d. 2027-12-31. Semester 2 sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.

## Q1 · Bereskan sisa 2026, siapkan eksekusi
2027-01-01 s.d. 2027-03-31. Versi terbaik sudah live sejak awal Januari. Kuartal ini membuktikannya di data baru.

Target:
- Semua: Swing, XAU, dan Intraday lulus uji maju versi live (T9) (Masing-masing ≥ 30 trade dan ≥ 6 minggu, tanpa ganti setelan)
- FX: FX punya mesin yang lolos T1 dan T9, atau dihentikan 31 Maret (Peluang rendah: 25 mesin baru diuji 24–27 Des, 0 lolos)
- Semua: Win rate ≥ 45% dan pertumbuhan ≥ 11% per tahun di semua bot aktif (Di backtest sudah terpenuhi 3 bot; FX belum. Hasil uji maju tidak boleh jauh di bawahnya)
- Semua: Eksekusi otomatis lulus uji demo 4 minggu tanpa salah order
- Semua: Skill SNR lulus tahap 2 (bisa memakai) di ≥ 1 bot (Definisi lama gagal di semua bot; memakai definisi baru)

Cara:
- FX: 3 mesin baru yang tidak saling mirip diuji di data yang belum dipakai (paling lambat 27 Januari)
- Semua: Cadangan tiap bot masuk uji bayangan (Januari; batas akhir 9–14 Februari)
- Semua: Audit independen untuk tiap klaim lolos (sebelum dipasang)
- Semua: Token tambahan diajukan Jumat bila ada pekerjaan yang jelas menaikkan peluang (tiap Jumat sebelum 17:00)

Keputusan pemilik: 31 Mar: bot yang belum lolos T1–T9 dihentikan, modalnya pindah ke bot yang lolos.
Bila gagal: Pencarian mesin FX jalan terus sampai ketemu. Bila 31 Maret belum ada yang lolos, bot FX live berhenti mengirim sinyal dan modalnya pindah, tetapi pencarian tidak berhenti.

## Q2 · Automation berjalan, standar baru tercapai
2027-04-01 s.d. 2027-06-30. Bot yang lolos dieksekusi otomatis, sementara versi live dinaikkan ke standar baru.

Target:
- Semua: Profit factor ≥ 1,5 di semua bot aktif (Target terberat. Hanya Swing yang kini di atasnya)
- Semua: Semua bot yang lolos otomatis paling lambat 30 Juni
- Intraday: Setiap hari ada order Intraday yang terisi (≥ 95% hari)
- Semua: SNR live di ≥ 1 bot, skill ke-2 lulus tahap 1 di ≥ 1 bot
- Semua: Kuartal 2 tidak rugi, rata-rata ≥ 2% per bulan, drawdown ≤ 20% (Kesepakatan 24 Des)

Cara:
- Semua: April ukuran minimum, Mei risiko separuh, Juni risiko penuh (Apr–Jun)
- Semua: Tiap order dicocokkan dengan sinyal: harga, ukuran, SL, TP (tiap hari)

Keputusan pemilik: 30 Jun: target semester 2.
Bila gagal: Bila eksekusi bermasalah, bot kembali ke sinyal manual hari itu juga dan perbaikan diuji di demo.

## Q3 · Ditahan: menunggu diskusi
2027-07-01 s.d. 2027-09-30. Kuartal 3 sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.

## Q4 · Ditahan: menunggu diskusi
2027-10-01 s.d. 2027-12-31. Kuartal 4 sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.

## Bulan 01 · Versi terbaik live, celah standar baru dipetakan
2027-01-01 s.d. 2027-01-31. Swing pindah versi 1 Januari, XAU di sinyal pertama 4 Januari. Semua celah ke standar baru diukur bulan ini.

Target:
- Semua: Versi terbaik Swing (1 Jan) dan XAU (4 Jan) terpasang live, 0 selisih dengan mesin riset selama 2 minggu (Kode dan uji kesetaraan sudah siap 28 Des)
- FX: ≥ 1 mesin baru lolos T1–T8 di data yang belum dipakai paling lambat 27 Januari (26 mesin baru diuji 24–28 Des, 0 lolos. Lewat 27 Januari pencarian tetap jalan, tetapi uji maju tidak sempat selesai sebelum 31 Maret)
- Semua: Profit factor: kelompok trade yang menariknya ke bawah 1,5 ditemukan di tiap bot, ≥ 1 perbaikan per bot masuk bayangan (Pilih di data lama, uji di data yang belum dilihat)
- Intraday: Penyebab hari tanpa order terukur, dan ≥ 2 rancangan pengisi hari kosong diuji (Penyebab sudah terukur 28 Des (2026): 28% hari BTC turun dan 14% hari BTC netral tanpa order, 12% hari ada order tetapi tidak terisi. 5 pengisi sederhana diuji, semuanya rugi)
- Semua: Kode eksekusi Binance dan EA MT5 tersimpan di repo dan lulus uji tanpa mengirim order (Eksekutor Binance tidak ada di repo; EA MT5 belum dibuat)
- Semua: SNR: definisi baru ditulis dan diuji tahap 2 di keempat bot (Aturan Anda: skill berikutnya tidak dimulai sebelum SNR tuntas)

Cara:
- FX: Cari mesin FX sampai ketemu (2x sehari sampai 31 Des, lalu Rabu dan Minggu); aturan ditulis dulu, data uji dibuka satu kali per ide (terus sampai ketemu)
- Swing: Hitung ulang risiko K4 (aturan tiap 1 Januari) dan laporkan bila berbeda dari 0,54% (minggu ke-1)
- Semua: Saringan malam memakai versi live baru sebagai pembanding dan standar S1–S3 sebagai skor (minggu ke-1)
- Semua: Laporan bulan: tercapai atau gagal, dan sebabnya (31 Jan)
- XAU: Modul balik arah XAU dikecilkan ke 0,25x di bayangan: profit factor backtest 1,39 → 1,47, drawdown 11,9% → 9,6% (minggu ke-1)
- Intraday: Modul pagi hanya koin peringkat 1–25, jual pagi 0,5x, dan tutup dengan order limit: profit factor backtest 1,33 → 1,42 (minggu ke-1, di bayangan)
- Swing: Bandingkan koin peringkat 1–10 dengan 11+ (sejak 2024 profit factor 1,93 lawan 1,1) memakai daftar koin sesuai masanya (minggu ke-2)
- Intraday: Mesin khusus hari BTC turun dan netral, aturan ditulis sebelum diuji (minggu ke-2 sampai 4)

Keputusan pemilik: Laporan akhir Januari: strategi mana yang diganti cadangannya.

## Bulan 02 · Putusan uji maju, eksekusi demo mulai
2027-02-01 s.d. 2027-02-28. Tiga uji maju selesai sekitar pertengahan bulan. Order demo mulai dikirim otomatis.

Target:
- Intraday: Lulus uji maju: ≥ 30 trade, ≥ 6 minggu, untung (Perkiraan 1 Februari)
- Semua: Swing dan XAU: uji maju versi live baru diputuskan (XAU sekitar 15 Februari, Swing pertengahan Februari)
- Semua: Profit factor versi uji ≥ 1,4 di ≥ 3 bot, dinilai di data yang tidak dipakai memilih
- Intraday: ≥ 60% hari punya order terisi di versi uji, tanpa menurunkan profit factor
- Semua: Eksekutor mengirim, mengubah, dan menutup order demo 2 minggu tanpa salah
- Semua: SNR definisi baru lolos uji berjalan di ≥ 1 bot dan masuk bayangan

Cara:
- Semua: Bandingkan tempat eksekusi: jalur gratis, server, dan biaya terhadap modal (minggu ke-1)
- Semua: Rem drawdown (15% separuh, 25% berhenti) diuji di data sejarah (minggu ke-2)
- XAU: Risiko lot terkecil emas ≤ ukuran sinyal terkecil (0,1% saldo) (minggu ke-1)
- Semua: Laporan bulan (28 Feb)
- Intraday: Bila mesin hari kosong belum lolos: ajukan pilihan order kecil 0,1x (menutup 80% hari, biaya sekitar 3–5% per tahun) (28 Feb, keputusan Anda)
- Semua: Bot yang belum untung di penilaian Februari tetap diuji dengan setelan sama; penilaian terakhir 31 Maret (Februari)

Keputusan pemilik: Tempat eksekusi: jalur gratis atau server berbayar.

## Bulan 03 · Lolos atau berhenti
2027-03-01 s.d. 2027-03-31. Tidak ada perpanjangan. Tiap bot mendapat putusan akhir dengan bukti.

Target:
- Semua: Putusan akhir 4 bot, teraudit
- Semua: Win rate ≥ 45% dan pertumbuhan ≥ 11% per tahun terpenuhi di semua bot yang lanjut
- Semua: Demo otomatis genap 4 minggu tanpa salah order
- Semua: Paket mulai automation: daftar bot, risiko, rem, cara mematikan
- Intraday: ≥ 70% hari punya order terisi di versi uji

Cara:
- Semua: Audit independen semua versi yang akan otomatis (minggu ke-2 dan 3)
- XAU: Jumat Agung: emas libur, FX tetap mengirim sinyal (26 Mar)
- Semua: Laporan bulan dan kuartal (31 Mar)
- Semua: Versi dengan profit factor lebih tinggi masuk live hanya bila menang di bayangan ≥ 6 minggu (minggu ke-3)

Keputusan pemilik: 31 Mar: bot mana yang mulai otomatis pada April.

## Bulan 04 · Automation mulai, ukuran minimum
2027-04-01 s.d. 2027-04-30. Uang sungguhan mulai bekerja. Yang dinilai bulan ini adalah eksekusinya.

Target:
- Semua: ≥ 2 bot otomatis di akun asli
- Semua: 0 salah order selama 2 minggu pertama; tombol berhenti dan rem terbukti bekerja
- Semua: Profit factor ≥ 1,5 di ≥ 2 bot (versi uji)
- Intraday: ≥ 80% hari punya order terisi
- Semua: SNR genap 4 minggu di bayangan, tidak lebih buruk dari versi tanpa SNR

Cara:
- Semua: Bot pertama minggu ke-1, bot kedua minggu ke-3 (sepanjang bulan)
- Semua: Laporan bulan (30 Apr)
- Semua: Bot yang profit factor versi ujinya masih di bawah 1,5 mendapat satu mesin tambahan, bukan saringan tambahan (sepanjang April)

Keputusan pemilik: Naik ke risiko separuh di Mei, atau tahan.

## Bulan 05 · Risiko separuh
2027-05-01 s.d. 2027-05-31. Risiko naik ke separuh normal setelah eksekusi terbukti bersih.

Target:
- Semua: 4 minggu berturut-turut tanpa salah order
- Semua: Selisih harga eksekusi dan sinyal ≤ yang dipakai di backtest
- Semua: Profit factor ≥ 1,5 di ≥ 3 bot (versi uji)
- Intraday: ≥ 90% hari punya order terisi
- Semua: Usulan pasang SNR ke bot live diajukan, dan skill ke-2 mulai tahap 1

Cara:
- Semua: Bot ketiga otomatis bila lolos (minggu ke-2)
- Semua: Laporan bulan (31 Mei)
- Semua: Perpanjang bayangan versi terbaik sampai 30 Juni supaya angka Juni bukan dari backtest saja (sepanjang Mei)

Keputusan pemilik: Naik ke risiko penuh di Juni, dan pasang SNR atau tidak.

## Bulan 06 · Standar baru penuh, evaluasi semester
2027-06-01 s.d. 2027-06-30. Semua target semester 1 dinilai apa adanya.

Target:
- Semua: Semua bot yang lolos otomatis pada risiko yang disetujui
- Semua: Profit factor ≥ 1,5, win rate ≥ 45%, pertumbuhan ≥ 11% per tahun di semua bot aktif
- Intraday: ≥ 95% hari punya order terisi
- Semua: Skill ke-2 lulus tahap 1 di ≥ 1 bot
- Semua: Rapor semester 1 dan target semester 2 disepakati
- Semua: Rata-rata kuartal 2 ≥ 2% per bulan

Cara:
- Semua: Bandingkan hasil live dengan simulasi, perbaiki simulasinya bila terlalu optimistis (minggu ke-2)
- Semua: Diskusi semester 2 bersama Anda (minggu ke-3)
- Semua: Laporan bulan, kuartal, semester (30 Jun)

Keputusan pemilik: Target semester 2, tambah modal atau tahan.

## Bulan 07 · Ditahan: menunggu diskusi
2027-07-01 s.d. 2027-07-31. Juli sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.

## Bulan 08 · Ditahan: menunggu diskusi
2027-08-01 s.d. 2027-08-31. Agustus sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.

## Bulan 09 · Ditahan: menunggu diskusi
2027-09-01 s.d. 2027-09-30. September sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.

## Bulan 10 · Ditahan: menunggu diskusi
2027-10-01 s.d. 2027-10-31. Oktober sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.

## Bulan 11 · Ditahan: menunggu diskusi
2027-11-01 s.d. 2027-11-30. November sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.

## Bulan 12 · Ditahan: menunggu diskusi
2027-12-01 s.d. 2027-12-31. Desember sengaja dikosongkan. Targetnya dibahas bersama paling lambat Juni karena direncanakan terobosan yang lebih besar.

Target:
- Semua: Target dibahas bersama paling lambat Juni (Draf lama tersimpan di riwayat repo (revisi 3))

Cara:

Keputusan pemilik: Isi target periode ini.
