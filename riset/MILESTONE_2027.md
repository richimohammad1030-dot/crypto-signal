# MILESTONE 2027

Status: **draf** · diperbarui 2026-12-28. Berkas ini DIBUAT OTOMATIS dari `rencana_2027.json` (`python riset/rencana.py --md`); jangan diubah tangan.

Target T1-T9 di `MILESTONE_2026.md` tetap berlaku apa adanya. Sesi riset cukup menjalankan `python riset/rencana.py <bot>`.

## 2027 · Lolos di kuartal 1, otomatis di kuartal 2, lalu tumbuh
2027-01-01 s.d. 2027-12-31. Empat bot dijalankan sebagai satu modal yang diputar terus. Setahun dibagi tiga tahap: lolos (Jan–Mar), otomatis (Apr–Jun), tumbuh (Jul–Des).

Target:
- Semua: Keempat bot lolos T1–T9 paling lambat 31 Maret; yang belum lolos dihentikan (Peluang: intraday tinggi, Swing sedang, XAU sedang, FX rendah)
- Semua: Automation mulai April, semua bot yang lolos otomatis paling lambat 30 Juni
- Semua: Kualitas model naik tiap kuartal: 2,4 → 2,5 → 2,7 → 2,9 → 3,1 (Diukur otomatis tiap hari dengan cara yang sama)
- Semua: Pertumbuhan rata-rata per bulan: Q2 ≥ 2%, Q3 ≥ 3,5%, Q4 ≥ 5% (Simulasi 28 Des dengan rem, median setahun: 4 bot 6,8% per bulan bila live sebaik backtest, 2,3% bila separuhnya. Bila hanya Swing dan Intraday yang lolos: 4,1% dan 1,4%)
- Semua: Tidak ada kuartal rugi, dan bulan rugi maksimal 3 dari 9 (Apr–Des) (Simulasi: 3–5 bulan rugi per tahun. Nol bulan rugi peluangnya di bawah 2%)
- Semua: Drawdown gabungan tidak pernah melewati 30% (Batas Anda. Rem: risiko separuh di 15%, semua berhenti di 25%. Di simulasi rem ini menurunkan peluang lewat 30% dari 8–33% menjadi 0%)

Cara:
- Semua: Tiap bot punya versi cadangan yang diuji bersamaan sejak Januari, bukan setelah versi utama gagal (mulai Januari)
- Semua: Tiap target kerja yang meleset 7 hari dilaporkan ke Anda beserta gantinya (sepanjang tahun)
- Semua: Versi baru hanya menggantikan versi lama bila menang di data baru (sepanjang tahun)
- Semua: Profit diputar lagi; modal ditambah hanya setelah 3 bulan berturut-turut sesuai target (mulai Juli)

Keputusan pemilik: 31 Des 2027: naikkan target di atas 5% per bulan, tambah modal, atau tahan.
Bila gagal: Target kerja (uji, audit, pasang, putusan) wajib tercapai. Target hasil bergantung pada pasar: bila meleset satu kuartal, risiko diturunkan dan penyebabnya diaudit sebelum lanjut.

## S1 · Lolos, lalu mulai menghasilkan
2027-01-01 s.d. 2027-06-30. Kuartal 1 menyelesaikan kelulusan. Kuartal 2 menjalankan uang sungguhan secara otomatis, mulai kecil.

Target:
- Semua: 4 slot bot punya putusan akhir pada 31 Maret: lolos atau berhenti
- Semua: Automation berjalan ≥ 8 minggu tanpa salah order
- Semua: Pertumbuhan rata-rata kuartal 2 ≥ 2% per bulan
- Semua: Drawdown gabungan ≤ 20% selama semester 1

Cara:
- Semua: Q1: uji maju, mesin cadangan, dan uji eksekusi berjalan bersamaan (Jan–Mar)
- Semua: Q2: ukuran minimum dulu, lalu risiko normal setelah 4 minggu bersih (Apr–Jun)

Keputusan pemilik: 30 Jun: tambah modal atau tahan di $100.
Bila gagal: Bila hanya 2 bot yang lolos, automation tetap mulai April dengan 2 bot itu. Slot kosong diisi mesin baru, bukan bot yang belum lolos.

