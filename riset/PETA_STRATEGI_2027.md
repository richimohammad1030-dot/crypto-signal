# PETA STRATEGI SEMESTER 1 2027

DIBUAT OTOMATIS dari `rencana_2027.json` -> `peta`. Peta strategi semester 1 (28 Des 2026, diminta pemilik). Tiap target dipegang tepat satu jalur. Peluang = hitungan dari sejarah bila tertulis "hitungan", selain itu penilaian peneliti. Diperbarui tiap akhir bulan.

## J1 · Uji maju versi live
Kini: Intraday 5 dari 30 trade. Swing mulai 1 Januari, XAU 4 Januari.

Strategi:
1. Setelan live dibekukan sampai 31 Maret; perbaikan hanya di bayangan
2. Mesin malam mencocokkan tiap trade live dengan mesin riset
3. Penilaian pertama Februari (≥ 30 trade, ≥ 6 minggu), penilaian terakhir 31 Maret

Cadangan: Bot yang belum untung di Februari diteruskan sampai 31 Maret. Yang tetap rugi berhenti.
Peluang: Hitungan: tiap bot 79–83% bila live = backtest, 67–75% bila separuhnya. Ketiganya sekaligus 53% dan 34%. Mesin tanpa keunggulan pun bisa lulus 52–66%, jadi uji maju bukan satu-satunya bukti.

Target yang dipegang:
- 01-T1: Versi terbaik Swing (1 Jan) dan XAU (4 Jan) terpasang live, 0 selisih dengan mesin riset selama 2 minggu
- 02-T1: Lulus uji maju: ≥ 30 trade, ≥ 6 minggu, untung
- 02-T2: Swing dan XAU: uji maju versi live baru diputuskan
- 03-T1: Putusan akhir 4 bot, teraudit
- Q1-T1: Swing, XAU, dan Intraday lulus uji maju versi live (T9)

## J2 · Profit factor ≥ 1,5
Kini: Swing 1,59 (1,48 dengan koin sesuai masanya), XAU 1,39, Intraday 1,33, FX 1,19.

Strategi:
1. XAU: modul balik arah dikecilkan ke 0,25x (1,39 → 1,47). Modul ini sudah lemah sejak 2015–2021, jadi bukan hanya dilihat dari hasil terbaru
2. Intraday: koin 1–25, jual pagi 0,5x, tutup dengan order limit (1,33 → 1,42)
3. Swing: jaga di atas 1,5 memakai koin sesuai masanya
4. Sisa celah ditutup mesin tambahan, bukan saringan tambahan

Cadangan: Bila mentok di 1,4: laporkan angka apa adanya dan harga yang harus dibayar (jumlah trade, pertumbuhan). Anda yang memutuskan.
Peluang: Penilaian: Swing 60%, XAU 45%, Intraday 25%, FX 10%.

Target yang dipegang:
- 01-T3: Profit factor: kelompok trade yang menariknya ke bawah 1,5 ditemukan di tiap bot, ≥ 1 perbaikan per bot masuk bayangan
- 02-T3: Profit factor versi uji ≥ 1,4 di ≥ 3 bot, dinilai di data yang tidak dipakai memilih
- 04-T3: Profit factor ≥ 1,5 di ≥ 2 bot (versi uji)
- 05-T3: Profit factor ≥ 1,5 di ≥ 3 bot (versi uji)
- 06-T2: Profit factor ≥ 1,5, win rate ≥ 45%, pertumbuhan ≥ 11% per tahun di semua bot aktif
- Q2-T1: Profit factor ≥ 1,5 di semua bot aktif
- S1-T2: Standar baru (S1–S3) terpenuhi di semua bot yang masih aktif
- 2027-T1: Keempat bot memenuhi profit factor ≥ 1,5, win rate ≥ 45%, dan pertumbuhan ≥ 11% per tahun paling lambat 30 Juni

