# PRA-DAFTAR R22 · Selisih kinerja saham antarnegara -> mata uang — ditulis & di-push 27 Des 2026 (sesi 13:23) SEBELUM angka R22 maupun R24

**KOREKSI ANTREAN**: AGENDA menulis ide F024 "belum pernah diuji". Itu salah. Push 22 Des (`push_2026_12_22/PRADAFTAR_4_T1T8.md`) sudah menguji:
- K5 = jual mata uang yang sahamnya unggul, hari kerja terakhir bulan (persis F024/Melvin & Prins): 2011-18 Sharpe 0,57, 2019-26 **−0,28**. GAGAL di masa uji -> F024 dan arah "penyeimbangan" [Hau & Rey] DITUTUP, tidak diulang di sini.
- K6 = IKUT negara yang sahamnya unggul 12 bulan [Turkington & Yazdani, FAJ 2020], EUR GBP JPY AUD: 2011-18 Sharpe 0,62, 2019-26 **0,50**. Tidak pernah dicek di masa sebelum 2011 karena HistData indeks baru mulai akhir 2010.
R22 karena itu diganti menjadi **pemeriksaan K6 di tahun yang belum pernah dilihat (2006-2010) dan di pasangan yang belum dilihat (CAD, CHF, NZD)**, cara yang sama dengan yang meloloskan gotobi dan SUSULAN ke TRIO. Arah dan lama 12/6/3 bulan disalin dari K6, tidak ada yang baru disetel.
**Kejujuran**: sebagian masa PILIH (2011-16) dan UJI (2019-26) sudah terlihat untuk 4 pasangan asli, jadi lolos di sini lebih lemah daripada keluarga yang benar-benar baru. Masa 2006-2010 dilaporkan terpisah.
**Alasan ekonomi**: modal global mengejar negara yang labanya tumbuh lebih cepat; arus itu lambat (berbulan-bulan) dan ikut menaikkan mata uangnya.

## Data & sinyal
- Indeks harian Yahoo Finance: ^GSPC (USD), ^GDAXI (EUR), ^FTSE, ^N225, ^AXJO, ^GSPTSE, ^SSMI, ^NZ50. Tanggal = tanggal lokal bursa. Dipakai hanya tutup s.d. Jumat sebelumnya.
- Tiap Senin 01:00 UTC: m_c = return indeks n bulan. Trade dibuka ulang tiap pekan: keluar Senin 01:00 UTC berikutnya, SL 3 ATR harian (atr0), tanpa target, biaya alat.spread. (K6 asli menahan sampai tanda berubah; di sini dihitung per pekan supaya jumlah trade dan ukuran risiko jelas. Biayanya lebih mahal, bukan lebih murah.)
- **A ASLI**: EURUSD GBPUSD USDJPY AUDUSD, beli mata uang bila m_c > m_USD, jual bila sebaliknya.
- **B LUAS**: 7 mayor, aturan sama.
- **C SILANG**: 8 mata uang diperingkat menurut m_c; peringkat 1 lawan 8 dan 2 lawan 7, 1 lawan 7 dan 2 lawan 8 (4 pasangan, tanpa taruhan khusus ke USD). Arah pasangan mengikuti nama di alat.SEMUA.

## 9 varian (tidak ada yang lain): A, B, C x n = 12 (utama), 6, 3 bulan
## Gerbang (AGENDA.md)
Sharpe PILIH 2006-2016 tertinggi diambil. Lolos bila Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, untung pada stres biaya, dua varian lain di huruf yang sama rata-rata R > 0, **dan 2006-2010 sendiri untung**. Lolos -> UJI dibuka satu kali. Gagal -> UJI tersegel. Tidak membalik arah, tidak membuang pasangan atau krisis 2008.

---
# HASIL R22: LOLOS PILIH, GAGAL UJI (dibuka satu kali, 27 Des 2026)
| Varian | PILIH 12 · 6 · 3 bln (Sharpe) | PF 12 bln | thn untung 12 bln | 2006-10 · 2011-16 (12 bln) |
|---|---|---|---|---|
| A asli (4 pasangan) | **+0,93** · +0,23 · +0,37 | 1,21 | 10/11 | +1,28 · +0,66 |
| B luas (7 mayor) | +0,79 · +0,51 · +0,54 | 1,15 | 11/11 | +1,01 · +0,62 |
| C silang (8 mata uang) | +0,81 · +0,55 · +0,84 | 1,22 | 8/11 | +0,78 · +0,84 |

- Semua 9 varian plus di PILIH, semua syarat gerbang terpenuhi untuk A 12 bln -> UJI dibuka untuk varian itu saja.
- **UJI 2017-2026 A 12 bln: Sharpe +0,28 (syarat 0,50), PF 1,063 (syarat 1,10), stres +0,22, 7/10 tahun untung** (R per tahun: 2017 +8,4 · 2018 +9,8 · 2019 −2,6 · 2020 −9,7 · 2021 +6,6 · 2022 +5,9 · 2023 −8,4 · 2024 +4,9 · 2025 +2,0 · 2026 +6,9). GAGAL, bukan pelengkap sah.
- Efeknya menyusut dari masa ke masa: +1,28 -> +0,66 -> +0,28. Varian B dan C tidak dibuka (satu kali per keluarga) dan tidak boleh dibuka belakangan.
- Data indeks Yahoo; DAX sudah termasuk dividen (sama dengan K6 asli), jadi EUR sedikit diuntungkan di sinyal. Tidak diubah sesudah hasil.
