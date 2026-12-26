# PRA-DAFTAR R21 · Pendanaan dolar jangka pendek bank (commercial paper) -> arah USD — ditulis & di-push 26 Des 2026 (sesi 19:23) SEBELUM angka R20 maupun R21

Dijalankan hanya bila R20 gagal dan waktu cukup. Belum pernah diuji di proyek (grep "commercial paper", "neraca fed", "likuiditas dolar" di riset/: kosong).
**Alasan ekonomi**: bank dan lembaga keuangan mendanai diri dengan surat utang pendek dalam dolar. Saat pendanaan ini tumbuh, kapasitas neraca longgar, imbalan risiko atas aset luar negeri turun, dan dolar cenderung menguat pada minggu-minggu berikutnya; saat menyusut, sebaliknya [Adrian, Etula & Shin, NY Fed Staff Report 361: pertumbuhan liabilitas dolar perbankan meramalkan penguatan USD, terpisah dari carry]. Arah diambil dari makalah itu, bukan dari data proyek.
**Kelemahan yang sudah diketahui**: makalah itu sendiri menyebut hubungan ini bergeser saat krisis 2007-09; sampelnya sebagian tumpang tindih dengan PILIH.

## Data & sinyal
- FRED FINCPN: commercial paper lembaga keuangan yang beredar, mingguan (posisi Rabu), TANPA penyesuaian musim (versi yang disesuaikan direvisi belakangan = bocor). 1.355 minggu 2001-2026, tidak ada yang kosong. Terbit Kamis; dipakai mulai **Senin 07:00 UTC** berikutnya (5 hari sesudah posisi).
- **A PERTUMBUHAN**: g = log(CP_t / CP_{t−K}). **B PERTUMBUHAN TANPA MUSIM**: g = log(CP_t / CP_{t−K}) − log(CP_{t−52} / CP_{t−52−K}).
- z = (g − rata-rata g 52 minggu SEBELUM minggu ini) / simpangan baku g di 52 minggu yang sama. z >= ambang -> BELI USD, z <= −ambang -> JUAL USD.
- Pasangan: 7 mayor (EURUSD GBPUSD USDJPY AUDUSD USDCAD USDCHF NZDUSD), semuanya searah USD, tidak dipilih sesudah hasil. Senin tanpa candle dalam 30 menit = tidak ada trade.
- Keluar Senin 07:00 UTC sesudah H minggu, SL 2 ATR harian (atr0), tanpa target, satu posisi per pasangan, biaya alat.spread.

## 8 varian (tidak ada yang lain)
Untuk A dan B masing-masing: utama K4, ambang 1,0, H1; tetangga H2, K13, ambang 0,5.

## Gerbang (AGENDA.md)
- Diambil Sharpe PILIH (2006-2016) tertinggi. Lolos bila Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, rata-rata R stres > 0, dan varian lain dalam huruf yang sama rata-rata R > 0. Karena ketujuh pasangan searah USD, juga wajib >= 15 minggu keputusan per tahun. Lolos -> UJI dibuka satu kali untuk varian itu saja. Gagal -> UJI tersegel.
- Tidak membalik arah, tidak membuang pasangan atau masa krisis, tidak mengganti seri data sesudah melihat hasil.

---
# HASIL R21 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Huruf | Sharpe utama · H2 · K13 · ambang 0,5 | PF utama · terbaik | thn untung (terbaik) |
|---|---|---|---|
| A pertumbuhan | +0,12 · +0,14 · −0,03 · **+0,41** | 1,05 · 1,13 | 6/11 |
| B tanpa musim | +0,21 · +0,15 · +0,02 · +0,25 | 1,09 · 1,08 | 6/11 |

- Terbaik A ambang 0,5: 209 trade/thn, 30 minggu keputusan/thn, +0,036R per trade, stres +0,37. Kurang di tiga syarat: Sharpe 0,70, PF 1,15, 7 tahun; varian K13 juga minus.
- Arahnya sesuai makalah di 7 dari 8 varian, tetapi terlalu lemah untuk ditradingkan. Seri data tidak diganti (tidak mencoba repo atau CP asing sesudah melihat hasil).
