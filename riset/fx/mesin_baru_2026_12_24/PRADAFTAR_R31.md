# PRA-DAFTAR R31 · Ikut reaksi rilis data ekonomi AS 08:30 New York — ditulis & di-push 28 Des 2026 (sesi 13:23) SEBELUM angka apa pun
**Alasan ekonomi**: sebagian besar pengaruh berita makro masuk ke kurs lewat arus order yang berjalan sepanjang hari itu, bukan sekaligus di menit pertama [Evans & Lyons 2008, "How is macro news transmitted to exchange rates?", JFE]. Lawannya: Andersen dkk 2003 menemukan penyesuaian selesai dalam hitungan menit. Uji ini memutuskan mana yang berlaku setelah biaya.
**Belum pernah diuji** (grep NFP, CPI, rilis, reaksi): #41 hanya melewati hari NFP di mesin SUSULAN. R11/R11B menguji keputusan bank sentral dan ditutup; ini jadwal lain, jauh lebih sering, dan masuk-keluar di hari yang sama. R11B gagal, jadi harapan awalnya rendah.

## Data
Tanggal rilis resmi dari ALFRED (`alfred.stlouisfed.org/release/downloaddates?rid=..`), hanya tanggalnya, tidak ada angka rilis yang dipakai. Semua terbit 08:30 New York (ikut DST AS).
- **Besar (4)**: lapangan kerja (50), CPI (10), penjualan ritel (9), PDB (53).
- **Luas (8)**: + PPI (46), pendapatan pribadi (54), neraca dagang (51), pembangunan rumah (27).
Tanggal yang cuma revisi tersaring sendiri oleh ambang reaksi. Beberapa rilis di hari sama = satu keputusan.

## Aturan
- Reaksi per pasangan = (open M5 di jam masuk − open M5 di 08:25) / atr0. Jam masuk M = 08:45 atau 09:00 New York.
- **A / B keranjang**: reaksi USD = rata-rata reaksi 7 mayor searah USD. |reaksi USD| >= ambang -> ikut arah USD di 7 mayor; hasil keputusan = rata-rata R tujuh pasangan. A = daftar Besar, B = daftar Luas.
- **C per pasangan**: daftar Luas, tiap mayor ikut reaksinya sendiri bila |reaksi| >= ambang; hasil keputusan = rata-rata R pasangan yang masuk hari itu.
- Masuk open M5 di jam M, SL 0,5 ATR harian (atr0), tanpa target, keluar 16:00 UTC (23:00 WIB). 
- Biaya alat.spread **+ 0,5 pip per trade** karena spread melebar sesudah berita (rata-rata per jam tidak menangkapnya). Stres = 1,5 x seluruh biaya itu.

## 12 varian (tidak ada yang lain)
A: M {15, 30 menit} x ambang {0,10; 0,20} · B: sama · C: M {15, 30 menit} x ambang {0,15; 0,30}. Utama: B, 30 menit, 0,10.

## Gerbang (AGENDA.md), dihitung per keputusan (satu hari rilis = satu)
PILIH 2006-2016: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 keputusan/tahun, untung pada stres biaya, dan tetangga (ambang lain dan menit lain di huruf yang sama) juga untung. Dibawa: satu varian dengan Sharpe tertinggi yang lolos semua. Lolos -> UJI dibuka satu kali (pembukaan #2). Gagal -> UJI tersegel. Arah tidak dibalik.

---
# HASIL R31 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
Jam rilis benar: gerak candle 08:30 New York 1,9-6,8 kali gerak candle 08:20 di kedelapan jenis rilis.

| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| A 15m 0,1 / 0,2 | -0,52 / -0,13 | 0,77 / 0,91 | 4 / 5 | 24 / 11 | -0,017 / +0,023 |
| A 30m 0,1 / 0,2 | -0,96 / -0,41 | 0,63 / 0,76 | 1 / 4 | 27 / 14 | -0,048 / -0,010 |
| B 15m 0,1 / 0,2 | -0,94 / -0,43 | 0,68 / 0,75 | 3 / 6 | 38 / 14 | -0,038 / -0,021 |
| **B 30m 0,1 (utama)** / 0,2 | **-1,40** (-1,68) / -0,63 | 0,58 / 0,69 | 0 / 4 | 43 / 18 | -0,059 / -0,029 |
| C 15m 0,15 / 0,3 | -1,34 / -0,43 | 0,66 / 0,82 | 0 / 1 | 66 / 29 | -0,057 / -0,008 |
| C 30m 0,15 / 0,3 | -1,55 / -0,79 | 0,63 / 0,72 | 1 / 2 | 75 / 36 | -0,055 / -0,036 |

- Pengaruh rilis habis dalam 15-30 menit, sesuai Andersen dkk 2003. Sisanya malah condong kembali (11 dari 12 varian minus sebelum biaya).
- Arah tidak dibalik. Hitungan kasar: membalik varian utama menyisakan ±0,06R sebelum biaya lawan biaya 0,042R, dan arah itu baru diketahui setelah melihat data ini. Bila mau diuji, harus di jadwal yang belum dilihat (R34).
