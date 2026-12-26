# Jurnal riset · INTRADAY

Catatan setiap ide yang diuji: tanggal, ide, angka utama, keputusan. Ide yang gagal tidak diuji ulang
kecuali ada data baru yang relevan. Semua angka net fee (maker 0,02% / taker 0,07%), slippage, dan funding.
Periode lama 2020-2023 dipakai untuk memilih; periode baru 2024-Okt 2026 hanya untuk menguji.

## 2026-10-27 · Fondasi (riset di chat bersama pemilik)
Permintaan pemilik: bot crypto kedua dengan trade intraday/scalping, ada sinyal hampir setiap hari, TP/SL jelas.

**Jalur yang GAGAL (jangan diuji ulang tanpa data baru):**
- Holding ala XAU untuk strategi swing (filter tren + breakout 3-24 candle, SL 1,5-3 ATR, TP 2-4R, tutup 23:00 WIB):
  16 kombinasi semua rugi; versi persis XAU -0,12R/trade, tanpa biaya pun -0,03R.
- Literatur intraday (H1, 49 koin, tutup 23:00): seasonality BTC 22-24 UTC, intraday TSMOM (Shen dkk. 2022),
  noise-area breakout (Zarattini/Concretum), breakout range sesi Asia: semua rugi setelah biaya.
- Scalping 5m (10 koin, 2023-2026): EMA 9/21, VWAP reversion 2SD, Bollinger+RSI, Connors RSI2:
  edge kotor +0,01% s.d. +0,03%/trade, rugi bahkan dengan biaya maker.
- Modul per rezim volatilitas (stop order breakout, straddle OCO, market momentum, limit mean-reversion) dengan
  tutup 23:00: hanya limit mean-reversion saat volatilitas tinggi yang positif; gabungan harian +0,015R/trade.
  (Sempat +0,14R karena bias memilih modul dari order yang sudah terisi; sudah diperbaiki.)
- Cross-sectional harian (long terkuat/short terlemah, reversal, funding carry): -0,02 s.d. -0,07R/posisi 2024-2026.
- Open interest + rasio taker (20 koin, 2022-2026): flush likuidasi +0,05R di 2022-2023 tetapi -0,06R di 2024-2026 (overfit).

**Jalur yang LOLOS:**
- Dip RSI2 limit (tren naik) di H1 lalu 15m: +0,09R/trade di 2024-2026, positif tiap tahun.
- Tanpa tutup paksa 23:00 + sistem kadaluarsa: modul B (limit pagi saat volatilitas tinggi) menjadi kuat.

**Optimasi & penguncian:**
- Diagnosa: hold > 8 jam rata-rata -0,13 s.d. -0,25R → time stop. Hari terburuk = 10-19 order terisi bersamaan → batas posisi.
  Kerugian 2025 dari sisi LONG → filter tren BTC.
- Parameter modul B dipilih dari 864 kombinasi (Calmar 2020-2023): SL 1,5 ATR, filter BTC, time stop 24 jam.
  81 tetangga parameter: semua positif di 2024-2026, 2025 positif di semua.
- **Model realistis**: order menunggu ikut memakan slot / dibatalkan saat posisi penuh. Angka turun dari simulasi
  sederhana (yang mengabaikan order menunggu): 3 posisi 53 → ±30 R/thn di 2024-2026. Semua angka resmi memakai model realistis.
- Jumlah posisi & order menunggu (dipilih Calmar 2020-2023): **2 posisi, maks 12 order menunggu**.
- Slot dinamis 2/3 berdasarkan conviction (I-09): gagal.

**Juara v1 dikunci** (lihat `STRATEGI.md`, `PARAM` di `riset/backtest_intraday.py`):
2.963 trade, win 66,9%, +0,092R/trade, +41R/thn, DD 14,4R, PF 1,32.
2020-2023: +0,113R, rasio 5,67 · 2024-skrg: +0,060R, rasio 1,85. Semua tahun positif (2024 +15R terlemah).
Fill rate order 14% (dari 15 order dikirim ±2 terisi). Win beruntun maks 21, kalah beruntun maks 8.

## 2026-10-27 · Revisi pemilik → juara v2
Keberatan pemilik atas v1: fill rate 14% (±60 alert/minggu, mengganggu anggota), risiko harus 1% (bukan 0,5%),
dan 2 vs 3 posisi belum diuji dengan conviction harian.
- **Modul B saja** (model realistis): 3 posisi / 3 order menunggu: fill 61%, +0,073R (2024-skrg), rasio baru 1,41,
  CAGR risiko 1% ±30%. Lebih rendah dari gabungan → modul A tetap dipakai, tetapi dirancang ulang.
- **Conviction harian (I-11)**: 9 fitur jam 07:00 × 2 arah × 2 batas order. Aturan terbaik di 2020-2023 (3 posisi jika
  volatilitas kandidat < median) rasio baru 0,79 vs tetap 3 posisi 1,41. **Gagal.** Tidak ada aturan harian yang lebih
  baik dari jumlah posisi tetap.
- **Desain ulang modul A (I-01)**: 30 kombinasi (limit 0,25-1,5 ATR × berlaku 30/60/120 mnt × ATR ≥ 1%/1,5%) bersama B,
  3 posisi. Filter ATR ≥ 1,5% konsisten menurunkan DD 2024-skrg (11-16R vs 17-29R). Dipilih: fill total ≥ 65% dan rasio
  2020-2023 terbaik → limit 0,25 ATR, berlaku 2 jam, ATR ≥ 1,5%.
- **Jumlah posisi**: rasio 2020-2023: 1 → 2,65 · 2 → 5,70 · 3 → 5,66 · 4 → 4,58 · 5 → 4,04. 2 dan 3 seri;
  dipilih **3** karena berada di dataran (tetangga 2 dan 4 sama-sama tinggi), bukan berdasarkan hasil 2024-skrg.
- **Juara v2 dikunci**: 4.886 trade, fill 70,9%, win 66,5%, +0,064R/trade, +47R/thn, DD 13,4R, PF 1,30.
  2020-2023 rasio 5,66 · 2024-skrg rasio 2,24 (v1: 1,85). Semua tahun positif (2025 terlemah +10,5R).
  Risiko 1%: CAGR ±58%, DD ekuitas 14,0%; periode uji 2024-skrg CAGR ±33%.
- Koreksi angka: simulasi awal (sebelum model realistis) mengabaikan order menunggu yang memakan slot dan memilih dari
  order yang sudah terisi, sehingga terlalu optimis (CAGR 76-95%). Semua angka resmi memakai model realistis.

## 2026-10-27 · Live
- `intraday_bot.py` memakai mesin per-candle yang sama dengan backtest (order bayangan untuk jeda sinyal per koin,
  portofolio 3 posisi / 3 order menunggu, pembatalan saat penuh). Replay 2020-2026: 4.883 dari 4.886 trade identik
  (selisih R maks 0,14 pada trade di celah data Binance 2020-2021); 2025-2026: 1.086 = 1.086 trade, selisih R ≤ 0,00005.
- Jadwal: tiap 15 menit (cron-job.org), pesan saat ada kejadian + ringkasan 2 jam. Channel sama dengan swing, label 🟠 INTRADAY.

## 2026-10-30 · Review bulanan + riset I-02, I-03
Data diperbarui s.d. 30 Okt 2026 01:45 WIB (49 koin + BTC, H1 + funding + 15m, tanpa kegagalan unduh).
Juara v2 (data baru): 4.931 trade, fill 70,9%, win 66,4%, +0,062R/trade, +45,9R/thn, DD 13,4R, rasio 3,41.
2020-2023 rasio 5,66 (tetap) · 2024-skrg +0,040R, rasio 2,00 (turun dari 2,24 karena Okt 2026 -6,8R).
- **I-02 kadaluarsa B** (4/6/8/10/12/16 jam, replay penuh): rasio lama 4,85/5,33/5,39/5,45/**5,66**/4,80,
  baru 1,29/1,00/1,19/1,44/**2,00**/2,05. Jam pendek menaikkan DD baru (17-20R) dan menurunkan R. 16 jam baru sedikit lebih baik
  tetapi lama -15%. **GAGAL**: 12 jam sudah puncak.
- **I-03 batas order menunggu per modul** (A≤1, A≤2, B≤1, B≤2, A≤1+B≤2, A≤2+B≤1; total tetap 3): semua rasio lama turun
  (-1% s.d. -25%). A≤1 rasio baru +14% (2,29) tetapi lama -10%, 3/7 tahun, tanpa_top2 215 vs 230. **GAGAL**.
- Review: modul A melemah (2025 -6,1R, 2026 +0,7R; 6 bln terakhir +0,013R/trade), B-long kuat (+0,16R 6 bln). 6 bln terakhir
  total +0,059R/trade ≥ rata-rata 2024-skrg (+0,040R) → bukan PERINGATAN. Ide baru I-14 (filter BTC modul A).
- Live vs backtest (27-30 Okt): 4 trade tertutup (PEPE, modul A) identik R dan waktu keluar; ZRO terbuka di kedua mesin.

## 2026-10-30 · Fondasi riset diperkuat (chat bersama pemilik) · bias koin selamat
Aturan baru: `riset/ATURAN_BERSAMA.md` (2 ide/minggu termasuk 1 ide baru, signifikansi ≥ 0,90, data terkunci, uji maju).
- **Daftar koin sesuai masanya** (`riset/pit_intraday.py`, 195 koin termasuk yang delisting) vs daftar tetap, juara v2:
  semua: +0,052R vs +0,064R, DD 23,9 vs 13,4R · 2020-2023: rasio 5,58 vs 5,66 (hampir sama) ·
  **2024-skrg: +0,021R vs +0,044R, R/thn +15,5 vs +30,0, DD 23,9 vs 13,4R, rasio 0,65 vs 2,24**. Per tahun PIT:
  2024 +9 · 2025 -1 · 2026 +35.
