# Push riset 22 Des 2026 (sesi pemilik) · sumber edge baru + validasi data kedua

Pra-daftar: `PRADAFTAR.md` (di-push SEBELUM hasil: e4c269d7, putaran 2: 9407af36). Bot live tidak diubah. OOS sumber edge baru TIDAK pernah
dibuka karena tidak ada yang lolos saringan IS.

## 1. Data baru
HistData M1 bid 2010 - 13 Nov 2026 (XAU, XAG, 7 major) -> M5. Zona waktunya BUKAN EST tetap (s.d. 2018 DST AS, 2019+ DST Eropa); setelah
dikoreksi korelasi return jam-an vs Dukascopy 0,98-1,00 tiap tahun (USDCHF 2015 0,56 = kejutan SNB). Ditambah FRED, CBOE, COT CFTC, FOMC.

## 2. Sumber edge baru: 18 hipotesis + 2 putaran kedua, SEMUA gagal saringan IS
- XAU (2010-18): noise-area, perak lead, real yield, VIX, COT, residu USD, FOMC. Terbaik real-yield 3 hari Sharpe +0,11.
  FOMC +0,51 (64 trade; di bawah ambang 0,70 dan terlalu sedikit).
- FX (2010-18): yield, noise-area, reversal/momentum lintas, COT, VIX, balik sesi Asia: semua Sharpe negatif setelah biaya.
- Crypto (2020-23, PIT): momentum lintas 28 hari +0,32 (varian 14 hari +1,12 tidak didukung tetangga), ensembel 7-28 +0,80 tetapi 2023 minus,
  reversal, funding, koin muda, MAX: gagal.
- Sebab struktural: masuk-keluar tiap hari (tutup 23:00) membebani sleeve ±0,7-0,9 Sharpe (sinyal acak emas rata ±-0,9). Tanpa biaya pun
  sinyal terbaik hanya ±0,7. Untuk T9 dibutuhkan ±1-1,5 bersih (#135a) -> tidak realistis dari sleeve harian.

## 3. FX: P3 TURUN dari 7/9 menjadi 4/9
Seluruh pipa P3 (termasuk seleksi WF) diulang apa adanya:
| Data | T1 minus | PF | %/thn | DD | runtun | mgg | P 2019+/2023+ | stres | lolos |
|---|---|---|---|---|---|---|---|---|---|
| Dukascopy H1 (18 Des) | - | 1,36 | 12,4 | 13,6 | 10 | 3,05 | 0,886/0,976 | PF 1,17 | 7/9 |
| HistData H1 | 2019, 2023 (-8,2) | 1,29 | 9,7 | 18,8 | 12 | 3,11 | 0,78/0,89 | PF 1,10 | 4/9 |
| HistData M5 | 2019, 2023 (-15,7) | 1,28 | 8,3 | 22,0 | 7 | 3,06 | 0,889/0,916 | PF 1,07 | 4/9 |
Mesin LIVE di M5 (7 pair, 2015 - Nov 2026): PF 1,16 · +9,1%/thn · DD 33,6% · minus 2018/19/23/24 (2023 -21,5%); stres 0,05R: PF 1,04, +2,2%/thn.
H1 Dukascopy: PF 1,26, DD 24,3%. UTAMA nyaris tanpa edge di M5 (+0,01R/trade), SUSULAN +0,08R.
Risiko 0,4% -> DD M5 19,3% (stres 26,6%). Live sejak 20 Nov: 12 trade, -2,5R.

## 4. XAU: mesin live terverifikasi, #133c rapuh
- 3.231 trade mesin LIVE v2 diputar ulang di M5: PF 1,22 -> 1,23, %/thn 9,5 -> 9,9, hanya 11 alasan keluar berbeda -> tidak ada bias optimis H1.
- Live vs bayangan sejak 30 Nov: 16/16 trade OCO live cocok (selisih entry <= $0,4). Rugi Des = OCO, bukan salah eksekusi.
- Pembanding T9 sesi 18-22 Des memakai mesin v1 LAMA, bukan mesin live. Terhadap live v2: P 0,63 (vs v1 0,71). T9 tetap gagal.
- #133c di sumber data kedua (HistData H1): seleksi WF diulang -> memilih kunci-ytd lain, hanya +3,1%/thn, 0,9 trade/mgg, minus 2021.
  Dengan pilihan Dukascopy dipaksa: 0 minus, PF 1,29, DD 9,4%, tetapi +7,8%/thn (T5 X), runtun 12 (T7 X), stres minus 2018.
  -> klaim T1-T8 #133c hanya berlaku di Dukascopy; yang tahan = pengurangan risiko, bukan T5/T7. Mesin live v2 stabil di kedua sumber
  (+9,5 vs +8,0%/thn, DD 10,9 vs 10,7%).

## 5. Crypto swing
K4 direproduksi (PIT +332R, bot +372R). T9 PIT 39,2 < 42,7 (belum). Uji maju (harian resmi 22 Des): 15 trade, +3,23R vs juara 7 trade +1,97R; butuh 40.

## 6. T9 dipakai dengan 3 ukuran berbeda (untuk keputusan pemilik; status TIDAK diubah)
MILESTONE: "hasil OOS & data baru tidak jauh di bawah backtest". Praktiknya: XAU/FX = P_rasio >= 0,90 MENGALAHKAN juara; crypto = OOS >= 0,7 x
masa lalu DAFTAR BOT (bukan PIT sendiri); intraday = live sejak 30 Okt sesuai ekspektasi (P 0,669).
INFO bila ukuran "OOS >= 0,7 x backtest di semesta yang sama, PF > 1,1" dipakai seragam: crypto PIT 39,2/54,0 = 0,73 (lewat tipis);
XAU #133c 12,9/12,5 = 1,03 tetapi T5/T7-nya tidak tahan sumber data kedua; FX tetap gagal T1/T2/T5/T6.
Ukuran ini diusulkan SETELAH melihat hasil -> bukan bukti baru.

## 7. Yang dipasang di pipa riset (bukan bot live)
- Unduhan XAU malam memakai candle yang sudah disimpan bot (gold_cache) -> sejak Setra dihapus unduhan waktu habis 30 menit dan bayangan dilewati.
- #133c masuk bayangan harian (`kandidat_133c.py`, identik 554/554 trade 2025-26) + baris "UJI MAJU sejak 22 Des".
- `fx_be_bug.patch`: perbaikan BE (R terburuk -2,21 -> -1,15; PF H1 1,264 -> 1,254). Sudah diuji, BELUM dipasang.