## S2 · Tumbuh dengan komponding
2027-07-01 s.d. 2027-12-31. Semua bot yang lolos bekerja sebagai satu modal. Laju dinaikkan bertahap sejalan dengan kualitas model.

Target:
- Semua: Pertumbuhan rata-rata ≥ 4% per bulan
- Semua: 0 kuartal rugi (Simulasi 4 bot: peluang sekitar 50% untuk setahun penuh)
- Semua: Kualitas model ≥ 3,1
- Semua: Audit independen semua bot live selesai

Cara:
- Semua: Q3: laju 3,5% dan slot kosong terisi (Jul–Sep)
- Semua: Q4: laju 5% dan audit tahunan (Okt–Des)

Keputusan pemilik: 31 Des: target, modal, dan rencana produk 2028.
Bila gagal: Bila Q3 tidak mencapai 2% per bulan, Q4 tidak menaikkan risiko. Yang dikejar kualitas model lebih dulu.

## Q1 · Semua lolos, tanpa toleransi
2027-01-01 s.d. 2027-03-31. Tiap bot punya jalur utama dan cadangan. Cadangan yang mulai setelah batas akhirnya tidak sempat lolos sebelum 31 Maret.

Target:
- Intraday: Lulus uji maju: ≥ 30 trade dan ≥ 6 minggu (Sudah 9/9. Perkiraan pertengahan Februari)
- Swing: K4 lulus (≥ 40 trade), terpasang di live, 9/9 (22/40 trade per 28 Des, sekitar +0,02R per trade (syarat ≥ 0,042R). T9 ditutup lewat uji maju)
- XAU: Versi XAU yang lolos T7 di dua sumber data lulus uji maju (XAU-T8 runtun 12 di sumber kedua (batas 10), dan uji maju tidak mengubah hasil itu. Jalur utama kini versi dengan runtun lebih pendek; XAU-T8 tetap diuji sebagai pembanding)
- FX: Mesin baru lolos T1–T8 paling lambat 27 Januari, uji maju selesai 31 Maret (Peluang rendah: 25 mesin baru diuji 24–27 Des, 0 lolos. TRIO untung di 20 dari 21 tahun, tetapi 2023 minus 12,5% sehingga T1 gagal)
- Semua: Eksekusi otomatis lulus uji demo 4 minggu
- Semua: Kualitas model ≥ 2,5

Cara:
- FX: 3 mesin baru yang tidak saling mirip diuji bersamaan di data yang belum dipakai (paling lambat 27 Januari (aman: 12 Januari))
- XAU: Jalur utama: versi dengan runtun rugi lebih pendek, masuk uji bayangan (dikerjakan sejak 4 Januari, masuk bayangan paling lambat 22 Januari (batas akhir 9 Februari))
- Swing: Cadangan: penantang kedua setelah K4, masuk uji bayangan (masuk bayangan paling lambat 28 Januari (batas akhir 14 Februari))
- Semua: Token tambahan diajukan Jumat bila ada pekerjaan yang jelas menaikkan peluang (tiap Jumat sebelum 17:00)
- Semua: Audit independen untuk tiap klaim lolos (sebelum dipasang)
- Intraday: Cadangan: penantang versi live, masuk uji bayangan (paling lambat 26 Januari (batas akhir 10 Februari))

Keputusan pemilik: 31 Mar: bot yang belum lolos dihentikan, modalnya pindah ke bot yang lolos (keputusan Anda 24 Des).
Bila gagal: Tanpa FX, simulasi portofolio turun hanya dari 7,2% ke 6,2% per bulan dengan drawdown lebih kecil. Jadi berhentinya FX tidak menggagalkan target tahunan.

## Q2 · Automation berjalan
2027-04-01 s.d. 2027-06-30. Bot yang lolos dieksekusi otomatis. Ukuran minimum dulu, risiko normal setelah terbukti bersih.

Target:
- Semua: ≥ 2 bot otomatis di akun asli paling lambat 30 April
- Semua: Semua bot yang lolos otomatis paling lambat 30 Juni
- Semua: Rata-rata ≥ 2% per bulan
- Semua: Kuartal 2 tidak rugi, drawdown ≤ 20%
- Semua: Kualitas model ≥ 2,7

