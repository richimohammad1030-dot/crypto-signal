# MILESTONE 2027

Status: **draf** · diperbarui 2026-12-24. Berkas ini DIBUAT OTOMATIS dari `rencana_2027.json` (`python riset/rencana.py --md`); jangan diubah tangan.

Target T1-T9 di `MILESTONE_2026.md` tetap berlaku apa adanya. Sesi riset cukup menjalankan `python riset/rencana.py <bot>`.

## 2027 · Dari lolos uji menjadi terbukti live
2027-01-01 s.d. 2027-12-31. Tahun 2026 membangun mesin dan standar. Tahun 2027 membuktikannya di hasil live, lalu mengotomatiskan bot yang terbukti.

Target:
- Semua: Keempat bot LIVE lolos T1–T9 (Peluang sedang. FX paling berat: T1 butuh mesin baru, bukan setelan baru)
- Semua: Tiap bot punya ≥ 6 bulan live versi beku: PF > 1,1 dan drawdown ≤ 20% (Versi harus beku paling lambat akhir Juni)
- Semua: Pertumbuhan ≥ 10%/thn dinilai dari hasil live; drawdown gabungan 4 bot ≤ 20% (Peluang sedang. T5 2026 baru dinilai dari backtest)
- Semua: ≥ 2 bot dieksekusi otomatis di akun asli (Peluang sedang. Tergantung VPS, saldo, dan 11 butir auditor)
- XAU: XAU tanpa tahun minus sejak 2004 (Peluang rendah. Tahun 2004–2014 belum pernah lolos (keputusan Anda 3 Des))
- Semua: Skill pertama (SNR) lulus tahap 2 di keempat bot, ≥ 1 dipakai live (Peluang rendah. Sudah 3–7 putaran gagal per bot; butuh definisi baru)

Cara:
- Semua: Q1: selesaikan semua uji maju tanpa mengubah versinya (Jan–Mar)
- Semua: Q2: naikkan yang lulus ke live, otomatiskan bot pertama (Apr–Jun)
- Semua: Q3: otomatiskan bot kedua, jaga risiko gabungan (Jul–Sep)
- Semua: Q4: bekukan versi, audit independen, putuskan siap dijual atau belum (Okt–Des)

Keputusan pemilik: 31 Des 2027: Anda memutuskan bot mana yang siap dijadikan produk, berdasarkan hasil live dan bukan backtest.
Bila gagal: Target T1–T9 tidak dilonggarkan. Bot yang gagal dua kuartal berturut-turut dihentikan sinyalnya atau diganti mesinnya, atas keputusan Anda.

## S1 · Buktikan, lalu otomatiskan yang pertama
2027-01-01 s.d. 2027-06-30. Semua uji maju yang berjalan sekarang mendapat vonis, dan satu bot sudah berjalan otomatis dengan risiko minimum.

Target:
- Semua: ≥ 2 bot live lolos 9/9 (Kini 1 dari 4 (intraday))
- Semua: 4 vonis uji maju: intraday, Swing K4, XAU-T8, FX M4
- Intraday: Bot otomatis pertama berjalan di akun asli (Calon terdekat menurut auditor)
- Semua: Versi live tiap bot dibekukan paling lambat 30 Juni (Supaya bukti live 6 bulan cukup di Desember)

Cara:
- Semua: Q1: kumpulkan trade uji maju, tidak ada pergantian versi di tengah uji (Jan–Mar)
- Semua: Q2: pasang yang lulus, siapkan VPS dan eksekutor (Apr–Jun)

Keputusan pemilik: 30 Jun: pilih versi yang dibekukan untuk semester 2.
Bila gagal: Bila baru 1 bot yang lolos 9/9, semester 2 dipusatkan ke satu bot berikutnya yang paling dekat, bukan dibagi rata.

## S2 · Perluas dan kunci bukti live
2027-07-01 s.d. 2027-12-31. Versi beku mengumpulkan bukti live, bot kedua otomatis, lalu audit penuh sebelum keputusan produk.

Target:
- Semua: Keempat bot live lolos 9/9
- Semua: ≥ 2 bot otomatis, selisih eksekusi vs sinyal tercatat
- Semua: 6 bulan live versi beku: PF > 1,1 dan drawdown ≤ 20% per bot
- Semua: Audit independen keempat bot selesai

Cara:
- Semua: Q3: bot otomatis kedua dan batas risiko gabungan (Jul–Sep)
- Semua: Q4: bekukan, audit, putuskan (Okt–Des)

Keputusan pemilik: 31 Des: keputusan produk dan target 2028.
Bila gagal: Bila bukti live belum 6 bulan, keputusan produk digeser ke kuartal 1 2028. Buktinya tidak dipersingkat.

