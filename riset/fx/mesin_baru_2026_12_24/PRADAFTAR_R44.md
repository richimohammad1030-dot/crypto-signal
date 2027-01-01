# PRA-DAFTAR R44 · Hari Bank Jepang (BOJ) membeli obligasi — ditulis & di-push 31 Des 2026 (sesi 13:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: di hari tertentu BOJ menawarkan pembelian obligasi pemerintah. Uang yen baru masuk ke bank dan yield tertahan, jadi yen lebih murah untuk dipegang. Dugaan: JPY melemah dari pengumuman sampai sore/malam itu.
**Lawannya**: jumlahnya hampir selalu sama dengan tawaran sebelumnya, jadi pasar sudah menduga. Yen dari pembelian obligasi juga tidak harus keluar dari Jepang. R16 (lelang AS) dan R33/R31 (kejadian terjadwal) gagal. Harapan awal rendah.
**Bukan ulangan**: R11/R11B memakai keputusan suku bunga; R40 (Fed) tidak dijalankan. Grep "boj" di ide.md: hanya catatan antrean.

## Data
- Berkas bulanan operasi BOJ (`r44.py unduh`; htm, pdf, zip, xlsx). Pembaca dicek SEBELUM pra-daftar ini, tanpa melihat hasil trade: tidak ada bulan kosong 2005-2016, tidak ada tawaran di akhir pekan maupun hari libur Jepang.
- Hari pembelian per tahun: 2006-2009 = 47, 45, 45, 48; 2010-2013 = 51, 63, 82, 105; 2014-2016 = 120, 120, 121. Paling banyak Senin, Rabu, Jumat.
- Jam tawaran 10:10 Tokyo = 01:10 UTC [jadwal operasi BOJ, per 2 Mei 2022]. Jam di 2006-2016 dianggap sama; **ini belum terbukti dari sumber**. Masuk 01:15 UTC, sesudah pengumuman.
- **Dibuang karena jumlah, bukan hasil**: "jumlah tawaran berubah" hanya 0-34 kejadian/tahun dan hampir kosong sebelum 2012; "tenor > 10 tahun" 0-12/tahun sebelum 2013; rasio penawaran masuk tidak tercatat sebelum Nov 2010.

## 4 varian (tidak ada yang lain)
- Di hari pembelian: jual JPY pada candle 01:15 UTC (08:15 WIB), SL 1 x atr0, tanpa target, biaya alat.spread.
- Isi: **UJ** = beli USDJPY; **J4** = beli USDJPY, EURJPY, GBPJPY, CADJPY bobot sama (AUDJPY tidak dipakai karena 2012 berlubang). Satu hari = satu keputusan.
- Keluar: **16** = 16:00 UTC (23:00 WIB) atau **06** = 06:00 UTC (15:00 Tokyo).
- **Utama: UJ 16.**
- Pembanding (bukan varian): trade yang sama di hari kerja Jepang TANPA pembelian.

## Gerbang
AGENDA.md: Sharpe ≥ 0,7, PF ≥ 1,15, ≥ 7 dari 11 tahun untung, ≥ 40 keputusan/tahun, untung pada stres biaya, varian tetangga (isi lain dan jam keluar lain) juga untung. **Tambahan**: rata-rata R hari pembelian harus lebih tinggi daripada hari tanpa pembelian; kalau tidak, itu hanya tren USDJPY 2012-2015, bukan efek pembelian. Lolos -> UJI dibuka satu kali untuk varian ber-Sharpe tertinggi (pembukaan #2). Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R44 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya | Hari tanpa pembelian: Sharpe / R sebelum biaya |
|---|---|---|---|---|---|---|
| **UJ 16 (utama)** | **−0,39** (−0,50) | 0,89 | 4/11 | 76 | −0,010 | −0,50 / −0,008 |
| UJ 06 | −1,41 (−1,67) | 0,63 | 0/11 | 76 | −0,025 | −1,40 / −0,019 |
| J4 16 | −0,89 (−1,07) | 0,77 | 3/11 | 76 | −0,028 | −0,40 / +0,003 |
| J4 06 | −1,38 (−1,76) | 0,64 | 0/11 | 76 | −0,014 | −1,22 / −0,005 |

- JPY tidak melemah di hari pembelian. Sebelum biaya pun arahnya terbalik, dan hari tanpa pembelian hampir sama. Jadi pembelian obligasi BOJ tidak meninggalkan jejak yang bisa dipakai.
- Gerbang tambahan juga gagal: di keempat varian rata-rata R hari pembelian lebih rendah daripada hari tanpa pembelian.
- Arah tidak dibalik. Sebagai catatan ukuran saja: gerak kotor terbesar 0,025R, biaya 0,014R.
