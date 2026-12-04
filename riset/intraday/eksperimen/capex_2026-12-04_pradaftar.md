# PRA-DAFTAR CAPEX 4 Des 2026 (sore) · intraday · perbesar margin stres −0,03R
Ditulis 08:45 UTC SEBELUM data diunduh dan sebelum satu pun hasil dilihat. Tidak diubah setelah run.
Dasar = versi milestone: juara v3 (PARAM `riset/backtest_intraday.py`) + I-51 (revenge setelah SL modul A, market 15m berikutnya,
SL 1,0 ATR H1, TP 1,0×SL, hold 8 jam, slot sendiri CAP 1), replay penuh PIT seperti `sesi_2026-12-03.py`.
Masalah (AUDIT 3 Des): stres −0,03R/trade → 2025 −0,6R (T1) dan DD 20,0% majemuk / 21,5R (T6).

## Sebab (dari biaya, bukan dari hasil 2025)
Biaya per trade dalam R ex-ante = (taker + maker)/100 × harga masuk ÷ jarak SL = fee% ÷ (SL% harga). Trade dengan SL sempit relatif
harga (ATR% kecil) membayar biaya R besar; bagian edge kotornya ikut habis bila eksekusi sedikit lebih buruk (stres). Menurut
PROSEDUR (ARAH UTAMA), fee ±17% edge kotor (2025: 42%) dan B-long paling peka biaya (TP 1R). Membuang trade dengan biaya/R tertinggi
= menaikkan R/trade sisa → lebih tahan −0,03R. Revenge I-51 kecil dan tidak positif di tahun uji → skala risikonya jadi tuas DD.

## Hipotesis (maks 3, dikunci)
- **H1 · saring biaya/R semua modul (A, B, revenge)**: order dilewati bila biaya/R ex-ante > q × MEDIAN biaya/R order juara 2020-2021
  (median dihitung dari ORDER yang dibuat, tanpa melihat hasil, hanya 2020-21). q ∈ {1,5 · 2,0 · 2,5}.
- **H2 · skala risiko revenge I-51**: w ∈ {0,5 · 1,0} (w = 0 dilarang: ATURAN J/T8 wajib revenge).
- **H3 · saring biaya/R hanya modul B** (paling peka biaya, TP 1R): q ∈ {1,5 · 2,0 · 2,5} dengan median yang sama.
Grid = {off, H1 q×3, H3 q×3} × w{0,5; 1,0} = 14 varian (termasuk versi milestone = off-w1,0). Tidak ada varian lain.
Biaya/R ex-ante: A = (TAKER+MAKER)/100 × lim ÷ (A_SL×ATR), B = sama dengan B_SL×ATR H1, revenge = 2×TAKER/100 × open ÷ (1,0×ATR H1).
(Ini setara syarat ATR% minimum; parameter A_VMIN/B_ATRP juara tidak diubah.)

## Aturan WF (dikunci)
Berlabuh per 2 tahun: pilih ≤2021 → uji 2022-23 · ≤2023 → uji 2024-25 · ≤2025 → uji 2026. Skor pemilihan = (−jumlah tahun ≤ 0 pada
STRES −0,03R, lalu rasio R/thn ÷ DD harian pada STRES) di jendela pilih. P_rasio (`signifikansi.banding`) uji 2022-26 vs versi milestone,
nominal DAN stres.

## Kriteria KLAIM (semua wajib; tidak dilonggarkan)
Varian tetap yang dipilih WF (bila WF memilih varian berbeda antar jendela: yang diklaim = pilihan jendela terakhir, dan tetap wajib lolos
di seluruh 2020-26), PIT 2020-26, tahun = tahun WIB waktu keluar (konvensi audit):
- T1-T9 NOMINAL: 0 tahun minus · PF > 1,1 (juga WF uji) · WR ≥ 40% · ≥ 10%/thn @1% · DD ≤ 20% (majemuk dan R) · runtun ≤ 10 ·
  T8 = revenge ada + trade/minggu ≥ 5 tiap tahun (PROSEDUR) · T9/T2 = WF uji 2022-26 tidak lebih buruk dari milestone (P_rasio ≥ 0,5).
- STRES −0,03R/trade: tiap tahun ≥ 0 (termasuk 2025) · DD < 20% (majemuk dan R) · PF > 1,1 · runtun ≤ 10.
- Tetangga q ikut lolos (mayoritas). Lolos semua → "KLAIM — butuh auditor independen". Gerbang LIVE tetap P_rasio ≥ 0,90 + uji maju.
Skrip: `eksperimen/capex_2026-12-04.py`, log `eksperimen/hasil_capex_2026-12-04.log`.