## Q1 · Uji maju selesai
2027-01-01 s.d. 2027-03-31. Mengumpulkan data baru sampai cukup untuk vonis. Setelan versi uji tidak disentuh.

Target:
- Intraday: Lulus uji maju: ≥ 6 minggu dan ≥ 30 trade (Mulai 21 Des. Laju lama ±4,5 trade/minggu → sekitar pertengahan Februari)
- Swing: Vonis K4: ≥ 40 trade, R/trade ≥ 0,042, tidak lebih buruk dari live − 2R (20/40 trade per 23 Des)
- XAU: Vonis XAU-T8: ≥ 6 minggu dan ≥ 30 trade, lebih baik dari bot live (Mulai 23 Des. Paling cepat 3 Februari)
- FX: Laporan tengah M4: ±50 dari 60 trade (Laju ±4 trade/minggu, jadi vonis baru sekitar pertengahan April)

Cara:
- Semua: 2 sesi riset per bot tiap minggu, ditambah rutinitas dan saringan otomatis tiap hari (sepanjang kuartal)
- Semua: Uji stres biaya −0,03R untuk tiap versi live, diaudit (Januari)
- FX: Cari mesin baru untuk tahun breakout palsu (2023, 2025) (sepanjang kuartal)

Keputusan pemilik: 31 Mar: versi yang lulus dipasang ke live satu per satu. Putuskan sewa VPS bila intraday lulus.
Bila gagal: Versi yang gagal uji maju dipensiunkan, dan penantang berikutnya memulai uji maju dari nol. Hasilnya tidak ditawar.

## Q2 · Naik live dan otomatis pertama
2027-04-01 s.d. 2027-06-30. Versi yang lulus menggantikan versi lama, dan satu bot dieksekusi otomatis dengan risiko minimum.

Target:
- Semua: ≥ 2 bot live lolos 9/9
- FX: Vonis M4: ≥ 60 trade dan ≥ 8 minggu, PF > 1,1, drawdown ≤ 10%
- Intraday: Otomatis ≥ 4 minggu tanpa salah order
- XAU: Rancangan untuk tahun minus 2004–2014 diuji walk-forward

Cara:
- Semua: Pasang versi lulus: persetujuan Anda → uji kesetaraan → live (April)
- Semua: VPS disiapkan, eksekutor diuji dalam mode cek (April–Mei)
- Intraday: Mulai otomatis dengan ukuran minimum 2 minggu, lalu naik bertahap (Mei–Juni)

Keputusan pemilik: 30 Jun: bekukan versi tiap bot.
Bila gagal: Bila VPS tidak disewa, sinyal tetap dieksekusi manual dan target otomatis pindah ke semester 2.

## Q3 · Perluas dengan risiko terkendali
2027-07-01 s.d. 2027-09-30. Bot kedua otomatis. Keempat bot dinilai sebagai satu portofolio, bukan sendiri-sendiri.

Target:
- Semua: Bot otomatis kedua berjalan (XAU atau Swing, mana yang lolos auditor lebih dulu)
- Semua: Drawdown gabungan 4 bot ≤ 20%
- Semua: SNR lulus tahap 2 di ≥ 2 bot
- Semua: 3 bulan pertama versi beku: tiap bot PF > 1,0

Cara:
- Semua: Uji korelasi dan risiko terbuka bersamaan keempat bot (Juli)
- XAU: EA MT5 untuk XAU dan FX diuji di akun demo (Juli–Agustus)
- Semua: Jurnal dengan login dibangun setelah VPS berjalan (Agustus–September)

Keputusan pemilik: 30 Sep: tentukan bot yang masuk calon produk.
Bila gagal: Bila drawdown gabungan melewati 20%, risiko semua bot diturunkan dulu sebelum menambah bot otomatis.

## Q4 · Kunci bukti dan putuskan
2027-10-01 s.d. 2027-12-31. Tidak ada strategi baru di bot live. Bukti dikumpulkan, diaudit, lalu diputuskan.

Target:
- Semua: Keempat bot live lolos 9/9
- Semua: 6 bulan live versi beku per bot, PF > 1,1 dan drawdown ≤ 20%
- Semua: Audit independen selesai tanpa temuan kritis
- Semua: Keputusan produk dan target 2028 dikunci

Cara:
- Semua: Bekukan perubahan strategi live, kecuali perbaikan bug (Oktober–Desember)
- Semua: Audit independen per bot (November)
- Semua: Laporan tahunan dan usulan 2028 (Desember)