## J3 · Order Intraday tiap hari
Kini: 44% hari di 2026. Hari kosong hampir seluruhnya saat BTC turun atau netral.

Strategi:
1. 5 pengisi sederhana sudah diuji 28 Des: semuanya rugi. Menutup 80% hari menurunkan profit factor 1,22 → 1,02
2. Cari mesin khusus hari BTC turun dan netral (Januari–Februari)
3. Bila belum ada: order kecil 0,1x. Profit factor 1,31 → 1,23 dan biaya sekitar 3–5% per tahun

Cadangan: Order kecil 0,1x, hanya dengan persetujuan Anda akhir Februari.
Peluang: Penilaian: 10% tanpa menurunkan profit factor, 70% dengan order kecil.

Target yang dipegang:
- 01-T4: Penyebab hari tanpa order terukur, dan ≥ 2 rancangan pengisi hari kosong diuji
- 02-T4: ≥ 60% hari punya order terisi di versi uji, tanpa menurunkan profit factor
- 03-T5: ≥ 70% hari punya order terisi di versi uji
- 04-T4: ≥ 80% hari punya order terisi
- 05-T4: ≥ 90% hari punya order terisi
- 06-T3: ≥ 95% hari punya order terisi
- Q2-T3: Setiap hari ada order Intraday yang terisi (≥ 95% hari)
- 2027-T3: Setiap hari ada order Intraday yang terisi paling lambat 30 Juni

## J4 · Mesin FX baru
Kini: 26 mesin diuji, 0 lolos. Kandidat terkuat TRIO, gagal tahun 2023 dan runtun 11.

Strategi:
1. Pencarian jalan terus sampai ketemu, tanpa batas tanggal (sesi Rabu dan Minggu)
2. Mesin yang tutup sebelum 23:00 didahulukan supaya bisa dipasang
3. TRIO tetap diuji maju di bayangan
4. Makin banyak ide diuji, makin tinggi syarat lolosnya

Cadangan: 31 Maret belum lolos: bot live berhenti, pencarian jalan terus.
Peluang: Penilaian: 10–15% ketemu sebelum 27 Januari, 5–10% lolos semua syarat 31 Maret.

Target yang dipegang:
- 01-T2: ≥ 1 mesin baru lolos T1–T8 di data yang belum dipakai paling lambat 27 Januari
- Q1-T2: FX punya mesin yang lolos T1 dan T9, atau dihentikan 31 Maret

## J5 · Trading otomatis
Kini: Kode eksekusi Binance tidak ada di repo, EA MT5 belum dibuat, server belum ada.

Strategi:
1. Januari: tulis ulang eksekutor Binance dan EA MT5, uji tanpa order
2. Februari: order demo 2 minggu; server harus sudah dipilih
3. Maret: demo genap 4 minggu, paket mulai untuk disetujui
4. April ukuran minimum, Mei separuh, Juni penuh

Cadangan: Server crypto belum ada: XAU jalan lebih dulu lewat EA MT5, bot crypto tetap manual.
Peluang: Penilaian: 80% bila server ada paling lambat 1 Februari, 30% bila tidak.

Target yang dipegang:
- 01-T5: Kode eksekusi Binance dan EA MT5 tersimpan di repo dan lulus uji tanpa mengirim order
- 02-T5: Eksekutor mengirim, mengubah, dan menutup order demo 2 minggu tanpa salah
- 03-T3: Demo otomatis genap 4 minggu tanpa salah order
- 03-T4: Paket mulai automation: daftar bot, risiko, rem, cara mematikan
- 04-T1: ≥ 2 bot otomatis di akun asli
- 04-T2: 0 salah order selama 2 minggu pertama; tombol berhenti dan rem terbukti bekerja
- 05-T1: 4 minggu berturut-turut tanpa salah order
- 05-T2: Selisih harga eksekusi dan sinyal ≤ yang dipakai di backtest
- 06-T1: Semua bot yang lolos otomatis pada risiko yang disetujui
- Q1-T4: Eksekusi otomatis lulus uji demo 4 minggu tanpa salah order
- Q2-T2: Semua bot yang lolos otomatis paling lambat 30 Juni
- S1-T3: Automation berjalan ≥ 8 minggu tanpa salah order
- 2027-T2: Automation mulai April, semua bot yang lolos otomatis paling lambat 30 Juni

