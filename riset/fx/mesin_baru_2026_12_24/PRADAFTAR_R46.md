# PRA-DAFTAR R46 · Laporan persediaan minyak AS -> CAD — ditulis & di-push 31 Des 2026 (sesi 19:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: persediaan minyak AS terbit terjadwal: angka swasta (API) Selasa 16:30 New York, angka resmi (EIA) Rabu 10:30 New York. Harga minyak menilai kabar itu dalam menit. Pendapatan ekspor Kanada bergantung pada minyak, tetapi tidak semua pedagang mata uang memantau laporan ini, jadi CAD mungkin menyusul belakangan [minyak -> CAD: Ferraro, Rogoff & Rossi 2015].
**Lawannya**: R13 (minyak -> CAD tanpa jadwal) rugi bahkan sebelum biaya, dan R31 (reaksi rilis data AS) juga tidak berlanjut. Harapan rendah.
**Bukan ulangan**: R13 memakai gerak minyak kapan saja dengan syarat "CAD belum menyusul"; R25 mingguan. Jadwal persediaan belum pernah dipakai (grep EIA, persediaan: hanya catatan antrean).

## Data
- m5 WTIUSD (HistData, mulai Nov 2010), USDCAD, CADJPY. PILIH efektif **2011-2016 = 6 tahun**.
- Situs EIA menolak akses (403), jadi **isi laporan tidak dipakai**; arah kejutan dibaca dari reaksi harga minyak. Jadwal memakai aturan umum: Rabu 10:30 New York. Minggu dengan hari libur federal AS pada Senin-Rabu DIBUANG karena jadwalnya bergeser (B: Senin-Kamis).
- Cek wajib sebelum hasil (hanya besar gerak, bukan untung): |gerak 5 menit| WTI pada 10:30 Rabu harus jelas lebih besar daripada 10:20 Rabu dan daripada 10:30 hari Selasa/Kamis, tiap tahun. Kalau tidak, jadwal atau jam data salah dan tahun itu dibuang. Jumlah kejadian per tahun juga dihitung.

## 6 varian (tidak ada yang lain)
- **A API semalam**: tanda gerak WTI Selasa 16:25 New York -> Rabu 00:00 UTC. Trade CAD Rabu 00:00 UTC (07:00 WIB) -> 16:00 UTC (23:00 WIB). SL 1 x atr0.
- **B EIA kemarin**: tanda gerak WTI Rabu 10:25 -> 11:00 New York. Trade CAD Kamis 00:00 -> 16:00 UTC. SL 1 x atr0.
- **C EIA langsung**: tanda gerak WTI Rabu 10:25 -> 10:45 New York. Trade 10:45 New York -> 21:00 UTC. SL 0,5 x atr0. **Tutup lewat 23:00 WIB**, jadi bila lolos pun belum bisa dipasang tanpa izin pemilik.
- Isi: **UC** = USDCAD saja; **CC** = USDCAD + CADJPY bobot sama. Minyak naik = beli CAD. Satu kejadian = satu keputusan. Tanpa target, tanpa ambang (dengan ambang, jumlah pasti di bawah 40 per tahun).
- Harga WTI awal dan akhir jendela: open candle pertama pada/sesudah jam itu, paling telat 10 menit (awal A: candle terakhir sebelum 16:25, paling tua 15 menit). Gerak nol atau data kosong = tidak ada trade.
- **Utama: A CC.** Biaya alat.spread.
- Pembanding (bukan varian): aturan A yang sama di hari Senin, Selasa, Kamis, Jumat (tanpa laporan persediaan malam sebelumnya).

## Gerbang
Sharpe ≥ 0,7, PF ≥ 1,15, **≥ 5 dari 6 tahun untung**, ≥ 40 keputusan/tahun, untung pada stres biaya, isi lain di huruf yang sama juga untung. Untuk A: rata-rata R harus lebih tinggi daripada pembandingnya. Lolos -> UJI dibuka satu kali untuk varian ber-Sharpe tertinggi yang lolos (pembukaan #2, dicatat dulu). Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R46 (PILIH 2011-2016): GAGAL. UJI tidak dibuka.
Cek jadwal lolos: gerak 5 menit WTI Rabu 10:30 New York = 20-67 bp, 1,6-3,3 kali hari lain di jam sama dan 2,6-4,2 kali 10 menit sebelumnya, di keenam tahun.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya | biaya |
|---|---|---|---|---|---|---|
| A UC | −0,06 (−0,21) | 0,98 | 2/6 | 38 | +0,018 | 0,023 |
| **A CC (utama)** | **+0,11** (−0,10) | 1,04 | 2/6 | 38 | +0,036 | 0,029 |
| B UC | −0,03 (−0,17) | 0,99 | 3/6 | 43 | +0,020 | 0,022 |
| B CC | −0,23 (−0,44) | 0,92 | 1/6 | 43 | +0,012 | 0,028 |
| C UC | −0,31 (−0,49) | 0,88 | 2/6 | 44 | +0,008 | 0,046 |
| C CC | −0,67 (−0,96) | 0,77 | 1/6 | 44 | −0,008 | 0,059 |
| Pembanding A UC / CC (hari tanpa laporan) | −0,37 / −0,52 | – | 4/6, 3/6 | 111 | +0,003 / +0,004 | 0,023 / 0,029 |

- Hari sesudah laporan API sedikit lebih baik daripada hari biasa (+0,036R lawan +0,004R sebelum biaya), jadi arahnya sesuai dugaan, tetapi hampir seluruhnya dimakan biaya dan untungnya hanya di 2012 dan 2015.
- Jumlah A 38/tahun, di bawah syarat 40, karena 2011 hanya punya 8 kejadian (candle WTI malam kosong). Tanpa sebab itu pun A gagal di Sharpe, PF, tahun untung, dan stres.
- Reaksi langsung sesudah laporan EIA (C) tidak berlanjut: CAD sudah menyusul dalam 15 menit pertama.