Keputusan pemilik: 31 Des: siap dijual, lanjut diuji, atau dihentikan. Diputuskan per bot.
Bila gagal: Bot tanpa bukti cukup tidak dijual dan masuk rencana 2028.

## Bulan 01 · Mulai tahun dan vonis Swing K4
2027-01-01 s.d. 2027-01-31. Riset AI per bot aktif lagi, dan uji maju pertama mendapat vonis.

Target:
- Swing: K4 mencapai ≥ 40 trade dan diberi vonis (20/40 per 23 Des, perkiraan pertengahan Januari)
- Semua: Hasil uji stres biaya versi live teraudit untuk ≥ 2 bot (Celah A3 di auditor)
- Swing: Revenge atau susulan untuk bot live siap diusulkan (Celah A2 di auditor)
- Semua: Target 2027 dikunci pemilik

Cara:
- Semua: Libur pasar 1 Januari: XAU dan FX tanpa sinyal (1 Jan)
- Semua: 8 sesi riset per minggu dimulai (mulai 1 Jan)
- Swing: Hitung ulang risiko K4 (aturan tiap 1 Januari) (sesi pertama)
- Semua: Evaluasi bulan dan isi hasil di halaman ini (31 Jan)

Keputusan pemilik: Pasang K4 ke bot swing live bila lulus.

## Bulan 02 · Vonis intraday dan XAU-T8
2027-02-01 s.d. 2027-02-28. Dua uji maju terpenting mencapai syarat waktu di awal bulan.

Target:
- Intraday: ≥ 30 trade versi baru dan hasil dalam rentang backtest (6 minggu tercapai 1 Februari)
- XAU: XAU-T8 mendapat vonis (6 minggu tercapai 3 Februari, tetap menunggu 30 trade)
- FX: M4 melewati 8 minggu, laporan trade sementara (8 minggu tercapai 17 Februari, tetapi trade baru ±30 dari 60)

Cara:
- Intraday: Cek 11 butir auditor, tutup sisanya (minggu ke-2)
- XAU: Sebelum live: cek risiko lot minimum emas ≤ 1,0% saldo (minggu ke-1)
- FX: Uji mesin baru di data yang belum pernah dipakai (sepanjang bulan)
- Semua: Evaluasi bulan (28 Feb)

Keputusan pemilik: Pasang XAU-T8 bila lulus. Risiko 1,0% sudah Anda setujui.

## Bulan 03 · Evaluasi kuartal 1
2027-03-01 s.d. 2027-03-31. Merapikan hasil uji maju menjadi keputusan pasang, lanjut, atau pensiun.

Target:
- Semua: Vonis tertulis untuk 3 dari 4 uji maju (FX menyusul April)
- Semua: Paket keputusan VPS: biaya, spesifikasi, bot yang dijalankan
- Semua: SNR dengan definisi baru diuji di keempat bot (Tahap 2, gerbang tetap P ≥ 0,90)

Cara:
- Semua: Bandingkan 2–3 VPS yang bisa menjalankan 4 bot dan MT5 sekaligus (minggu ke-2)
- XAU: Jumat Agung: emas libur, FX tetap mengirim sinyal (26 Mar)
- Semua: Evaluasi kuartal (31 Mar)

Keputusan pemilik: Sewa VPS atau tetap manual.

## Bulan 04 · Pasang versi lulus
2027-04-01 s.d. 2027-04-30. Versi yang lulus naik ke live satu per satu supaya penyebab masalah mudah dilacak.

Target:
- Semua: Versi yang lulus terpasang dan identik dengan mesin riset
- FX: M4 mencapai 60 trade dan diberi vonis (Perkiraan pertengahan April)
- Semua: VPS siap dan stabil 7 hari (Hanya bila disewa)

Cara:
- Semua: Satu pemasangan per minggu, bukan sekaligus (sepanjang bulan)
- FX: Bila M4 gagal: pilih mesin baru dari hasil kuartal 1 (setelah vonis)
- Semua: Evaluasi bulan (30 Apr)

Keputusan pemilik: FX: pasang M4, ganti mesin, atau hentikan sinyal sementara.

## Bulan 05 · Otomatis pertama, ukuran minimum
2027-05-01 s.d. 2027-05-31. Intraday mulai dieksekusi otomatis dengan ukuran terkecil. Yang diuji adalah eksekusinya, bukan labanya.

Target:
- Intraday: 2 minggu otomatis tanpa salah order
- Intraday: Selisih harga eksekusi vs sinyal tercatat
- Semua: Batas rugi harian dan tombol STOP teruji

