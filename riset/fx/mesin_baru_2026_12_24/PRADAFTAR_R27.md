# PRA-DAFTAR R27 · Kurs riil murah/mahal — ditulis & di-push 30 Des 2026 (sesi 19:23) SEBELUM angka hasil apa pun. Dijalankan hanya bila R36 gagal
**Alasan ekonomi**: mata uang yang kurs riilnya (kurs dikoreksi harga barang) jauh di bawah kebiasaannya membuat ekspornya murah, dan kurs itu pelan-pelan kembali [Asness, Moskowitz & Pedersen 2013; Menkhoff dkk 2017]. Belum pernah diuji di proyek (grep: REER, kurs riil, PPP hanya usulan di AGENDA).
**Harapan rendah**: kembalinya butuh bertahun-tahun, sedangkan bot kita trade harian. R29 menunjukkan arah makro lambat habis oleh biaya.

## Data
FRED RBxxBIS (BIS, kurs riil bulanan, 8 mata uang, 1994-2026 lengkap). Bulan M dipakai mulai hari pertama bulan M+2. **Kelemahan**: angka BIS bisa direvisi; yang dipakai versi hari ini, bukan versi saat itu.

## 8 varian (tidak ada yang lain)
{V, L} x {2 lawan 2, 3 lawan 3} x {H, M}
- **V**: rata kurs riil 54-66 bulan lalu dikurangi sekarang (ukuran "value" 5 tahun di makalah). **L**: jarak dari rata-rata 60 bulan sebelumnya.
- Urutkan 8 mata uang dari termurah; beli peringkat 1 lawan 8, 2 lawan 7 (, 3 lawan 6).
- H dan M persis seperti R36 (`r36.jalankan`): H harian 07:00-23:00 WIB SL 1 x atr0; M tahan seminggu SL 2 x atr0, menginap.
- **Utama: V 2v2 H.** Satu keranjang = satu keputusan. Jumlah: 52-53 minggu/tahun di semua tahun PILIH dan 45-53 di UJI; susunan berganti ±5 kali setahun, jadi keputusan yang benar-benar berbeda jauh lebih sedikit daripada jumlah trade.

## Gerbang (AGENDA.md)
Sama dengan R36: Sharpe >= 0,7, PF >= 1,15, >= 7 dari 11 tahun untung, >= 40 keputusan/tahun, untung pada stres biaya, tetangga (jumlah pasangan lain, ukuran lain, cara tahan lain) juga untung. Lolos -> UJI satu kali untuk varian ber-Sharpe tertinggi. Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R27 (PILIH 2006-2016): GAGAL, 8 dari 8 varian minus. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | R sebelum biaya |
|---|---|---|---|---|
| **V 2v2 H (utama)** / V 3v3 H | **−1,16** / −1,44 (−1,58 / −1,95) | 0,83 / 0,79 | 2 / 1 | −0,008 / −0,009 |
| V 2v2 M / V 3v3 M (menginap) | −0,06 / −0,18 (−0,13 / −0,27) | 0,98 / 0,93 | 4 / 5 | +0,007 / −0,001 |
| L 2v2 H / L 3v3 H | −0,72 / −1,05 (−1,08 / −1,50) | 0,89 / 0,84 | 3 / 3 | −0,000 / −0,004 |
| L 2v2 M / L 3v3 M (menginap) | −0,10 / −0,37 (−0,16 / −0,45) | 0,97 / 0,88 | 4 / 4 | +0,003 / −0,014 |

- Sebelum biaya hasilnya ±0: mata uang yang murah secara riil tidak kembali dalam hitungan hari atau minggu. Biaya 0,010-0,024R jadi kerugian murni.
- Arah tidak dibalik: nilainya nol, bukan terbalik. "Kurs riil murah/mahal" DITUTUP untuk trade harian dan mingguan.
