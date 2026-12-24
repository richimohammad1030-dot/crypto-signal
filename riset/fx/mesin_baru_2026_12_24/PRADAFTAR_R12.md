# PRA-DAFTAR R12 · Posisi trader besar (COT) yang EKSTREM — ditulis & di-push 24 Des 2026 (sesi 19:23) SEBELUM angka apa pun

Dijalankan sesudah R11B. **Bukan ulangan F5** (22 Des, gagal): F5 mengikuti *perubahan* posisi spekulan 1/4/13 minggu. R12 hanya bertindak saat *tingkat* posisi ekstrem.
**Alasan ekonomi**: (A) bila hampir semua spekulan sudah searah, pembeli berikutnya habis dan kerugian memaksa mereka keluar bersamaan [Brunnermeier, Nagel & Pedersen 2008, "Carry Trades and Currency Crashes"]. (B) lebih aman menunggu pembongkaran itu mulai, lalu ikut. (C) trader kecil (nonreportable) cenderung terlambat ikut tren; saat mereka ekstrem, lawan.

## Data
- CFTC laporan lama (futures saja) deacotYYYY.zip, 2003-2016 untuk PILIH; kontrak CME menurut kode: EUR 099741, JPY 097741, GBP 096742, CAD 090741, CHF 092741, AUD 232741, NZD 112741.
- s = (long − short)/open interest; A & B memakai noncommercial, C memakai nonreportable. Persentil s = peringkat dalam W minggu terakhir (termasuk minggu ini, minimal 100 minggu data).
- **Waktu tahu**: posisi Selasa, terbit Jumat 15:30 New York, tetapi mundur ke Senin saat ada hari libur. Karena itu masuk baru **Selasa berikutnya 07:00 UTC** (7 hari sesudah tanggal posisi). Laporan bertanggal 1-29 Okt 2013 terlambat terbit (pemerintah AS tutup) -> tidak dipakai untuk masuk.
- Pasangan: tiap mata uang lawan USD (EURUSD GBPUSD AUDUSD NZDUSD USDJPY USDCAD USDCHF).

## 12 varian (tidak ada yang lain)
Umum: masuk Selasa 07:00 UTC, keluar Selasa 07:00 UTC H minggu kemudian, SL 2 ATR harian, tanpa target. Satu posisi per mata uang; sinyal baru diabaikan selama posisi lama terbuka.
- **A LAWAN EKSTREM**: persentil >= 90 -> jual mata uang itu; <= 10 -> beli. Utama W156 H1; tetangga H2, ambang 80/20, W104.
- **B IKUT PEMBONGKARAN**: dalam 4 laporan sebelumnya persentil pernah >= 90 dan sekarang < 80 -> jual; pernah <= 10 dan sekarang > 20 -> beli. Utama W156 H1; tetangga H2, jendela 8 laporan, W104.
- **C LAWAN TRADER KECIL**: seperti A dengan posisi nonreportable. Utama W156 H1; tetangga H2, ambang 80/20, W104.

## Gerbang (AGENDA.md)
- Diambil Sharpe PILIH (2006-2016) tertinggi. Lolos bila Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, rata-rata R stres > 0, dan ketiga tetangga dalam huruf yang sama rata-rata R > 0. Lolos -> UJI dibuka satu kali untuk varian itu saja. Gagal -> UJI tersegel.
- Tidak membalik arah, tidak memilih mata uang, tidak menambah saringan sesudah melihat hasil.

---
# HASIL R12 (PILIH 2006-2016): GAGAL, 12 varian. UJI tidak dibuka.
| Varian | Sharpe utama · H2 · ambang/jendela · W104 | PF utama | thn untung (utama) | trade/thn |
|---|---|---|---|---|
| A lawan ekstrem | −0,56 · −0,40 · −0,42 (80/20) · −0,65 | 0,83 | 2/11 | 93 |
| B ikut pembongkaran | −0,12 · **+0,20** · −0,05 (8 laporan) · +0,12 | 0,95 | 4/11 | 33 |
| C lawan trader kecil | −0,84 · −0,66 · −0,63 (80/20) · −0,73 | 0,76 | 2/11 | 82 |

- Terbaik B H2: Sharpe +0,20, PF 1,14, 6/11 tahun, 20 trade/tahun. Gagal di semua gerbang utama.
- Melawan posisi yang ekstrem rugi di 8 dari 8 varian: posisi ekstrem biasanya masih berlanjut. Arahnya TIDAK dibalik (dilarang pra-daftar): membalik sesudah melihat hasil berarti memilih di data yang sama, dan isinya ikut tren mingguan, keluarga yang sudah gagal (R5 +0,10; F5).
