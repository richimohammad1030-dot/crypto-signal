# PRA-DAFTAR R26 · Kemiringan kurva suku bunga antarnegara — ditulis & di-push 27 Des 2026 (sesi 19:23) SEBELUM angka R25 maupun R26
Hanya dijalankan bila R25 gagal di PILIH.
**Alasan ekonomi**: kurva yang datar (bunga pendek tinggi dibanding bunga panjang) = kebijakan ketat, imbalan memegang mata uangnya lebih tinggi; kurva curam = kebijakan longgar, mata uangnya cenderung melemah. Beli kurva datar, jual kurva curam [Ang & Chen 2010, "Yield Curve Predictors of Foreign Exchange Returns"; Chen & Tsang 2013, REStat; Lustig, Stathopoulos & Verdelhan 2019, AER].
**Beda dari yang sudah diuji**: R10 = perubahan yield 2 tahun 5-20 hari (tidak ada bunga panjang). B3 (22 Des) = carry, peringkat bunga pendek saja. **Kejujuran**: kemiringan dan bunga pendek berkaitan erat, jadi R26 sebagian adalah carry dengan nama lain; bila lolos, itu harus disebut.

## Data
- Rencana awal (harian, 10 thn − 2 thn) tidak bisa: AUD harian RBA baru mulai 2013 dan NZD tidak ada. Diganti OECD lewat FRED, bulanan, lengkap untuk 8 mata uang sejak 2004: bunga 10 tahun IRLTLT01xxM156N dan 3 bulan IR3TIB01xxM156N (EUR = Jerman DE). Ang & Chen juga memakai 10 tahun − 3 bulan.
- Angka bulan M dipakai mulai Senin pertama pada/sesudah **tanggal 20 bulan M+1** (sesudah terbit). Data lebih tua dari 100 hari sejak awal bulannya = tidak ada.
- Simulasi tidak menghitung bunga inap (swap), sama dengan semua keluarga lain.

## Sinyal (tiap Senin 01:00 UTC; keluar Senin berikutnya; SL 3 ATR harian atr0; tanpa target; biaya alat.spread — sama dengan R22)
s_c = bunga 10 tahun − bunga 3 bulan.
- **A TINGKAT**: skor = −s_c (utama); tetangga −(s_c − rata-rata 12 bulan), −(s_c − rata-rata 24 bulan). 8 mata uang diperingkat; 4 pasangan seperti R22 C: peringkat 1 lawan 8, 2 lawan 7, 1 lawan 7, 2 lawan 8.
- **B PERUBAHAN**: skor = −(s_c sekarang − s_c n bulan lalu), n = 3 (utama), 1, 6. Pasangan seperti A.
- **C LAWAN DOLAR**: 7 mayor; beli mata uang asing bila −(s_c − s_USD) berubah naik dalam n bulan, jual bila turun, n = 3 (utama), 1, 6. Perubahan nol -> tidak trade.

## 9 varian (tidak ada yang lain)
## Gerbang (AGENDA.md)
Sharpe PILIH 2006-2016 tertinggi diambil. Lolos bila Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, untung pada stres biaya, dan dua varian lain di huruf yang sama rata-rata R > 0. Lolos -> UJI dibuka satu kali. Gagal -> UJI tersegel. Arah tidak dibalik, krisis 2008 tidak dibuang.

---
# HASIL R26 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe | PF terbaik | thn untung |
|---|---|---|---|
| A tingkat (apa adanya · −rata 12 bln · −rata 24 bln) | −0,45 · −0,46 · −0,85 | 0,90 | 5 · 4 · 3 dari 11 |
| B perubahan 3 · 1 · 6 bulan | −0,10 · −0,52 · −0,47 | 0,98 | 4 · 4 · 2 dari 11 |
| C lawan dolar 3 · 1 · 6 bulan | −0,31 · −0,71 · −0,26 | 0,96 | 2 · 2 · 5 dari 11 |

- Semua 9 varian minus, juga bila 2008 dikeluarkan. Beli kurva datar / jual kurva curam rugi di 2006-2016. Arah tidak dibalik (aturan).
- Batas uji ini: (1) data bulanan yang dipakai 3-7 minggu sesudah bulannya selesai, jadi perubahan cepat sudah lewat; (2) bunga inap tidak dihitung, padahal di makalah sebagian untungnya datang dari selisih bunga itu. Akun kita bebas swap, jadi bagian itu memang tidak kita terima.
- Pemeriksaan kode: arah satu Senin (23 Jul 2012, data Juni 2012) dicocokkan dengan peringkatnya untuk A dan C; benar.