- Diagnosa 2024-skrg (PIT): **modul A ±0,000R/trade (1.236 trade, tanpa edge)**; B-long +0,039R; B-short +0,084R.
  Peringkat 11-25 +0,061R; 1-10 +0,022R; 26-50 -0,002R. Koin di luar daftar kini -0,008R (597 trade).
  Kesimpulan: edge modul A di 2024-skrg sebagian besar berasal dari daftar koin yang sudah "tahu pemenang". Modul B tahan uji.
- Kalibrasi signifikansi: v1 → v2 P_rasio_lebih_baik 0,66 (2024-skrg). Ide baru I-15, I-16 (prioritas 1).
- Cek kesehatan & rekap intraday aktif (baseline.json["intraday"], R bersih 2024-skrg). Risiko gabungan swing+intraday
  (risiko 1%): korelasi harian -0,05, DD gabungan 25,0% (swing 16,3 / intraday 13,4), risiko terbuka maks 13%,
  1.737 trade intraday di koin yang sedang dipegang swing (8 berlawanan arah).

## 2026-10-30 · Eksplorasi PIT: struktur, scalping SL/TP 1:1 (permintaan pemilik)
Semua dengan daftar koin sesuai masanya (PIT), 3 posisi / 3 order menunggu. IS = 2020-2023, OOS = 2024-skrg.
- Struktur (OOS avg / R/thn / DD / rasio): juara A+B +0,021 / +15,5 / 23,9 / 0,65 · **B saja** +0,056 / +18,3 / 17,7 / 1,03 ·
  A saja +0,006 / +3,1 / 13,3 / 0,23 · **A hanya peringkat 1-25 + B** +0,045 / +21,3 / 16,5 / **1,29** · semua 1-25 +0,053 / +21,2 / 17,1 / 1,24.
  Catatan penting: di IS juara tetap terbaik (rasio 5,58 vs 4,25); IS 2020-2023 tidak membedakan versi yang tahan di 2024-skrg
  (perubahan rezim pasar altcoin). Ide I-15 lahir dari diagnosa OOS → bukti OOS-nya "terpakai", wajib uji maju.
- **Modul A gaya scalping SL/TP tetap 1:1** (SL 0,5/1/1,5/2/3 ATR × hold 2/4/8/24 jam × limit 0,25/0,5; 40 varian): **GAGAL**.
  SL kecil (0,5 ATR) -0,12 s.d. -0,14R/trade; terbaik menurut IS (SL 3 ATR, hold 2 jam, limit 0,5) OOS +0,009R, rasio 0,24.
  Win rate 1:1 ±50% → biaya memakan edge.
- **Modul B 1:1** (12 varian): terbaik menurut IS (SL 1,5 ATR, limit 1 ATR, TP 1,5 ATR dari entry, hold 24 jam) OOS +0,068R,
  R/thn +21,9, tetapi DD 28,3 (rasio 0,78) vs B sekarang (TP di open) rasio 1,03. **GAGAL** (rasio lebih buruk).
- Signifikansi vs juara (OOS 2024-skrg): A 1-25 + B P_rasio 0,96 (seluruh periode 0,34); B saja 0,84; B 1:1 0,73.
  Risiko 1% OOS: juara CAGR 15% DD 23% · A 1-25 + B CAGR 22% DD 16% (±40 trade/bln) · B saja 19% DD 17% (±27 trade/bln).
- Status: I-15 (A hanya peringkat 1-25) → `uji-maju` atas persetujuan pemilik / keputusan pemilik; scalping 1:1 → `gagal` (I-17).

## 2026-10-30 · Intraday 1:1 (bukan scalping): modul A peringkat 1-25 diperkuat + modul B 1:1 (permintaan pemilik, risiko 1%)
PIT, 3 posisi / 3 order menunggu. Skrip: `eksperimen/pit_a_diperkuat_b11_2026-10-30.py`.
- **Modul A diperkuat** (56 varian, peringkat 1-25): exit RSI (hold 2 jam) vs 1:1 (SL 2/3 ATR, hold 4/8/24 jam), filter tren BTC,
  ATR ≥ 1,5/2%, dip standar vs dalam (RSI2 < 2). Terbaik di KEDUA periode: **1:1, SL 3 ATR, hold maks 4 jam, BTC tren naik,
  ATR ≥ 1,5%, dip standar, limit 0,5 ATR** → rasio A saja IS 2,69 / OOS 1,35 (juara A di 1-25: IS 2,75 / OOS 0,74). Peringkat ke-4
  menurut IS saja (terbaik IS: RSI + BTC, IS 2,91 / OOS 0,63).
- **Gabungan** (OOS 2024-skrg; avg / R/thn / DD / rasio / CAGR 1% / DD ekuitas / P>juara):
  juara A+B: +0,021 / +15,5 / 23,9 / 0,65 / 15% / 23% / - ·
  A 1-25 + B: +0,045 / +21,3 / 16,5 / 1,29 / 22% / 16% / 0,96 ·
  **A diperkuat 1:1 + B (TP open)**: +0,059 / +23,3 / 17,2 / **1,36** / **25%** / **17%** / **0,94** (±37 trade/bln) ·
  A diperkuat 1:1 + B 1:1 SL1,0 h24: +0,061 / +24,1 / 21,1 / 1,14 / 25% / 20% / 0,84 ·
  A diperkuat 1:1 + B 1:1 SL1,5 h24: +0,068 / +26,4 / 26,9 / 0,98 / 28% / 25% / 0,85 · B 1:1 hold 12 jam lebih buruk (rasio 0,56-0,68).
- Kesimpulan: 1:1 memperkuat modul A; untuk modul B, 1:1 menaikkan profit sedikit tetapi DD naik 17% → 20-25% (B sekarang RR ±0,67:1).
  Seluruh periode (IS+OOS) risiko 1%: A diperkuat + B CAGR 44% DD 17%; + B 1:1 SL1,0 CAGR 42% DD 26%. Menunggu keputusan pemilik.

## 2026-10-30 · Rasio TP:SL 0,5 / 1 / 1,5 / 2 (permintaan pemilik: win rate tinggi + R lumayan, risiko 1%)
PIT, modul A diperkuat (peringkat 1-25, BTC naik, ATR ≥ 1,5%, limit 0,5 ATR) + modul B. Skrip: `eksperimen/pit_rasio_tp_sl_2026-10-30.py`.
- Modul A saja (SL 3 ATR, hold 4 jam; OOS win / rasio): TP 0,5× 64,5% / 1,41 · 1× 58,4% / 1,35 · 1,5× 58,4% / 1,76 · **2× 58,4% / 1,96**
  (IS 3,21, terbaik di kedua periode). Dengan hold 4 jam TP ≥ 1× jarang tersentuh: TP 2× → 80% keluar karena batas waktu (+0,23R),
  TP 3,5%, SL 16%. Artinya exit nyata modul A = batas 4 jam; TP jauh hanya pengaman.
- Modul B saja (limit 1 ATR dari open; OOS win / rasio / DD): TP 0,5× SL1,5 70,8% / 1,00 / 14,8R · 1× 54,4% / 0,78 / 28,3R ·
  1,5× 46% / 0,61 / 44,6R · 2× 42% / 0,73 / 44,0R. B sekarang (TP di open = 0,67× SL) tetap terbaik; RR besar → DD melonjak.
- Gabungan OOS 2024-skrg (win / CAGR 1% / DD ekuitas / P>juara): semua 0,5: 71,2% / 23% / 17% / 0,91 · semua 1: 55,2% / 28% / 25% / 0,85 ·
  semua 1,5: 48,4% / 38% / 34% / 0,82 · semua 2: 45,3% / 46% / 33% / 0,89 ·
  **A TP 2× (SL 3 ATR, maks 4 jam) + B tetap: 63,4% / 27% / 16% / 0,96** (seluruh periode CAGR 46%, rasio OOS 1,57) ·
  A TP 1,5× + B tetap: 63,4% / 26% / 15% / 0,96 · A TP 1× + B tetap: 63,4% / 25% / 17% / 0,94 · A TP 0,5× (hold 24j) + B tetap: 65,8% / 26% / 20% / 0,96.

## 2026-10-30 · Matriks rasio TP:SL modul A × modul B (boleh berbeda; permintaan pemilik)
PIT, A diperkuat (SL 3 ATR, maks 4 jam; TP 0,5× pakai maks 24 jam) × B (SL 1,5 ATR; TP 0,5× / 0,67× sekarang / 1× / 1,5× / 2×), 20 kombinasi.
Skrip: `eksperimen/pit_matriks_rasio_2026-10-30.py`. Pola: B dengan TP ≥ 1× selalu menaikkan DD ke 24-36%; A dengan TP 1,5-2× terbaik.
OOS 2024-skrg (win / RR tercapai / exp / PF / CAGR 1% / DD / rasio / P>juara; seluruh periode CAGR / DD):
- **A 2× + B 0,5×**: 68,7% / 0,55 / +0,056R / 1,20 / 24% / **13,5%** / **1,59** / 0,96 · semua 40% / 13,5% · bulan positif 65%, bulan terburuk -7R
- A 1,5× + B 0,5×: 68,7% / 0,54 / +0,055R / 1,20 / 23% / 13,3% / 1,58 / 0,95 · semua 39% / 13,4%
- **A 2× + B 0,67× (B sekarang)**: 63,4% / 0,69 / +0,064R / 1,19 / **27%** / 15,6% / 1,53 / 0,96 · semua **46%** / 15,6% · bulan positif 71%
- A 1,5× + B 0,67×: 63,4% / 0,68 / +0,063R / 1,19 / 26% / 15,4% / 1,52 / 0,96 · semua 45% / 15,4%
- A 1× + B 0,67×: 63,4% / 0,68 / +0,060R / 1,18 / 25% / 16,7% / 1,32 / 0,94
- A 2× + B 1×: 55,2% / 0,95 / +0,072R / 1,17 / 30% / 23,8% / 1,08 / 0,88 · A 2× + B 2×: 45,3% / 1,47 / +0,109R / 1,22 / 46% / 33,3% / 1,05 / 0,89
Win/kalah beruntun maks 21/8 untuk semua kombinasi teratas. IS rasio: A2+B0,5 3,25 · A2+B0,67 3,47 (tertinggi bersama A1+B0,67).

