# PRA-DAFTAR R42 · Tegangnya pendanaan dolar dari poin swap harian — ditulis & di-push 30 Des 2026 (sesi 13:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: bila meminjam dolar lewat pasar valas lebih mahal daripada selisih bunga resmi, dolar sedang langka di luar AS. Kelangkaan ini bergerak bersama dolar yang menguat [Du, Tepper & Verdelhan 2018, JF; Avdjiev, Du, Koch & Shin 2019, AER: Insights]. Dugaan: kelangkaan yang melebar mendorong bank luar AS membeli dolar beberapa hari, jadi USD menguat keesokan harinya.
**Lawannya**: kedua makalah menunjukkan gerak **bersamaan**, bukan mendahului. R10, R21, R25 juga bergerak bersamaan dan sisanya habis. Harapan awal rendah.
**Bukan ulangan**: R21 memakai jumlah commercial paper (mingguan). Di sini harga pinjam dolar, harian. Grep "basis", "swap point" di ide.md dan push 22 Des: belum ada.

## R40 dilewati, tanpa angka hasil
Yang dihitung hanya jumlah hari Fed membeli obligasi: 2009-2014 = 109, 63, 166, 172, 212, 147; 2015-2018 = 0, 2, 2, 2; 2019-2022 = 64, 220, 222, 31; 2023-2025 = 12, 14, 17 (hampir semua pembelian uji berukuran kecil); 2026 = 70 (surat utang pendek). Syarat UJI "≥ 7 dari 10 tahun untung" **mustahil** dipenuhi karena pembelian rutin hanya ada di ±5 tahun. Syarat tidak dilonggarkan, jadi R40 tidak dijalankan.

## Data
- Kolom poin swap USD/JPY di berkas harian Click 365 (`r38.py unduh`), 14 Agu 2008 - 2016; berkas hari D terbit ±22:05 UTC, dipakai 00:00 UTC hari kerja berikutnya.
- Hari valuta = selisih tanggal valuta (T+2, libur AS & Jepang dari kalender). Biaya pinjam = jumlah swap 5 hari / kurs x 365 / jumlah hari valuta.
- Dikurangi selisih bunga resmi yang sudah diketahui: Fed funds hari D-2 dan bunga antarbank Jepang (bulanan, dipakai 1 bulan sesudah bulannya habis).
- Mutu dicek (bukan hasil trade): median kelebihan biaya 0,24% (2008), 0,07-0,13% (2010-2014), 0,32% (2016); naik di akhir 2008, akhir 2011, dan 2015-2016, sama seperti yang dilaporkan makalah.
- Keterbatasan: swap ini dari bursa ritel, dibulatkan 1 yen per 10.000 USD (±0,04% per tahun).
- PILIH = 2009-2016 (8 tahun), seperti R38.

## 8 varian (tidak ada yang lain)
- **TINGKAT**: z = (kelebihan biaya − rata 60 hari) / sd 60 hari, jendela berakhir 5 hari sebelum D. |z| ≥ 1 (utama) atau ≥ 0,5.
- **PERUBAHAN**: peringkat perubahan 5 hari terhadap 250 hari sebelumnya; 20% atau 10% teratas/terbawah.
- Arah: melebar -> beli USD; menyempit -> jual USD.
- Keranjang bobot sama: **U6** = USD lawan EUR GBP AUD NZD CAD CHF; **E3** = USD lawan EUR GBP CHF.
- **Utama: TINGKAT 1,0 U6.** Masuk 00:00 UTC (07:00 WIB), SL 1 x atr0, tanpa target, keluar 16:00 UTC (23:00 WIB), biaya alat.spread. Satu hari = satu keputusan.
- Jumlah keputusan/tahun (dihitung lebih dulu, tanpa melihat hasil; ambang dipilih agar > 40): TINGKAT 70 / 147, PERUBAHAN 97 / 48. Ambang awal 1,5 dan ukuran sd dibuang karena kejadiannya < 40/tahun.
- Pembanding (bukan varian): beli USD setiap hari.

## Gerbang
AGENDA.md: Sharpe ≥ 0,7, PF ≥ 1,15, ≥ 6 dari 8 tahun untung, ≥ 40 keputusan/tahun, untung pada stres biaya, tetangga (sinyal sama, ambang lain dan keranjang lain) juga untung. Lolos -> UJI dibuka satu kali untuk varian ber-Sharpe tertinggi (pembukaan #2). Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R42 (PILIH 2009-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| **TINGKAT 1,0 U6 (utama)** | **+0,18** (+0,03) | 1,06 | 5/8 | 68 | +0,024 |
| TINGKAT 1,0 E3 | +0,04 (−0,07) | 1,01 | 4/8 | 68 | +0,014 |
| TINGKAT 0,5 U6 / E3 | −0,24 / −0,27 | 0,95 / 0,95 | 3 / 3 | 145 | +0,007 / +0,002 |
| PERUBAHAN 20% U6 / E3 | −0,50 / −0,61 | 0,88 / 0,86 | 3 / 2 | 96 | −0,006 / −0,017 |
| PERUBAHAN 10% U6 / E3 | −0,04 / −0,03 | 0,99 / 0,99 | 4 / 4 | 47 | +0,013 / +0,011 |
| Pembanding: beli USD tiap hari U6 / E3 | −0,46 / +0,03 | 0,93 / 1,01 | 2 / 3 | 259 | +0,003 / +0,013 |

- Datanya bagus (pola tekanan dolar terbaca), tetapi tidak mendahului kurs. Sama seperti R10, R21, R25: bergerak bersamaan.
- Arah varian utama benar dan sedikit di atas pembanding, tetapi untungnya di paruh pertama saja (+0,59 lalu −0,03). Tidak dibela, tidak disetel ulang.