Cara:
- Intraday: Mode cek 3 hari, lalu akun asli ukuran minimum (minggu ke-1)
- Swing: Verifikasi ukuran minimum Binance terhadap saldo (minggu ke-1)
- Semua: Evaluasi bulan (31 Mei)

Keputusan pemilik: Naikkan ukuran otomatis atau tahan.

## Bulan 06 · Bekukan versi, evaluasi semester 1
2027-06-01 s.d. 2027-06-30. Versi tiap bot dikunci supaya bukti live semester 2 bersih.

Target:
- Semua: Versi live keempat bot dibekukan
- Intraday: Otomatis pada risiko normal ≥ 2 minggu
- XAU: Hasil walk-forward rancangan 2004–2014

Cara:
- Semua: Rapor semester: target vs hasil live per bot (minggu ke-4)
- Semua: Biaya riset semester 1 vs target yang naik (30 Jun)

Keputusan pemilik: Bot yang gagal dua kuartal: hentikan atau ganti mesin.

## Bulan 07 · Risiko gabungan
2027-07-01 s.d. 2027-07-31. Keempat bot dihitung sebagai satu portofolio sebelum bot otomatis ditambah.

Target:
- Semua: Drawdown gabungan dan korelasi keempat bot terukur
- Semua: Batas risiko terbuka bersamaan ditetapkan
- XAU: EA MT5 untuk XAU siap diuji di demo

Cara:
- Semua: Simulasi portofolio dari trade live dan backtest (minggu ke-1 dan 2)
- XAU: Uji EA di akun demo (minggu ke-3 dan 4)
- Semua: Evaluasi bulan (31 Jul)

Keputusan pemilik: Setujui batas risiko gabungan.

## Bulan 08 · Otomatis kedua
2027-08-01 s.d. 2027-08-31. Bot kedua masuk eksekusi otomatis dengan pola yang sama: mode cek, ukuran minimum, lalu naik.

Target:
- Semua: Bot kedua otomatis 2 minggu tanpa salah order
- Semua: SNR: bot yang lulus tahap 2 masuk uji bayangan ≥ 4 minggu
- Semua: Versi beku melewati 2 bulan, dicatat apa adanya

Cara:
- Semua: Mode cek, lalu ukuran minimum (minggu ke-1 dan 2)
- Semua: Mulai jurnal dengan login (minggu ke-3)
- Semua: Evaluasi bulan (31 Agu)

Keputusan pemilik: Naikkan ukuran bot kedua atau tahan.

## Bulan 09 · Evaluasi kuartal 3
2027-09-01 s.d. 2027-09-30. Tiga bulan bukti versi beku cukup untuk memilih calon produk.

Target:
- Semua: Rapor 3 bulan versi beku per bot
- Semua: Daftar calon produk beserta kekurangannya
- Semua: Drawdown gabungan live ≤ 20%

Cara:
- Semua: Bandingkan hasil live dengan rentang backtest (minggu ke-3)
- Semua: Evaluasi kuartal (30 Sep)

Keputusan pemilik: Pilih calon produk.

## Bulan 10 · Beku total
2027-10-01 s.d. 2027-10-31. Tidak ada perubahan strategi di bot live. Riset hanya berjalan di bayangan.

Target:
- Semua: 0 perubahan strategi live, kecuali perbaikan bug
- Semua: Data dan catatan trade lengkap untuk audit

Cara:
- Semua: Siapkan bahan audit per bot (sepanjang bulan)
- Semua: Evaluasi bulan (31 Okt)

Keputusan pemilik: Setujui anggaran audit independen.

## Bulan 11 · Audit independen
2027-11-01 s.d. 2027-11-30. Pemeriksa terpisah menghitung ulang semua klaim dari data mentah.

Target:
- Semua: Audit 4 bot selesai
- Semua: Semua temuan kritis ditutup atau diakui

Cara:
- Semua: Audit satu bot per minggu (minggu ke-1 sampai 4)
- Semua: Tetapkan jadwal riset Desember dan 2028 (30 Nov)

Keputusan pemilik: Jadwal riset Desember: jadwal otomatis berakhir 30 November.

## Bulan 12 · Keputusan akhir
2027-12-01 s.d. 2027-12-31. Hasil setahun dibandingkan dengan target di halaman ini, apa adanya.

Target:
- Semua: Laporan tahunan 2027
- Semua: Keputusan per bot: siap dijual, lanjut diuji, atau dihentikan
- Semua: Target 2028 dikunci

Cara:
- Semua: Libur Natal: emas tutup 24 Desember (24 Des)
- Semua: Evaluasi tahunan bersama Anda (minggu ke-4)

Keputusan pemilik: Keputusan produk dan target 2028.