## 2026-10-30 · Juara v3 dipasang (pilihan pemilik: strategi #2)
- Modul A: peringkat 1-25, BTC H1 naik, limit 0,5 ATR, SL 3 ATR, TP 2× SL, tutup paksa 4 jam (tanpa exit RSI). Modul B tetap.
- Verifikasi: `pit_intraday.py` mereproduksi eksperimen persis (2.944 trade; 2024-skrg 1.091 trade, +0,064R, rasio 1,57).
  Daftar tetap: 2.665 trade, +0,098R, rasio 2,98 (2024-skrg 2,34). Replay mesin bot: 2.662/2.665 identik (3 = celah data 2020-2021).
- LIVE_START intraday = 30 Okt 2026 16:00 WIB; baseline.json["intraday"] dibuat ulang dari juara v3.
- Pemilik meminta riset mingguan tetap berjalan untuk mengoptimalkan v3. Mulai sekarang keputusan intraday wajib memakai uji
  daftar koin sesuai masanya (PROSEDUR langkah 1-3).

## 2026-11-06 · Riset mingguan: I-22 (A-short cermin), I-23 [lit] (dip idiosinkratis)
Data diperbarui s.d. 6 Nov 2026 ±02:00 WIB (49 koin + BTC, 177 koin tambahan PIT; H1 + funding + 15m, tanpa kegagalan unduh).
Skrip: `eksperimen/pit_2026-11-06.py` (salinan `orders()` + replay penuh portofolio, PIT = uji utama, daftar tetap = pembanding).
Juara v3 (data baru) · PIT: 2.965 trade, +0,087R, DD 15,8R, rasio 2,45 · 2020-23 rasio 3,49 · **2024-skrg +0,060R, R/thn +23,6, rasio 1,49**
(saat dikunci 1,57) · per tahun 38/93/36/25/25/9/32. Daftar tetap: 2.689 trade, +0,096R, rasio 2,90 (2024-skrg 2,17).
- **I-22 modul A cermin SHORT saat BTC H1 turun** (ditambahkan ke juara; 11 varian PIT): dasar rasio lama 2,80 vs 3,49 (-20%),
  baru 0,75 vs 1,49 (-50%), 1/7 tahun, tanpa_top2 114 vs 160, P 0,00. Modul A-short 2024-skrg 111 trade **-16,6R** (-0,15R/trade);
  hanya 2022 terbantu (+45 vs +36). Tetangga (tanpa funding, RSI 90/65 & 97/75, limit 0,25/0,75, hold 3/6 j, SL 2 ATR, TP 1×,
  peringkat 1-50) semua lebih buruk (rasio baru 0,41-1,12). Daftar tetap: rasio baru 1,01 vs 2,17. **GAGAL**: lonjakan di tren turun
  tidak berbalik dalam 4 jam seperti dip di tren naik (asimetri long/short), dan order short memakan slot modul B.
- **I-23 [lit] modul A hanya dip idiosinkratis** (lewati jika RSI2 BTC 15m < 5/10/20/30/50): rasio lama -19% s.d. -55%,
  baru -23% s.d. -36%, P 0,07-0,32; daftar tetap juga gagal (rasio lama -37% s.d. -55%). **GAGAL**. Di PIT 2024-skrg edge modul A
  justru terkumpul saat BTC ikut turun (sisa sinyal dengan RSI2 BTC ≥ 50 hanya 54 trade +1,3R), tetapi di daftar tetap polanya
  terbalik → tidak konsisten, tidak dijadikan ide baru. Sumber: Da, Liu & Schaumburg (2014), "A Closer Look at the Short-Term
  Return Reversal", Management Science 60(3).
- Data terkunci tidak dipakai (tidak ada ide lolos tahap 1-2). Total ide intraday bernomor yang sudah diuji: 14 (I-01 s.d. I-23,
  di luar ±15 jalur fondasi 27 Okt). Kandidat penantang: tidak ada; juara v3 tetap.

## 2026-11-06 (sore) · TAHAP 0 "untung di semua tahun" + PROGRAM UTAMA OPTIMASI putaran 1 (permintaan pemilik)
Data diunduh ulang s.d. 6 Nov 2026 ±15:00 WIB (49 koin + 177 koin PIT; H1 + funding + 15m, tanpa kegagalan).
Skrip: `eksperimen/tahap0_semua_tahun_2026-11-06.py` (tabel per tahun, 4 varian), `celah_2026-11-06.py` (kondisi pasar),
`opt1_ukuran_posisi_2026-11-06.py` + `opt1b_tetangga_dispersi_2026-11-06.py` (jalur ukuran posisi).
- **Tahap 0, PIT biaya juara: LULUS tipis.** 2.968 trade, +259,5R, PF 1,28, DD 15,8R, fill 62%. Per tahun (R / tanpa 2% terbaik per tahun):
  2020 +38,0/+24,0 · 2021 +92,6/+62,7 · 2022 +35,6/+31,2 · 2023 +24,9/+18,1 · 2024 +25,3/+10,6 · **2025 +9,4/+1,6** · 2026 +33,7/+29,3.
  12 bulan bergulir terendah +5,5R (0 dari 70 jendela minus). Per koin 71/119 positif; tanpa koin terbaik tiap tahun tetap positif (2025 +6R).
  Daftar tetap: semua tahun positif, 2025 +18,0R (tanpa 2% +10,5).
- **Uji stres eksekusi** (taker 0,12%, limit/TP harus tembus 0,05%): PIT +155R (-40%), **2025 -6,5R**, tanpa 2% terbaik 2024 -6,3 & 2025 -13,7;
  daftar tetap 2025 +3,8 (tanpa 2% -3,6). Kesimpulan: edge 2024-2025 (±0,03-0,05R/trade) lebih kecil dari ketidakpastian eksekusi.
- **Celah:** B-long 2024 +5,7R / 2025 -2,8R (2025: peringkat 1-10 -9,1R, BTC naik > 10%/30 hari -10,0R, Mei 2025 -10,5R);
  B-short 2022 -6,1R; sesi isi 15-20 WIB +13,5R/442 (stres -12,1R); dispersi rendah avg +0,053R vs tinggi +0,129R; akhir pekan +0,137R vs hari kerja +0,070R.
- Program ditetapkan **OPTIMASI** (aturan pemilik: lulus → optimasi), dengan usulan pagar stres (lihat PROSEDUR PROGRAM UTAMA).
- **Putaran 1 · ukuran posisi** (bobot pasca-trade, trade sama; rata-rata bobot 2020-23 = 1):
  - I-08 risiko per modul (60 kombinasi): terbaik 2020-23 A 1,5 / B-long 0,75 / B-short 0,5 rasio 4,28 (+23%) / 2,06 (+36%), P 0,91, tetapi
    2025 tanpa 2% terbaik -5R; 6 teratas semuanya ≤ 0 di 2025 tanpa 2% → **GAGAL** (syarat semua tahun).
  - I-24 [lit] volatility-managed (Moreira & Muir 2017): rasio lama +10..+27%, baru -16..+6%, P ≤ 0,39 → **GAGAL**
    (sesuai kritik Cederburg dkk. 2020: tidak stabil di luar sampel).
  - **I-25 [lit] bobot dispersi** (std return 24 jam 25 koin teratas ÷ median 365 hari, batas [0,5; 2]): rasio 3,49 → **4,44** (+27%) lama,
    1,51 → **1,89** (+25%) baru, P 0,95, DD 15,8 → 17,7R (+12%), DD ekuitas 15,6 → 17,5%, CAGR 1% 45,7 → 54,6% (2024+ 25,6 → 34,7%).
    Per tahun +48/+114/+22/+27/+34/+13/+41 (2022 turun dari +36), tanpa 2% semua +, stres terburuk -6,5 → 0,0R; daftar tetap rasio baru 2,20 → 3,01.
    Tetangga: k 0,5/1/1,5 × batas 1,5/2 → 5/6 lolos; jendela 12/48 jam, median 180/730 hari, 48j-top50 lolos; top 10 koin & 12j-top10 gagal,
    top 50 batas (P 0,90). Risiko terbuka bersamaan maks 4,4% (juara 3%). → **UJI-MAJU** sejak 6 Nov 2026. Data terkunci intraday (PIT) sudah
    menjadi uji utama sejak v3, jadi tidak ada data baru tersisa selain uji maju.
- Total ide intraday bernomor yang sudah diuji: 17. Juara v3 tidak berubah.

## 2026-11-11 · UPDATE pemilik dari riset XAU: siklus Jumat, pembagian data, arah, kurikulum skill + evaluasi lengkap
Data diperbarui s.d. 11 Nov 2026 ±18:00 WIB (49 koin + 177 koin PIT) + data baru 2017-08 s.d. 2019-12 (150 koin, `eksperimen/unduh_2018.py`).
Hasil riset crypto swing 11 Nov belum ada di `riset/crypto/log.md` saat dikerjakan (entri terakhir 6 Nov) → tidak ada yang dipakai.
- **Evaluasi lengkap juara v3** (`eksperimen/evaluasi_2026-11-11.py`, PIT biaya juara): 2.972 trade, 8,5/mg, +259,4R, +0,087R/trade,
  win 63,3%, RR 0,74, PF 1,28, DD 15,8R, beruntun 21/9, CAGR 1% 45,5%, DD ekuitas 15,6%. 2020-23 +0,103R/tr rasio 3,50 ·
  2024-skrg +0,061R/tr rasio 1,51. Per tahun +38/+93/+36/+25/+25/+9/+34 (tanpa 2% terbaik terendah 2025 +1,6). A-long +0,124 ·
  B-long +0,080 · B-short +0,054R/tr. Jam isi terbaik 04-07 & 21-22 WIB (sedikit trade), lemah 15 & 17 WIB (-2,2/-10,3R).
  DD terdalam 15,8R (10 Mar → 18 Sep 2024, pulih 3 Okt 2024: 207 hari); 13,6R 2025 (8 Apr → 16 Jun, pulih 27 Okt: 202 hari).
  Biaya: kotor +322,7R, fee+slip -55,8R (-0,019R/trade = 17% edge kotor; 2025 42%), funding -7,5R (-0,0025R/trade, 2%).
  Peluang tahun minus 2020-26: normal dari R tahunan 6,6% (rata 39,5, sd 26,3) · iid per trade 0,8% · bootstrap bulan 2,2%;
  era 2024+ ±5%. Daftar tetap: semua tahun +, 2025 +18,0R, DD 13,3R.
