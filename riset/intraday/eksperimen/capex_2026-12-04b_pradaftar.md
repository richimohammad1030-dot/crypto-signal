# PRA-DAFTAR CAPEX 4 Des 2026 (sore b) · intraday · prioritas biaya/R (bukan buang)
Ditulis SEBELUM menjalankan replay (09:26 UTC). Disetujui pemilik (Jumat 4 Des). Kerangka = `capex_2026-12-04.py` (replay PIT 227 koin, live-konsisten).

## Hipotesis
Putaran 1: membuang order biaya/R tinggi (q1,5) lolos stres tetapi T8 4,6/mgg. Di sini TIDAK ada order dibuang:
- **Prioritas (PR)**: order yang muncul pada waktu keputusan yang sama (t sama, mis. B 00:00 UTC) diurutkan menurut biaya/R ex-ante
  terendah (seri: peringkat universe) alih-alih peringkat universe saja → urutan pengisian slot PEND/CAP. Ex-ante, live-konsisten
  (biaya/R = fee pp × limit ÷ SL, diketahui saat order dibuat).
- **Ukuran (SZ q)**: order A/B/revenge dengan biaya/R > q × MED (MED = median order 2020-21 = 0,0204R) diambil dengan ukuran 0,5×
  (R × 0,5). Stres untuk trade 0,5× = −0,03R × 0,5 (biaya sebanding nosional) — dicatat juga versi datar −0,03 penuh sebagai sekunder.

## Varian (6, dikunci)
1. `off` = versi milestone (juara v3 + I-51 revenge A w1,0) — acuan
2. `PR` prioritas saja
3. `SZ1.5` ukuran 0,5× bila cr > 1,5×MED (tanpa prioritas)
4. `SZ2.0` ukuran 0,5× bila cr > 2,0×MED
5. `PR+SZ1.5`
6. `PR+SZ2.0`
Revenge I-51 dihitung dari posisi yang benar-benar diambil di varian itu (w 1,0; SZ berlaku juga pada revenge).

## WF (sama putaran 1)
Jendela pilih ≤2021→uji 2022-23, ≤2023→uji 2024-25, ≤2025→uji 2026; skor = (−jumlah tahun ≤0 stres, rasio R/thn÷DD harian stres).
Laporkan P_rasio (sg.banding) nominal & stres vs milestone.

## Kriteria KLAIM (semua wajib)
- Nominal T1 T3 T4 T5 T6 T7 T8 (definisi `target()` putaran 1).
- Stres −0,03R: tidak ada tahun minus (2025 ≥ 0), DD stres < 20% (dan ≤ 20R harian), T8 ≥ 5 trade/mgg tiap tahun.
- WF memilih varian penantang di ≥ 2 dari 3 jendela dan tidak lebih buruk dari milestone di uji (stres).
- Tetangga dataran: bila hanya satu q lolos sementara q lain rusak (seperti putaran 1) → bukan dataran, tidak diklaim.
Lolos semua → "KLAIM — butuh auditor independen". Dilarang menyetel q di luar grid ini.
