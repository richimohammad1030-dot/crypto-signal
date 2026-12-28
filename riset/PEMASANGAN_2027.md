# Pemasangan versi terbaik · live mulai Januari 2027 (perintah pemilik 28 Des 2026)
Saklar: `versi_2027.py`. Sebelum 1 Jan 2027 00:00 WIB bot berjalan persis seperti sebelumnya (diuji di `tes/test_versi_2027.py`). Kembali ke versi lama: isi `SWING_K4` / `XAU_T8` dengan `False`.

| Bot | Versi mulai Januari | Sinyal pertama | Angka sejak 2022, sesudah biaya |
|---|---|---|---|
| Swing | K4 @0,54% (`swing_k4.py`) | 1 Jan 2027 | PF 1,59 · WR 68% · +24,7%/thn · DD 7,7% · runtun 9 (daftar koin sekarang; sesuai masanya PF 1,48, +20,6%/thn) |
| XAU | XAU-T8 satu sinyal (`gold_t8.py`), risiko 0,1-1,0% | 4 Jan 2027 (1 Jan libur) | PF 1,39 · WR 49% · +19,5%/thn · DD 11,9% · runtun 7 |
| Intraday | tetap (sudah versi terbaik sejak 21 Des) | - | PF 1,33 · WR 64% · +26%/thn · DD 9% · runtun 9 (dengan I-51 dan SZ1.5; v3 polos 1,27 · +30%) |
| FX | tetap, menunggu keputusan pemilik | - | M4 menahan posisi indeks berhari-hari dan melanggar aturan tutup 23:00 |

## Swing K4
- Kesetaraan: 4.139 trade 2019-2026, semua sama dengan mesin riset (koin, waktu masuk/keluar, R; beda maks 5e-7).
- Posisi yang dibuka sebelum 1 Jan selesai dengan aturan lama.
- KONSEKUENSI: pertumbuhan turun dibanding versi lama @0,8% (+55,9%/thn, PF 1,67, WR 40%, runtun 25). Yang didapat: WR 68%, DD 13,1% → 7,7%, runtun 25 → 9.
- 28% trade ditutup karena harga sudah melewati titik kunci saat dicek → pesan "TUTUP SEKARANG di harga pasar".
- Lebih banyak trade: ±11,5 per minggu (dulu ±7).

## XAU-T8 satu sinyal
- Entry, SL, jam 07:00 dan 23:00 tidak berubah. Yang baru: ukuran per sinyal, kunci untung saat rugi ≥ 5 beruntun (±3% trade), sinyal tambahan 15:00 (±5x setahun).
- Modul tren emas menginap DILEPAS karena melanggar aturan tutup 23:00. Akibat sampingannya: runtun di sumber data kedua turun 12 → 7, sehingga T7 lolos di dua sumber.
- 2015-26: Dukascopy +14,9%/thn PF 1,28 DD 11,9 runtun 7; HistData +13,3%/thn PF 1,25 DD 11,7 runtun 7; 0 tahun minus di keduanya. Stres −0,05R per trade: gagal (PF 1,11-1,15, 1-2 tahun minus).
- Peringatan: setelan 2027 dipilih dari 8 tahun terakhir, jadi angka 2018-26 optimistis. Bukti berikutnya = uji maju live.
- Kesetaraan: mesin live vs riset 2004-2026 6.207 dari 6.210 trade sama (3 beda di lubang data 2012-13); simulasi run tiap jam Desember 2026 memakai bibit malam: 15/15 sama.
- Riwayat ukuran dihitung ulang tiap malam (`riset/xau/t8_bibit.py`); bila gagal, bot melanjutkan catatannya sendiri.

## Sesudah pemasangan
- Uji maju dihitung ulang (`riset/kelayakan.py`). Kesetaraan langkah swing tiap malam otomatis memakai mesin K4.
- Belum: saringan malam masih memakai versi lama sebagai pembanding (rencana 01-C3); teks panduan yang sudah di-pin di channel perlu dikirim ulang (`/panduan`) setelah 1 Jan.