Cara:
- Semua: April ukuran minimum, Mei risiko separuh, Juni risiko penuh (Apr–Jun)
- Semua: Tiap order dicocokkan dengan sinyal: harga, ukuran, SL, TP (tiap hari)
- Semua: Slot bot yang berhenti diisi mesin baru lewat jalur uji yang sama (Apr–Jun)

Keputusan pemilik: 30 Jun: naikkan risiko gabungan untuk mengejar 3,5% per bulan, atau tahan.
Bila gagal: Bila eksekusi bermasalah, bot kembali ke sinyal manual hari itu juga dan perbaikan diuji di demo.

## Q3 · Naikkan laju
2027-07-01 s.d. 2027-09-30. Laju naik dari kualitas model dan jumlah bot, bukan hanya dari menaikkan risiko.

Target:
- Semua: Rata-rata ≥ 3,5% per bulan
- Semua: Kuartal 3 tidak rugi, bulan rugi maksimal 1
- Semua: Pembagian risiko antar bot teruji dan terpasang
- Semua: 4 slot terisi bot yang lolos 9/9
- Semua: SNR lulus tahap 2 di ≥ 2 bot, dengan definisi baru
- Semua: Kualitas model ≥ 2,9

Cara:
- Semua: Bagi risiko antar bot menurut korelasi, dihitung ulang tiap bulan (Juli)
- XAU: Rancangan untuk tahun minus 2004–2014 (Juli–September)
- Semua: Jurnal dengan login disiapkan bila sudah ada server (Agustus)

Keputusan pemilik: 30 Sep: tambah modal bila 3 bulan berturut-turut sesuai target.
Bila gagal: Bila drawdown melewati 15%, risiko dipotong separuh otomatis sampai pulih.

## Q4 · Laju 5% per bulan
2027-10-01 s.d. 2027-12-31. Mengejar target 5% dengan sistem yang sudah stabil, sambil mengunci bukti setahun.

Target:
- Semua: Rata-rata ≥ 5% per bulan (Simulasi: peluang rata-rata ≥ 5% setahun 64% bila live sebaik backtest, 22% bila separuhnya)
- Semua: Kuartal 4 tidak rugi, drawdown ≤ 30%
- Semua: Kualitas model ≥ 3,1
- Semua: Audit independen semua bot selesai
- Semua: Rencana 2028 dikunci di awal Desember

Cara:
- Semua: Tidak ada strategi baru di live selama audit, kecuali perbaikan bug (November)
- Semua: Laporan tahunan: target vs hasil, per bot dan gabungan (Desember)

Keputusan pemilik: Target 2028, tambahan modal, dan bot mana yang siap dijual.
Bila gagal: Bila 5% belum tercapai, target 2028 ditentukan dari hasil live, bukan dari simulasi.

## Bulan 01 · Putusan Swing, mesin baru FX
2027-01-01 s.d. 2027-01-31. Bulan paling menentukan. Semua cadangan harus masuk uji bulan ini supaya sempat selesai sebelum 31 Maret.

Target:
- Swing: K4 mencapai 40 trade dan diputuskan (22/40 per 28 Des. Perkiraan pertengahan sampai akhir Januari)
- FX: ≥ 1 mesin baru lolos T1–T8 di data yang belum dipakai dan masuk uji maju paling lambat 27 Januari (24–27 Des: 25 mesin baru diuji, 0 lolos. TRIO dan M4 sudah di uji maju, tetapi keduanya gagal T1)
- XAU: Penyebab runtun 12 di sumber kedua ditemukan, versi cadangan masuk bayangan
- Intraday: ≥ 12 trade uji maju, selisih live vs mesin 0
- Semua: Keempat bot punya versi cadangan yang sedang diuji
- Semua: Kode eksekusi Binance dan MT5 tersimpan dan lulus uji tanpa mengirim order (Eksekutor Binance tercatat selesai 29 Nov, tetapi berkasnya tidak ada di repo. EA MT5 untuk emas dan forex belum dibuat)

