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

# BAGIAN 2 · BONGKAR TOTAL (22 Des siang, pemilik: strategi/instrumen/aturan tutup dibebaskan; target tetap)
Pra-daftar per putaran: `PRADAFTAR_3_BONGKAR.md` (di-push sebelum tiap hasil). Data: `data/` (D1 24 instrumen, trade sleeve, P3 di M5).

## A. Sleeve baru multi-hari & multi-aset (9 sleeve): 1 lolos sendiri (noise-area indeks AS, IS +0,61 / OOS +0,56)
## B. PORT = 5 sleeve kecil digabung (tren emas, tren 8 indeks, tren minyak+perak, dip indeks, noise indeks)
Harian: Sharpe IS 0,72 -> OOS 0,75; 16 dari 17 tahun positif (hanya 2019 -1,6% @vol 10%); korelasi dengan FX 0,02. DENGAN swap 0,39 / 0,48 ->
nilainya bergantung akun BEBAS SWAP untuk emas & indeks. Temuan terbaik sesi ini; ambang internal (0,8 / 0,6) tidak tercapai.
## C. FX + PORT
| Versi | T1 | T3 | T4 | T5 | T6 | T7 | T8 | T9 P 2019+/2023+ |
|---|---|---|---|---|---|---|---|---|
| ukuran harian (teoretis) | X 2019 -1,6 | - | - | V 16,2 | X 25,8 | - | V | V 0,969 / 0,994 |
| level trade (bisa jadi sinyal) | X 2019 -4,0; 2023 -4,9 | V 1,23 | V 42% | X 6,8 | V 11,5 | X 15 | V 15,8 | X 0,81 / 0,97 (harian) |
| WF memilih sendiri | X 2019, 2023 | V 1,25 | V 53% | X 5,1 | V 14,4 | V 7 | V 3,8 | X 0,75 / 0,87 |
## D. XAU + PORT (level trade): minus 2019 -0,6 · PF 1,19 · WR 41% · +8,6%/thn · DD 10,1% · runtun 16 · P 0,46 -> tidak lolos. WF: 3 tahun minus.
## E. Crypto: 7 varian jendela/trailing/SL
Ensembel jendela gagal (rasio 0,63, runtun 28). Trailing 48 jam melewati semua angka T1-T9 normal & stres, TETAPI dilihat setelah OOS dan
margin 0,3-0,5 R/thn; saat dipilih jujur lewat WF -> T9 PIT 41,6 >= 41,4 V, daftar bot 38,8 < 41,4 X, stres PIT 2025 minus X. Belum lolos.
Peluang uji maju K4 mencapai 40 trade pada 31 Des: +-10% (laju historis).
## F. Alasan utama tidak tercapai 31 Des
1. T9 meminta bukti dari data baru; uji maju butuh waktu (XAU paling cepat 2 Feb 2027, crypto 40 trade +-pertengahan Jan). Riset tidak bisa mempercepat waktu.
2. T7 vs T9 saling tarik: T9 butuh rasio untung/DD jauh lebih tinggi -> diversifikasi (banyak trade, WR 35-40%) -> runtun 15-16 (T7 X). WR tinggi/kunci profit
   -> T7 V tetapi untung turun -> T5/T9 X.
3. Edge FX (Sharpe +-0,7 di M5) dan emas intraday (+-1,1) tipis; 2019 & 2023 tahun tanpa edge untuk hampir semua gaya yang diuji.