- **VONIS APA ADANYA Mar 2018 - Feb 2020** (data belum pernah dilihat, `eksperimen/vonis_2018_2026-11-11.py`; funding & B-short tidak
  ada sebelum Sep 2019): PIT 575 trade, +12,7R, +0,022R/trade, PF 1,07, DD 16,9R · **2018 +12,8 · 2019 -5,6 · Jan-Feb 2020 +5,5** ·
  stres: 2019 -17,2R, total -3,7R · daftar tetap 374 trade +14,1R (2019 +5,8, Jan-Feb 2020 -1,5). 2019: A-long -2,4, B-long -3,3R,
  Juni -5,5R, rugi XRP/LTC/XLM; 12 bulan bergulir terendah -11,3R. R tahunan 2018-2026 rata +31, sd 28 → peluang tahun minus ±13%/thn.
  Periode 2018-Feb 2020 kini terpakai sekali untuk vonis; selanjutnya hanya konfirmasi ide yang sudah lolos walk-forward.
- **Konfirmasi I-25** (sekali): GAGAL — 2018 +9,2 vs +12,8, 2019 -10,3 vs -5,6, total +4,1 vs +12,7R, DD 25,7 vs 17,9R. Uji maju dihentikan.
- **Arah** (aturan pemilik): belum semua tahun untung (2019 di data konfirmasi) → **NAIKKAN EDGE PER TRADE / turunkan variansi**
  (usulan; PROSEDUR ARAH UTAMA). Program OPTIMASI 6 Nov menjadi daftar ide dengan ukuran sukses R/trade & variansi.
- **Siklus Jumat** dipasang di PROSEDUR + `riset/intraday/sebab_sl.py` + `riset/intraday/bayangan.py`. Minggu ini (7 hari): 7 trade
  live tutup, +1,68R, 1 SL = RENDER B-short 9 Nov (CELAH; B-short, BTC searah, ATR rel tinggi; historis kondisi sama SL 32% dari 145 =
  porsi modul → normal). 14 hari: + PEPE A-long 30 Okt (LONJAKAN 3,5 ATR, BTC ikut). Kesetaraan sejak v3: live 9 trade +2,98R vs
  replay 9 +2,48R; 1 beda = HYPE B-short 6 Nov live (-0,53R WAKTU) vs replay ADA (-1,04R SL): replay melewati HYPE karena data 15m
  < 5.000 candle (listing spot 24 Sep 2026) → keterbatasan replay, bukan bug bot (hilang sendiri ±16 Nov).
- **Putaran riset (pustaka + KOMBINASI, walk-forward 2 tahun)** `eksperimen/kombinasi_2026-11-11.py`: 16 komponen H1 × 1-4 sepakat ×
  4 lingkup = 10.064 kombinasi (filter pasca-trade). Gabungan uji 2022-26: R/trade +0,093 vs +0,073 tetapi R 95 vs 129; uji pembanding
  20 teratas 0%/60%/40% vs semua 81%/8%/60% → **gagal (I-29)**. Temuan pustaka: B-long + Alligator H1 searah +0,118R vs -0,018R
  (6/7 tahun) → **I-28** antri (replay penuh). D1 SMA100 searah justru lebih buruk (1/7 tahun) untuk B-long & B-short.
- **KURIKULUM SKILL intraday · SNR** (`eksperimen/skill_snr_2026-11-11.py`; 25 koin bot, H1, level H4/D1, 2020-22 & 2023-26):
  Tahap 0 definisi 4 jenis selesai. Tahap 1 PAHAM (pantul vs level acak bergeser 0,5-2 ATR D1, bootstrap bulan):
  PERIODE (high/low hari & minggu) pantul 33,5-35,7% vs acak 36,1-38,3% (lift -1,7 s.d. -3,8 poin; tembus lebih sering) P(beda) ≥ 0,99
  di 4 sel → **LULUS TAHAP 1 (efek: level lebih sering DITEMBUS)**; SWING-D1 lift -0,8 s.d. -2,2 (P ≥ 0,95 di 4 sel) → lulus, efek sama;
  SWING-H4 -0,4 poin (nyata tetapi sangat kecil); BULAT & SD tidak konsisten → belum. Lanjut: tahap 1b (lanjutan setelah tembus) &
  tahap 2 (I-30). Status juga perlu dicatat di tabel `riset/KURIKULUM_SKILL.md` (berkas di luar riset/intraday; perlu disalin manual).
- Total ide intraday bernomor diuji: 18 (+ I-29; I-25 kini gagal). Juara v3 & bot tidak diubah.

## 2026-11-13 · riset mingguan (siklus Jumat)
Data diunduh ulang s.d. 13 Nov 2026 ±01:40 WIB (49 koin + 177 koin PIT; H1 + funding + 15m, tanpa kegagalan). Laporan:
`riset/laporan/intraday/riset-2026-11-13.md`; keluaran mentah `eksperimen/hasil_2026-11-13.log`.
- **Juara v3 PIT**: 2.973 trade, +0,0875R/trade, DD 15,8R; 2020-23 rasio 3,49 · 2024-skrg 1,52; per tahun +38/+93/+36/+25/+25/+9/+34.
  Daftar tetap 2.697 trade, rasio 2,91 (2024-skrg 2,20).
- **Kesehatan**: live sejak v3 10 trade +3,64R vs replay 10 +3,13R; beda tetap HYPE 6 Nov (koin baru listing, keterbatasan replay).
  7 hari: 8 trade +2,33R, 1 SL (RENDER B-short 9 Nov, CELAH, porsi kondisi sama 32% = normal). Tidak ada CELAH berulang.
  Bayangan W44 +0,65 · W45 +2,06 (replay +1,56) · W46 +0,92 (+0,93). Semua trade live B-short.
- **I-28** (B-long + Alligator H1 searah), walk-forward 2 tahun, replay penuh PIT (`eksperimen/wf_b_filter_2026-11-13.py`), 5 varian:
  terpilih LS-bukanlawan (≤2021, ≤2023), L-bukanlawan (≤2025). Uji 2022-26 R +126,2 vs +129,4, R/tr +0,075 vs +0,074, DD 13,3 vs 15,8,
  per tahun +29,9/+28,8/+29,2/+14,0/+24,3 vs +35,6/+24,9/+25,3/+9,4/+34,2; P_rasio 0,49 → **GAGAL**.
- **I-33** [lit] (baru; momentum BTC 24 jam untuk modul B, x 0-5%): walk-forward memilih off di ketiga jendela → **GAGAL**.
  x=0% menurunkan R/trade (+0,080) dan B-short (+0,027R). Sumber: Wen dkk. (2022) NAJEF 62:101733; Gao dkk. (2018) JFE 129(2).
- **Skill SNR tahap 1b** (`eksperimen/skill_snr_1b_2026-11-13.py`): PERIODE tembusan lanjut +1 ATR lebih sering dari acak
  (2020-22 +3,4/+2,9 poin, 2023-26 +2,8/+1,1, P 1,00/1,00/1,00/0,96) → **LULUS TAHAP 1b**; drift 12 jam tidak konsisten (tembus atas
  lebih lemah dari acak, P 0,10). SWING-D1 3/4 sel (belum). Langkah berikut: tahap 2 = I-30 (filter risiko order limit di level PERIODE).
  Status perlu dicatat juga di tabel `riset/KURIKULUM_SKILL.md` (di luar riset/intraday; salin manual).
- Data konfirmasi 2018-Feb 2020 tidak dipakai (tidak ada ide yang lolos walk-forward). Total ide bernomor diuji: 20. Juara v3 & bot tidak diubah.

## 2026-11-20 · riset mingguan (siklus Jumat)
Data diunduh ulang s.d. 20 Nov 2026 ±01:45 WIB (50 koin + 177 koin PIT; H1 + funding + 15m, tanpa kegagalan). Laporan:
`riset/laporan/intraday/riset-2026-11-20.md`; keluaran mentah `eksperimen/hasil_2026-11-20.log`.
- **Juara v3 PIT**: 2.978 trade, +0,0870R/trade, DD 15,8R; 2020-23 rasio 3,49 · 2024-skrg 1,49; per tahun +38/+93/+36/+25/+25/+9/+33.
  Daftar tetap 2.702 trade, rasio 2,89 (2024-skrg 2,16).
- **Kesehatan**: live sejak v3 14 trade +3,27R vs replay 15 +2,13R. Beda baru ASTER B-short 16 Nov (hanya replay, -0,65R): riwayat
  `intraday_state.json` menunjukkan live mengirim SOL/HYPE/TAO (batas 3 order menunggu), replay tidak memuat HYPE → ASTER masuk.
  Koreksi catatan 11/13 Nov: yang membatasi HYPE adalah data **H1 (1.352 < 1.400 candle)**, bukan 15m → beda hilang ±22 Nov.
  Keterbatasan replay, bukan bug. 7 hari: 4 trade -0,37R, 1 SL ETH B-short 15 Nov = LONJAKAN (2,8 ATR, pasar). CELAH berulang
  B-short/searah/ATR tinggi 2/6 (33%) vs historis 32% = normal. Bayangan W47 live -0,63 (1) vs replay -1,27 (2).
- **I-30** (skill SNR tahap 2; `eksperimen/wf_snr_akhirpekan_2026-11-20.py`), 15 varian lewat/antara/dekat × A/B/AB, walk-forward
  replay penuh PIT: terpilih antara-B → dekat0.25-B → dekat0.5-B. Uji 2022-26 R +133,0 vs +128,4, R/tr +0,079 vs +0,073, DD 14,2 vs
  15,8, per tahun +32,2/+22,4/+32,7/+24,1/+21,6 vs +35,6/+24,9/+25,3/+9,4/+33,2; P_rasio 0,68 → **GAGAL**. Filter di modul A selalu
  merusak; "antara" (SL di balik level) merusak 2024+. Pasca-hoc: dekat0.25-B & dekat0.5-B tetap P_rasio 0,91, lewat-B 0,76 (DD 11,7)
  → dicatat **I-35 perlu-data** (dinilai hanya di data baru sejak 20 Nov, tanpa status uji-maju).
