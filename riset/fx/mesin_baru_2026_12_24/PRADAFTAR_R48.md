# PRA-DAFTAR R48 · Arus asing harian di bursa Taiwan -> AUD/NZD — ditulis 3 Jan 2027 (sesi Minggu 03:18 WIB) SEBELUM angka hasil apa pun
**Alasan ekonomi**: investor asing memegang ±40% saham Taiwan dan masuk-keluar berhari-hari searah (dana global menambah/mengurangi porsi Asia). Beli bersih asing besar = selera risiko global naik -> mata uang risiko (AUD, NZD) menguat, USD dan JPY melemah. Angka resmi terbit sore Taipei; pasar FX 24 jam mungkin belum menyerapnya sepenuhnya.
**Lawannya**: arus asing Taiwan terutama mengikuti saham teknologi AS semalam sebelumnya (sudah masuk harga AUD). R13, R25, R47 menunjukkan gerak aset lain dan kurs terjadi bersamaan, sisanya habis oleh biaya. Harapan rendah.
**Bukan ulangan**: R18 arus investor Jepang (mingguan, MoF), R38 posisi ritel Jepang, R22/K6 kinerja saham 12 bulan, R47 harga bursa Tiongkok. Arus dana harian per jenis investor belum pernah dipakai (grep Taiwan/TWSE/asing harian di ide.md dan pra-daftar R: hanya agenda R48).

## Data
- Sumber utama: FinMind `TaiwanStockTotalInstitutionalInvestors` (salinan BFI82U TWSE), baris `Foreign_Investor`, net = buy − sell (TWD). Diunduh per tahun 2005-2026 (batas permintaan anonim). Kecocokan dicek ke TWSE BFI82U pada beberapa tanggal sampel sebelum hasil dihitung; tidak cocok = R48 berhenti.
- Jam terbit TWSE: **tidak tahu persis** (sore Taipei, sesudah bursa tutup 13:30). Karena itu varian utama masuk **besok pagi** (aman). Varian "hari yang sama" masuk 10:00 UTC (18:00 Taipei, 17:00 WIB) dengan anggapan angka sudah terbit; anggapan ini wajib dicek sebelum dipasang.
- Hanya hari bursa Taiwan yang jatuh Senin-Jumat; hari bursa Sabtu (hari pengganti libur) dibuang.

## 8 varian (tidak ada yang lain), ambang tetap 1,0
- **H** (harian): z = net hari ini / simpangan baku net 60 hari bursa SEBELUM hari ini (min 40).
- **L** (berturut 5 hari): z = jumlah net 5 hari terakhir / simpangan baku jumlah-5-hari 60 hari bursa sebelumnya (min 40).
- Sinyal bila |z| >= 1,0. Arah: asing beli bersih = beli AUD & NZD.
- Masuk: **B** besok (hari kerja FX berikutnya) 00:05 UTC (07:05 WIB); **S** hari yang sama 10:00 UTC.
- Isi: **US** = AUDUSD + NZDUSD; **JP** = AUDJPY + NZDJPY (bobot sama; AUDJPY 2012 berlubang, hari itu hanya NZDJPY). Satu hari = satu keputusan.
- Keluar 16:00 UTC (23:00 WIB), SL 1 x atr0, tanpa target, biaya alat.spread.
- **Utama: H B US.**

## Gerbang (sama dengan R47, AGENDA.md)
PILIH 2006-2016: Sharpe >= 0,7, PF >= 1,15, >= 7 dari 11 tahun untung, >= 40 keputusan/tahun, untung pada stres biaya, varian tetangga (sinyal lain atau isi lain, masuk sama) juga untung. Lolos -> UJI dibuka satu kali untuk varian ber-Sharpe tertinggi yang lolos (dicatat dulu di BUKA_UJI.md; pembukaan ke-2 dari 6, syarat Sharpe UJI 0,5). Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R48 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
Data dicek sebelum hitung: FinMind = TWSE BFI82U persis pada 4 Jan 2016 (−13.936.840.078) dan 15 Jun 2021 (+14.285.546.665); 239-251 hari/tahun 2005-2026, tanpa tahun bolong.

| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya | biaya |
|---|---|---|---|---|---|---|
| **H B US (utama)** | **+0,36** (+0,22) | 1,11 | 6/11 | 74 | +0,039 | 0,017 |
| H B JP | −0,04 (−0,25) | 0,99 | 6/11 | 74 | +0,024 | 0,027 |
| H S US | −0,16 (−0,35) | 0,95 | 7/11 | 74 | +0,010 | 0,017 |
| H S JP | −0,41 (−0,73) | 0,88 | 2/11 | 74 | +0,010 | 0,027 |
| L B US | +0,26 (+0,10) | 1,07 | 6/11 | 95 | +0,030 | 0,016 |
| L B JP | +0,05 (−0,19) | 1,01 | 7/11 | 95 | +0,030 | 0,027 |
| L S US | +0,29 (+0,07) | 1,08 | 6/11 | 95 | +0,027 | 0,017 |
| L S JP | +0,01 (−0,36) | 1,00 | 5/11 | 95 | +0,028 | 0,027 |

- Utama gagal di Sharpe (0,36 < 0,7), PF (1,11 < 1,15), dan tahun untung (6 < 7). Paruh kedua melemah (+0,53 -> +0,18).
- Arah benar di semua varian sebelum biaya (+0,01..+0,04R per hari), tetapi biaya memakan separuh sampai seluruhnya. Pola sama dengan R10-R47: informasi umum sudah hampir habis masuk harga.
- Masuk besok pagi (B) lebih baik daripada hari yang sama (S): sebagian gerak terjadi semalam/di Asia, bukan sesudah angka terbit.
