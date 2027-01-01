# PRA-DAFTAR R41 · Ketakutan ekor saham AS (SKEW & VVIX) — ditulis & di-push 30 Des 2026 (sesi 13:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: SKEW naik = perlindungan terhadap jatuhnya saham makin mahal; VVIX naik = perlindungan terhadap lonjakan VIX makin mahal [Park 2015, J. Financial Markets]. Bila keduanya naik sementara VIX diam, ada pelaku besar yang membeli perlindungan lebih dulu. Risiko bencana juga tercermin di kurs mata uang berisiko [Farhi & Gabaix 2016, QJE]. Dugaan: keesokan harinya mata uang berisiko melemah lawan JPY dan CHF.
**Lawannya**: teori yang sama mengatakan bayaran risiko yang tinggi memberi imbal hasil **positif** sesudahnya (berminggu-minggu), arah sebaliknya. Karena itu arah di sini hanya dugaan jangka satu hari. F6 (VIX) dan R28 (premi varians) yang serumpun sudah gagal. Harapan rendah.
**Bukan ulangan**: grep "SKEW", "VVIX" di riset/ hanya menemukan usulan di AGENDA.

## Data
CBOE SKEW_History.csv dan VVIX_History.csv (harian; VVIX dipakai sejak Apr 2006, dua nilai Maret 2006 tidak masuk akal), VIX dari FRED. Hari D tutup 16:15 New York, dipakai 00:00 UTC hari kerja berikutnya. Anggapan yang belum dibuktikan: angka hari D sudah terbit sebelum 00:00 UTC. Pemanasan 80-250 hari, jadi PILIH = 2007-2016 (10 tahun).

## 8 varian (tidak ada yang lain)
{SKEW, VVIX} x {perubahan 1 hari, 5 hari} x {JPY: AUDJPY NZDJPY CADJPY GBPJPY; CHF: AUDCHF NZDCHF CADCHF GBPCHF}.
- Sinyal: peringkat perubahan log terhadap 250 hari sebelumnya di 25% teratas -> jual mata uang berisiko; 25% terbawah -> beli. Hanya bila VIX diam: |perubahan log VIX| < 0,75 sd di jendela yang sama.
- **Utama: SKEW 5 hari JPY.** Masuk 00:00 UTC, SL 1 x atr0, keluar 16:00 UTC (23:00 WIB), biaya alat.spread. Satu hari = satu keputusan.
- Jumlah keputusan/tahun (dihitung lebih dulu, tanpa hasil; ambang dilonggarkan dari 20% & 0,5 sd karena VVIX hanya 23-29/tahun): SKEW 70 / 72, VVIX 55 / 57.

## Gerbang
AGENDA.md: Sharpe ≥ 0,7, PF ≥ 1,15, ≥ 7 dari 10 tahun untung, ≥ 40 keputusan/tahun, untung pada stres biaya, tetangga (ukuran sama, jendela lain dan keranjang lain) juga untung. Lolos -> UJI satu kali untuk varian ber-Sharpe tertinggi. Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R41 (PILIH 2007-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| SKEW 1 hari JPY / CHF | +0,07 / +0,13 (−0,12 / −0,05) | 1,02 / 1,05 | 5 / 4 | 69 | +0,029 / +0,035 |
| **SKEW 5 hari JPY (utama)** / CHF | **−0,38** / −0,16 | 0,89 / 0,94 | 4 / 4 | 72 | +0,002 / +0,015 |
| VVIX 1 hari JPY / CHF | −0,28 / −0,26 | 0,91 / 0,89 | 4 / 2 | 55 | +0,006 / +0,003 |
| VVIX 5 hari JPY / CHF | +0,27 / −0,10 (+0,10 / −0,30) | 1,10 / 0,97 | 6 / 5 | 57 | +0,042 / +0,019 |

- Sebelum biaya kedelapan varian sedikit positif (+0,002..+0,042R), searah dugaan, tetapi seukuran biayanya (±0,025R).
- Terbaik VVIX 5 hari JPY: untung hanya di paruh pertama (+0,89 lalu −0,30), tetangganya rugi.
- Rumpun "ketakutan pasar saham AS" (F6, R28, R41) DITUTUP untuk trade harian.