Cara:
- FX: Cari pelengkap TRIO yang tidak bergerak bersama TRIO, dari sumber data baru; aturan ditulis dulu, data uji dibuka satu kali (24–31 Des 2026, sisanya minggu ke-1 sampai 3)
- Swing: Hitung ulang risiko K4 (aturan tiap 1 Januari), lalu siapkan paket pasang (minggu ke-1 dan 2)
- Semua: Uji stres biaya dan audit independen untuk versi yang lulus (minggu ke-3)
- Semua: Laporan bulan: target tercapai atau gagal, dan sebabnya (31 Jan)

Keputusan pemilik: Pasang K4 bila lulus. Bila FX belum punya mesin baru pada 27 Januari, hentikan FX lebih awal.

## Bulan 02 · Putusan intraday dan XAU, uji eksekusi
2027-02-01 s.d. 2027-02-28. Dua uji maju selesai, dan eksekusi otomatis mulai diuji di akun demo.

Target:
- Intraday: Lulus uji maju ≥ 30 trade (6 minggu tercapai 1 Februari)
- XAU: XAU-T8 diputuskan (6 minggu tercapai 3 Februari, tetap menunggu 30 trade)
- FX: Mesin baru berjalan ≥ 4 minggu di uji maju tanpa ganti setelan
- Semua: Eksekutor mengirim, mengubah, dan menutup order demo 2 minggu tanpa salah
- Semua: Ukuran order terkecil dicek terhadap modal $100

Cara:
- Semua: Uji jalur eksekusi tanpa biaya bulanan untuk akun Cent, bandingkan dengan sewa server (minggu ke-1)
- Semua: Aturan rem drawdown (15% separuh, 25% berhenti) diuji di data sejarah (minggu ke-2)
- XAU: Risiko lot terkecil emas ≤ 1,0% saldo (minggu ke-1)
- Semua: Laporan bulan (28 Feb)

Keputusan pemilik: Pilih tempat eksekusi: jalur gratis atau server berbayar.

## Bulan 03 · Lolos atau berhenti
2027-03-01 s.d. 2027-03-31. Tidak ada perpanjangan. Tiap bot mendapat putusan akhir dengan bukti.

Target:
- Semua: Putusan akhir 4 bot, teraudit
- FX: Uji maju mesin baru ≥ 30 trade dan ≥ 8 minggu (Bila tidak lulus, sinyal FX dihentikan)
- Semua: Demo otomatis genap 4 minggu tanpa salah order
- Semua: Paket mulai automation: daftar bot, risiko, rem, cara mematikan

Cara:
- Semua: Audit independen semua versi yang akan otomatis (minggu ke-2 dan 3)
- XAU: Jumat Agung: emas libur, FX tetap mengirim sinyal (26 Mar)
- Semua: Laporan bulan dan kuartal (31 Mar)

Keputusan pemilik: 31 Mar: bot mana yang mulai otomatis pada April.

## Bulan 04 · Automation mulai, ukuran minimum
2027-04-01 s.d. 2027-04-30. Uang sungguhan mulai bekerja. Yang dinilai bulan ini adalah eksekusinya.

Target:
- Semua: ≥ 2 bot otomatis di akun asli
- Semua: 0 salah order selama 2 minggu pertama
- Semua: Tombol berhenti dan rem drawdown terbukti bekerja di akun asli
- Semua: Rugi bulan ini, bila ada, ≤ 5% modal

Cara:
- Semua: Bot pertama minggu ke-1, bot kedua minggu ke-3 (sepanjang bulan)
- Semua: Cocokkan tiap order dengan sinyal (tiap hari)
- Semua: Laporan bulan (30 Apr)

Keputusan pemilik: Naik ke risiko separuh di Mei, atau tahan.

## Bulan 05 · Risiko separuh
2027-05-01 s.d. 2027-05-31. Risiko naik ke separuh normal setelah eksekusi terbukti bersih.

Target:
- Semua: 4 minggu berturut-turut tanpa salah order
- Semua: Selisih harga eksekusi vs sinyal ≤ yang dipakai di backtest
- Semua: Bulan ini ≥ 1,5%

Cara:
- Semua: Bot ketiga masuk bila lolos (minggu ke-2)
- Semua: Laporan bulan (31 Mei)

Keputusan pemilik: Naik ke risiko penuh di Juni, atau tahan.

## Bulan 06 · Risiko penuh, evaluasi semester
2027-06-01 s.d. 2027-06-30. Semua bot yang lolos berjalan pada risiko yang disetujui.

