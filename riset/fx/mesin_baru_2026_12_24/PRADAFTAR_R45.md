# PRA-DAFTAR R45 · Manajer aset dan dana spekulatif dipisah (CFTC TFF) — ditulis & di-push 31 Des 2026 (sesi 13:23) SEBELUM angka hasil apa pun
Dijalankan hanya bila R44 gagal di PILIH.
**Alasan ekonomi**: manajer aset (dana pensiun, reksa dana) memindahkan uang pelan dan searah berminggu-minggu, jadi perubahan posisinya bisa berlanjut dan ikut mendorong kurs. Dana spekulatif lebih cepat dan mudah dipaksa keluar. Laporan COT lama mencampur keduanya.
**Lawannya**: R12 dan F5 (posisi spekulan) serta R36 (open interest) gagal dengan data serumpun; R18 (arus modal Jepang) paling dekat tetapi juga gagal. Harapan awal rendah.
**Bukan ulangan**: pembagian manajer aset / dana spekulatif belum pernah dipakai (R12 = posisi ekstrem spekulan laporan lama).

## Data
- CFTC Traders in Financial Futures 13 Jun 2006 - 27 Des 2016, mingguan, EUR GBP AUD JPY CAD CHF, tanpa lubang (dicek). NZD tidak dipakai supaya sama dengan R36.
- **Keterbatasan**: laporan ini baru terbit sejak 2010; angka 2006-2010 disusun belakangan, jadi penggolongan pedagangnya bisa memuat pengetahuan sesudahnya. Kalau hasilnya hanya bagus sebelum 2010, dianggap gagal.
- Posisi Selasa, terbit Jumat, dipakai mulai **Selasa berikutnya** 00:00 UTC (sama seperti R36). Laporan yang terbit terlambat dibuang (daftar di r36.py).
- PILIH = 2008-2016 (9 tahun), karena peringkat perlu minimal 52 minggu sesudah perubahan 13 minggu.

## 8 varian (tidak ada yang lain)
{A, B} x {13, 4 minggu} x {H, M}
- N = (beli − jual) / open interest. p = peringkat perubahan N selama n minggu terhadap 156 minggu terakhir (min 52), per mata uang.
- **A**: ikut manajer aset. p ≥ 0,7 -> beli mata uang itu lawan USD; p ≤ 0,3 -> jual.
- **B**: manajer aset melawan dana spekulatif. Skor = (p manajer aset − p dana spekulatif)/2 + 0,5; ambang sama.
- **H**: trade harian 07:00-23:00 WIB Selasa s.d. Senin, SL 1 x atr0. **M**: tahan seminggu, SL 2 x atr0 (menginap; tidak bisa dipasang tanpa izin pemilik).
- **Utama: A 13 H.** Satu keranjang = satu keputusan. Biaya alat.spread.
- Pembanding (bukan varian): aturan A memakai dana spekulatif, 13 dan 4 minggu, H.
- Jumlah (dihitung lebih dulu, tanpa hasil): A 48-53 minggu/tahun; B 38-49 (rata-rata 45).

## Gerbang (AGENDA.md)
Sharpe ≥ 0,7, PF ≥ 1,15, ≥ 6 dari 9 tahun untung, ≥ 40 keputusan/tahun, untung pada stres biaya, tetangga (jendela lain dan cara tahan lain, jenis sama) juga untung. Lolos -> UJI dibuka satu kali untuk varian ber-Sharpe tertinggi. Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R45 (PILIH 2008-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya | paruh 1 / 2 |
|---|---|---|---|---|---|---|
| **A 13 H (utama)** | **−0,23** (−0,54) | 0,96 | 4/9 | 254 | +0,009 | +0,49 / −0,72 |
| A 4 H | −0,26 (−0,57) | 0,96 | 3/9 | 254 | +0,008 | +0,06 / −0,47 |
| B 13 H | −0,13 (−0,35) | 0,98 | 6/9 | 224 | +0,010 | +0,26 / −0,36 |
| B 4 H | −0,27 (−0,48) | 0,95 | 5/9 | 226 | +0,005 | +0,48 / −0,73 |
| A 13 M / A 4 M (menginap) | +0,30 / −0,12 | 1,11 / 0,95 | 6 / 4 | 51 | +0,024 / −0,002 | +0,76 / −0,02 · −0,05 / −0,15 |
| **B 13 M (menginap, terbaik)** | **+0,48** (+0,43) | 1,19 | 7/9 | 45 | +0,044 | +0,74 / +0,25 |
| B 4 M (menginap) | −0,22 (−0,26) | 0,92 | 5/9 | 45 | −0,013 | +0,43 / −0,61 |
| Pembanding dana spekulatif 13 H / 4 H | −0,53 / −1,05 | 0,92 / 0,84 | 3 / 1 | 254 | 0,000 / −0,012 | |

- Arah varian harian sesuai dugaan (+0,005 s.d. +0,010R), tetapi lebih kecil dari biaya 0,013R. Pola yang sama dengan R36.
- B 13 M melewati syarat PF, tahun, dan jumlah, tetapi Sharpe 0,48 < 0,70 dan dua tetangganya (B 4 M dan B 13 H) rugi. Menginap pula, jadi tidak bisa dipasang tanpa izin pemilik.
- Untung hampir semua varian ada di paruh pertama, yaitu masa ketika penggolongan pedagang disusun belakangan. Sesuai keterbatasan yang ditulis di atas, ini alasan tambahan untuk tidak membelanya.
