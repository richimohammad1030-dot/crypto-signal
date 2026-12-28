# PRA-DAFTAR R30 · Arus tick (jumlah tick naik lawan turun, kepadatan tick) — ditulis & di-push 28 Des 2026 13:30 WIB SEBELUM angka apa pun
**Alasan ekonomi**: arus order menggerakkan kurs, dan sebagian dampaknya baru masuk ke harga beberapa jam kemudian [Evans & Lyons 2002; 2005 "Meese-Rogoff Redux"]. Arus order asli tidak tersedia untuk ritel. Wakilnya: berapa kali kuotasi naik dibanding turun, dan berapa ramai kuotasi [Easley & O'Hara 1992: pasar yang ramai membawa informasi]. Belum pernah dipakai sebagai sinyal di proyek (grep ide.md dan push 18/22 Des: kosong; tick hanya dipakai untuk biaya).

## Data — berbeda dari baris antrean, alasannya
- Arsip tick Exness Cent mulai sekitar 2016 (sudah dicek: 2015 tidak ada, Jan 2016 ada). Kalau dipakai, masa PILIH 2006-2016 tidak terisi dan T1-T8 2015-2026 tidak bisa dinilai.
- HistData ternyata punya **tick** sejak sebelum 2006 (dicek 5 berkas: EURUSD Mar 2006 172 ribu tick, Mar 2013 1,2 juta). Jadi PILIH dan UJI tetap memakai masa baku, tanpa pembagian 60/40.
- 7 pasangan mayor. Yang dibaca per candle M5: jumlah tick, tick mid naik, tick mid turun, mid terakhir. Mid = rata-rata dua kolom (urutan bid/ask terbalik di berkas lama). Jam diubah ke UTC dengan aturan konversi_m5.py; dicek dengan mencocokkan mid ke m5/ (harus cocok paling baik di geseran 0).
- Kepadatan tick HistData berubah antar tahun (4 digit ke 5 digit). Karena itu semua ukuran dinormalkan ke 60 hari kerja sebelumnya di jendela jam yang sama; hari itu sendiri tidak ikut. Minimal 40 hari.

## Sinyal (jendela berakhir di jam S, semua diketahui di S)
- S = 07:00 UTC (jendela 00:00-07:00, sesi Asia) atau S = 12:00 UTC (jendela 07:00-12:00, pagi London).
- I = (naik − turun) / (naik + turun). ret = perubahan mid di jendela / atr0. K = jumlah tick / median 60 hari.
- **A ikut arus**: zA = (I − rata 60 hari) / simpangan 60 hari. Arah = tanda zA bila |zA| >= ambang.
- **B arus yang belum tercermin di harga** (utama): sisa regresi I terhadap ret pada 60 hari sebelumnya, dibagi simpangan sisanya = zB. Arah = tanda zB bila |zB| >= ambang. Inilah informasi yang tidak dimiliki candle biasa.
- **C gerak yang ramai**: arah = tanda ret, hanya bila K >= ambang K, |ret| >= 0,25 dan tanda (I − rata) sama dengan tanda ret.

## Trade
Masuk open M5 pertama di S, SL 1 ATR harian (atr0), tanpa target, keluar 16:00 UTC (23:00 WIB, aturan pemilik: masuk dan keluar di hari yang sama). Hari jendela dengan tick < 20% median dilewati. Biaya alat.spread. Risiko sama per trade, tanpa batas jumlah posisi.

## 12 varian (tidak ada yang lain)
{A, B, C} x S {07, 12} x ambang {A/B: 1,0 dan 1,5; C: 1,25 dan 1,75}. Utama: B, S = 12, ambang 1,0.

## Gerbang (AGENDA.md)
PILIH 2006-2016: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, untung pada stres biaya, dan varian tetangga (ambang lain, S yang sama) juga untung. Boleh varian mana pun dari 12, paling tinggi Sharpe-nya; hanya satu yang dibawa.
**Syarat tambahan sebelum UJI dibuka**: arah sinyal varian itu dihitung ulang dari tick Exness Cent 2016 (masih masa PILIH); harus sama dengan HistData pada >= 80% hari sinyal. Kalau tidak, sinyalnya milik satu penyedia data dan tidak bisa dipasang di akun Cent -> gagal.
Gagal -> UJI tersegel. Arah tidak dibalik.

---
# HASIL R30 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
Data lengkap (924 dari 924 berkas bulanan); jam cocok dengan candle M5 (korelasi 1,0 di geseran 0; 0 di geseran ±1 jam).

| Varian | Sharpe (stres) | PF | tahun untung | R sebelum biaya |
|---|---|---|---|---|
| A S07 1,0 / 1,5 | -0,46 / -0,29 | 0,94 / 0,95 | 3 / 5 | +0,003 / +0,004 |
| A S12 1,0 / 1,5 | -0,61 / -0,22 | 0,92 / 0,96 | 2 / 4 | +0,003 / +0,009 |
| B S07 1,0 / 1,5 | -0,41 / -0,65 | 0,95 / 0,90 | 5 / 4 | +0,005 / -0,006 |
| **B S12 1,0 (utama)** / 1,5 | **-0,80** (-1,23) / -0,59 | 0,91 / 0,90 | 2 / 4 | +0,001 / +0,000 |
| C S07 1,25 / 1,75 | -0,42 / -0,19 | 0,89 / 0,91 | 4 / 4 | -0,011 / -0,007 |
| C S12 1,25 / 1,75 | -0,31 / -0,30 | 0,92 / 0,84 | 4 / 3 | +0,002 / -0,014 |

- Semua 12 varian minus. Sebelum biaya pun hasilnya nol: arah kuotasi tidak menuntun harga beberapa jam berikutnya, baik diikuti maupun dibalik. Biaya 0,015R per trade.
- Pencocokan dengan tick Exness Cent tidak dijalankan karena gerbang PILIH sudah gagal.
