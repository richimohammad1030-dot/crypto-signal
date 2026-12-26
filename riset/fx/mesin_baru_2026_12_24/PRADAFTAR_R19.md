# PRA-DAFTAR R19 · Nilai relatif AUD, NZD, CAD yang melebar TANPA sebab umum — ditulis & di-push 26 Des 2026 (sesi 13:23) SEBELUM angka R18 maupun R19

Dijalankan hanya bila R18 gagal dan waktu cukup.
**Bukan ulangan H1 BALIK SILANG** (push 22 Des, gagal: harga jauh dari MA20 dilawan mentah-mentah) dan bukan R6 (kejutan satu hari). Pelajarannya: selisih yang melebar karena ada sebab (minyak, sentimen, suku bunga) tidak perlu kembali. R19 membuang dulu bagian yang punya sebab umum dan hanya melawan SISA-nya.
**Alasan ekonomi**: AUD, NZD, dan CAD adalah mata uang komoditas dengan pendorong mirip. Gerak relatif yang tidak dijelaskan minyak, sentimen risiko, dolar, dan suku bunga AS/Kanada kemungkinan besar tekanan order sesaat, dan pemberi likuiditas dibayar saat tekanan itu mereda [Avellaneda & Lee 2010, arbitrase statistik atas sisa regresi; Nagel 2012, imbalan pemberi likuiditas].

## Data & sinyal
- Pasangan: AUDNZD, AUDCAD, NZDCAD (m5 HistData). Penutupan harian alat.Pair.D (hari UTC).
- Sebab umum (perubahan harian): minyak WTI (us_DCOILWTICO, persen), VIX (us_VIXCLS, log), yield 2 tahun AS (us_DGS2), yield 2 tahun Kanada (ca_2y), dan gerak rata-rata tiga mata uang itu lawan USD (AUDUSD, NZDUSD, −USDCAD). Hari tanpa data makro = perubahan 0. Yield AUD baru ada sejak Sep 2013 dan NZD tidak ada -> tidak dipakai.
- **Waktu tahu**: minyak, VIX, dan yield terbit di FRED/BoC sehari kemudian, padahal nilainya sudah ada di pasar sore New York. Aturan agenda: hari D dipakai paling cepat D+1 00:00 UTC. Di sini masuk **07:00 UTC hari kerja berikutnya**.
- Regresi OLS gerak harian pasangan atas 5 sebab + konstanta, jendela 120 hari yang berakhir di D−N (jendela tidak memuat N hari yang dinilai). Sisa e = gerak − perkiraan (tanpa konstanta, agar tren pelan tidak dianggap wajar). S = jumlah e selama N hari terakhir; z = S / (simpangan baku sisa regresi × akar N).

## 8 varian (tidak ada yang lain)
Umum: SL 2 ATR harian (atr0), tanpa target, keluar 07:00 UTC sesudah H hari kerja, satu posisi per pasangan, biaya alat.spread.
- **A LAWAN SISA**: z >= ambang -> jual pasangan, z <= −ambang -> beli. Utama N10, ambang 1,0, H5; tetangga H10, N20, ambang 1,5.
- **B LAWAN SISA YANG SUDAH BERBALIK**: seperti A, tetapi gerak pasangan di hari D sudah berlawanan dengan tanda z (tekanan mulai reda). Utama & tetangga sama.

## Gerbang (AGENDA.md)
- Diambil Sharpe PILIH (2006-2016) tertinggi. Lolos bila Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, rata-rata R stres > 0, dan varian lain dalam huruf yang sama rata-rata R > 0. Lolos -> UJI dibuka satu kali untuk varian itu saja. Gagal -> UJI tersegel.
- Tidak membalik arah, tidak membuang pasangan, tidak menambah sebab atau saringan sesudah melihat hasil. AUDCAD HistData 2-6 Juni 2008 salah pasangan: sinyal dan masuk 26 Mei-20 Juni 2008 di AUDCAD tidak dipakai.

**Diperjelas sesudah cek data, SEBELUM angka apa pun**: AUDNZD & AUDCAD baru ada sejak Okt 2007 dan NZDCAD sejak Mar 2008, jadi PILIH di sini efektif 2008-2016 (9 tahun). Syarat tetap >= 7 tahun untung (bukan diturunkan sebanding), trade/tahun dihitung atas 9 tahun. Gerak AUDCAD 2-11 Juni 2008 (data salah) dikeluarkan dari regresi. Panjang masa UJI tidak berubah.

---
# HASIL R19 (PILIH, efektif 2008-2016): GAGAL, 8 varian, semua minus. UJI tidak dibuka.
| Huruf | Sharpe utama · H10 · N20 · ambang 1,5 | PF utama | thn untung (utama) | trade/thn |
|---|---|---|---|---|
| A lawan sisa | −1,35 · −0,98 · −0,72 · −0,54 | 0,66 | 1/9 | 71 |
| B lawan sisa yang berbalik | −1,20 · −0,79 · −0,75 · **−0,40** | 0,64 | 0/9 | 44 |

- Rugi −0,06..−0,14R per trade, biaya hanya 0,014R: jadi arahnya yang salah, bukan biayanya. Selisih yang tidak punya sebab umum cenderung BERLANJUT 1-2 minggu, bukan menutup.
- Cek terpisah tanpa stop & biaya: sesudah |z| >= 1 harga berlanjut searah +9..+12 bp dalam 5 hari di ketiga pasangan (korelasi hanya 0,02-0,07, lemah).
- Arah TIDAK dibalik di data ini. Gagasan "ikut sisa" diuji di 10 pasangan lain yang belum dilihat: PRADAFTAR_R20.md.