- **I-34** [lit] (baru; hari dalam seminggu/akhir pekan, 6 varian): walk-forward B-tanpaMin → off → off; uji 2022-26 R +117,1 vs +128,4,
  P_rasio 0,14 → **GAGAL**. Akhir pekan justru menguntungkan (tanpa B Sabtu B-short 0R). Sumber: Caporale & Plastun (2019) FRL 31:258-269;
  Aharon & Qadan (2019) FRL 31:415-424.
- **Skill SNR tahap 2**: belum lulus. Status perlu dicatat juga di `riset/KURIKULUM_SKILL.md` (di luar riset/intraday; salin manual).
- Data konfirmasi 2018-Feb 2020 tidak dipakai. Total ide bernomor diuji: 22. Juara v3 & bot tidak diubah. Jumat depan = review bulanan.

## 2026-11-21 · riset (PERCEPATAN E, sesi Sabtu)
Data diunduh ulang s.d. 21 Nov 2026 ±04:15 WIB (50 koin bot + koin PIT, 226 koin dimuat; tanpa kegagalan). Laporan:
`riset/laporan/intraday/riset-2026-11-21.md`; keluaran mentah `eksperimen/hasil_2026-11-21.log`. Mode: riset biasa (sesi berikutnya
Rabu 25 Nov masih November; review bulanan = Sabtu 28 Nov).
- **Rutinitas** dibaca dari `riset/harian/intraday.md` (20 Nov, semua OK, < 36 jam): 7 hari 4 trade -0,37R, 1 SL LONJAKAN (ETH 15 Nov,
  pasar); CELAH berulang B-short/searah/ATR tinggi 33% vs historis 32% = normal; kesetaraan beda HYPE/ASTER = keterbatasan replay.
- **Juara v3 PIT**: 2.978 trade, +0,0870R/trade, DD 15,8R; per tahun +38/+93/+36/+25/+25/+9/+33 (sama dengan 20 Nov).
- **bayangan.py**: ditambah kandidat I-35 (I35a dekat0.25-B, I35b dekat0.5-B; sejak 20 Nov) dan I-36 (I36 SWING-D1 dekat0.5-B; sejak
  21 Nov), replay penuh daftar bot. Cek: tanpa filter = replay juara identik (2.702 trade, +258,05R).
- **Saringan ≤2021 (10 varian, `eksperimen/saringan_2026-11-21.py`)**, rasio R/DD sistem (juara 5,00): SW-dekat0.5-B 6,38 ·
  SW-dekat0.25-B 5,81 · SW-lewat-B 4,51 · I-06 3,87 · I-04 3,86 · T-minggu-1.5 0,36 · T-minggu-1.0 0,12 · T-hari-1.0/1.5 & T-swing -0,52.
  Ke uji penuh: SNR-SWING + TEMBUS (sumber edge baru wajib).
- **I-36** (skill SNR tahap 2 putaran 2, SWING-D1 filter B): walk-forward dekat0.25-B → dekat0.25-B → dekat0.5-B; uji 2022-26 R +137,7
  vs +128,4, R/tr +0,080 vs +0,073, DD 15,9 vs 15,8, per tahun +34,8/+27,1/+29,4/+11,7/+34,8 vs +35,6/+24,9/+25,3/+9,4/+33,2;
  P_R 0,79 · P_rasio 0,825 → **kandidat** (bayangan). Pasca-hoc tetap dekat0.5-B P_rasio 0,92 (tidak dipakai untuk keputusan).
- **I-37** (SUMBER EDGE BARU, modul TEMBUS stop OCO di level PERIODE/SWING-D1, slot sendiri): walk-forward memilih off di ketiga
  jendela; modul sendiri -0,35..-0,51R/trade tiap tahun 2020-26 → **GAGAL**. Pelajaran: lift tembus relatif ≠ edge absolut.
- **I-04** (rem harian 2 SL) & **I-06** (B-short tanpa funding) → **disaring** (lebih buruk dari juara di periode pilih).
- Ide baru antri: I-38 (fade tembusan, cermin I-37), I-39 (filter level hanya B-long).
- Total ide bernomor diuji: 26 (+ 10 varian saringan hari ini). Juara v3 & bot tidak diubah.

## 2026-11-25 · riset (PERCEPATAN E + MILESTONE F, sesi Rabu)
Data diunduh ulang s.d. 25 Nov 2026 ±04:00 WIB (koin bot + 177 koin PIT, 227 koin dimuat; tanpa kegagalan). Laporan:
`riset/laporan/intraday/riset-2026-11-25.md`; keluaran mentah `eksperimen/hasil_2026-11-25.log`. Mode: riset biasa (Sabtu 28 Nov
masih November = review bulanan).
- **Rutinitas** dibaca dari `riset/harian/intraday.md` (24 Nov 10:04 WIB, < 36 jam, semua OK): 7 hari 3 trade +1,95R, 0 SL;
  kesetaraan sejak v3 live 17 trade +5,22R vs replay 17 +5,24R, beda 0. Bayangan: kandidat I-35/I-36 = juara (3 trade +1,95R).
- **Saringan massal** (`massal/terbaru.md` 24 Nov, 173 varian): 0 penantang. Teratas IM001 monitorPF koin 90 h (IS rasio 4,56 vs 3,72,
  OOS sama dengan juara).
- **Juara v3 PIT**: 2.980 trade, +0,0880R/trade, DD 15,8R, kalah beruntun 9; per tahun +38,0/+92,6/+35,6/+24,9/+25,3/+9,4/+36,3.
- **Saringan ≤2021 (10 varian, `eksperimen/sesi_2026-11-25.py`)**, rasio R/DD (juara 5,00): L-PS-0.5 8,81 · M-bot-365 7,18 ·
  L-PS-0.25 7,03 · L-SW-0.5 6,72 · M-modul-365 5,41 · M-koin-90 5,02 · F-minggu 0,03 · F-hari-cermin -0,23 · F-hari-semua -0,32 ·
  F-hari-0.5 -0,42. Ke uji penuh: ketiga keluarga (skill sesi 3/3, sumber edge baru, celah T2).
- **I-39** (skill SNR definisi terakhir, filter level B-long saja): WF L-PS-0.25 → L-SW-0.5 → L-PS-0.25; uji 2022-26 R +132,2 vs +131,5,
  R/tr +0,077 vs +0,074, DD 17,9 vs 15,8; per tahun +32,9/+27,3/+26,9/+15,1/+30,1 vs +35,6/+24,9/+25,3/+9,4/+36,3; P_R 0,53 ·
  P_rasio 0,671, jendela 1 & 3 lebih buruk → **GAGAL**.
- **I-38** (SUMBER EDGE BARU, fade tembusan, slot sendiri): WF off di ketiga jendela; modul F -0,15..-0,42R/trade, minus tiap tahun,
  korelasi bulanan vs juara +0,02..+0,07 → **GAGAL**. Tembus (I-37) dan fade sama-sama rugi = whipsaw di level.
- **SKILL 1 SNR DITUTUP** (3 sesi tahap 2 + definisi terakhir gagal): 📕 DIPELAJARI. Skill aktif berikutnya: 2 STRUKTUR PASAR, tahap 0
  ditulis di PROSEDUR (BOS/CHoCH H1, fraktal n=3); tahap 1 = I-41.
- **I-40 MILESTONE T2** (monitor PF, bobot 0,5, pasca-trade = tepat): bot-365 aktif hanya 2020 (awal data, 158 trade, R 38,0 → 34,6,
  DD ≤2021 14,4 → 9,8), tidak pernah aktif 2021-26 → WF identik juara (P_rasio 0,50); per modul merusak (P 0,04); per koin 90 h ±tidak
  pernah aktif. → T2 bot-365 = pengaman netral, usulan pasang ke pemilik (perubahan bot, persetujuan). Konfirmasi 2018-19 belum.
- Keluarga massal baru IM006 (monitor per modul 5×3×3 = 45 varian) dititipkan di `riset/intraday/massal_usulan.py` (sesi tidak boleh
  menulis `riset/massal/`). Total ide bernomor diuji: 29 (+ 10 varian hari ini). Juara v3 & bot tidak diubah.

## 2026-11-28 · REVIEW BULANAN (ATURAN_BERSAMA E/F/G/H, sesi Sabtu)
Data diunduh ulang s.d. 28 Nov 2026 ±04:00 WIB (koin bot + 177 koin PIT, 227 koin dimuat) + data konfirmasi 2018 (150 koin). Laporan:
`riset/laporan/intraday/riset-2026-11-28.md`; keluaran mentah `eksperimen/hasil_2026-11-28.log`. Mode: review bulanan (Rabu 2 Des = bulan baru).
- **Kinerja live (H)** dari `riset/harian/intraday.md` (27 Nov 07:49 WIB, < 36 jam, semua OK): W48 3 trade +1,94R, W47 2 trade +0,02R, sejak v3
  18 trade +5,86R (ekspektasi +1,6R ± 3,2R) — semua B-short (rezim BTC turun; A & B-long 0 trade). 0 SL 7 hari. Tidak ada pemicu aksi.
- **DATA live ≠ replay (I-45)**: satu-satunya trade hanya-replay (ATOM B-short 26 Nov +0,65R) dijelaskan: jendela funding 72 jam live [t-72j, t]
  (73 nilai HL) vs replay (t-72j, t] (72 nilai); ATOM +7,6e-7 vs -1,2e-7. Usulan teknis ke pemilik (blocker B5).