Target:
- Semua: Semua bot yang lolos otomatis
- Semua: Rapor semester 1: target vs hasil per bot
- Semua: Rata-rata kuartal 2 ≥ 2% per bulan

Cara:
- Semua: Bandingkan hasil live dengan simulasi, perbaiki simulasinya bila terlalu optimistis (minggu ke-3)
- Semua: Laporan bulan, kuartal, semester (30 Jun)

Keputusan pemilik: Tambah modal atau tahan.

## Bulan 07 · Bagi risiko antar bot
2027-07-01 s.d. 2027-07-31. Risiko dibagi menurut korelasi supaya laju naik tanpa memperdalam drawdown.

Target:
- Semua: Pembagian risiko baru lolos uji dan disetujui
- Semua: Mesin pengisi slot kosong masuk uji maju
- Semua: Bulan ini ≥ 3%

Cara:
- Semua: Uji pembagian risiko di data yang belum dipakai (minggu ke-1 dan 2)
- Semua: Laporan bulan (31 Jul)

Keputusan pemilik: Setujui pembagian risiko baru.

## Bulan 08 · Pertajam entry
2027-08-01 s.d. 2027-08-31. Mengurangi SL yang tidak perlu. Skill hanya dipakai bila menang di data baru.

Target:
- Semua: 1 skill dengan definisi baru lulus tahap 2 di ≥ 1 bot
- Semua: Penyebab SL terbesar tiap bot punya perbaikan yang teruji
- Semua: Bulan ini ≥ 3,5%

Cara:
- Semua: Bedah semua SL live sejak April (minggu ke-1)
- Semua: Laporan bulan (31 Agu)

Keputusan pemilik: Pasang perbaikan yang menang di data baru.

## Bulan 09 · Empat slot penuh
2027-09-01 s.d. 2027-09-30. Slot kosong terisi, dan syarat tambah modal dinilai.

Target:
- Semua: 4 slot terisi bot yang lolos
- Semua: Rapor 6 bulan automation
- Semua: Rata-rata kuartal 3 ≥ 3,5% per bulan

Cara:
- Semua: Audit mesin baru sebelum masuk live (minggu ke-2)
- Semua: Laporan bulan dan kuartal (30 Sep)

Keputusan pemilik: Tambah modal bila 3 bulan berturut-turut sesuai target.

## Bulan 10 · Laju penuh
2027-10-01 s.d. 2027-10-31. Risiko gabungan mendekati batas yang Anda setujui, dijaga oleh rem drawdown.

Target:
- Semua: Risiko gabungan disetel untuk drawdown simulasi ≤ 30%
- Semua: Rem drawdown diuji ulang di akun asli
- Semua: Bulan ini ≥ 4,5%

Cara:
- Semua: Naikkan risiko hanya bila Q3 tercapai (minggu ke-1)
- Semua: Laporan bulan (31 Okt)

Keputusan pemilik: Setujui kenaikan risiko.

## Bulan 11 · Audit tahunan
2027-11-01 s.d. 2027-11-30. Pemeriksa terpisah menghitung ulang semua klaim dari data mentah.

Target:
- Semua: Audit semua bot live selesai
- Semua: Jadwal riset Desember dan draf target 2028 siap
- Semua: Bulan ini ≥ 5%

Cara:
- Semua: Audit satu bot per minggu (minggu ke-1 sampai 4)
- Semua: Laporan bulan (30 Nov)

Keputusan pemilik: Jadwal riset Desember: jadwal otomatis berakhir 30 November.

## Bulan 12 · Tutup tahun, kunci 2028
2027-12-01 s.d. 2027-12-31. Hasil setahun dibandingkan dengan halaman ini, apa adanya.

Target:
- Semua: Rencana 2028 dikunci sebelum 10 Desember (Pelajaran 2026: rencana terlambat berarti cadangan terlambat)
- Semua: Laporan tahunan 2027
- Semua: Rata-rata kuartal 4 ≥ 5% per bulan

Cara:
- Semua: Libur Natal: emas tutup 24 Desember (24 Des)
- Semua: Evaluasi tahunan bersama Anda (minggu ke-3)

Keputusan pemilik: Target 2028, modal, dan rencana produk.
