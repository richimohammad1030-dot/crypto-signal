# PRA-DAFTAR R24 · Jatuh tempo opsi valas 10:00 New York — ditulis & di-push 27 Des 2026 (sesi 13:23) SEBELUM angka R22 maupun R24

Dijalankan bila R22 gagal. Beda dari R2 (angka bulat babak 1: tembus/pantul 07:00-17:00 UTC tanpa jam potong): di sini jamnya yang penting.
**Alasan ekonomi**: opsi valas paling banyak jatuh tempo 10:00 New York, dengan harga kesepakatan menumpuk di angka bulat. Pedagang opsi yang memegang posisi beli menyeimbangkan lindung nilai dengan menjual saat harga naik dan membeli saat turun, sehingga harga tertarik ke angka itu menjelang jam potong [mekanisme di saham: Avellaneda & Lipkin 2003; Ni, Pearson & Poteshman 2005; angka bulat di valas: Osler 2003]. Sesudah jam potong tarikan itu hilang dan harga bebas bergerak.
**Kelemahan yang sudah diketahui**: ukuran opsi tiap hari tidak tersedia gratis untuk 2006-2016, jadi angka bulat hanya perkiraan kasar. Jarak trade pendek, biaya besar.

## Aturan (7 mayor, Senin-Jumat, SL dicek di M5, SL dulu, biaya alat.spread)
- Kisi angka: 100 = kelipatan 0,0100 (yen 1,00); 50 = kelipatan 0,0050 (yen 0,50). ATR = atr0 harian.
- **A TERTARIK**: pada jam masuk (NY), jarak ke angka terdekat 0,12-0,30 ATR -> trade MENUJU angka itu. Target = angka itu, SL = jarak yang sama ke arah sebaliknya, keluar paksa 10:00 NY.
- **B LEPAS**: bila semua tutup M5 08:00-10:00 NY berada dalam 0,15 ATR dari satu angka -> tutup M5 pertama di luar rentang (tertinggi/terendah) 08:00-10:00, antara 10:00 dan 12:00 NY, diikuti di candle berikutnya. SL = sisi rentang seberang (paling dekat 0,10 ATR), tanpa target, keluar paksa.

## 6 varian (tidak ada yang lain)
A: kisi 100 masuk 08:00 (utama); kisi 50 masuk 08:00; kisi 100 masuk 09:00. B: kisi 100 keluar 16:00 NY (utama); kisi 50 keluar 16:00; kisi 100 keluar 13:00.
Pembanding (BUKAN kandidat): kisi yang sama digeser setengah langkah (titik tengah antara dua angka bulat). Bila hasil pembanding sama baiknya, efeknya bukan karena opsi dan keluarga dinyatakan gagal.
## Gerbang (AGENDA.md)
Sharpe PILIH tertinggi: >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, untung pada stres biaya, varian lain di huruf yang sama rata-rata R > 0, dan lebih baik dari pembandingnya. Lolos -> UJI dibuka satu kali. Gagal -> UJI tersegel. Arah tidak dibalik.

---
# HASIL R24 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe | PF | trade/thn | thn untung | R sebelum biaya | pembanding titik tengah (Sharpe · sebelum biaya) |
|---|---|---|---|---|---|---|
| A 100, 08:00 | −2,13 | 0,83 | 674 | 0/11 | −0,005 | −2,69 · −0,021 |
| A 50, 08:00 | −3,14 | 0,78 | 789 | 0/11 | −0,015 | −3,06 · −0,013 |
| A 100, 09:00 | −2,38 | 0,81 | 685 | 0/11 | +0,002 | −2,97 · −0,017 |
| B 100, s.d. 16:00 | −0,27 | 0,92 | 86 | 3/11 | +0,017 | −0,98 · −0,060 |
| B 50, s.d. 16:00 | −0,84 | 0,83 | 169 | 1/11 | −0,022 | −1,05 · −0,036 |
| B 100, s.d. 13:00 | −0,53 | 0,86 | 86 | 2/11 | +0,003 | −0,79 · −0,024 |

- Sebelum biaya pun hasilnya sekitar nol: harga tidak tertarik ke angka bulat dan tidak bergerak terarah sesudah jam potong, setidaknya bila angka bulat dipakai sebagai perkiraan letak opsi. Angka bulat sedikit lebih baik dari titik tengah di 5 dari 6 varian, tetapi selisihnya jauh di bawah biaya (0,05-0,09R).
- Data ukuran opsi harian yang asli tidak dimiliki, jadi mekanisme opsinya sendiri belum terbantah; yang gagal adalah versi yang bisa kita jalankan.
