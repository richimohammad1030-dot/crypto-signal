# PRA-DAFTAR R47 · Bursa saham Tiongkok tutup -> AUD/NZD di sesi Eropa — ditulis & di-push 31 Des 2026 (sesi 19:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: Tiongkok pembeli terbesar ekspor Australia dan Selandia Baru. Bursa Shanghai didominasi investor dalam negeri dan lama tertutup bagi orang asing, jadi kabar ekonomi Tiongkok bisa masuk ke sana lebih dulu. Bursa tutup jam 14:00 WIB, tepat sebelum pedagang Eropa mulai. Dugaan: AUD dan NZD melanjutkan arah bursa Tiongkok selama sesi Eropa.
**Lawannya**: AUD diperdagangkan 24 jam dan pedagangnya melihat layar yang sama; R10, R13, R25 menunjukkan gerak aset lain dan kurs terjadi bersamaan, sisanya habis. Bursa Shanghai juga banyak digerakkan spekulasi lokal yang tidak ada hubungannya dengan ekspor. Harapan rendah.
**Bukan ulangan**: R13 memakai indeks AS, minyak, perak dalam hari; R17 kurs tengah yuan; R22/K6 kinerja saham 12 bulan. Grep Shanghai, Hang Seng, saham Tiongkok di ide.md, push 22 Des, dan pra-daftar R: kosong (HK50 hanya disebut sebagai instrumen).

## Data
- Yahoo Finance 000001.SS (Shanghai Composite) dan ^HSI (Hang Seng), harga tutup harian. Akses dan jumlah hari dicek sebelum pra-daftar ini: 238-259 hari/tahun 2005-2016 untuk keduanya, tanpa tahun bolong.
- Tutup Shanghai 15:00 waktu setempat = 07:00 UTC; Hong Kong 16:00 = 08:00 UTC (lelang penutup sampai 08:10). Sinyal hanya memakai harga tutup hari itu dan hari-hari sebelumnya; masuk sesudah bursa tutup.

## 8 varian (tidak ada yang lain)
- z = return tutup-ke-tutup hari ini / simpangan baku return 60 hari bursa SEBELUM hari ini. Sinyal bila |z| >= ambang. Arah: bursa naik = beli AUD & NZD.
- Bursa: **S** Shanghai, masuk 07:05 UTC (14:05 WIB); **H** Hang Seng, masuk 08:15 UTC (15:15 WIB).
- Ambang: **1,0** atau **0,5**.
- Isi: **US** = AUDUSD + NZDUSD; **JP** = AUDJPY + NZDJPY (bobot sama; AUDJPY 2012 berlubang, hari itu hanya NZDJPY). Satu hari = satu keputusan.
- Keluar 16:00 UTC (23:00 WIB), SL 1 x atr0, tanpa target, biaya alat.spread.
- **Utama: S 1,0 US.**

## Gerbang
AGENDA.md: Sharpe ≥ 0,7, PF ≥ 1,15, ≥ 7 dari 11 tahun untung, ≥ 40 keputusan/tahun, untung pada stres biaya, varian tetangga (ambang lain dan isi lain, bursa sama) juga untung. Lolos -> UJI dibuka satu kali untuk varian ber-Sharpe tertinggi yang lolos (dicatat dulu di BUKA_UJI.md). Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R47 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya | biaya |
|---|---|---|---|---|---|---|
| **S 1,0 US (utama)** | **−0,38** (−0,55) | 0,89 | 4/11 | 69 | −0,003 | 0,017 |
| S 1,0 JP | −0,38 (−0,63) | 0,89 | 5/11 | 69 | +0,007 | 0,028 |
| S 0,5 US | −0,56 (−0,78) | 0,88 | 3/11 | 131 | −0,004 | 0,017 |
| S 0,5 JP | −0,56 (−0,93) | 0,88 | 1/11 | 131 | +0,006 | 0,027 |
| H 1,0 US | −0,94 (−1,11) | 0,76 | 1/11 | 75 | −0,028 | 0,016 |
| H 1,0 JP | −0,77 (−1,04) | 0,79 | 1/11 | 75 | −0,011 | 0,026 |
| H 0,5 US | −1,05 (−1,30) | 0,80 | 1/11 | 140 | −0,019 | 0,016 |
| H 0,5 JP | −1,02 (−1,42) | 0,79 | 1/11 | 140 | −0,008 | 0,027 |

- Semua minus. Sebelum biaya Shanghai ±0: saat bursa tutup, AUD dan NZD sudah selesai menilai kabarnya.
- Sesudah Hang Seng harga justru sedikit berbalik (sebelum biaya sampai 0,028R per hari, biaya 0,016R). Arah tidak dibalik di data ini; ukurannya pun terlalu tipis.
