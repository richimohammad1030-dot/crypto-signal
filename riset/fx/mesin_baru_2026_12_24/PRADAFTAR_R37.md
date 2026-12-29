# PRA-DAFTAR R37 · Berita koran: risiko geopolitik (GPR) dan ketidakpastian kebijakan (EPU) — ditulis & di-push 29 Des 2026 (sesi 13:23) SEBELUM angka hasil apa pun
**Mengapa keluarga ini, bukan R34**: R34 dibuka dulu aksesnya. Kalender ONS (Inggris) kosong untuk 2006-2016, arsip harian StatCan (Kanada) baru bisa dibaca sejak 2012 (2006, 2008, 2010 menjawab 404), ABS (Australia) menjawab 503. Masa PILIH tidak bisa dipenuhi: "data tidak cukup". R28, R27, R36, R23 bergerak mingguan dan harus menginap (prioritas rendah sejak R29 gagal). Aturan pemilik butir 5: utamakan sumber data yang belum pernah dipakai.
**Alasan ekonomi**: lonjakan berita perang/ancaman menurunkan harga saham dan mengalirkan modal ke negara aman [Caldara & Iacoviello 2022, AER]; ketidakpastian kebijakan menekan aset berisiko [Baker, Bloom & Davis 2016, QJE]. Bila investor menyesuaikan posisi bertahap, mata uang komoditas (AUD NZD CAD) masih melemah terhadap JPY, CHF, dan USD sehari sesudah lonjakan. Lawannya: berita koran sudah basi dan harga sudah bergerak sehari sebelumnya; harapan awal rendah.
**Belum pernah diuji**: grep geopolit, GPR, EPU, policy uncertainty di riset/fx dan push 22 Des kosong.

## Data
- GPRD harian (matteoiacoviello.com, 10 koran, sejak 1985); USEPUINDXD harian (FRED). Akses dicek; hanya ketersediaan yang dilihat.
- Tanggal D = koran terbit pagi D. Dipakai mulai D+1 00:00 UTC. Selasa-Jumat memakai D-1; Senin memakai rata-rata Sabtu & Minggu.
- Kejutan K = ln(1 + nilai) - median 10 nilai sebelumnya **di hari perdagangan yang sama** (koran akhir pekan berbeda isi). Ambang = persentil K dalam 250 hari perdagangan sebelumnya (tanpa hari ini).
- Peringatan: GPR dihitung mundur; berkas resminya diperbarui berkala, bukan harian. Bila lolos, pemasangan harus dicek ulang dengan data yang benar-benar tersedia di pagi hari.

## Aturan
Masuk 00:00 UTC (07:00 WIB), SL 1 x atr0, tanpa target, keluar 16:00 UTC (23:00 WIB), biaya alat.spread. Satu hari = satu keputusan = rata-rata R keranjang.
- Keranjang **J**: AUDJPY NZDJPY CADJPY AUDCHF. Keranjang **U**: AUDUSD NZDUSD USDCAD (searah USD kuat).
- **A** lonjakan: K di 20% atau 35% teratas -> jual mata uang komoditas. {GPR, EPU} x {20%, 35%} x {J, U} = 8.
- **B** dua arah: K 35% teratas -> jual, K 35% terbawah -> beli. {GPR, EPU} x {J, U} = 4.
Total 12. **Utama: A GPR 20% J.** Jumlah kejadian dihitung dulu: 20% x ±255 = ±51/tahun (di atas syarat 40).
Pembanding (bukan varian): rata-rata R menjual keranjang yang sama setiap hari, supaya terlihat apakah berita menambah sesuatu.

## Gerbang (AGENDA.md)
PILIH 2006-2016: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun, >= 40 keputusan/tahun, untung pada stres biaya, tetangga (satu setelan berbeda, huruf sama) juga untung. Dibawa: satu varian dengan Sharpe tertinggi yang lolos semua -> UJI dibuka satu kali. Gagal -> UJI tersegel. Arah tidak dibalik.

---
# HASIL R37 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
Tanggal berita benar: bom Paris (Jumat malam 13 Nov 2015) menaikkan GPR di sinyal Senin-Selasa (persentil 0,93 lalu 1,00); Brexit 24 Jun 2016 menaikkan EPU (persentil 1,00).
Keranjang J efektif mulai 2007 (10 tahun, bukan 11): CADJPY baru ada Mar 2007, AUDCHF Apr 2008, NZDJPY Sep 2006; keputusan butuh minimal 3 pasangan.

| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| **A GPR 20% J (utama)** / U | **-0,81** (-1,01) / -0,44 | 0,75 / 0,86 | 3 / 4 | 47 / 52 | -0,027 / -0,010 |
| A GPR 35% J / U | -1,17 / -0,53 | 0,73 / 0,87 | 1 / 4 | 81 / 91 | -0,033 / -0,008 |
| A EPU 20% J / U | -0,37 / -0,35 | 0,88 / 0,88 | 4 / 4 | 46 / 52 | -0,002 / -0,007 |
| A EPU 35% J / U | -0,36 / -0,52 | 0,91 / 0,87 | 3 / 4 | 81 / 91 | +0,005 / -0,009 |
| B GPR J / U | -1,32 / -0,64 | 0,78 / 0,89 | 1 / 3 | 162 / 182 | -0,021 / -0,005 |
| B EPU J / U | -0,57 / -0,51 | 0,89 / 0,91 | 4 / 3 | 159 / 180 | +0,004 / -0,001 |
| Pembanding: jual tiap hari J / U | -0,98 / -0,87 | - | 2 / 3 | - | -0,005 / -0,008 |

- Koran sudah basi: sehari sesudah lonjakan berita, mata uang komoditas tidak melemah lagi (sebelum biaya paling besar +0,005R lawan biaya 0,017-0,026R).
- Sesudah lonjakan GPR harga malah sedikit pulih (-0,027R untuk yang menjual). Itu ±sebesar biayanya sendiri, jadi dibalik pun tidak menghasilkan mesin. Arah tidak dibalik.
