# PRA-DAFTAR R36 · Pertumbuhan open interest berjangka mata uang — ditulis & di-push 30 Des 2026 (sesi 19:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: open interest (jumlah kontrak terbuka) naik bila uang baru masuk. Harga bereaksi terlalu pelan terhadap kabar di balik uang baru itu, jadi open interest ikut meramal harga [Hong & Yogo 2012, JFE; hasil untuk mata uang disebut lebih lemah daripada komoditas]. Arah A (naik -> mata uang asing menguat) adalah **anggapan** saya dari makalah itu, tidak dicek ulang ke naskahnya. B = aturan lama pedagang berjangka: tren yang didukung uang baru lebih sehat.
**Bukan ulangan**: F5 dan R12 memakai *arah* posisi spekulan; R38 open interest ritel Jepang harian. Open interest COT belum pernah dipakai.
**Harapan rendah**: sinyal mingguan; R12, R21, R25, R26, R29 yang sejenis gagal.

## Data
COT lama CFTC 2003-2016, kolom Open Interest (All): EUR GBP AUD JPY CAD CHF (NZD tidak dipakai, 10 lubang). Rata 4 minggu supaya lonjakan ganti kontrak triwulan teredam. g(n) = perubahan log selama n minggu; peringkat terhadap 156 minggu (min 100).
Waktu tahu: posisi Selasa, terbit Jumat (mundur ke Senin saat libur) -> dipakai mulai Selasa berikutnya 00:00 UTC. Laporan yang terbit terlambat dibuang: Okt 2013, dan di UJI Des 2018-Mar 2019, Jan-Mar 2023, Okt 2025-awal Jan 2026.

## 8 varian (tidak ada yang lain)
{A, B} x {52, 13 minggu} x {H, M}
- **A**: rata g enam mata uang di atas median -> beli keenamnya lawan USD; di bawah -> jual.
- **B**: mata uang yang g-nya di 40% teratas -> ikut arah harganya selama n minggu yang sama.
- **H**: trade harian 07:00-23:00 WIB, Selasa s.d. Senin, SL 1 x atr0 (sesuai aturan tutup 23:00). **M**: tahan Selasa 07:00 UTC s.d. Selasa berikutnya, SL 2 x atr0 (menginap; tidak bisa dipasang tanpa izin pemilik).
- **Utama: A 52 H.** Satu keranjang sehari/seminggu = satu keputusan. Biaya alat.spread.
- Pembanding (bukan varian): B saat open interest TURUN (40% terbawah), dan jual USD terus. Bila sama kuat, open interest tidak menambah apa-apa.
- Jumlah (dihitung lebih dulu, tanpa hasil): A 48-53 minggu/tahun; B 36-52 minggu/tahun, kecuali B 52 yang kosong di 2008 dan 21 di 2009 (open interest anjlok). Di UJI 39-53 minggu di kesepuluh tahun.

## Gerbang (AGENDA.md)
Sharpe >= 0,7, PF >= 1,15, >= 7 dari 11 tahun untung, >= 40 keputusan/tahun, untung pada stres biaya, tetangga (ukuran sama: jendela lain dan cara tahan lain) juga untung. Lolos -> UJI satu kali untuk varian ber-Sharpe tertinggi. Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R36 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| **A 52 H (utama)** / A 13 H | **−0,09** / −0,31 (−0,36 / −0,58) | 0,99 / 0,95 | 5 / 4 | 256 | +0,011 / +0,006 |
| A 52 M / A 13 M (menginap) | +0,24 / −0,09 (+0,19 / −0,14) | 1,08 / 0,97 | 7 / 5 | 51 | +0,023 / +0,001 |
| B 52 H / B 13 H | −0,17 / −0,36 (−0,41 / −0,59) | 0,97 / 0,94 | 4 / 5 | 211 / 222 | +0,009 / +0,003 |
| B 52 M / B 13 M (menginap) | +0,03 / −0,01 (−0,01 / −0,06) | 1,01 / 0,99 | 4 / 5 | 42 / 45 | +0,009 / +0,005 |
| Pembanding B saat open interest turun, 52 / 13 H | −0,54 / −0,21 | 0,91 / 0,96 | 2 / 4 | 218 / 226 | −0,002 / +0,008 |
| Pembanding jual USD terus H | −0,63 | 0,90 | 4 | 256 | −0,002 |

- Arah A sesuai dugaan (sebelum biaya +0,011R per hari, lebih baik daripada jual USD terus), tetapi lebih kecil daripada biaya harian 0,014R.
- Menahan seminggu memangkas biaya, tetapi terbaiknya hanya +0,24, sepertiga syarat, dan tetangganya (13 minggu) minus.
- Tren yang didukung open interest naik tidak konsisten lebih baik daripada yang tidak: unggul di 52 minggu, kalah di 13 minggu.