## J6 · Skill bot
Kini: SNR gagal tahap 2 di keempat bot (Intraday 7 putaran).

Strategi:
1. Definisi baru: SNR sebagai penentu ukuran posisi di modul yang lemah, bukan saringan
2. Mulai dari bot dengan modul lemah yang jelas: XAU (balik arah) dan Intraday (jual pagi)
3. Skill ke-2 baru mulai setelah SNR lulus tahap 2

Cadangan: Definisi baru gagal lagi di akhir Februari: minta keputusan Anda, lanjut SNR atau pindah skill.
Peluang: Penilaian: 20%.

Target yang dipegang:
- 01-T6: SNR: definisi baru ditulis dan diuji tahap 2 di keempat bot
- 02-T6: SNR definisi baru lolos uji berjalan di ≥ 1 bot dan masuk bayangan
- 04-T5: SNR genap 4 minggu di bayangan, tidak lebih buruk dari versi tanpa SNR
- 05-T5: Usulan pasang SNR ke bot live diajukan, dan skill ke-2 mulai tahap 1
- 06-T4: Skill ke-2 lulus tahap 1 di ≥ 1 bot
- Q1-T5: Skill SNR lulus tahap 2 (bisa memakai) di ≥ 1 bot
- Q2-T4: SNR live di ≥ 1 bot, skill ke-2 lulus tahap 1 di ≥ 1 bot
- 2027-T4: Skill SNR dipakai live di ≥ 1 bot, dan skill ke-2 berjalan

## J7 · Hasil gabungan
Kini: Backtest gabungan versi Januari 5,9% per bulan, drawdown 20%.

Strategi:
1. Rem: risiko separuh di drawdown 15%, berhenti di 25%
2. Risiko per bot tidak dinaikkan untuk mengejar target
3. Tiap bulan hasil live dibandingkan dengan simulasi

Cadangan: Dua bulan berturut-turut di bawah separuh backtest: risiko diturunkan sampai sebabnya ketemu.
Peluang: Hitungan: ≥ 2% per bulan di kuartal 2 77% (55% bila live separuh backtest). Drawdown ≤ 20% 95% (80%).

Target yang dipegang:
- 03-T2: Win rate ≥ 45% dan pertumbuhan ≥ 11% per tahun terpenuhi di semua bot yang lanjut
- 06-T6: Rata-rata kuartal 2 ≥ 2% per bulan
- Q1-T3: Win rate ≥ 45% dan pertumbuhan ≥ 11% per tahun di semua bot aktif
- Q2-T5: Kuartal 2 tidak rugi, rata-rata ≥ 2% per bulan, drawdown ≤ 20%
- S1-T4: Drawdown gabungan ≤ 20% selama semester 1
- 2027-T5: Drawdown gabungan tidak pernah melewati 30%

## J8 · Pengelolaan
Kini: Laporan bulanan sudah dijadwalkan di rencana.

Strategi:
1. Tiap akhir bulan: tercapai atau gagal, sebabnya, dan jalur yang diganti cadangannya
2. Target kerja yang telat 7 hari dilaporkan tanpa menunggu akhir bulan

Peluang: Penilaian: 95%.

Target yang dipegang:
- 06-T5: Rapor semester 1 dan target semester 2 disepakati
- S1-T1: 22 milestone kuartal 1 dan 21 milestone kuartal 2 punya hasil tertulis: tercapai atau gagal
- 2027-T6: Target semester 2 disepakati paling lambat 30 Juni