- **Review bulanan**: juara PIT 2.982 trade +0,088R/tr DD 15,8R; per tahun +38,0/+92,6/+35,6/+24,9/+25,3/+9,4/+37,6; A +0,124 · B-long +0,080 ·
  B-short +0,061R/tr; keluar TP 1.438 / SL 824 / WAKTU 720. 6 bulan terakhir +0,106R/tr (2024+ +0,064) → tidak PERINGATAN (Okt -2,4R, Nov +5,9R).
  Live v3 vs backtest: 20/20 trade B identik. Gabungan swing+intraday DD 23,6% (< 30%). Bias koin selamat: daftar tetap +0,097 vs PIT +0,088R/tr.
- **Konfirmasi T2 di 2018-Feb 2020** (`eksperimen/konfirmasi_t2_2018_2026-11-28.py`): monitor live aktif akhir 2019-2020 (terlambat). Standar:
  2019 -5,6 → -7,9R, 2020 47,4 → 44,1R, DD 2018-26 18,0 → 20,1R (lebih buruk). Stres: 2019 -17,2 → -12,5R, DD 33,7 → 23,1R, tetapi 2024 12,8 → 4,5R.
  Kesimpulan: monitor = ASURANSI untuk skenario eksekusi buruk, bukan penambah edge; tetap terpasang (sudah disetujui), I-46 (pemulihan cepat) antri.
- **Skill 2 STRUKTUR tahap 1 (I-41) putaran 1/3: belum lulus**; tahap 2 filter (S-B/S-AB/C24) WF P_rasio 0,17 → gagal. 
- **Skill 1 SNR dibuka lagi** (KURIKULUM T10 26 Nov: tidak ditutup sebelum 31 Des; penutupan 25 Nov dikoreksi). Cara pakai baru I-43 (bobot
  risiko 0,5 dekat level PERIODE): WF P_rasio 0,33; pasca-hoc W-0.25 0,93 (tidak dipakai keputusan).
- **Edge baru I-44 lead-lag BTC → altcoin**: -0,13..-0,15R/trade → gagal.
- **Saringan massal** (terbaru.md 27 Nov): 0 varian baru, 0 penantang. Keluarga baru di `massal/keluarga_usulan.py`: IM007 struktur bobot (45),
  IM008 SNR bobot (64) — diuji malam ini. Penyebab SL backtest terbesar (B-long) → mitigasi_sl `diuji`.
- Tidak ada kandidat baru → bayangan.py tidak diubah. Total ide bernomor diuji: 32 (+ 9 varian hari ini). Juara v3 & bot tidak diubah.

## 2026-12-02 · RISET BIASA (Rabu; ATURAN_BERSAMA E/F/G/H/I/J, KURIKULUM T10)
Data diunduh ulang s.d. 2 Des 2026 ±04:00 WIB (227 koin PIT) + **tambalan celah November** (`eksperimen/isi_celah_bulan.py`). Laporan:
`riset/laporan/intraday/riset-2026-12-02.md`; keluaran mentah `eksperimen/hasil_2026-12-02.log`. Mode: riset biasa (Sabtu 5 Des masih Desember).
- **Alarm**: tidak ada. Keputusan owner belum diproses: 0.
- **DATA (I-50, temuan utama)**: harian 1 Des "replay 1 trade vs live 18" BUKAN bug bot: arsip bulanan Binance Nov 2026 belum terbit (404) → unduh_crypto &
  unduh_intraday kehilangan seluruh November (celah 31 Okt 23:00 - 1 Des 00:00 UTC). Dibuktikan dengan unduhan baru; setelah ditambal dari API:
  live 18/18 identik, 3 hanya-replay (ATOM = I-45 sudah diperbaiki 29 Nov; SKY 17 Nov −1,03R & MORPHO 24 Nov +0,65R, belum terjelaskan). unduh_pit juga
  gagal di awal bulan (snapshot CMC bulan berjalan). Pengawas tidak memberi alarm. Usulan perbaikan file bersama → blocker B7.
- **Kinerja (H)**: W49 0 trade, W48 3 trade +1,94R, sejak v3 18 trade +5,86R (semua B-short). 0 SL 7 hari → tidak ada pemicu aksi.
- **Skill SNR tahap 2 (T10) I-47**: dataran massal IM009 diuji replay penuh PIT WF: filter P_rasio 0,089, bobot 0,383 → belum lulus. Pasca-hoc bobot
  w0.5 x0.75-1.0 hari/dua B P 0,91-0,94 (10/36 varian, tidak dipakai keputusan).
- **Tindak lanjut (ATURAN J) = sumber edge baru**: I-48 revenge 'balik' −0,15..−0,27R/tr (gagal), 'lanjut' +0,03..+0,05R/tr tetapi WF P_rasio 0,201,
  DD 22,5 vs 15,8R → gagal; I-49 susulan −0,06..−0,08R/tr → gagal. Keluarga massal baru IM010 (revenge/susulan ACAK 150/putaran) di keluarga_usulan.py.
- Penantang massal 'IM009 ACAK snr dua B1 x1 w0' (P_semua 0,889 pasca-trade, daftar bot) tidak bertahan di replay PIT → bukan kandidat.
- Tidak ada kandidat baru → bayangan.py tidak diubah. Total ide bernomor diuji: 35 (+ 81 varian hari ini). Juara v3 & bot tidak diubah.

## 3 Des 2026 (Kamis) · sesi dorong bersama pemilik — T8 revenge (ATURAN J)
- Prioritas Des (pemilik): intraday dulu karena tinggal T8 + T10. Data unduh baru PIT 226 koin (Nov masih celah, B7).
- `eksperimen/sesi_2026-12-03.py`: 162 varian revenge 'lanjut' (balik sudah gagal 2 Des), seleksi WF dengan RASIO (bukan R/thn seperti 2 Des, yang memilih varian ber-DD besar). Hipotesis & gerbang dikunci di docstring sebelum hasil.
- Temuan: SL modul A (pullback dalam rezim naik) diikuti lanjutan naik yang bisa diambil: modul revenge A positif 27/27 varian. Revenge setelah SL B (limit harian) tipis dan tidak stabil di WF (2022, 2025, 2026 minus).
- I-51 (WF keluarga A, pilihan sama 3 jendela: sl1 tp1 h8): P_rasio 0,669, stres 0,642; R/thn 26,8 vs 25,9, DD 15,2 vs 15,8R. Revenge sendiri di tahun uji +1,0/+0,8/+3,7/−0,1/−1,1R. Belum lulus gerbang biasa 0,90 → kandidat, masuk bayangan (menggantikan kolom I-25 yang gagal).
- Cek daftar koin bot (bukan PIT): 81 trade +0,166R/tr, tahun 2022 −0,1R dan 2026 −1,0R → konsisten.
- Blocker B8 ke pemilik: gerbang netral untuk komponen wajib ATURAN J. Bila disetujui, I-51 = revenge intraday → T8 lolos.
- Pemilik MENOLAK gerbang netral (B8 dibatalkan): target & gerbang tidak dilonggarkan. Gerbang LIVE tetap P_rasio ≥ 0,90 + uji maju.
- Bagian B `eksperimen/sesi_2026-12-03b.py` (hipotesis dikunci): H4 bobot revenge A 1,5-2× → WF P 0,589 (stres 0,63), 2026 −2,2R; H5 susulan A: positif 9/27, WF memilih off tiap jendela → gagal; H6 revenge+susulan A: P 0,647, DD 20,2R → gagal. Total hari ini 9 keluarga, 351 varian.
- Kesimpulan jujur: revenge A = edge nyata tapi kecil; P ≥ 0,90 belum bisa dibuktikan dengan data 2020-26. Tidak dicari terus sampai "kebetulan lolos" (ATURAN G/bias seleksi).
- Milestone (MILESTONE_2026: versi lolos T1-T10 di backtest+WF DAN di bayangan): versi juara + I-51 lolos T1-T9 (semua periode PF 1,28, WR 63%, DD 15,2R, runtun 9, 0 tahun minus; WF 2022-26 rasio 8,67 vs 8,05). I-51 tetap BAYANGAN; dipasang live hanya bila uji maju + P_rasio ≥ 0,90.
- **Skill SNR tahap 2 putaran 3 (T10)** `eksperimen/skill_snr_t2c_2026-12-03.py`: SNR sebagai TP/SL (definisi baru, hipotesis dikunci). 45 varian PIT WF: CAP 0,432 · EXT 0,416 · SLLV 0,454 · gabungan 0,443 → BELUM LULUS (gerbang 0,90 tidak dilonggarkan). Pelajaran: TP sebelum SWING-D1/level lawan di modul B memangkas DD secara konsisten (dataran), efeknya terlalu kecil untuk dibuktikan di WF. Gagal 3 putaran → wajib definisi baru (KURIKULUM butir 4), skill tidak ditutup.

## 3 Des 2026 · agen riset SNR (T10) — SNR sebagai acuan keluar (lapisan manajemen keluar) · skill SNR tahap 2 putaran 4b (I-54)
Skrip `eksperimen/skill_snr_keluar_2026-12-03.py` (replay penuh PIT 226 koin seperti sesi_2026-12-03.py; hipotesis/grid/gerbang
dikunci di docstring sebelum run), keluaran `eksperimen/hasil_skill_snr_keluar_2026-12-03.log` + `.json`. Data /tmp/data (unduhan 3 Des).
- Dasar = versi milestone juara v3 + I-51 (n 3.056, PF 1,28, WR 63,1%, DD 15,2R, runtun 9 — sama dengan hasil_2026-12-03.log; juara PIT
  n 2.965 DD 15,8R identik). Lapisan dijalankan di jalur 15m antara isi & keluar asli (keluar hanya lebih awal; slot tetap = konservatif).
  Hemat memori: RSI float32/rezim int8 (angka juara identik).
- Pembanding wajib "versi sama tanpa SNR" = lapisan sama dengan pemicu fixed-R (F1 kunci +0,5R, F2 +1R, F3 parsial +0,5R, F4 +1R, F5 b0,5+p1).
  Lapisan F sendiri TIDAK memperbaiki versi milestone (WF_F vs milestone P 0,59; F1/F5 menaikkan WR 63 → 70% tetapi R −15%).
