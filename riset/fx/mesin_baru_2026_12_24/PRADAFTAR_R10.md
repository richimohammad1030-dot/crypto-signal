# PRA-DAFTAR R10 · Selisih suku bunga 2 tahun antarnegara — ditulis & di-push SEBELUM angka apa pun dijalankan (24 Des 2026, sesi 13:23 WIB)

**Alasan ekonomi**: kurs mengikuti selisih suku bunga jangka pendek dua negara. Arus dana besar (lindung nilai, realokasi obligasi) pindah berhari-hari, jadi kurs bisa terlambat menyusul.
**Beda dari yang sudah gagal**: F1 (22 Des) hanya yield AS, arah USD, tahan 16 jam. R9 hanya memberi yield AS sebagai fitur mesin belajar. Di sini dua sisi pasangan, tahan berhari-hari, dan ada bentuk "belum menyusul".

## Data
- Yield 2 tahun harian: USD us_DGS2, EUR de_2y (cadangan eu_2y), JPY jp_all kolom 2Y, GBP uk_kurva (titik 2 tahun nominal), CAD ca_2y, AUD au_2y, CHF ch_yield (2 tahun). NZD tidak punya data -> pasangan NZD tidak dipakai.
- Mata uang yang datanya tidak ada/bolong di suatu masa -> pasangannya tidak ditradingkan di masa itu (tidak ditambal). Data macet > 5 hari kerja = dianggap tidak ada.
- Data hari D dipakai paling cepat **D+1 (hari kerja) 07:00 UTC**: lebih lambat dari syarat agenda, semua negara sudah terbit.
- Pasangan: anggota alat.CENT tanpa NZD.

## Definisi
- ds(N) = perubahan (yield dasar − yield lawan) selama N hari kerja s.d. D. zs = ds / simpangan baku ds(N) 250 hari s.d. D.
- zr = return log pasangan N hari s.d. tutup D / simpangan bakunya 250 hari.
- Keputusan tiap hari kerja 07:00 UTC. Satu posisi per pasangan; maksimal 4 posisi baru per hari (|sinyal| terkuat). SL 2 x ATR14 (atr0), tanpa TP, keluar 07:00 UTC setelah H hari kerja. Biaya alat.spread; stres 1,5x.

## 12 varian (tidak ada yang lain)
- **A IKUT**: |zs| >= 1 -> searah zs. Utama N10 H5; tetangga N5 H5, N20 H5, N10 H2, N10 H10.
- **B BELUM MENYUSUL**: |zs| >= 1 dan (tanda zs) x zr <= 0,25 (kurs belum bergerak searah) -> searah zs. Kekuatan = |zs − zr|. Utama N10 H5; tetangga N5 H5, N20 H5, N10 H2, N10 H10.
- **C NILAI WAJAR**: regresi bergulir W hari log kurs terhadap selisih yield (jendela s.d. D), hanya bila kemiringannya positif; sisa z >= 2 -> jual, <= −2 -> beli, tahan H5. W60; tetangga W120.

## Gerbang
- Dari 12 varian diambil yang Sharpe PILIH (2006-2016) tertinggi. Lolos bila: Sharpe >= 0,7, PF >= 1,15, >= 7 dari 11 tahun untung, >= 40 trade/tahun, rata-rata R stres > 0, dan SEMUA tetangga langsungnya (beda satu langkah N atau H atau W) rata-rata R > 0.
- Lolos -> UJI 2017-2026 dibuka satu kali untuk varian itu saja (Sharpe >= 0,5, PF >= 1,10, >= 7/10 tahun, stres untung, |r| bulanan dengan TRIO < 0,2). Gagal -> UJI tetap tersegel, tidak ada penyetelan ulang.
- Dengan 12 varian yang saling mirip, satu Sharpe 0,5 bisa muncul karena kebetulan; karena itu gerbang 0,7 + tetangga.
- Pemeriksaan alat (bukan untuk memilih): sinyal dengan yield hari D+1 (bocor sengaja) harus jauh lebih baik; kalau tidak, penyelarasan tanggalnya salah.

---
# HASIL R10 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | thn untung | | Varian | Sharpe (stres) | PF | thn untung |
|---|---|---|---|---|---|---|---|---|
| **A10/5** | **+0,40 (+0,29)** | 1,07 | 8/11 | | B10/5 | +0,10 (+0,02) | 1,03 | 5/11 |
| A5/5 | −0,03 | 0,99 | 6/11 | | B5/5 | +0,01 | 1,00 | 7/11 |
| A20/5 | +0,18 | 1,03 | 4/11 | | B20/5 | +0,32 | 1,09 | 6/11 |
| A10/2 | +0,34 | 1,05 | 6/11 | | B10/2 | +0,25 | 1,05 | 6/11 |
| A10/10 | +0,37 | 1,07 | 7/11 | | B10/10 | +0,32 | 1,08 | 8/11 |
| C60 | −0,23 | 0,94 | 4/11 | | C120 | −0,11 | 0,97 | 5/11 |
- Cek alat lulus: yield hari D+1 (bocor sengaja) memberi Sharpe +1,9 s.d. +2,7. Artinya kurs dan yield bergerak di hari yang SAMA; sesudah diketahui, sisanya hampir habis.
- Perbaikan data: satu candle GBPCHF 121,2 (6 Agu 2007) membuat A10/10 dan B10/10 palsu −3.500R di putaran pertama; candle mustahil kini dibuang di alat.py, varian dan gerbang tidak berubah.
- Data: AUD baru ada sejak Sep 2013. AUDCAD HistData 2-6 Juni 2008 salah pasangan (±8%); tidak dipakai di R10/R11.
