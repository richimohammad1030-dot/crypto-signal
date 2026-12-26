# PRA-DAFTAR R18 · Arus modal mingguan investor Jepang (MOF) → pasangan yen — ditulis & di-push 26 Des 2026 (sesi 13:23) SEBELUM angka apa pun

**Alasan ekonomi**: investor Jepang (asuransi jiwa, dana pensiun, bank trust, dana investasi) memindahkan uang ke luar negeri secara bertahap, berminggu-minggu. Bagian yang tidak dilindungi nilainya harus menjual yen. Bila arus itu berlanjut, pembelian minggu ini memberi tahu arah tekanan yen minggu depan [Evans & Lyons 2002; Froot & Ramadorai 2005: arus institusi menuntun kurs beberapa minggu; Hau & Rey 2006: arus saham paling jarang dilindungi nilainya]. Belum pernah diuji di proyek (dicek di ide.md dan push 22 Des).

## Data
- mof.go.jp week.csv, "International Transactions in Securities (Weekly)", sejak 2 Jan 2005, Minggu s.d. Sabtu, satuan 100 juta yen, + = beli bersih. Yang sudah dilihat sebelum menulis ini: hanya bentuk berkas & tanggalnya, bukan hubungannya dengan kurs.
- Kolom: aset saham bersih (Ekuitas), aset obligasi jangka panjang bersih, kewajiban saham bersih & obligasi jangka panjang bersih (asing beli di Jepang). Surat utang jangka pendek tidak dipakai (banyak gulung ulang).
- **Waktu tahu**: terbit Kamis 08:50 Tokyo pada minggu berikutnya; mundur bila ada hari libur Tokyo. Dipakai hari kerja Tokyo ke-4 sesudah minggu itu berakhir (jpholiday, 31 Des-3 Jan dianggap libur), masuk **07:00 UTC hari itu** (16:00 Tokyo, ±7 jam sesudah terbit). Hari kerja ke-4 jatuh di Sabtu/Minggu tidak mungkin; bila mundur ke minggu berikutnya, masuknya ikut mundur.
- Bila dua laporan jatuh di hari masuk yang sama (libur panjang), dipakai laporan terakhir saja (diperjelas sebelum angka, dari cek kalender).
- Kelemahan yang diketahui: berkas berisi angka revisi terakhir, bukan angka terbitan pertama; jam terbit tahun-tahun awal belum dibuktikan. Karena itu ada cek telat 1 hari (lihat gerbang).

## 12 varian (tidak ada yang lain)
X = jumlah arus K minggu terakhir. z = (X − rata-rata X 52 minggu) / simpangan baku X 52 minggu (termasuk minggu ini; minimal 40 minggu).
z >= +ambang: investor Jepang membawa uang keluar lebih deras dari biasa -> BELI USDJPY, EURJPY, AUDJPY (jual yen). z <= −ambang -> JUAL ketiganya. Keluar 07:00 UTC pada hari masuk laporan ke-H berikutnya; SL 2 ATR harian (atr0); tanpa target. Satu posisi per pasangan; sinyal baru diabaikan selama posisi terbuka.
- **A ARUS KELUAR**: X = aset saham + obligasi jangka panjang bersih. Utama K4, ambang 0,5, H1; tetangga H2, K8, ambang 1,0.
- **B ARUS BERSIH**: X = (aset saham + obligasi) − (kewajiban saham + obligasi). Utama & tetangga sama.
- **C SAHAM SAJA**: X = aset saham bersih (paling jarang dilindungi nilainya). Utama & tetangga sama.

## Gerbang (AGENDA.md)
- Diambil Sharpe PILIH (2006-2016) tertinggi. Lolos bila Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, rata-rata R stres > 0, ketiga tetangga dalam huruf yang sama rata-rata R > 0 (bila yang terpilih adalah tetangga: utama dan tetangga lain di huruf itu).
- Tambahan: masuk telat 24 jam harus tetap rata-rata R > 0 (penjaga terhadap jam terbit yang belum pasti).
- Lolos -> UJI dibuka satu kali untuk varian itu saja. Gagal -> UJI tersegel. Tidak membalik arah, tidak memilih pasangan, tidak menambah saringan sesudah melihat hasil.
- AUDJPY HistData 2012 bolong di sumber: tahun itu hanya USDJPY & EURJPY.

---
# HASIL R18 (PILIH 2006-2016): GAGAL di gerbang Sharpe, 12 varian. UJI tidak dibuka.
| Huruf | Sharpe utama · H2 · K8 · ambang 1 | PF utama | thn untung (utama) | trade/thn |
|---|---|---|---|---|
| A arus keluar | +0,52 · **+0,60** · +0,53 · +0,52 | 1,20 | 10/11 | 96 |
| B arus bersih | +0,03 · +0,01 · +0,16 · +0,22 | 1,00 | 5/11 | 96 |
| C saham saja | +0,41 · +0,16 · +0,30 · +0,06 | 1,15 | 7/11 | 102 |

- Terbaik A H2: Sharpe +0,60 (syarat 0,70), PF 1,32, 8/11 tahun, 54 trade/tahun, WR 52%, +0,108R per trade; stres +0,57; telat 1 hari +0,098R. Lolos semua gerbang KECUALI Sharpe, jadi tetap gagal. Ambang tidak diturunkan.
- Yang menarik: empat varian A rata (+0,52..+0,60), ketiga pasangan untung, dan arah beli maupun jual untung (+0,09R / +0,13R). Ini hasil PILIH yang paling merata sejauh ini. Keterbatasan: tiga pasangan yen bergerak bersama, jadi trade yang benar-benar terpisah jauh lebih sedikit dari 54/tahun; 2014 dan 2016 minus; paruh kedua (+0,41) lebih lemah dari paruh pertama (+0,76); angka MOF adalah versi revisi.
- Korelasi dengan TRIO tidak dihitung dan hasil 2017-2026 tidak dilihat. Tidak dilanjutkan dengan menambah pasangan yen atau menggabung varian: itu menyetel sesudah melihat hasil.