- Tetap (tanpa seleksi) vs milestone 2022-26: S PER A/B/L/AB P 0,56-0,66 (netral; DD naik 16,5-17,7R), S SW/ALL 0,11-0,54 (DD 16-21R).
- **WF** (pilih ≤2021/≤2023/≤2025, skor −tahun minus lalu rasio): WF_S memilih PER-B, PER-B, SW-A → uji 2022-26 R/thn 26,2, DD 17,1R;
  WF_F memilih p0,5, p0,5, b1,0 → R/thn 24,4, DD 15,8R. **P_rasio WF_S vs WF_F 0,522 (stres 0,655)**; vs milestone 0,638 (stres 0,52);
  vs juara v3 0,686 (stres 0,58) → **SNR BELUM LULUS tahap 2 (T10 intraday belum)**. Gerbang tidak dilonggarkan.
- Pelajaran: TP intraday sudah dekat (A 2R, B 1R) → jarang ada level di jalur sebelum TP; trailing di balik level yang ditembus memotong
  pemenang (PERIODE netral, SWING merugikan) — konsisten dengan tahap 1 (level lebih sering ditembus) dan I-53.
- Keluarga malam baru `massal/keluarga_usulan.py` **IM013_ACAK_snr_keluar** (40 varian acak/putaran, F vs A/B/L/AB × swing/dua × n × umur,
  + I-51), smoke-test OK (daftar bot, 43 dtk untuk 5 varian).
- Tidak ada kandidat baru → bayangan.py tidak diubah. Bot live tidak diubah.
- **SNR putaran 6** (`eksperimen/skill_snr_sinyal_2026-12-03.py`, sesi dorong prioritas 1): SNR sebagai sumber sinyal (ikut tembus) → modul sendiri negatif 128/128 varian, WF selalu menolak → GAGAL. Total cara pakai SNR yang gagal di intraday: 6 (pantul, filter, bobot, TP/SL, acuan keluar, sinyal tembus). Sisa ruang yang belum dicoba: SNR timeframe tinggi (H4/D1) sebagai konteks rezim (mis. jarak ke level D1 sebagai pengganti filter rezim reg) — diserahkan ke sesi rutin. Laporan jujur ke pemilik: T10 intraday berisiko tidak tercapai per 31 Des.

## 4 Des 2026 (CAPEX sore) · agen riset CAPEX — perbesar margin stres −0,03R versi milestone (juara v3 + I-51) · GAGAL
Disetujui pemilik (Jumat 4 Des). Pra-daftar ditulis SEBELUM data/hasil: `eksperimen/capex_2026-12-04_pradaftar.md`. Skrip
`eksperimen/capex_2026-12-04.py` (replay penuh PIT 227 koin seperti sesi_2026-12-03.py; saringan dipasang DI DALAM generator order →
live-konsisten: kunci per koin & slot ikut berubah, revenge I-51 dari posisi yang benar-benar diambil). Log `eksperimen/hasil_capex_2026-12-04.log`.
Data /tmp/data unduhan baru 4 Des (data.binance.vision), celah Nov ditambal `isi_celah_bulan.py` (172 file). Tahun = tahun WIB waktu keluar (konvensi audit).
- Reproduksi dasar (off-w1,0 = versi milestone): n 3.075 · WR 63,2% · PF 1,285 · 41,1%/thn · DD 15,2R/14,8% · runtun 9 · 0 tahun minus;
  stres −0,03R: PF 1,18 · 2025 **−0,6R** · DD 21,5R/**20,0%** — sama dengan AUDIT 3 Des.
- Hipotesis (biaya/R ex-ante = fee pp ÷ SL%, ambang = q × median order 2020-21 = 0,0204R): H1 saring semua modul, H2 bobot revenge w 0,5/1,0,
  H3 saring hanya B; q 1,5/2,0/2,5 → 14 varian.

| Varian | Nominal T1 T3 T4 T5 T6 T7 T8 | Stres T1 (2025) | Stres DD R / % | trade/mgg min | revenge n |
|---|---|---|---|---|---|
| milestone off-w1,0 | ✅✅✅✅✅✅✅ | ❌ −0,6 | 21,5 / 20,0 ❌ | 5,9 | 91 |
| off-w0,5 | ✅ semua | ❌ −0,5 | 21,4 / 20,2 ❌ | 5,9 | 91 |
| H1 q1,5 (w1/w0,5) | T8 ❌ | ✅ +8,8 | 17,4 / 16,7-17,2 ✅ | **4,6 ❌** | 19 |
| H3 q1,5 (w1/w0,5) | T8 ❌ | ✅ +8,7 | 17,0-17,7 / 16,9-17,5 ✅ | **4,6 ❌** | 91 |
| H1 q2,0 | T1 ❌ (2025 −6,9..−7,4) T6 ❌ 22R | ❌ −16,3 | 29-30 / 26,5 ❌ | 5,6 | 53 |
| H3 q2,0 | T1 ❌ (2025 −7,9) T6 ❌ 23R | ❌ −17,4 | 30 / 27,3 ❌ | 5,6 | 92 |
| H1 q2,5 | ✅ semua | ✅ +0,0/+0,5 (tipis) | 21,4-21,5 / 20,0-20,1 ❌ | 5,8 | 80 |
| H3 q2,5 | identik milestone (tidak ada order B di atas 2,5×) | ❌ | ❌ | 5,9 | 91 |
T3/T4/T5/T7 lolos di semua varian nominal & stres (PF stres ≥ 1,18, WR ≥ 62%, runtun ≤ 10).
- **WF** (skor = tahun minus stres, lalu rasio stres): ≤2021 & ≤2023 memilih **milestone (off-w1,0)**; ≤2025 memilih q1,5 (H3 di SEMUA, H1 di H1+H2).
  Uji 2022-26: P_rasio **0,177** (stres 0,21) SEMUA · 0,181 (stres 0,221) H1+H2 · 0,177 (0,21) H3+H2; uji 2026 +22,3R vs milestone +36,1R; stres 2025 tetap −0,6R.
- **Vonis: GAGAL — tidak ada KLAIM.** Satu-satunya titik yang lolos stres (q1,5) melanggar T8 (4,6 trade/mgg < 5 pada 2022) dan
  tetangganya q2,0 justru merusak (2025 −7R nominal) → bukan dataran, efek slot/urutan (kacau), bukan edge biaya. q1,5 juga memindahkan
  R antar tahun (2020 44 → 26, 2022 37 → 11, 2024 29 → 47, 2025 9 → 16) = menambal, bukan menaikkan edge (ARAH UTAMA). H2 (bobot revenge) netral.
- Sebab: stres −0,03R datar per trade → saringan biaya tinggi menaikkan R/trade sisa, tetapi order yang dilewati membebaskan slot (CAP)
  untuk order lain yang tidak lebih baik; hasil per tahun ditentukan oleh rantai slot, bukan biaya.
- Langkah berikut (usulan): (1) margin stres dari sisi EKSEKUSI, bukan seleksi sinyal: keluar TP maker/limit masuk lebih dalam — model stres
  per biaya nyata (bukan datar) supaya trade ber-SL lebar tidak ikut dihukum; (2) uji saringan biaya bersama CAP/PEND tetap dengan prioritas
  peringkat biaya/R terendah (bukan buang) agar T8 terjaga; (3) pra-daftar baru, bukan menyetel q di antara 1,5-2,0 (dilarang: pasca-hoc).
- Bot live & bayangan.py tidak diubah. status.json tidak diubah (tidak ada klaim).

## 4 Des 2026 (CAPEX sore b) · agen riset CAPEX putaran 2 — PRIORITAS biaya/R & ukuran 0,5× (bukan buang) · KLAIM BERSYARAT — butuh auditor independen
Disetujui pemilik (Jumat 4 Des). Pra-daftar SEBELUM replay: `eksperimen/capex_2026-12-04b_pradaftar.md` (6 varian, MED 0,0204R, WF sama putaran 1).
Skrip `eksperimen/capex_2026-12-04b.py` (turunan capex_2026-12-04.py; prioritas = urutan event (t, biaya/R, peringkat) di portfolio();
ukuran = R×0,5 untuk order A/B/revenge cr > q×MED, revenge I-51 dari posisi yang benar-benar diambil). Log `hasil_capex_2026-12-04b.log`
(stres −0,03R × ukuran) dan `hasil_capex_2026-12-04b_datar.log` (sekunder: stres datar −0,03R penuh walau 0,5×). Reproduksi milestone identik putaran 1.

| Varian | Nominal T1-T8 | %/thn | Stres 2025 | Stres minus | Stres DD R / % | mgg_min | trade 0,5× |
|---|---|---|---|---|---|---|---|
| off (milestone) | ✅ | 41,1 | −0,6 | 2025 | 21,5 / 20,0 ❌ | 5,9 | 0 |
| PR prioritas | ✅ | 34,2 | +12,7 | **2022 −6,2** | 17,1 / 16,4 | 5,8 | 0 |
| **SZ1.5** | ✅ PF 1,315 DD 11,7R/11,8% | 34,5 | **+5,9** (datar +3,0) | – | **13,6 / 13,4** (datar 14,0/13,8) | 5,9 | 1.301 |
| SZ2.0 | ✅ | 38,3 | **−3,0** (datar −3,8) | 2025 | 19,3 / 18,1 | 5,9 | 342 |
| PR+SZ1.5 | ✅ | 32,4 | +12,7 | 2022 −0,8 | 17,1 / 16,2 | 5,8 | 546 |
| PR+SZ2.0 | ✅ | 34,1 | +10,9 | 2022 −3,4 | 17,8 / 17,0 | 5,8 | 112 |
- **Prioritas biaya/R (hipotesis utama): GAGAL** — memindahkan R antar tahun lagi (2021 95→58, 2022 37→3; stres 2022 −6,2R). WF PR-vs-milestone memilih milestone 3/3.
- **SZ1.5 lolos semua kriteria pra-daftar**: nominal T1-T8 + stres (0 tahun minus, DD 13,4% < 20%, T8 5,9/mgg), juga di stres datar.
  WF (6 varian) memilih SZ1.5 di 3/3 jendela; uji 2022-26 stres: 0 tahun minus, DD 13,6R/13,4% vs milestone 21,5R/20,0%; P_rasio nominal 0,697 · stres 0,732.
- **Catatan (untuk auditor, alasan "bersyarat")**: (1) ini PENGURANGAN RISIKO, bukan edge baru: 42% trade (1.301) di 0,5×, R/thn uji 21,8 vs 27,9 (P_R 0,02),
  %/thn 41→34,5; (2) tetangga SZ2.0 TIDAK lolos stres 2025 (−3,0, lebih buruk dari milestone) → dataran q lemah/tidak monoton;
  (3) WF stres datar memilih milestone di jendela ≤2023 (P_rasio 0,023) → hasil peka terhadap model stres; (4) ukuran 0,5% risiko perlu cek
  ukuran minimum order Binance di koin kecil; (5) stres proporsional (−0,03×ukuran) adalah asumsi pra-daftar yang harus diperiksa auditor.
- Vonis: **KLAIM — butuh auditor independen** (SZ1.5), dengan 5 catatan di atas; tidak dihitung milestone sebelum audit (ATURAN 2).
- Langkah berikut: auditor independen (kode, look-ahead cr ex-ante, konsistensi bot live, stres) + uji maju bayangan SZ1.5; jangan setel q di antara 1,5-2,0.
- Bot live, bayangan.py, status.json tidak diubah.

## 5 Des 2026 (Sabtu, sesi rutin terjadwal) · jaga milestone + perbaiki mesin malam + SNR putaran 7 (I-57) GAGAL
- ALARM: (1) B7 menunggu pemilik (tidak berubah); (2) MESIN MALAM IM011/IM012/IM013 GAGAL "not enough values to unpack" → SEBAB: kunci cache
  `_CACHE["lv"]` dipakai dua struktur berbeda (IM008/IM009 menyimpan 2 pasang, `_periode` IM011-IM013 4 nilai) → `_periode` pindah ke kunci `lv4`.
  Diuji lokal setelah IM009: IM011/IM012/IM013 jalan (n=1). Malam ini ketiganya ikut saringan lagi.
- Kesehatan (data diunduh ulang + `isi_celah_bulan.py`, arsip Nov masih belum lengkap 5 Des): 7 hari 0 trade live, 0 SL. Kesetaraan setelah tambal:
  **live 18/18 identik**, hanya-replay 3: ATOM 26 Nov (I-45), **SKY 17 Nov & MORPHO 24 Nov kini TERJELASKAN** = sumber funding beda (I-58): replay
  memakai funding Binance (+), live Hyperliquid (−) → live melewati B-short. ETH B-short 2 Des "hanya replay" di harian 4 Des = artefak celah data
  (hilang setelah tambal). Usulan B9.
- Bayangan (data ditambal): replay juara 21 trade +6,16R vs live 18 +5,86R; I-35a/b & I-36 = juara (+3,90R); I-51 0 trade (tidak ada SL modul A sejak 3 Des).
  Ditambah kolom SZ1.5 (I-56, kandidat bersyarat, sejak 4 Des): 0 trade sejauh ini; cek historis 42% trade 0,5× (sama dgn CAPEX).
- Versi milestone (juara v3 + I-51): nominal T1-T9 tetap lolos (bot list 2024+: PF 1,24, DD 12,9%, 0 tahun minus, stres 0 minus). Catatan PIT
  stres (audit 3 Des: 2025 −0,6R, DD 20,0%) tetap terbuka → perbaikan SZ1.5 menunggu auditor independen (sesi terjadwal dilarang membuat agen).
- Penantang massal 4 Des: 10 penantang = IM010 revenge 'lanjut' (sudah dicakup WF 162 varian 3 Des → I-51; varian AB OOS runtun 11 = T7 gagal) dan
  IM009 monPF (sudah P 0,09/0,38 di replay PIT 2 Des) → tidak ada yang baru untuk WF.
- T10 (add-on) SNR putaran 7 (I-57, keluarga IM014 di saringan malam): GAGAL, WF P_rasio 0,492 (stres 0,649). Lihat ide.md.

## 12 Des 2026 (Sabtu, sesi rutin terjadwal) · ATURAN H B-short + WF penantang malam IM013/IM014 · tidak ada kandidat baru
- ALARM: (1) B7/B9 menunggu pemilik; arsip Nov kini lengkap (data riset Nov pulih), risiko berulang 1-2 Jan. (2) PENANTANG SIAP 19 varian
  IM013/IM014 (P sampel penuh 0,91-0,97) → WF. (3) SESI TERLAMBAT: tidak ada laporan Rabu 9 Des (sesi terlewat; dicatat, sesi tidak membuat jadwal).
- Kesehatan (harian 11 Des 15:14 WIB, < 36 jam, OK): live = replay (beda 0; hanya-replay 3 lama: SKY/MORPHO = B9, ATOM = B5).
- Penyebab SL 7 hari: 5 SL B-short (3 LONJAKAN pasar 6 Des 19:45 BTC/ETH/BNB; 2 CELAH 7 Des ETH/BTC isi 09:00). Pola = klaster koin besar.
- ATURAN H (B-short rugi W49 −2,41R & W50 −0,76R; SL sama ≥ 3): audit `eksperimen/aksi_bshort_2026-12-12.py` — B-short backtest +0,065R/tr,
  WR 63,6%, SL 31,5%; 16,8% pasangan minggu berurutan sama-sama minus; 8 trade ≤ −3,17R peluang 10,3% → dalam rentang, bukan rusak.
  Aksi diuji: klaster (K 1-3 × w 0-0,5) + adaptif (N 2/3 × w 0/0,5): WF P_rasio 0,533 (stres 0,532) → GAGAL; B-short tidak diubah (I-59).
- WF penantang malam `eksperimen/wf_penantang_2026-12-12.py` (aturan pilih sama dengan 5 Des): IM013 P 0,349 (stres 0,217), IM014 0,635
  (stres 0,726; P_R 0,986 karena risiko A ×1,5), gabungan 0,538 → GAGAL. Kontrol `kontrol_a15_2026-12-12.py`: A ×1,25 tanpa SNR P 0,767
  → keunggulan IM014 sebagian besar = ukuran A (I-60), bukan SNR.
- Versi milestone (bot list 12 Des): 40,3%/thn, DD 12,9R, 0 tahun minus; WF 2022-26 milestone 151,8R DD 13,4R; stres −0,03R 99,7R, 0 tahun
  minus (2025 +8,8R bot list; catatan PIT stres 2025 −0,6R tetap terbuka → SZ1.5 menunggu auditor). I-51: 0 trade (modul A belum trade sejak W44).
- Keluarga malam baru IM015 (klaster B-short × ukuran A), smoke-test OK. bayangan.py tidak diubah (tidak ada kandidat). Bot live tidak diubah.

## 18 Des 2026 — Sesi push pemilik (sore), diintegrasikan sesi direktur
- File: push-2026-12-18.md, eksperimen/push_2026_12_18_* (+ hasil log). DD MTM dicek di hasil_push_2026_12_18_mtm.log (cocok: off nom 17,0R,
  S1 23,1R; SZ1.5 13,7R / 15,5-16,0R).
- Versi milestone (juara v3 + monitor T2 live + I-51 revenge A bayangan): LOLOS T1-T9 nominal (PIT, daftar bot, WF). Stres: PIT 2025 −0,6R
  dan DD MTM 23,1R gagal. SZ1.5 tahan stres (0 minus S1-S3, DD MTM 15,5-16,0R); syarat auditor 1-3 diuji (dataran informatif).
- Paket keputusan pemilik K1-K6 di push-2026-12-18.md (tidak dipasang): K1 tetapkan lolos nominal, K2 SZ1.5 jadi versi milestone,
  K3 SZ1.5 di intraday_bot.py mode log, K4 SZ1.5 live (tunggu uji maju s.d. 15 Jan 2027), K5 I-51 tetap bayangan, K6 sumber funding B9.
- 18 Des malam: pemilik SETUJU paket K1-K6. K1 tercatat (lolos nominal). K3 (intraday_bot.py mode log) dan K2 (audit independen) menunggu sesi project; K4 tunggu 15 Jan 2027; K5 tetap bayangan; K6 opsi (b) = pekerjaan riset berikutnya. Blocker B-INTRA-K16.

## 21 Des 2026 · versi milestone dipasang LIVE (keputusan pemilik)
- Pemilik memilih "I-51 + SZ1.5 live" (menggantikan K4/K5 18 Des). `intraday_bot.py` VERSI intraday-v3-ms.
- Paritas replay 2020-sekarang: juara tidak berubah (2.713 sama, 3 beda lama 2020-21), revenge 81/81 identik dengan rev_i51, SZ 0,5x 41,9%.
- Uji maju B4 direset ke 21 Des 11:00 WIB; infrastruktur.json intraday revenge_susulan_live = true (A2).
- sebab_sl.py & bayangan.py: kesetaraan juara mengabaikan trade revenge (m = "R").


- 22 Des: T1-T8 dihitung ulang dari data mentah (227 koin PIT, SZ1.5): +34,2R/thn, runtun 9, MTM maks 17,4R, 0 tahun minus normal & stres. Log: riset/push_2026_12_22/hasil_intraday_ulang.log.

- 22 Des malam: B9 selesai. Riset memakai funding Hyperliquid dulu (backtest_intraday.funding_avg72, unduh_crypto.py, riset/data/funding_hl_72j.json.gz). D1/D2 lolos T1-T8; live = replay beda 0. Angka juara di saringan malam bergeser sedikit mulai malam ini. Rincian: eksperimen/b9_funding_hl_pradaftar.md.

## 27 Des 2026 · audit kode SZ1.5 (sesi direktur, tanpa data)
- push_2026_12_18_sz.py vs intraday_bot.py (v3-ms): ambang 1,5×MED, ukuran 0,5x, cr modul A/B/revenge, syarat short funding rata-rata: SAMA. Replay tidak dijalankan (data diblok di sesi Duet). Rincian eksperimen/audit_sz15_kode_2026-12-27.md.
