# Jurnal riset · XAU

Catatan setiap ide yang diuji: tanggal, ide, angka utama, keputusan. Ide yang gagal tidak diuji ulang
kecuali ada data baru yang relevan.

## 2026-10-20 · Fondasi
- **Backtest XAU** (Feb 2025 - Okt 2026): 425 trade, win rate 41%, +0,18R/trade kotor (+0,16R setelah biaya 0,40 USD),
  drawdown terburuk 14,1R. Histori sumber data hanya tersedia sejak Feb 2025.

## 2026-10-23 · Pemisahan riset
- Riset XAU dipisah dari crypto: routine, prosedur, daftar ide, jurnal, dan laporan sendiri.
  Kriteria lolos disesuaikan dengan data XAU yang hanya ±20 bulan (lihat riset/xau/PROSEDUR.md).

## 2026-10-30 · Review bulanan Oktober
- **Juara** (Feb 2025 - 29 Okt 2026, bersih biaya 0,40 USD): 433 trade, +66,4R, +0,153R/trade, win 41%, DD 15,2R, R/DD 4,37.
  P1 2025 R/DD 1,81; P2 2026 R/DD 3,22. 2026Q4 sejauh ini -1,1R (21 trade). Keluar: SL 55%, TP 7%, tutup 23:00 38% (+1,17R kotor).
- **Live vs backtest** sejak 18 Okt 2026: 9 trade, sisi dan R identik 9/9 (total -0,74R kotor).
- **#5 Filter lebar range/ATR** (ambang kuantil 20/80% dari 2025): lewati sempit R/DD 1,81→1,68 dan 3,22→2,71; lewati lebar
  1,95 dan 2,87; keduanya 1,58 dan 1,15. **GAGAL**: ujung distribusi tetap untung, kalah di 4-6 dari 7 kuartal.
  Zona 0,88-1,06 negatif di kedua paruh → ide baru #18 (prioritas rendah).
- **#13 Sisi searah tren** (EMA200/100/50 H1; satu sisi atau lawan tren risiko 1/2): EMA200 satu sisi R/DD 1,03 / 3,19;
  terbaik EMA50 lawan tren 1/2 3,17 / 3,69 tapi hanya tidak lebih buruk di 3/7 kuartal. **GAGAL**; sensitif terhadap periode EMA.
- Kandidat penantang: tidak ada. Usulan menunggu persetujuan: tidak ada.

## 2026-10-30 · Data terkunci Dukascopy 2015-2026 (fondasi riset diperkuat, chat bersama pemilik)
Sumber: `riset/unduh_xau_panjang.py` (Dukascopy BID, 69.952 candle H1, Jan 2015 - Okt 2026). Validasi vs Setra (Feb 2025-skrg):
418 dari 433 trade sama waktu buka, arah hasil sama 99%; hasil +68,7R vs +66,4R (bersih). Data Dukascopy setara data bot.
- **Juara di 2015 - Jan 2025 (data terkunci): RUGI.** 2.579 trade, win 34,4%, -0,061R/trade bersih, total -157R, DD 222R.
  Per tahun (R bersih): 2015 -26 · 2016 -38 · 2017 -28 · 2018 -38 · 2019 -35 · 2020 +3 · 2021 -14 · 2022 +5 · 2023 -25 ·
  2024 +20 · 2025 +48 · 2026 +38. Positif hanya 5 dari 12 tahun.
- Kotor (tanpa biaya) 2015-2023 ±0 (-0,06 s.d. +0,08R/trade); biaya tetap 0,40 USD = 0,08-0,12R saat r0 hanya 3-5 USD.
  Edge muncul saat volatilitas emas tinggi: r0/harga 0,44% (2025) dan 0,62% (2026) vs 0,26-0,40% sebelumnya;
  2024 (+0,126R kotor) dan 2020/2022 juga relatif lebih baik.
- Kesimpulan: edge juara XAU kemungkinan besar bergantung pada rezim volatilitas tinggi 2024-2026 (reli emas), bukan permanen.
  Ide baru #21 (filter rezim volatilitas, prioritas 1). Hasil periode Setra tetap dipakai sebagai uji utama; data terkunci untuk
  konfirmasi sesuai ATURAN_BERSAMA (filter #21 boleh dirancang dengan alasan ekonomi, lalu dicek sekali di 2015 - Jan 2025).

## 2026-10-30 · AUDIT MENYELURUH (permintaan pemilik, chat) · data Dukascopy 2015-2026 + Setra
Skrip: `riset/xau/eksperimen/audit_*.py` (mesin `audit_mesin.py`, identik trade-per-trade dengan `backtest_xau.py` di Setra 433/433
dan Dukascopy 3.024/3.024). Biaya 0,40 USD/trade, stress slip +0,20 USD. Pembagian data ditetapkan SEBELUM eksplorasi:
**pilih 2015-2021 · uji 2022 - Jan 2025 (Dukascopy) · konfirmasi Feb 2025 - skrg (Setra, data sambung untuk pemanasan fitur)**.
Catatan: dengan audit ini data Dukascopy 2015 - Jan 2025 **sudah terpakai** untuk memilih/menguji (bukan lagi data terkunci).

**1. Reproduksi & validasi**
- Setra: 433 trade, +66,4R, +0,153R/trade, DD 15,2R, R/DD 4,37 (cocok dengan log). Dukascopy 2015-Jan 2025: 2.579 trade, -0,061R, -157R (cocok).
- Setra vs Dukascopy (periode sama, 19 Feb 2025 - 29 Okt 2026): candle 10.308 sama waktu, selisih close median 0,26 USD (bid vs mid),
  korelasi rentang 0,998; trade 433/433 hari sama, arah 98,4%, arah+tanda hasil 97,2%, korelasi R 0,977.
  **Koreksi log 30 Okt**: pada periode yang sama Dukascopy +61,0R vs Setra +66,4R (angka +68,7R memakai periode sejak 1 Feb, 445 trade).
- Bibit data `riset/data/xau_dukascopy_h1.json.gz` ternyata tidak pernah ter-commit (`.gitignore: data/`); kini di-commit (s.d. Sep 2026).

**2. Kelemahan model: candle ambigu (PENTING)**
- 6,2% hari (2015-skrg 187/3.023; era Setra 38/444 = 8,6%; 2022-skrg 86 hari) candle H1 saat terisi menyentuh high DAN low range. Bot & backtest selalu memilih BUY.
- Urutan sebenarnya dari candle M1 Dukascopy (`audit_m1.py`, hasil `ambigu_m1_2022_2026.json`): 2022-skrg BUY duluan 39, **SELL duluan 47**;
  Setra-era BUY 14 / SELL 24. Asumsi BUY melebih-lebihkan hasil (emas naik): juara Feb 2025-skrg **+43,3 → +29,3R/thn, DD 15,2 → 21,5R,
  R/DD 4,96 → 2,37**; 2022-Jan 2025 +5,8 → ±0R/thn. 2015-2021 belum diresolusi (angka = batas atas). Pencatatan live (`hist`) juga
  bisa salah sisi di hari ambigu. Semua angka di bawah memakai urutan M1 untuk 2022-skrg.

**3. Diagnosa juara (2015-skrg, bersih)**
- Per tahun (R): 2015 -26 · 2016 -38 · 2017 -29 · 2018 -38 · 2019 -35 · 2020 +4 · 2021 -14 · 2022 -3 · 2023 -22 · 2024 +10 · 2025 +33 · 2026 +32.
  Untung 4 dari 12 tahun. Kotor (tanpa biaya) 2015-2023 ±0 (-0,06 s.d. +0,08R/trade); biaya 0,05-0,13R/trade sebelum 2024.
- Kuartal: sangat acak (2022Q4 +33R, 2023Q1-Q2 -36R, 2025Q1 +37R). Keluar: SL 58% (-1,075R), TP 6% (+3,92R), tutup 23:00 36% (+0,98R).
- Arah: BUY -0,001R/trade, SELL -0,061R. Hari: tidak konsisten (Setra: Kamis terburuk; 12 tahun: Rabu terburuk). Jam terisi 07-08 WIB = 90% trade.
- Rezim volatilitas: kuintil ATR H1/harga teratas kotor +0,137R, kuintil lain ±0; tetapi per periode TIDAK stabil (≥0,45%: 2015-21 +0,11,
  2022-25 -0,24, Setra +0,03). Versi relatif (ATR vs rata-rata/persentil 1 tahun) tidak monoton.
- **Tren H1 EMA200** satu-satunya pemisah yang konsisten di ketiga periode: trade searah vs lawan (kotor) 2015-21 +0,075 / -0,078,
  2022-25 +0,171 / -0,011, Setra +0,301 / +0,059. D1 EMA50 tidak konsisten (terbalik di Setra).
- Hari terburuk: kalah beruntun maks 21; DD terdalam 226R (2015-2023).

**4. Eksplorasi (seleksi hanya 2015-2021; 75 varian satu-dimensi + grid 126 + tren 12 + kombinasi 24)**
- Tetap NEGATIF di 2015-2021 (R/thn; juara -25,2): TP 0,5/1/1,5/2/3/6R/tanpa TP -23 s.d. -31 · SL 1/1,25/1,75/2/2,5/3 ATR -10 s.d. -54 ·
  SL di sisi range -32 s.d. -190 · tutup 20:00-04:00 WIB -19 s.d. -24 · range 1-6 candle -13 s.d. -29 · pasang 08/09/10 WIB -9 s.d. -14 ·
  London 14 WIB -17/-27 · NY 19 WIB -46 · buffer entry 0,1-0,5 ATR -24 s.d. -30 · breakeven 1R/2R -23/-25 · lewati 1 hari -15 s.d. -26 ·
  hanya searah tren (1 sisi) -19 s.d. -25 · ATR vs 1 thn ≥ 0,8-1,2 -4 s.d. -23 · persentil 1 thn ≥ 30-70 -6 s.d. -17 ·
  ATR D1 ≥ 0,8-1,4% -9 s.d. -27 · filter kurva ekuitas (N 20-150) -6 s.d. -13.
- Positif hanya filter volatilitas absolut/biaya dengan trade sangat sedikit: ATR H1 ≥ 0,35% +1,2R/thn (2,3 trade/bln); biaya ≤ 0,05R
  (SL ≥ 8 USD) +3,1R/thn (2,6/bln). Grid terbaik (biaya ≤ 0,04-0,05R + range 04-08 WIB, pasang 08): K1-K4 diuji di 2022-Jan 2025:
  P_rasio vs juara 0,54-0,68 → **GAGAL** (tanpa 2% terbaik negatif). Di Setra filter ini hampir tidak aktif (emas mahal → SL selalu besar).
- **K6: OCO tetap 2 sisi, hari dilewati bila sisi LAWAN tren H1 EMA200 yang terisi duluan** (K6b: sisi lawan risiko 1/2).
  Catatan jujur: pilihan EMA200 dipengaruhi diagnosa semua periode; varian terbaik menurut 2015-2021 saja (D1 EMA20) GAGAL di uji
  (P 0,36). Tetangga H1 EMA50/100/150/200/300 (bobot 0 dan 0,5) semuanya lebih baik dari juara di uji (P 0,85-0,93); EMA400 tidak.

**5. Hasil kandidat (bersih biaya; urutan M1 2022-skrg; risiko 1% kecuali disebut)**

| | Periode | Trade/bln | Win | RR | Exp | PF | R/thn | DD R | DD% 1% | CAGR 1% | DD% 0,5% | CAGR 0,5% | W/L maks | Bln+ | Tanpa 2% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Juara | 2015-2021 | 21,4 | 34,2% | 1,64 | -0,098 | 0,85 | -25,2 | 200,7 | 88,6% | -24,5% | 64,9% | -12,5% | 5/21 | 37% | -317 |
| Juara | 2022-Jan25 | 21,4 | 34,0% | 1,94 | ±0,000 | 1,00 | ±0,0 | 45,7 | 40,8% | -3,1% | 21,8% | -0,8% | 6/15 | 38% | -63 |
| Juara | Setra Feb25-skrg | 21,3 | 39,2% | 1,85 | +0,115 | 1,19 | +29,3 | 21,5 | 19,5% | +29,8% | 10,2% | +14,8% | 4/8 | 67% | +15 |
| K6 | 2015-2021 | 10,0 | 35,2% | 1,79 | -0,017 | 0,97 | -2,0 | 39,3 | 36,6% | -3,4% | 19,1% | -1,4% | 5/13 | 48% | -81 |
| K6 | 2022-Jan25 | 10,8 | 36,2% | 2,01 | +0,090 | 1,14 | +11,6 | 26,7 | 23,8% | +10,4% | 12,6% | +5,5% | 5/17 | 51% | +4 |
| K6 | Setra Feb25-skrg | 11,5 | 40,2% | 2,05 | +0,226 | 1,38 | +31,2 | 13,8 | 13,4% | +33,9% | 6,8% | +16,3% | 5/11 | 67% | +34 |
| K6b | 2015-2021 | 21,4 | 34,2% | 1,72 | -0,053 | 0,89 | -13,6 | 117,1 | 72,2% | -14,3% | 45,8% | -7,0% | 5/21 | 43% | -236 |
| K6b | 2022-Jan25 | 21,4 | 34,0% | 2,03 | +0,023 | 1,05 | +5,8 | 31,3 | 27,5% | +3,8% | 14,7% | +2,4% | 6/15 | 49% | -45 |
| K6b | Setra Feb25-skrg | 21,3 | 39,2% | 1,96 | +0,119 | 1,26 | +30,3 | 16,5 | 15,2% | +32,2% | 7,9% | +15,6% | 4/8 | 67% | +17 |

Per tahun K6 (R): 2015 +3 · 2016 -8 · 2017 +14 · 2018 -10 · 2019 -11 · 2020 +5 · 2021 -6 · 2022 +16 · 2023 ±0 · 2024 +10 · 2025 +47 · 2026 +18.
Signifikansi vs juara (P_rasio): K6 uji **0,939**, Setra 0,768 · K6b uji **0,946**, Setra 0,848. Slip +0,20 USD uji: juara -7,5 · K6 +7,8 · K6b +0,1 R/thn.
Aturan henti DD 20-25R hanya asuransi: mulai 2021/2023 akan berhenti padahal akhirnya +80-90R.

**6. Kesimpulan**: tidak ada edge permanen. Edge bersyarat: muncul di rezim emas tren kuat + volatil (2020, 2024-2026); di rezim tenang
kotor ±0 dan biaya membuatnya rugi. K6 (lewati hari bila sisi lawan tren EMA200 H1 terisi duluan) konsisten mengurangi kerugian dan
lolos tahap 1-3 di pembagian audit (status `uji-maju`), tetapi tetap sedikit rugi di 2015-2021. Pilihan & angka diserahkan ke pemilik;
bot live TIDAK diubah.

## 2026-10-31 · Analog/rezim, musiman, dan logika tren harian (permintaan pemilik, chat)
**Aturan tetap pemilik: sinyal 07:00 WIB dan semua ditutup 23:00 WIB tidak boleh diubah.** Semua kandidat di bawah mematuhinya.
Angka bersih biaya 0,40 USD; varian OCO memakai urutan M1 untuk candle ambigu 2022-skrg.
- **Logika tren harian dalam jendela 07:00-23:00** (`eksperimen/harian_mesin.py`, `harian_scan.py`; 880 varian: arah Donchian 10/20/55,
  EMA D1 20/50/100/200, momentum 20/60/120 hari, selalu long × masuk market/limit 0,25-1 ATR/stop × SL 1-3 ATR × TP 1/2/4R/tanpa;
  seleksi 2015-2021): **0 varian** lolos (≥ 300 trade & positif tanpa 2% terbaik); hanya 3/880 positif; terbaik (momentum 60 hari,
  market, SL 3 ATR, TP 4R) +0,004R/trade di 2015-2021, **-4,5R/thn di 2022-Jan 2025**, +14,2R/thn Setra. "Selalu BUY 07:00-23:00" pun
  rugi 2015-2021 (emas naik ±50% tetapi kenaikannya tidak terjadi di jendela ini setelah biaya). **GAGAL** (ide #26).
- Pembanding saja (melanggar aturan 23:00, bukan kandidat): swing emas multi-hari gaya bot crypto (`swing_pembanding.py`): positif hampir
  tiap tahun tetapi kecil, +0,049R/trade, ±1,4 trade/bln, ±+0,8R/thn.
- **Analog/rezim walk-forward** (`eksperimen/analog_wf.py`): tiap awal bulan ciri 3-6 bulan terakhir (return 63/126 hari, ATR D1/harga,
  ATR vs 1 thn) dicocokkan ke k bulan masa lalu paling mirip (hanya data sebelum keputusan); pilih dari menu tetap (juara, K6, K6b,
  hanya BUY, hanya SELL, SL 2,5 ATR, momentum 60 harian, JEDA). Sejak Feb 2018 (adil, semua aktif):
  K6 tetap +8,0R/thn DD 35R rasio 1,99 · analog k=24 +6,2 / 30 / 1,81 (P vs K6 0,49) · k=12 +3,9 / 41 / 0,84 · k=6 +1,2 / 64 / 0,17 ·
  momentum strategi 12 bln +7,4 / 45 / 1,45 (P 0,51) · juara -3,0 / 131 / -0,20. Analog mengalahkan juara hanya karena sering memilih
  K6/JEDA; tidak mengalahkan K6 tetap, dan sangat sensitif terhadap k. **GAGAL** (ide #25).
- **Musiman kalender** (`eksperimen/musiman.py`): korelasi peringkat bulan 2015-2021 vs 2022-skrg juara +0,26 (p 0,42), K6 -0,13 (p 0,70).
  Hanya April positif di kedua periode (wajar karena kebetulan dari 12 bulan). **GAGAL** (ide #27).
- Kesimpulan: dalam aturan tetap 07:00-23:00, satu-satunya perbaikan yang bertahan tetap K6 (ide #22, uji maju).

## 2026-10-31 · K6 dipasang (keputusan pemilik: risiko 1%, "coba jalankan K6")
- Live 10 trade (19-30 Okt): 4 menang / 6 kalah, +3,3R kotor (untung dari 22 Okt +3,35R dan 30 Okt +4R). K6 akan melewati
  27 & 28 Okt (BUY lawan tren turun, keduanya -1R) → +5,3R. Sampel terlalu kecil untuk menilai.
- OCO pemilik manual (pasang 2 order, batalkan satu setelah terisi). Implementasi K6: 1 order searah tren EMA200 H1 + BATAS BATAL
  (price alert) di sisi range seberang; bot mengirim "HARI INI DILEWATI" bila batas batal tersentuh lebih dulu.
- Uji kesetaraan `riset/replay_xau.py`: bot vs riset K6 IDENTIK (Setra 233/233, Dukascopy 2015-2026 1.476/1.476 trade).
- Patokan cek kesehatan baru `riset/baseline_xau.py` (K6 2022-skrg, urutan M1, R kotor): 642 trade, win 38,3%, +0,191R, DD 24,2R,
  kalah beruntun 17. LIVE_START XAU = 2 Nov 2026 (kesehatan.py, analisis.py). analisis.py tidak menimpa patokan ini.
- XAU_RISK_PCT default 0,5 → 1 (estimasi % rekap). Strategi dikunci di `riset/xau/STRATEGI.md`.

## 2026-10-31 · Frekuensi trade K6 vs syarat pemilik "minimal 1 entry per hari" (`eksperimen/frekuensi.py`)
- Trade per minggu (minggu 5 hari bursa, 2015-skrg): juara 4,97/5 · **K6 2,40/5** (52% minggu ≤ 2 trade, 17% minggu ≥ 4) ·
  K6b (lawan risiko 1/2) dan K6c (lawan risiko 1/4) 4,97/5. Per tahun K6 2,0-2,8/5 → **tidak memenuhi syarat pemilik**.
- K6c (OCO 2 sisi tetap, sisi lawan tren EMA200 H1 risiko 1/4; titik tengah antara K6 dan K6b yang sudah diuji, bukan puncak baru):
  2015-2021 -7,8R/thn DD 76R · 2022-Jan 2025 +8,7R/thn DD 29R · Setra +30,7R/thn DD 13,9R. P_rasio vs juara: pilih 0,962,
  uji 0,943, Setra 0,812; slip +0,20 USD uji +4,0R/thn. (K6: 0,986 / 0,939 / 0,768, slip +7,8; K6b: 0,933 / 0,946 / 0,848, slip +0,1.)
- Pemasangan K6 (commit lokal a77c051) DITAHAN menunggu pilihan pemilik antara K6 (lebih kuat, ±2,4 trade/minggu) dan K6c (trade tiap hari).

## 2026-10-31 · Riset strategi alternatif (kriteria pemilik: win ≥ 40%, PF > 1, ≥ 3 trade/minggu, beruntun seimbang, mayoritas tahun untung)
Aturan tetap 07:00-23:00 WIB. Seleksi 2015-2021, uji 2022 - Jan 2025, konfirmasi Setra. Bila 2 order terisi di candle yang sama →
hasil terburuk (konservatif). Mesin `eksperimen/strat_mesin.py`; skrip `strat_scan.py` (1.152 varian), `mr_scan.py` (1.792),
`mr_uji.py`, `strat_keluarga.py`, `gabung.py`.
- Literatur [lit]: pola jam emas "topi" (Donati & Jung, CBS: naik di jam Asia, turun sisa hari) → "selalu SELL 07-23" rugi di semua
  periode (-9,6 / -18,4 / -6,4 R/thn), pola tidak berlaku 2015-2026. Pembalikan overnight-intraday (Della Corte, Kosowski & Wang 2015):
  2015-21 -2,1, uji -0,4, Setra +22 R/thn. Momentum intraday (Gao, Han, Li & Zhou 2018; Baltussen dkk. 2021): win 26-28%, 2015-21
  -26,6 R/thn. Fade range Asia OCO (limit): win 53-55% tetapi PF 0,83-0,95 di semua periode. Tren EMA200 market: 2015-21 -2,0.
- Lulus kriteria pemilik di 2015-2021: hanya keluarga **RSI(2) fade** (mean reversion H1 jam 07:00; 67 varian, tetangga stabil),
  mis. ambang kuantil 35% (beli RSI2 ≤ 43,8 / jual ≥ 71,2), market, SL 3 ATR, TP 2R: 3,5 trade/mg, win 50%, PF 1,06, W/L 11/9,
  5/7 tahun. **Gagal di uji 2022 - Jan 2025**: PF 0,95-1,01, 2023 -18 s.d. -30R, P_rasio vs juara 0,37-0,52; Setra +6 s.d. +11 R/thn.
  Edge sangat tipis (PF ±1,04 selama 12 tahun; negatif dengan slip +0,20 USD di uji). **GAGAL** (ide #29).
- **Hipotesis** (lahir setelah melihat semua periode, BUKAN bukti): portofolio K6 + RSI2 fade (saling melengkapi: MR kuat 2015-21,
  tren kuat 2022-26), risiko 1% masing-masing: 6 trade/mg, win 44%, PF 1,07, +10,4 R/thn, DD 42R (36%), W/L 7/12, 8/12 tahun untung
  (2019 -16, 2023 -17). Per periode PF 1,01 / 1,08 / 1,25. Perlu uji maju (ide #30).
- Kesimpulan: dalam jendela tetap 07:00-23:00 dengan biaya 0,40 USD, tidak ditemukan strategi yang memenuhi semua kriteria pemilik
  secara konsisten di periode pilih DAN uji. Edge intraday emas bergantung rezim: mean reversion di masa tenang, tren di masa volatil.

## 2026-10-31 · Kriteria longgar: win ≥ 35% + RR terjamin (`eksperimen/rr_scan.py`)
Kriteria (ditetapkan sebelum melihat hasil): win ≥ 35%, RR tercapai ≥ 1,5, PF > 1,05, ≥ 3 trade/mg, kalah beruntun ≤ 2 × menang
beruntun, mayoritas tahun untung. 3.956 kandidat: K6 (SL 1-2 ATR × TP 2/3/4/6R/tanpa), RSI2 fade (kuantil 30/35/40%, ± filter tren,
SL 1,5-3 ATR, TP 1,5/2/3R/tanpa), portofolio K6 + RSI2 (bobot RSI2 1 / 0,5). Seleksi 2015-2021.
- Lulus di 2015-2021: **1** (portofolio K6 SL 1,25 tanpa TP + RSI2 35% searah tren SL 3 TP 3R): pilih win 40%, RR 1,58, PF 1,05,
  W/L 8/16; **uji gagal** (W/L 5/21, P_rasio vs juara 0,77); Setra win 41%, RR 1,92, PF 1,35. 12 thn: win 39%, RR 1,69, PF 1,10,
  +12,1 R/thn, DD 48R (46% ekuitas pada 1%), 8/12 tahun.
- Pola: K6 punya RR ±2 tetapi win 32-35% dan hanya 2,3 trade/mg; RSI2 punya win ±50% tetapi RR ±1,05. Menaikkan TP tidak
  menaikkan RR K6 (exit nyata = tutup 23:00); gabungan keduanya berakhir di win ±39% / RR ±1,6 / PF ±1,04 di masa emas tenang.
- Kesimpulan: kriteria longgar pun tidak terpenuhi secara konsisten. GAGAL (ide #31).

## 2026-10-31 · Bot multi-strategi berbasis rezim: bisakah rezim dideteksi? (`eksperimen/rezim_bulanan.py`, `rezim_harian.py`)
- Rezim bulanan (efficiency ratio close harian × ATR D1/harga, ambang median 2015-2021), Jan 2015 - Okt 2026: TREN-VOLATIL 44 bln,
  SIDEWAYS-VOLATIL 42, TREN-TENANG 30, SIDEWAYS-TENANG 25. **82 pergantian dalam 141 bulan, rata-rata 1,7 bln, terpanjang 5 bln**;
  peluang rezim bulan depan = bulan ini 41%.
- Edge per rezim NYATA bila rezim diketahui di bulan yang sama (R bersih/bln): TREN K6 +1,4/+2,2 vs RSI2 -0,7/+0,6; SIDEWAYS-VOLATIL
  RSI2 +1,1 vs K6 -0,9. Pilihan sempurna 2016-2026: +380R vs K6 saja +67R, RSI2 saja +41R.
- Tetapi rezim BULAN SEBELUMNYA hampir tidak memberi informasi; pemilih rezim walk-forward: **-21R** (lebih buruk dari strategi tunggal).
- Pemilih harian (ER 5/10/20/40 hari, K6 bila tren, RSI2 bila sideways): tidak konsisten; aturan KEBALIKAN (kontrol) sering sama/lebih
  baik (N=40: pilih -5,2 vs kontrol +7,4 R/thn; uji +11,3 vs +0,9). Deteksi rezim dari harga = noise pada skala ini.
- Deteksi lewat performa strategi: dengan sd R per trade ±1,4 dan selisih edge ±0,1R, butuh ±500 trade (±2 tahun) untuk membedakan
  "edge hilang" dari "kalah beruntun biasa" (95%); rezim rata-rata hanya ±1,7 bulan (±20 trade).
- **Tahun analog** (bulan m tahun Y diprediksi dari tahun lalu paling mirip di bulan 1..m-1): arah benar 42/88 = 48% vs selalu "naik"
  53% → tanpa edge. Contoh pemilik 2021 vs 2025: korelasi return bulanan -0,17, arah sama 5/12 bulan, total -4% vs +66%.
  [lit] Musiman yang terbukti di literatur adalah bulan-kalender yang sama (Heston & Sadka 2008; Keloharju, Linnainmaa & Nyberg 2016,
  termasuk komoditas), bukan pemetaan tahun analog; untuk XAU intraday sudah diuji (ide #27, gagal).

## 2026-10-31 · Risiko 2 posisi/hari (K6 + RSI2) vs maks 1 posisi/hari (`eksperimen/dua_posisi.py`)
- Portofolio boleh 2 posisi: 41% hari trade punya 2 posisi (820 berlawanan arah, 242 searah); korelasi R harian -0,30.
  Keduanya kena SL di hari yang sama: 115 hari (4,4%, ±10×/thn). Risiko 1%+1%: rugi terburuk/hari -2,28%, DD 41%.
  Risiko 0,5%+0,5%: terburuk -1,14%/hari, DD 20%, total +61%.
- Versi "maks 1/hari, K6 diprioritaskan" yang sempat dihitung MEMAKAI INFORMASI MASA DEPAN (fill K6 belum diketahui jam 07:00) → dibuang.
- **Aturan sah (diputuskan 07:00): ada sinyal RSI2 → hanya RSI2 market (K6 tidak dipasang); tidak ada → pasang K6.**
  Risiko 1%: 4,2 trade/mg, win 47%, RR 1,22, PF 1,07, W/L maks 10/8, 9/12 tahun untung, rugi terburuk/hari -1,18%, kalah hari beruntun 8,
  DD 37% (majemuk 32%); per periode PF 1,03 / 1,10 / 1,17, R/thn +2,9 / +9,9 / +15,6. Per tahun: 2015 +2 · 2016 +3 · 2017 +10 · 2018 -4 ·
  2019 -5 · 2020 +4 · 2021 +10 · 2022 +28 · 2023 -24 · 2024 +24 · 2025 +16 · 2026 +14. Risiko 0,5%: DD 18,6%.
  Satu-satunya kandidat yang memenuhi kriteria awal pemilik (win ≥ 40%, PF > 1, ≥ 3/mg, beruntun seimbang, mayoritas tahun) di KETIGA
  periode, tetapi dirakit setelah melihat semua periode → status `perlu-data`, wajib uji maju (ide #34).

## 2026-10-31 · Penyetelan bot multi-strategi (`eksperimen/multi_setel.py`) · risiko disetujui pemilik: 0,5%
Aturan main ditetapkan sebelum melihat hasil: seleksi 2015-2021 (kriteria awal pemilik + skor tetangga), diterima hanya bila PF > 1 di uji &
Setra DAN P_rasio vs baseline ≥ 0,90 di uji. Grid 324: RSI2 kuantil 30/35/40% × SL 2/2,5/3 × TP 2/3R/tanpa · K6 SL 1,25/1,5 × TP 4R/tanpa ·
aturan {RSI2 dulu, RSI2 hanya searah tren, RSI2 hanya lawan tren}.
- Lulus 2015-2021: 95, semuanya "RSI2 dulu" (dua aturan lain 0).
- Terbaik menurut skor (RSI2 30% SL 2-3 TP 2R/tanpa, K6 SL 1,25 tanpa TP): PF 1,07-1,28 di ketiga periode, R/thn lebih tinggi
  (12 thn +11,8 vs +6,6), tetapi DD 51-71R vs 37R dan **P_rasio uji vs baseline 0,25-0,56** → TIDAK diterima. Baseline tetap.
- **BASELINE (ide #34)**: maks 1 posisi/hari; RSI2 H1 jam 07:00 ≤ kuantil 35% (43,76) → BUY market / ≥ 71,22 → SELL market, SL 3 ATR,
  tanpa TP; selain itu K6 (SL 1,5 ATR, TP 4R). Tutup 23:00. Risiko 0,5%: 12 thn 4,2 trade/mg, win 47%, RR 1,22, PF 1,07, +6,6 R/thn,
  DD 37R (17,2% ekuitas), CAGR ±3%, W/L 10/8, bulan positif 53%. Per periode PF 1,03 / 1,10 / 1,17.
- Penantang untuk uji maju bayangan: RSI2 30% SL 2,5 TP 2R + K6 SL 1,25 tanpa TP (12 thn PF 1,12, +11,8 R/thn, DD 51R, W/L 12/12).

## 2026-10-31 · Implementasi bot multi-strategi (ide #34, keputusan pemilik: lanjut, risiko 0,5%)
- `gold_bot.py`: mode MR (RSI2 ≤ 43,76 BUY / ≥ 71,22 SELL market, SL 3 ATR, tanpa TP) diprioritaskan; selain itu K6. hist kini
  menyimpan label strategi di indeks 7 (`analisis.py` disesuaikan). XAU_RISK_PCT default 0,5. Pesan, /status_xau, panduan anggota baru.
- Acuan riset `eksperimen/multi_mesin.py` (konstanta dibaca dari gold_bot). `riset/replay_xau.py`: **IDENTIK** Setra 380/380
  (MR 339, K6 41), Dukascopy 2015-2026 2.581/2.581 (MR 2.168, K6 413).
- Patokan kesehatan (`riset/baseline_xau.py`, 2022-skrg, urutan M1, R kotor): 1.077 trade, win 47,6%, +0,079R, PF 1,19, DD 30,5R,
  kalah beruntun 8. LIVE_START XAU 2 Nov 2026.
- Catatan bayangan: `riset/xau/bayangan.py` (baseline, MR saja, K6 saja, juara lama, PENANTANG RSI2 30% 38,49/74,72 SL 2,5 TP 2R +
  K6 SL 1,25 tanpa TP) vs catatan live, untuk uji maju riset Jumat.
- Fakta penting: ±84% trade adalah MR; K6 hanya pada hari RSI2 tidak ekstrem (±1 dari 6 trade).

## 2026-11-02 · Insiden: tidak ada sinyal 07:00 (feed Setra macet sejak Jumat malam) · perbaikan dipasang (persetujuan pemilik)
- Setra H1/5m/1m berhenti di Sabtu 31 Okt 04:59 WIB; pasar buka Senin 06:00 WIB (Dukascopy aktif, gap turun 3.966 → 3.869).
  Run 07:05 WIB sukses tetapi tanpa candle baru → tidak ada pesan. Sinyal seharusnya: BUY market MR (RSI2 1,8).
- Perbaikan `gold_bot.py`: (1) peringatan data macet (> 2 jam di hari bursa) ke chat pribadi, sekali per kejadian + pesan pulih;
  (2) sinyal 07:00 yang baru diproses ≥ 10:00 WIB = TERLAMBAT (tidak dikirim/dicatat); < 10:00 diberi catatan keterlambatan;
  (3) cadangan Dukascopy (M1 harian + tick per jam hari berjalan, BID, hanya prefiks berurutan tanpa lubang).
  Replay tetap IDENTIK (aturan terlambat hanya live). Diuji end-to-end pada kondisi nyata pagi ini dan simulasi 10:30 WIB.
- Temuan sampingan: API Setra (1.000 candle terakhir) tidak memuat 80 candle yang ada di file unduhan riset untuk rentang yang sama →
  ATR live bisa sedikit berbeda dari backtest (pagi ini SL 66,9 vs 71,0 USD). Ide #35.
- 09:05 WIB: cadangan Dukascopy kosong di GitHub Actions. Penyebab (kesalahan kode): file M1 harian diunduh berurutan mulai
  Jumat termasuk Sabtu (pasar tutup); Dukascopy lambat (12-17 dtk/file, 503) → satu timeout menghentikan semuanya (aturan tanpa
  lubang). Perbaikan: hanya jam pasar buka (lewati Sabtu, Minggu < 21:00 UTC, Jumat ≥ 22:00 UTC), file tick per jam bila ≤ 8 jam per
  hari, timeout 60 dtk + log HTTP. Uji: 3 candle (Senin 06:00-08:00 WIB) dalam 66 dtk meski ada 503. API Setra semua timeframe
  masih macet di Sabtu 04:59 WIB.

## 2026-11-02 · SL lebar & lot minimum (pertanyaan pemilik)
- SL MR 3 ATR hari ini 66,9 USD (ATR naik 16,5 → 22,3 karena gap akhir pekan). Median jarak SL MR: 2024 17 · 2025 30 · 2026 56 USD
  (p90 2026 108, maks 336). Dengan 0,01 lot (1 oz) modal ±1.100 USD → risiko ±6%/trade; risiko 0,5% butuh modal ±11.200 USD (2026).
- SL MR 1,5/2/2,5/3 ATR (12 thn): PF 1,07/1,08/1,08/1,07, win 37/42/45/47%, DD 51/42/35/37R, W/L 9/16 · 10/16 · 10/8 · 10/8.
  SL lebih sempit tidak menyelesaikan masalah lot minimum. **Keputusan pemilik: tetap SL 3 ATR**; saran lot otomatis → ide #36
  untuk riset Jumat 6 Nov.

## 2026-11-05 · Ide #37 SINYAL SUSULAN pada hari tanpa trade (permintaan pemilik, chat) · `eksperimen/susulan.py`
Hari tanpa trade = hari K6 dilewati (batas batal tersentuh): 454/3.039 hari (15%, ±0,7/mg); 91% tersentuh sebelum 09:00 WIB.
Model realistis jadwal bot: keputusan di candle pertama yang close 09:00/11:00/.../21:00 WIB setelah batal; masuk candle berikutnya;
tutup 23:00; maks 1 posisi/hari. 450 hari susulan. Seleksi 2015-2021 (skor tetangga SL × TP), uji 2022-Jan 2025, Setra.
- S1 ikuti tembusan, S2 fade tembusan palsu, S4 breakout ulang searah tren, S5 straddle OCO range baru: susulan PF < 1 di pilih
  dan/atau uji; gabungan P_rasio uji vs baseline 0,001-0,28 → GAGAL.
- **S3 mean reversion RSI(2) di jam keputusan** (ambang kuantil 35% jam keputusan 2015-2021: ≤ 25,41 BUY / ≥ 77,10 SELL, market,
  SL 3 ATR, TP 1R; ±92% masuk 09:00 WIB): susulan saja PF 1,10 / 1,88 / 0,81 (n 198 / 81 / 46).
  Gabung baseline: pilih +3,8 vs +2,9 · uji +15,9 vs +9,9 (P_rasio 0,992) · Setra +13,6 vs +15,6 R/thn (DD 21 vs 17R).
  12 thn: 4,8 trade/mg, win 48%, PF 1,08, +8,4 vs +6,6 R/thn, DD 31 vs 37R (DD 0,5% 14,4% vs 17,2%), W/L 10/9, 9/12 tahun;
  slip +0,20 USD uji +11,7 vs +6,2. Per tahun gabung: 2015 +7 · 2016 +8 · 2017 +13 · 2018 -7 · 2019 0 · 2020 -4 · 2021 +10 ·
  2022 +34 · 2023 -10 · 2024 +22 · 2025 +19 · 2026 +8.
  Tetangga (32 varian, kuantil 35/50% × SL 1-3 × TP 1/2/4/tanpa): gabung uji P 0,88-0,99 SEMUA lebih baik dari baseline;
  Setra campuran (SL 1-1,5 + TP ≥ 2R lebih baik, SL 3 lebih buruk) — memilih varian menurut Setra = memilih pasca-lihat.
- Status: lolos tahap 1-2 (uji P 0,99, tetangga stabil); tahap 3 Setra sedikit lebih buruk dari baseline dengan sampel kecil
  (46 trade) → `perlu-data`. Menunggu keputusan pemilik (pasang langsung vs bayangan dulu; ±0,7 trade/mg → 20 trade ±7 bulan).

## 5 Nov 2026 — Optimasi susulan S3 (susulan_opt.py)
- Grid 2700 kombinasi: kuantil 0,25-0,50 × SL 1-3 ATR × TP 1/1,5/2/3/tanpa × masuk market/limit 0,25 ATR ×
  batas keputusan 09:00/≤13:00/≤21:00 WIB × filter tren (tanpa/searah/lawan). Dipilih HANYA di 2015-2021 atas hasil GABUNGAN
  (MR + K6 + susulan), kriteria pemilik + skor tetangga.
- 10 teratas pilih semuanya: limit, SL 1 ATR, hanya jam 09:00, searah tren. Di uji 2022-Jan 2025 GAGAL semua
  (susulan PF 0,67-1,05; P vs baseline 0,14-0,54) → optimasi pilih = overfit, DIBUANG.
- S3 asli (q35%, market, SL 3, TP 1R, semua jam keputusan ≤21:00 WIB, tanpa filter) tetap kandidat paling kokoh.
  Gabungan 12 thn vs baseline: 4,8 vs 4,2 trade/mg; win 48 vs 47%; PF 1,08 vs 1,07; +8,4 vs +6,6 R/thn; DD 31 vs 37R
  (0,5%: 14,4 vs 17,2%); W/L 10/9 vs 10/8; 9/12 thn. Pilih +3,8 vs +2,9; uji +15,9 vs +9,9; Setra +13,6 vs +15,6.
  Susulan sendiri dalam gabungan: 325 trade, win 56%, RR 0,97, PF 1,21, +21R (12 thn).
- Status tetap `perlu-data`; menunggu keputusan pemilik (pasang vs bayangan).

## 5 Nov 2026 — Susulan S3 DIPASANG (pilihan pemilik: pasang langsung; live 6 Nov 2026)
- gold_bot.py: langkah 5 GoldEngine (sus_wait setelah "skip", keputusan sekali di jam UTC 1,3,..,13; pend mode "SUS" market,
  SL 3 ATR, TP 1R, strat "SUS"); SUS_LATE_S 1 jam (live saja). Templat: 🔁 SINYAL SUSULAN, terlambat susulan, urutan bubble
  (dilewati sebelum susulan). commands.py: rekap per strategi + /status_xau + PANDUAN_XAU. multi_mesin.trades_sus + baseline(sus=).
- replay_xau: xau.json 425/425 (MR 339 K6 41 SUS 45) IDENTIK; xau_panjang 2906/2906 (MR 2168 K6 413 SUS 325) IDENTIK.
  (xau_sambung beda 1 = posisi MR terbuka di ujung data 30 Okt, sudah ada sebelum susulan; bukan beda mesin.)
- Simulasi live per run (28 Okt 2026): 07:09 order K6 → 09:09 dilewati + susulan BUY → 23:09 tutup −0,20R; run 09:09 terlewat → TERLAMBAT.
- bayangan.py: menu "Tanpa susulan"; baseline_xau.py: patokan kesehatan termasuk susulan.

## 5 Nov 2026 — Ide #38 "revenge" setelah kena SL (revenge.py, pertanyaan pemilik)
- Posisi ke-2 hari yang sama setelah SL, lot sama; keputusan di jam run berikutnya (close 09:00..21:00 WIB), market, tutup 23:00.
  942 SL dalam 12 thn, 763 bisa di-revenge. 24 varian (arah sama/balik × syarat tanpa/RSI2 × SL 1,5/3 × TP 1R/2R/tanpa).
- Hasil gabungan 12 thn: SEMUA di bawah baseline (+8,4 R/thn); terbaik "balik, SL 3, tanpa TP" +7,8 (DD 33R). P uji vs baseline
  0,01-0,56 (tidak ada yang ≥ 0,90). Revenge searah: PF 0,65-0,84 (12 thn), DD naik hingga 78R. Revenge berbalik: bagus HANYA di
  Setra (+20-25 vs +13,6; PF 1,1-1,4) tetapi rugi di 2015-2021 & 2022-Jan 2025 → khas rezim tren 2025-2026, bukan edge.
- Status: `ditolak`. Tetap maks 1 posisi/hari. "Balik" boleh dicek ulang bila data Setra berlipat (bayangan).

## 5 Nov 2026 — Ide #38b revenge DENGAN DIAGNOSA (revenge_diag.py, koreksi pemilik)
- Setelah SL (< 23:00), di jam run berikutnya bot menilai kenapa gagal lalu memilih aksi sama/balik/lewati (lot sama, market,
  SL 3 ATR, tanpa TP). Diagnosa ditetapkan sebelum melihat hasil: strategi gagal (FADE=MR/SUS, K6) × tren EMA200 / kecepatan SL
  (≤ 2 jam) / harga lanjut vs kembali dari SL / RSI2 / range hari ≥ 2,5 ATR. Aturan per sel dipilih di 2015-2021.
- Langkah 1: tanda rata-rata R per sel BERBALIK antar periode (mis. FADE gagal → balik: pilih +0,00..+0,05, uji -0,07..-0,22,
  Setra +0,09..+0,13; FADE → sama kebalikannya). Diagnosa tidak memprediksi arah revenge secara konsisten.
- Langkah 2 (5 aturan): pilih +4,7..+6,1 vs +3,8 baseline; uji +9,3..+11,1 vs +15,9 (revenge PF 0,66-0,78); Setra +17,9..+21,5
  vs +13,6; 12 thn +8,1..+9,2 vs +8,4. P uji 0,01-0,08 → GAGAL. Pola: 2015-21 & Setra suka "balik", 2022-Jan 2025 suka "sama"
  = bergantung rezim; belum ada detektor rezim yang terbukti (lih. ide #29-#33).
- Status: `ditolak`. Bot tetap maks 1 posisi/hari.

## 5 Nov 2026 — Ide #39 SESI TAMBAHAN 23:00-07:00 WIB (sesi2.py, usulan pemilik; sesi 1 tidak diubah)
- Dekomposisi log-return %/thn (2015-21 / 2022-Jan25 / Setra): sesi 1 07-23 WIB +0,5/+2,9/+3,4; sesi 2 23-07 hari kerja
  +3,5/+8,8/+15,0 (hampir semua di candle close 06:00 & 07:00 WIB; close 04:00 negatif = rollover); gap akhir pekan ±2,1.
- Sesi 2 (masuk 23:00, tutup 07:00, lewati malam Jumat, biaya 0,40 + swap long 0/0,3/0,6 USD/oz/malam; 5 arah × SL × TP = 45):
  di 2015-2021 SEMUA rugi (PF 0,74-0,87 walau swap 0). Swap 0: terbaik "long tren H1 SL 3" gabung 12 thn +9,5 vs +8,4,
  uji +22,6 vs +15,9 (P 0,95), Setra +24,7 vs +13,6, DD 32R — tetapi pilih -0,1 vs +3,8. Dengan swap 0,6: gabung 12 thn
  +4,4, pilih -6,5 (P 0,66). MR RSI2 di 23:00 (2 arah / long) rugi di semua periode.
- Long 05:00→07:00 WIB: Dukascopy +0,52/+0,63 USD kotor (2015-21/2022-25) tetapi Setra -0,03 → efek spread rollover di data BID
  Dukascopy, bukan edge yang bisa ditradingkan.
- Kesimpulan: "kenaikan malam" = tren naik emas 2022-2026 + artefak spread, bukan pola yang bertahan; sesi 2 hanya untung di
  pasar bull dan bergantung swap broker. Status `ditolak` (dicatat: bila pemilik ingin taruhan tren naik jangka panjang,
  itu keputusan alokasi/investasi, bukan edge intraday).

## 5 Nov 2026 — Statistik lengkap bot live + celah (statistik_live.py, celah_uji.py; permintaan pemilik)
- Live (MR+K6+SUS, 12 thn, bersih, M1): R/trade +0,015/+0,064/+0,054 (2015-21/2022-Jan25/Setra). MR BUY +0,052 (12t) vs
  MR SELL -0,010; K6 BUY +0,171 vs K6 SELL -0,064; SUS +0,064 (Setra -0,075). Biaya 0,40 USD = 12,9 / 8,4 / 2,9 R/thn
  (2015-21 biaya memakan 78% R kotor karena ATR kecil). DD terdalam -30,7R (Mei 2023-Feb 2024); DD sekarang -21,2R sejak
  Apr 2026 (dasar Agu 2026) belum pulih. Rabu/Kamis terbaik, Selasa terburuk (2/3 periode negatif).
- Segmen lemah 3/3 periode: K6 SELL; MR SELL RSI 71,22-85; MR ATR rel 1,0-1,25 (tidak monoton = kemungkinan acak).
  Catatan: ±57 segmen diperiksa → ±7 lemah-3/3 diharapkan secara acak; ditemukan 3 → harus diuji sebagai aturan.
- Uji aturan (R/thn 2015-21 · uji · Setra · 12t; baseline +3,8 · +15,9 · +13,6 · +8,4):
  A1 MR SELL ≥ X lalu sisanya K6: X75 +8,0·+17,1·+18,2·+11,9 (P uji 0,61) · X80 +5,6·+26,3·+14,4·+12,3 (0,95) ·
  X85 +10,4·+24,7·+13,9·+14,6 (0,87; DD 25R) · X90 +6,4·+25,5·+14,3·+12,6 (0,78). Semua tetangga lebih baik, Setra ≈ baseline.
  A2 (sisanya tanpa trade) lebih lemah (+9,1..+10,6). B K6+susulan hanya tren naik: P uji 0,27 → ditolak. C A1+B: Setra +22,3
  tetapi uji +23,4 (P 0,82), 3,7 trade/mg.
- Ide #40 = A1 (pilih-saja juga memilih X=85: pilih +10,4 tertinggi). Tahap 2 P 0,87 (X80 0,95), tetangga stabil; Setra tidak
  lebih baik. Risiko: aturan asimetris memihak tren naik emas 12 thn. Status `perlu-data` / menunggu keputusan pemilik.

## 5 Nov 2026 — Ide #41 PEMBAGI TUGAS (strategi saling menutup celah; pembagi.py, gagasan pemilik)
- Tiap hari (07:00) masuk sel kondisi; tiap sel diberi MR / K6(+susulan) / kosong terbaik di 2015-2021, diuji sesudahnya.
- R/thn 2015-21 · uji · Setra · 12t (baseline +3,8 · +15,9 · +13,6 · +8,4; 4,8 trade/mg):
  L1 RSI (7 sel) +11,2 · +12,2 · +6,8 · +10,8 (3,4/mg; P uji 0,43) · L2 RSI×tren (14) +13,8 · +13,3 · -3,8 · +11,0 (P 0,56) ·
  L3 RSI×tren×ATR (42) +20,6 · +8,5 · +4,4 · +15,0 (P 0,27) · L4 ×hari (202 sel, hanya 2 aktif) P uji 0,03.
- Pola klasik overfit: makin banyak sel → makin bagus di data pemilihan, makin buruk di data baru; trade/mg turun (sel "kosong").
  Pembagian sempit berdasar alasan (ide #40: 1 sel, dialihkan ke K6, uji tetangga) lebih kokoh daripada pembagi penuh.
- Status `ditolak` (versi otomatis banyak sel). Arah lanjut: penutup celah diuji juga di pasar lain (mis. XAG/USD) sebelum dipasang.

## 5 Nov 2026 — Ide #40b penutup celah sumber edge berbeda (celah_momentum.py) + persiapan uji perak
- Hari RSI2 71,22..X diberi BUY momentum (SL 3 ATR, TP 2R/tanpa; semua hari / hanya tren naik) vs K6 (ide #40):
  momentum terbaik X85 tren naik TP2 +6,9 · +21,6 · +13,9 · 12t +11,8 (P uji 0,85) < ide #40 X85 +10,4 · +24,7 · +13,9 · +14,6.
  Momentum polos lebih buruk (12t +6,8..+9,6). → K6 tetap penutup celah terbaik. #40b `ditolak`.
- Poin "strategi sumber edge berbeda": bot sudah trade ±4,8 dari 5 hari/mg → hampir tidak ada hari kosong; strategi baru hanya
  bisa menggantikan sel strategi lain (= pembagi tugas, ide #41) atau membuka posisi ke-2 (ditolak pemilik: maks 1/hari).
- Uji silang PERAK (XAG/USD) untuk ide #40: Dukascopy tidak bisa dijangkau dari sesi chat 5 Nov 15:20 WIB (connection reset,
  juga untuk XAU). Skrip siap: riset/unduh_xag.py + riset/xau/eksperimen/uji_xag.py → dijalankan di riset Jumat 6 Nov.

## 5 Nov 2026 — Ide #40 DIPASANG (pemilik: "push sekarang dan ubah bot live"; live 6 Nov 2026)
- gold_bot.py MR_SELL 71,22 → 85 (hari RSI2 71,22-85 → K6, otomatis lewat cabang yang sama). replay_xau: xau.json 413/413
  (MR 270 K6 76 SUS 67) & xau_panjang 2813/2813 (MR 1597 K6 699 SUS 517) IDENTIK.
- Ekspektasi baru (STRATEGI.md): 12 thn +14,6 R/thn, PF 1,15, DD 25R (12% @0,5%), CAGR +7,2%, 4,6 trade/mg, 8/12 thn untung.
  Kelemahan: P uji 0,87; Setra ≈ sama; 2026 berjalan -2 vs +8; asimetris. baseline.json diperbarui (2022+: PF 1,27, DD 18,7R).
- bayangan.py + menu "MR SELL lama 71,22"; uji_xag.py membandingkan bot live vs 71,22 di perak (riset lanjutan, PROSEDUR).

## 5 Nov 2026 — Kenapa 2026 lebih lemah setelah ide #40 (pertanyaan pemilik)
- Hari yang berubah (RSI 71,22-85; ±50/thn): versi baru lebih baik 8 dari 12 tahun (+2..+26R), lebih buruk 2015 (-13), 2021 (-12),
  2022 (-4), 2026 (-10). 2026: emas turun dari 5.387 (Mar) ke 3.997 (Okt) → SELL di jenuh beli ringan justru untung tahun ini.
- Diuji: ambang 85 hanya bila tren D1 (EMA 50/100/200 hari) naik → 12 thn +14,3..+14,9, P uji 0,95-0,97, tetapi 2026 tetap
  -2..-5 → tidak memperbaiki 2026; tidak dipasang (menambah aturan demi 1 tahun = overfit).

## 5 Nov 2026 — Ide #42 "baik tiap tahun, tidak condong BUY" (simetris.py; permintaan pemilik, riset literatur)
- Sumber: Connors & Alvarez (2008) RSI(2) + filter MA 200 hari & cermin short; RSI adaptif persentil bergulir (TradingView
  Adaptive RSI / RSI Median Deviation); saklar rezim ADX harian histeresis 20/30 (Top Gun Fast 1, MQL5); Unger Academy (tren &
  MR emas saling menyeimbangkan; fade high/low hari sebelumnya). Pilih 2015-2021 (skor = R/thn × porsi tahun untung), uji sesudahnya.
- R/thn 2015-21 · uji · Setra · 12t | tahun+ | terburuk | sd tahunan (bot live: +10,4 · +24,7 · +13,9 · +14,6 | 8/12 | -6 | 17,3):
  C Connors cermin MA100 b30 kuat85 (TERPILIH di pilih): +9,9 · +24,0 · +22,4 · +15,5 | 9/12 | -14 (2020) | 15,8 | P uji 0,45, P Setra 0,84
  C MA200 b30 kuat85: +7,5 · +19,8 · +25,9 · +13,5 | 10/12 | -10 (2020) | 12,3 | P uji 0,26, P Setra 0,92
  C MA50: 12t +12,3, Setra +20,6. Tetangga C (MA 50/100/200) semua Setra +20..+26 vs +13,9; 2015 +11..+16, 2026 +14..+20
  (bot live -6 / -2). P (persentil bergulir): 12t +8,1..+11,8, buruk. X (ADX): 12t +11,5..+14,6, sd 18-20 (tidak lebih rata).
- Kesimpulan: Connors cermin = kandidat terbaik untuk tujuan pemilik (tahun turun emas jadi untung, profil tahunan lebih rata),
  tetapi di 2022-Jan 2025 tidak lebih baik (P 0,26-0,45) dan 2020 rugi -10..-14. Status `perlu-data`; bayangan menu
  "Connors MA200/MA100 (#42)" (multi_mesin.sinyal_connors). Bot live tidak diubah (pemilik: pakai bot sekarang).
- Antrian lanjutan (Jumat): #43 fade high/low hari sebelumnya (Unger) sebagai sumber edge baru; #44 Connors + saklar ADX
  (atasi 2020); #45 ukuran posisi target-volatilitas agar R tahunan lebih rata; uji silang perak untuk #42.

## 5 Nov 2026 — Ide #42b HIBRIDA bot live + Connors cermin (hibrida.py, permintaan pemilik)
- Tren D1 naik → aturan MR live persis (≤ 43,76 / ≥ 85); turun → cermin (SELL ≥ 100-b, BUY ≤ 100-kuat); sisanya K6+susulan.
- R/thn 2015-21 · uji · Setra · 12t | tahun+ | terburuk (live +10,4 · +24,7 · +13,9 · +14,6 | 8/12 | -6):
  MA100 SELL≥70 BUY≤15 (TERPILIH di pilih) +9,4 · +28,6 · +23,2 · +16,5 | 9/12 | -8 | DD 28R | P uji 0,68, P Setra 0,86
  MA100 SELL≥70 BUY≤10 +8,6 · +28,8 · +17,9 · +15,2 · MA200 SELL≥70 BUY≤15 +5,8 · +21,4 · +25,4 · +12,8 | 11/12 | -1 | sd 12,7.
  Cermin dengan SELL ≥ 56,24 (= cermin persis 43,76) buruk (P uji 0,03-0,28).
- MA100: 2015 +18 (live -6), 2026 +14 (-2), 2020 +2, 2021 -8, 2018 -7. Tidak ada yang P ≥ 0,90 → `perlu-data`; bayangan
  "Hibrida MA100/MA200 (#42b)" (multi_mesin.sinyal_hibrida). Menunggu keputusan pemilik.

## 5 Nov 2026 — Ide #42b HIBRIDA MA100 DIPASANG (pilihan pemilik "1"; live 6 Nov 2026)
- gold_bot.py: TREND_D1_N 100, MR_SELL_TURUN 70, MR_BUY_TURUN 15; SMA dari close 07:00 (state["c07"] 150 hari + bibit
  gold_c07_seed.json 450 close Setra Feb 2025-Okt 2026; replay hanya rows). Pend MR + "d1"/"ma"; bubble menampilkan tren harian.
  multi_mesin.sinyal_live = sinyal_hibrida (konstanta dari gold_bot); baseline default = live.
- replay_xau: xau.json 413/413 (MR 253 K6 93 SUS 67) & xau_panjang 2811/2811 (MR 1541 K6 753 SUS 517) IDENTIK. Simulasi live
  (1000 candle + bibit) MA = MA data penuh. baseline.json diperbarui. Ekspektasi 12 thn +16,5 R/thn, PF 1,16, DD 28R, 9/12 thn.
- Bayangan: "Tanpa hibrida (#40 saja)", "Hibrida MA200 (#42b)", Connors MA100/MA200, MR SELL lama 71,22.

## 6 Nov 2026 — Riset mingguan (Jumat 6 Nov 2026 WIB)
- Data: Setra 11.480 candle s.d. 5 Nov 2026 16:00 UTC; Dukascopy 70.043 candle 2015 - 4 Nov 2026 (proxy Dukascopy sering
  terputus; semua bulan lengkap). replay_xau: xau.json 462/462 (MR 284 K6 106 SUS 72) & xau_panjang 2814/2814 IDENTIK.
- Uji maju (bayangan.py, sejak 2 Nov 2026, 3 trade): BASELINE -3,02R (3 SL; data final memberi MR SELL 2 Nov) · Tanpa hibrida
  (#40 saja) -1,52R · K6 saja +0,49R · Juara lama OCO +5,44R (4 trade) · LIVE catatan bot -1,11R kotor (+0,89 / -1 / -1).
  Terlalu sedikit untuk menilai (syarat ≥ 6 minggu & ≥ 20 trade).
- TEMUAN: sinyal live 2 Nov 2026 BERBEDA dengan backtest. Setra macet Senin pagi → bot memakai cadangan Dukascopy dan mencatat
  MR BUY (RSI2 1,8, ATR 22,3, entry 3.898,06). Data final Setra dan Dukascopy memberi RSI2 80,5 pada candle yang sama → MR SELL
  (-1R). Live kebetulan untung (+0,89R). Penyebab di jalur fetch_dukascopy belum bisa direproduksi (Dukascopy connection reset
  dari sesi riset). Dicatat sebagai ide #47 (audit cadangan, prioritas 1).
- Ide #36 saran lot (ide36_lot.py): jarak SL + biaya per 0,01 lot (Setra Feb 2025-skrg) median 39 USD (MR 47, K6 22, SUS 50),
  p90 77; 2026 median 53 (MR 58, p90 109). Modal 1.000 USD → 100% sinyal butuh peringatan, risiko 0,01 lot median 3,9%
  (maks 34%); 5.000 → 72% (median 1,0%); 10.000 → 35% (0,6%); 20.000 → 6%; 50.000 → 0,5%. Simulasi majemuk Feb 2025-skrg:
  ideal 0,5% +26%; lot bulat-bawah + terima lot minimum: 1.000 USD +146% DD 43%, 10.000 +28% DD 7%, 20.000 +23% DD 7%;
  + lewati: 10.000 +13% (108 sinyal dilewati). Rancangan & usulan perubahan bot di laporan. Status `lolos` (menunggu pemilik).
- Ide #46 keluar MR lebih awal (Connors; ide46_mr_keluar.py) R/thn 2015-21 · uji · Setra · 12t (BASELINE +9,4 · +28,6 · +21,4 ·
  +16,2): E-RSI 50/60/70/80/90 -0,4/-1,1/-0,7/+0,9/+4,2 di pilih; terbaik E-RSI 90 +4,2 · +31,2 · +10,7 · +12,3 (P uji 0,89,
  P Setra 0,09); E-SMA 5/10 -1,1/0,0 di pilih. Win MR naik 49% → 61-64% tetapi RR turun 1,27 → 0,9. GAGAL tahap 1.
- Uji silang PERAK ide #40 (uji_xag.py, uji_xag_a2.py; 69.916 candle XAG 2015 - Okt 2026, harga x80): seluruh bot rugi di perak
  (bot live PF 0,80, -22 R/thn @2 USD). X85 vs 71,22 R/thn 2015-21 · uji · Setra · 12t @2 USD: -33,0 · -15,4 · -4,9 · -24,2 vs
  -26,0 · -7,4 · -14,5 · -19,4 → X85 lebih baik hanya 1/3 periode, 12 thn lebih buruk (juga @1 & @3 USD). Kriteria PROSEDUR
  (≥ 2/3 periode + 12 thn) GAGAL → usulan ke pemilik: kembali ke 71,22. Nuansa: SELL RSI 71-85 juga negatif di perak (-4,2
  R/thn, semua periode @2 USD) dan "A2" (hari itu tanpa trade) lebih baik dari keduanya; yang buruk adalah penggantinya (K6/SUS
  -9,0 R/thn). Karena sistem tidak punya edge di perak, ini bukti lemah; keputusan di pemilik.

## 6 Nov 2026 — Ide #48 OCO juara lama sebagai UTAMA + strategi live sebagai tambahan (oco_utama.py, pertanyaan pemilik)
- Pemicu: bayangan minggu pertama OCO +5,44R (4 trade) vs live -1,11R (3 trade) — sampel terlalu kecil untuk menilai.
- 12 thn (R/thn 2015-21 · uji · Setra · 12t): OCO saja -25,2 · -0,0 · +29,3 · -10,6 (PF 0,94, DD 226R, kalah beruntun 21,
  untung 4/12 thn: hanya 2020, 2024, 2025, 2026) vs bot live +9,4 · +28,6 · +23,2 · +16,5.
- OCO + MR hibrida live: +6,4 (12t), DD 83R; OCO + MR hanya RSI ekstrem (b 5-30): -12,7..-2,7. Semua P uji vs live ≤ 0,08.
- Kesimpulan: OCO hanya unggul di rezim volatil 2025-2026; menjadikannya utama merugikan 2015-2023. `ditolak`. Bayangan
  "Juara lama (OCO)" tetap dipantau.

## 6 Nov 2026 — Ide #47 perbaikan jalur cadangan data (sinyal salah arah Senin 2 Nov)
- Log GitHub Actions run 2 Nov 02:33 UTC: sinyal MR BUY, close 07:00 = 3.898,06 (= candle Dukascopy Min 23:00 UTC, file tick
  normal: O 3.869,06 H 3.902,05 L 3.869,06 C 3.898,06), RSI2 1,8, ATR 22,31. State 00:05 & 02:06 UTC: last_ts / stale_warn =
  candle Setra **Jumat 21:00 UTC** (jam tutup pasar musim panas AS = 17:00 ET), candle yang tidak ada lagi di Setra sekarang.
  Setra sekarang s.d. Jum 20:00 UTC + Dukascopy Min 23:00 → RSI2 80,3 (SELL). Isi candle buruk tidak bisa direkonstruksi persis
  (satu candle saja tidak cukup untuk RSI 1,8) → ujung data Setra yang macet tidak bisa dipercaya.
- Perbaikan gold_bot.py: (1) _jam_tutup (zona America/New_York: 17:00 ET harian, Jumat ≥ 17:00 s.d. Minggu < 18:00) membuang
  candle Setra & Dukascopy di jam tutup; _pasar_buka/_tepi_pekan ikut ET (otomatis pergantian musim). (2) Setra macet → 48 jam
  terakhir Setra diganti Dukascopy bila cadangan melewati ujung Setra (selain itu sambung seperti dulu). (3) state cad_log
  (≤ 30 candle) & cad_aktif; pesan sinyal diberi "ℹ️ data cadangan Dukascopy, cocokkan dengan chart broker".
- Uji: replay_xau IDENTIK (filter hanya di jalur live; data riset Setra 0 candle jam tutup). Simulasi 2 Nov dengan Dukascopy
  nyata + candle buruk sintetis: cara lama RSI2 38,0 (BUY, salah), cara baru 79,8 (SELL = data final).

## 6 Nov 2026 — Ide #49 meta-strategi ADAPTIF walk-forward (adaptif.py, pemilik: "adaptif di semua kondisi, tanpa tahun minus")
- Tiap awal bulan pilih strategi menu dengan R bersih terbaik N bulan terakhir (masa lalu saja). N 1/3/6/12, ± syarat > 0.
- Hasil (R/thn · tahun minus · terburuk): N1 +5,7 · 3 · -17; N3 +8,3 · 4 · -23; N6 +12,8 · 3 · -16; N12 +7,9 · 5 · -13.
  Semua LEBIH BURUK dari strategi tetap: live hibrida MA100 +16,2 · 3 · -8; hibrida MA200 +12,6 · **1 · -1** (2015 -1;
  2018/2021/2023 ±0); Connors MA200 +13,2 · 2 · -10. Memilih menurut kinerja terakhir = terlambat & berganti-ganti (whipsaw).
- Kesimpulan: adaptasi harus dari KEADAAN PASAR (tren harian, seperti hibrida), bukan dari kinerja terakhir. #49 `ditolak`.
  Hibrida MA200 paling dekat ke target "tanpa tahun minus" (dipilih setelah melihat semua tahun → tetap perlu uji maju).

## 6 Nov 2026 — PROGRAM TAMBAL-CELAH putaran 1 (pemilik: sistem yang untung di SEMUA tahun dulu, lalu optimasi)
- Bedah celah hibrida MA200 (celah_ma200.py): 2015 -1 (MR-naik -12,4 = MA200 belum terbentuk ±10 bln pertama → efek data awal);
  2018 +0 & 2021 +0 = rezim mendatar di sekitar MA200 (hanya 39%/30% hari di atas MA200; trade dekat MA 0-2% dan saat sering
  menyeberang MA rugi di tahun lemah); 2023 +0 = tren kuat (ADX 27) → MR rugi dua arah. Bulan terburuk: 2018-09, 2025-12, 2021-01.
- Penambal (tambal1.py): zona netral 1% → aturan ketat 2 arah: 11/12 thn+, 2016-2026 semua positif, 12t +14,9, DD 22R;
  zona 1% → K6 saja: 12t +16,2, Setra +28,7. Zona 2-3% gagal; kemiringan MA200 (10/20/40 hari) lebih buruk (12t +9,5..+11,0).
- Ide #50 `perlu-data`; #51 data 2004-2014 (unduh terputus, 41 bulan) → putaran berikutnya di riset Jumat (PROSEDUR).
- 6 Nov 2026 14:50 WIB: data XAU H1 Dukascopy 2004-2014 lengkap (132 bulan, 68.237 candle; 2013-2014 ±5.950/thn) disimpan di
  riset/data/xau_dukascopy_h1_2004_2014.json.gz (+ riset/gabung_xau_lama.py). Riset Jumat tidak perlu mengunduh.
- 6 Nov 2026: pembagian data baru (pemilik): Langkah 1 uji apa adanya di 2004-2014 (sekali, Jumat 13 Nov); Langkah 2
  walk-forward berlabuh 2004-2026 (uji per 2 tahun, 2011-2026 semua tahun hasil uji). Ditulis di PROSEDUR.

## 10 Nov 2026 — Ide #52 SUSULAN WAJIB (tiap hari order pagi batal harus ada sinyal; susulan_wajib.py, permintaan pemilik)
- Pemicu: Selasa 10 Nov K6 BUY STOP batal (batas 4.133,25 tersentuh candle 07-08), keputusan susulan 09:00 RSI2 41,0 → tanpa
  susulan (sesuai aturan; bot & replay sama). Fakta: susulan S3 live sudah muncul di 70% hari batal (513/731, 12 thn).
- 200 varian (S3 + pengisi / satu strategi untuk semua hari batal; pengisi MR50/IKUT/FADE/D1/OCO × SL × TP), dipilih 2015-21.
  Terbaik: S3 + IKUT (arah tembusan, market) SL 2 ATR tanpa TP: gabung 12t +17,5 vs +16,5, pilih +12,0 vs +9,4, uji +27,6
  vs +28,6, Setra +21,8 vs +23,2, 10/12 thn, P uji 0,28 / Setra 0,33. S3 + OCO SL 1,5: 12t +17,9, uji +24,4, Setra +23,7.
- Pengisi saja (218 hari, ±0,35 trade/mg): IKUT SL2 2015-21 win 48% PF 1,28 tetapi 2022-Jan25 PF 0,88 dan Setra PF 0,77
  (-1,0 & -1,5 R/thn); OCO & TP 1,5 sama polanya → untung hanya di periode pemilihan. Status `perlu-data`/keputusan pemilik:
  100% cakupan bisa dipenuhi dengan biaya kecil di era terbaru, bukan peningkatan.

## 10 Nov 2026 — Ide #53 PENGISI BEBAS hari batal tanpa S3 (pengisi_bebas.py, pemilik: riset bebas & kreatif)
- 457 hari pengisi 2004-2026. Aturan "jika fitur > median maka arah A selain itu B" (10 fitur × 6 arah × 6 arah) + 6 aturan
  tetap × SL 1/1,5/2/3 × TP 0,3/0,5/0,75/1/1,5/2/tanpa = 8.568 kombinasi. Pilih 2015-21; konfirmasi 2004-14 (data baru) & 2022+.
- 15 teratas pilih (+0,33..+0,54 R/trade, semua SL 1 ATR tanpa TP, win 33-38%) RUGI di 2004-14 (-0,09..-0,46) dan 2022+.
  Dari 200 teratas: positif di 2004-14 48, 2022-Jan25 20, Setra 51, KETIGANYA 0. Semua kombinasi: positif 22% (2004-14),
  13% (2015-21), 14% (2022-Jan25), 42% (Setra). TP kecil (win tinggi) kalah oleh biaya.
- Kesimpulan: hari "order batal + RSI tidak ekstrem" tidak punya edge yang bisa ditemukan dari fitur harga; memaksa sinyal di
  hari ini = membayar biaya. `ditolak`. 2004-2014 dipakai sebagai konfirmasi (tidak untuk memilih).

## 10 Nov 2026 — Ide #54 PUSTAKA STRATEGI KLASIK (pustaka.py; pemilik: keluar dari RSI/EMA)
- 20 strategi (inside bar, turtle soup, fraktal Bill Williams, alligator, fibonacci 61,8, profil waktu TPO/POC sbg proksi volume
  profile [3 varian], donchian, NR7, bollinger fade & squeeze, supertrend, pivot R1/S1, PDH/PDL soup, heikin-ashi, MACD,
  ichimoku, parabolic SAR, stochastic) × SL 1/2 ATR × TP 0,5/1/2/tanpa; pilih 2015-21; konfirmasi 2004-14, 2022-Jan25, Setra.
- PENGISI hari batal: 0/20 untung di semua periode. Pengikut tren (alligator, supertrend, ichimoku, TPO terima di luar VA
  [PF 1,92, cakupan 20%]) untung di 2004-14, 2015-21 & Setra tetapi RUGI di 2022-Jan25 (-2,2..-7,2 R/thn).
- MANDIRI jam 07:00: 1/20 — bollinger fade (close di luar pita 2σ → lawan, SL 2 ATR tanpa TP) +1,8/+1,9/+1,7/+7,5, PF 1,43,
  tetapi hanya 4% hari dan 91% sudah = hari MR live searah (strategi sama, bukan sumber baru). Bollinger squeeze OCO 3/4
  periode (+7,3/+5,9/+0,5/-3,6). Turtle soup 3/4. Lainnya rugi di ≥ 2 periode (fibonacci, pivot, stochastic, NR7 terburuk).
- Belum diuji (riset lanjutan): volume profile ASLI (butuh volume tick Dukascopy, unduh ulang), Elliott wave (tidak bisa
  dimesinkan secara pasti; hanya proksi swing/fraktal). Antrian: #55 diagnosa kenapa pengikut tren gagal 2022-Jan25 di hari
  pengisi (rezim suku bunga/ATR?), #56 bollinger squeeze sebagai strategi tambahan hari tanpa sinyal, #57 volume tick.

## 10 Nov 2026 — Ide #58 KOMBINASI 2-4 indikator klasik (kombinasi.py, kombinasi_integrasi.py; gagasan pemilik)
- 16 komponen suara (ALG, ST, ICH, SAR, MACD, HA, TPO ikut/fade, BB fade, stoch fade, turtle soup, PDH/PDL soup, RSI2 30/70
  fade, EMA200, D1 SMA100, CLV) × kombinasi 2-4 yang SEPAKAT × SL 1/2 × TP 0,5/1/2/tanpa. Pilih 2015-21; konfirmasi 2004-14,
  2022-Jan25, Setra; uji pembanding = porsi lolos 100 teratas vs semua.
- PENGISI hari batal: 0% (100 teratas) vs 2% (semua) → tidak ada edge (konsisten dengan #53/#54).
- MANDIRI 07:00: 100 teratas 34% lolos vs 8% semua (4×) → ada informasi nyata. Pola: RSI2 jenuh (≤30/≥70) + konfirmasi tren
  (Alligator/MACD/SAR/EMA200) + CLV = beli koreksi dalam tren / jual pantulan dalam tren. Mis. ALG+RSIf+CLV SL2 TP2 untung di
  keempat periode (+6,5/+5,1/+6,0/+3,3 R/thn).
- **VONIS PERTAMA BOT LIVE DI 2005-2014 (data baru, apa adanya):** +8,6 R/thn tetapi 2005 -6, 2006 -14, 2013 -24, 2014 -16;
  2005-2026: +13,3 R/thn, DD 56R, 7/22 tahun minus, terburuk -24. (Langkah 1 PROSEDUR sebagian sudah dikerjakan di sini.)
- Integrasi V2 (kombinasi dulu → MR live → K6 + susulan): semua 18 varian V2 > bot live di 2005-2026 (+13,3..+16,7 R/thn).
  Terbaik ALG+MACD+RSIf SL2 tanpa TP: +12,4 · +14,2 · +28,8 · +29,0 (2005-14 · 2015-21 · uji · Setra), 2005-26 +16,6, DD 46R
  (live 56R), 6/22 thn minus, terburuk -17 (live -24). 907 hari kombinasi, 650 tumpang tindih dgn hari MR live.
  V1 (kombinasi mengganti MR) lebih buruk. Celah tersisa: 2005-06 & 2013-14 (rezim bearish/transisi emas), 2018, 2021.
- Status #58 `perlu-data` (dipilih setelah melihat semua periode integrasi; keluarga konsisten). Lanjut riset Jumat: P vs live,
  walk-forward, tambal-celah 2005-06 & 2013-14.

## 10 Nov 2026 — OPTIMASI #58 & DIPASANG (pemilik: "optimasikan ... jika iya terapkan ke bot live"; live 11 Nov 2026)
- optimasi58.py: 15.540 sistem (kombinasi 2-4 dari 16 komponen × SL 1,5/2/2,5/3 × TP 1/1,5/2/3/tanpa) sebagai V2 lengkap,
  dipilih HANYA di 2015-2021. Uji pembanding: 30 teratas 27% mengalahkan live di 2005-14 & uji & Setra vs 5% semua.
- Terpilih: Alligator + MACD + RSI2 (≤30/≥70), SL 1,5 ATR, tanpa TP. Sistem: 2005-14 +12,7 vs +8,6 · 2015-21 +15,1 vs +10,8 ·
  uji +29,0 vs +28,6 · Setra +29,2 vs +23,2 · 2005-26 +17,1 vs +13,3; DD 52 vs 56R; 6 vs 7 tahun minus. P 0,83/0,75/0,29/0,89.
- gold_bot.py: smma(), self.AL/self.MH, kombo(), mode "KOMBO" (prioritas di jam 07:00). multi_mesin: sinyal_kombo, sinyal_live =
  hibrida + kombo, trades_live_mr (strat0), baseline default = live. replay_xau: xau.json 415/415 (KOMBO 52 MR 215 K6 87 SUS 61),
  xau_panjang 2841/2841 (KOMBO 416) IDENTIK. Simulasi pesan 27 Okt (KOMBO BUY RSI 10,6 → +3,18R). baseline.json diperbarui.
  Bayangan: "Tanpa kombinasi (hibrida 6 Nov)".

## 10 Nov 2026 — Ide #59 cara keluar trade KOMBINASI (kombo_keluar.py; pertanyaan pemilik: TP 1:10 / trailing SL)
- 907 trade kombinasi 2005-2026. MFE intraday (gerak menguntungkan maks sebelum 23:00): median 1,12R, p90 3,43R, maks 10,3R;
  ≥ 3R 13,7%, ≥ 5R 2,6%, ≥ 10R 0,11% (1 trade) → TP 10R praktis = tanpa TP (hasil identik kecuali +0,3 R/thn di 2015-21).
- Trailing SL (1-3 ATR, segera / setelah +1R, ± breakeven, ± TP 10R; 33 varian): terbaik di pilih trail 3 ATR + TP10 +6,6 vs
  live +6,6 (sama), tetapi 2005-14 +6,6 vs +8,2 dan 2022-Jan25 -0,5 vs +1,9 → lebih buruk. Breakeven memangkas win jadi 31-35%.
  TP keras 2-5R lebih buruk di 2005-21. Kesimpulan: keluar jam 23:00 tanpa TP tetap terbaik; `ditolak` (TP 10R boleh dipasang
  sebagai pengaman, efeknya nol).

## 10 Nov 2026 — Tambal-celah putaran 2 pada sistem live baru (celah_live.py, tambal2.py)
- Tahun minus 2005-2026: 2005 -3, 2006 -19, 2013 -14, 2014 -24, 2018 -5, 2021 -8. Penyumbang: K6 (BUY -43R, SELL -22R di tahun
  minus vs +144R/+49R tahun lain); SUS-BUY -17R total 22 thn (rugi juga di tahun biasa); KOMBO & MR relatif aman. Tahun minus =
  emas anjlok (2013 -28%) atau mendatar/berganti arah (2014, 2018, 2021: 12-20 kali ganti tren harian).
- Penambal (18 varian): K6 hanya bila H1 searah D1 SMA100 → 4/22 minus (2005 +2, 2013 +1) TETAPI 2018 -10, 2021 -15 & total
  +15,4 vs +17,0; tetangga SMA50/200 tetap 6/22. Filter ATR rendah, tanpa susulan BUY (+17,7, DD 43R, tetap 6 minus), gabungan
  (4-7 minus). TIDAK ADA yang memperbaiki kedua paruh (2005-15 & 2016-26) sekaligus → rugi hanya dipindah antar tahun. Tidak dipasang.
- Hitungan statistik: rata +0,071R/trade × 239 trade/thn = +17,0 R/thn, simpangan tahunan 19,4R → peluang tahun minus 19%
  (≈ 4,2 dari 22 walau edge stabil sempurna). Agar ≤ 1 tahun minus dari 22 butuh edge/trade ≈ 2× (+0,14R) atau variansi jauh
  lebih kecil. Fokus berikutnya: menaikkan edge per trade (bukan filter tahun), mis. membuang komponen ber-edge rendah & menambah
  komponen ber-edge tinggi, dan sizing yang mengecilkan variansi.

## 11 Nov 2026 — Siklus Jumat & evaluasi penyebab SL (pemilik)
- PROSEDUR: siklus Jumat 6 langkah (kesehatan, penyebab SL, live vs bayangan, 1 putaran riset, gerbang pasang, ringkasan
  berbagian); perubahan strategi maks 1/bulan dengan P ≥ 0,90 + bayangan ≥ 4 minggu.
- riset/xau/sebab_sl.py: klasifikasi SL = DATA / NEWS / LONJAKAN / CELAH + pembanding historis 2005-2026. Uji 14 hari: 4 Nov MR
  SELL (LONJAKAN 3,1 ATR), 5 Nov MR SELL (LONJAKAN 2,5 ATR; news minggu lalu tidak tersedia di kalender minggu berjalan),
  11 Nov KOMBO SELL (CELAH: searah tren H1, ATR rel 1,05; historis KOMBO searah tren SL 48% dari 623 → kerugian normal).

## 11 Nov 2026 — Kurikulum skill (pemilik): riset/KURIKULUM_SKILL.md
- Tiap skill: tahap 0 definisi mesin → tahap 1 PAHAM (nyata vs acak, P ≥ 0,90 di 2004-14 & 2015-26) → tahap 2 BISA MEMAKAI
  (memperbaiki sistem walk-forward) → tahap 3 LIVE. Notif ringkasan Jumat "🎓 SKILL ...: LULUS TAHAP n".
- Skill 1 XAU = SNR (default pemilik: 4 jenis — swing fraktal, high/low hari & minggu sebelumnya, angka bulat, zona
  supply-demand; level H4 & D1, keputusan H1). Mulai Jumat 13 Nov. Antrian: struktur pasar, price action di level, sesi &
  likuiditas, volume, news, antar-pasar, konfluensi MTF. PROSEDUR langkah 4b.

## 13 Nov 2026 — Riset Jumat (siklus Jumat; mode mingguan)
- Data: Setra 11.475 candle s.d. 12 Nov 16:00 UTC. Dukascopy bulan Nov 2026 GAGAL diunduh (HTTP 429 / tunnel ditutup proxy) →
  xau_panjang dirakit dari cache bulanan s.d. 30 Okt 2026 (69.973 candle; cukup untuk replay & walk-forward). Data 2004-2026 =
  138.411 candle (bibit 2004-2014 + Dukascopy s.d. Jan 2025 + Setra sejak Feb 2025).
- Replay IDENTIK: Setra 464/464 (KOMBO 64 MR 237 K6 98 SUS 65), Dukascopy 2.842/2.842.
- Kesehatan minggu 6-12 Nov: 5 trade live (6 Nov MR BUY -0,47 · 9 Nov K6 BUY +1,76 · 11 Nov KOMBO SELL -1 · 12 Nov MR BUY -1;
  10 Nov tanpa trade) = replay data final persis (arah, entry, exit). Tidak ada cad_log/cadangan Dukascopy, tidak ada sinyal
  terlambat. Minggu ini -0,71R kotor.
- Penyebab SL (sebab_sl.py): 11 Nov KOMBO SELL = CELAH (searah tren H1, ATR rel 1,05; historis KOMBO searah tren SL 48% dari 626 →
  normal); 12 Nov MR BUY = CELAH (RSI2 10,9 saat tren harian turun [cermin BUY ≤ 15], lawan tren H1, ATR rel 0,83; historis MR lawan
  tren SL 30% dari 1.132 → normal). Tidak ada pola CELAH berulang (≥ 2 SL komponen & kondisi sama dalam 4 minggu: tidak).
- Bayangan sejak 2 Nov (biaya 0,40): BASELINE 7 trade -3,79R (2 Nov replay = KOMBO SELL -1, live = MR BUY +0,89 karena data cadangan
  #47); live catatan bot -1,82R kotor; Tanpa kombinasi -2,06; Tanpa hibrida -1,10; K6 saja +2,24 (2); OCO lama +9,61 (9). 2 minggu =
  terlalu sedikit untuk menilai.
- **LANGKAH 1 pembagian data (sekali, langkah1_2004.py): uji APA ADANYA 2005-2014.** R/thn · tahun minus/10 · terburuk · DD:
  bot live +12,7 · 4 · -24 · 52R; hibrida MA100 tanpa kombinasi +8,6 · 4 · -24 · 56; hibrida MA200 +7,7 · 5 · -25 · 63; #40 tanpa
  hibrida +9,6 · 5 · -14 · 43; MR SELL 71,22 +9,4 · **3** · **-8** · **24**; #50 zona 1% ketat +10,4 · 5 · -15 · 43; #50 → K6 +9,6 · 5 · -17 · 50.
  Hibrida MA200 & #50 yang 0/12 tahun minus di 2015-2026 jatuh ke 5/10 di data baru → penambal per tahun = overfit (#50 GAGAL).
  Bot live tetap R/thn tertinggi di data baru. **2004-2014 SUDAH DILIHAT sejak hari ini** (hanya walk-forward/konfirmasi).
- Putaran riset (walk-forward berlabuh, wf_bobot.py; uji 2011-2026 semua tahun hasil uji; sistem live +16,4 R/thn, 4/16 minus,
  terburuk -24, R/DD 5,03):
  · #64 (baru) bobot risiko per komponen (strategi × arah) dari edge masa lalu: +18,0 R/thn tetapi terburuk -44, DD 80R, P rasio 0,17
    (P1 0,19 · P2 0,29 · P3 0,09) → GAGAL. Sebab: edge komponen berganti tanda antar periode (K6 BUY -0,03/+0,13/+0,48; K6 SELL
    +0,19/-0,11/+0,05; SUS SELL -0,04/+0,10/+0,10), pembobotan mengejar masa lalu.
  · #45 (antri) target-volatilitas: WF memilih vt 0,5-2 tiap jendela: +17,5, terburuk -35, P 0,35; kebalikan (besar saat volatil)
    inv 0,75-1,25 terburuk -19 sd 18,8 tetapi P 0,40 → GAGAL.
  · #66 (baru, dipicu Langkah 1) KOMBO + MR tanpa hibrida 71,22: 2005-26 +11,6, terburuk -14, DD 34R, tetap 6/22 minus; P 0,52 /
    0,10 (2011-26) / 0,21 (Setra) → GAGAL; versi 85: P 0,45/0,41/0,10 → GAGAL.
  · Satu-satunya komponen ber-edge stabil di ketiga periode: KOMBO BUY +0,26/+0,17/+0,31 R/trade (n 201/93/71) → ide #65 antri
    (dipilih setelah melihat semua periode → wajib walk-forward).
- SKILL 1 SNR tahap 0 (skill_snr.py): 4 jenis pengenal (swing fraktal 2/3/5 H4 & D1 dengan zona versi tanpa-masa-depan, PDH/PDL &
  PWH/PWL, angka bulat 10/25/50/100, supply-demand H4 & D1 dengan status segar) + definisi sentuhan. Cek tanpa-masa-depan 0/2.218
  pelanggaran. Zona/thn: swing H4 210-463, D1 36-85; supdem 3-8; sentuhan ±77 per hari bursa (bulat10 & swing H4 terbanyak).
  LULUS TAHAP 0. Tahap 1 (PAHAM vs level acak, P ≥ 0,90 di 2004-14 & 2015-26) Jumat berikutnya.

## 20 Nov 2026 — Riset Jumat (siklus Jumat; mode mingguan)
- Data: Setra 11.470 candle s.d. 19 Nov 16:00 UTC. Dukascopy GAGAL lagi (tunnel proxy ditutup, 13+ koneksi) → xau_panjang dari
  cache bulanan s.d. 30 Okt 2026 (69.973 candle). Data 2004-2026 = 138.526 candle (Setra sejak Feb 2025).
- Replay IDENTIK: Setra 463/463 (KOMBO 63 MR 236 K6 98 SUS 66; jendela unduhan Setra bergeser), Dukascopy 2.842/2.842.
- Kesehatan minggu 13-19 Nov: 5 trade live = replay data final persis (13 Nov SUS SELL +0,64 · 16 Nov MR SELL +0,85 · 17 Nov MR SELL
  -0,26 [cermin tren turun, RSI 74,1] · 18 Nov K6 SELL TP +4,00 · 19 Nov KOMBO SELL +2,49). Tanpa cad_log/cadangan, tanpa sinyal
  terlambat. Minggu ini +7,72R kotor, 0 SL (emas turun ±4.070 → 3.670).
- Penyebab SL: tidak ada SL minggu ini.
- Bayangan sejak 2 Nov (biaya 0,40; 12 trade): BASELINE +3,88 · live catatan bot +5,90 kotor · Tanpa kombinasi +4,36 · Tanpa
  susulan +3,25 · Tanpa hibrida +0,61 · MR SELL 71,22 -1,17 · K6 saja +6,64 (4) · OCO lama +11,45 (14). 3 minggu = belum dinilai.
- Putaran ARAH UTAMA (ide65_67.py, WF berlabuh, uji 2011-2026; live +16,9 R/thn, 4/16 minus, terburuk -24, DD 52R, R/DD 5,18):
  · #65 (antri) KOMBO BUY bobot {1;1,25;1,5;2}: WF pilih ×2 di semua jendela → +18,7, R/DD 5,92, terburuk -26, P 0,64 (tetap 0,62-0,69;
    Setra 0,84-0,87) → GAGAL (arah konsisten, tidak signifikan).
  · #67 (baru) KOMBO SUSULAN di jam keputusan hari K6 dilewati: WF pilih A (ganti S3) di semua jendela → +17,2, terburuk -17, DD 45R,
    R/trade +0,082, 4,0/mg; P 0,54 (2005-26 0,65), Setra 0,92 → GAGAL (P utama < 0,70). SUSK SELL +0,08/+0,15/+0,65 R/trade stabil,
    SUSK BUY tidak (+0,04/-0,38/+0,34); S3 BUY 22 thn -0,041 → ide #68 antri (pasca-lihat, wajib WF).
- SKILL 1 SNR tahap 1 PAHAM putaran 1 (skill_snr_t1.py): BELUM LULUS. 548.400 sentuhan vs level acak (waktu acak tahun sama, jarak
  & lebar sama): peluang pantul nyata ≈ acak di semua jenis (lift -5..+5 poin); 0/18 jenis-tf lulus 4 sel. Terdekat SUPPLY H4
  (P 1,00/0,81/0,99/0,95). PDH/PDL & angka bulat tidak lebih baik dari acak; tembusan zona kuat tidak diikuti lanjutan.
  Pelajaran: SNR klasik di H1 XAU (dengan ukuran ATR) hampir tidak berbeda dari level sembarang. Putaran 2: supply-demand.
- Total ide XAU diuji: 44.

## 23 Nov 2026 — Sesi riset Senin (PERCEPATAN; mode riset biasa, sesi berikut 26 Nov masih November)
- **Rutinitas harian (riset/harian/xau.md 22 Nov 04:54) menulis Replay GAGAL: Setra BEDA 25 (452 vs 457), Dukascopy IDENTIK
  2.855/2.855 → dijalankan ulang.** Unduh Setra ulang (11.354 candle s.d. 20 Nov 21:00 UTC) tetap BEDA 25. Penyebab: **API Setra
  (unduhan riset DAN endpoint live limit=1000) kini tidak memuat candle Senin 00:00-16:00 UTC (07:00-23:00 WIB) untuk 7 Senin
  5 Okt - 16 Nov 2026** (unduhan 20-21 Nov masih lengkap: 463/463 IDENTIK). Data dipotong sebelum 5 Okt: IDENTIK 185/185.
  Lubang Oktober diisi Dukascopy (bibit riset/data s.d. 30 Okt): sisa beda 1 trade (3 Nov K6, sehari setelah Senin 2 Nov yang
  belum bisa diisi; Dukascopy Nov tidak terjangkau: tunnel proxy ditutup). Kesimpulan: **mesin bot = riset; BEDA = lubang data
  Setra** (kedua mesin menangani candle hilang berbeda). Dampak live: jendela 48 jam terakhir sudah Dukascopy (#47), tetapi
  EMA200 H1 / Alligator / MACD bot dihitung di 1.000 candle Setra berlubang. Ide #77 (perbaikan teknis, butuh persetujuan).
- Penyebab SL 7 hari: 20 Nov MR BUY -1R; harian 22 Nov menulis DATA (replay tanpa trade = efek lubang), arsip 21 Nov (data
  lengkap) = CELAH normal (MR BUY lawan tren H1, ATR rel 1,35, SL setelah 2 jam; historis MR lawan tren SL 30% dari 1.133).
- Bayangan sejak 2 Nov (harian 22 Nov; dihitung di data Setra berlubang → baca hati-hati): BASELINE 13 trade +3,13R, live catatan
  bot +4,90R kotor, Tanpa susulan +4,59, K6 saja +8,56 (10), OCO lama +12,17. 3 minggu = belum dinilai.
- SKILL SNR tahap 1 putaran 2 (skill_snr_t1b.py): **LULUS (PANTUL)** untuk SWING-sendiri (lift +1,6..+3,7 poin, P ≥ 0,98, 4 sel,
  3 horizon) & konfluensi ≥ 3 jenis (+0,9..+1,9). Jebakan yang dibuang: pembanding acak tanpa syarat konfluensi memberi lift
  palsu ±10-20 poin (sendiri = candle kecil, konfluensi = candle besar). SUPDEM segar, PDH/PDL, PWH/PWL, bulat tidak lulus; tidak
  ada jenis yang konsisten lebih sering DITEMBUS.
- SKILL tahap 2 putaran 1 + saringan cepat (saringan_1123.py, 10 ide/varian, hanya 2005-2014; live +12,7 R/thn, 4/10 minus, DD 52R):
  #68 +13,9 (DD 49) · #43 TS-PD -0,068R/trade · #70 TS-PW -0,120 · #71 SWEEP-ASIA -0,063 · **#72 BRK-PD +0,055, 3/10 minus** ·
  #73 BRK-ASIA +0,022 · #56 BB-SQZ -0,015 · #74 RANGE-FADE -0,326 · #75 SNR-FILTER +7,3 R/thn · #76 SNR-PANTUL -0,099 (win 62%).
  Pola: FADE level rugi, IKUT tembusan untung (sesuai pelajaran lintas bot).
- Uji penuh (uji_1123.py, WF berlabuh, uji 2011-2026; live +16,4 R/thn, 4/16 minus, terburuk -24, DD 52R, R/DD 5,05):
  · #72 BRK-PD (SUMBER EDGE BARU) di slot susulan: WF pilih "ganti S3" 7/8 jendela → +16,6, DD 38R, terburuk -19, sd 17,7,
    R/DD 6,93, minus 5/16, P 0,52; tidak konsisten (2015-18 & 2023 lebih buruk) → GAGAL. Mandiri +0,038R/trade, 9/22 minus.
  · #73 BRK-ASIA: WF P 0,39 → GAGAL. · #68 KOMBO-SUS-SELL: WF P 0,39 (tetap 0,57, Setra 0,96) → GAGAL.
  Tidak ada kandidat baru → MENU bayangan.py tidak berubah.
- Data penelitian: xau_2004 = bibit 2004-14 + Dukascopy bibit s.d. 30 Okt + Setra (lubang Okt diisi Dukascopy, Nov 2/9/16 masih
  berlubang; dampak kecil pada 2026).
- Total ide XAU diuji: 54 (+10 saringan).

## 26 Nov 2026 — Sesi riset Kamis (PERCEPATAN + MILESTONE; mode riset biasa, sesi berikut Senin 30 Nov masih November)
- Rutinitas harian (riset/harian/xau.md 25 Nov 08:06, ±18 jam): semua OK, replay IDENTIK (Setra 463/463, Dukascopy 2.857/2.857)
  → tidak dijalankan ulang. Cek lokal sesi ini (Setra s.d. 25 Nov 18:00 UTC): replay IDENTIK 463/463 & 2.842/2.842.
- Penyebab SL 7 hari (harian): 3 SL, semua CELAH MR (20 Nov MR BUY lawan tren H1 · 23 Nov MR SELL searah · 24 Nov MR BUY lawan
  tren -0,92R). Data lokal: 25 Nov K6 SELL juga SL. **CELAH BERULANG**: MR BUY lawan tren H1 (close < EMA200 H1) 4 trade sejak
  29 Okt (30 Okt, 12 Nov, 20 Nov SL; 24 Nov -0,92R) vs SL historis 30%. Statistik 2005-2026 (pasca-lihat, ATR rel = ATR/rata 20
  hari): MR BUY lawan tren di ATR rel 1,0-1,3 negatif di 3 periode (-0,045/-0,065/-0,342 R/trade, n 85/39/39); ATR rel < 1 justru
  terbaik (+0,10..+0,22). → ide #90 antri (wajib WF; bucket rawan kebetulan).
- Bayangan sejak 2 Nov (harian 25 Nov; 15 trade): BASELINE +0,94R · live catatan bot +2,98R kotor · Tanpa kombinasi +1,42 ·
  Tanpa susulan +0,31 · Tanpa hibrida -2,38 · MR saja -4,93 (12) · K6 saja +5,63 (5) · OCO lama +11,24 (17). 3,5 minggu = belum dinilai.
- SKILL SNR tahap 2 putaran 2/3 + saringan cepat (saringan_1126.py, 8 ide/varian, 2005-2014; juara +12,7 R/thn, 4/10 minus, DD 52R):
  1 SNR-SL-ZONA +12,6 (3/10, DD 45R) · 2 SL-KETAT +12,8 (3/10, DD 54) · 3 SL-D1 +12,1 (DD 44) · 4 FILTER konfluensi ≥ 3 lawan +8,6
  (lewati 307) · 5 TP-K6 di zona lawan +8,3 · 6 MOM-INTRA [lit Gao dkk 2018] -0,015R/trade · 7 **TOM-BUY [lit Ariel 1987]
  +0,106R/trade** (BUY semua hari -0,023 → lift +0,13) · 8 BOS-H4 n 40, -0,002.
- Uji penuh (uji_1126.py, WF berlabuh, uji 2011-2026; mesin massal: live +17,7 R/thn, 4/16 minus, terburuk -24, DD 52R):
  · A SNR SL zona: WF pilih KETAT 8/8 jendela → +19,7 R/thn tetapi terburuk -31, DD 57R, P 0,35 (tetap ZONA P 0,28 walau DD 43R
    & 2005-26 DD 20,7% vs 23,5%) → GAGAL. **SKILL SNR tahap 2 putaran 2 BELUM LULUS.**
  · B TOM (SUMBER EDGE BARU, korelasi +0,12): mandiri 2005-26 +0,074R/trade, stabil +0,106/+0,035/+0,118 per periode, tetapi 9/22
    tahun minus. Integrasi (maks 1 posisi/hari) WF P 0,19 (pilihan berganti TA/TC/dasar/TB/TD); tetap TD (lewati SELL hari TOM)
    P 0,77, 3/16 minus, Setra 0,99 (sudah dilihat) → GAGAL sebagai tambahan bot; edge disimpan sebagai keluarga X008 bank massal.
  · C T2 MONITOR EDGE (penantang massal X006/X002): WF dari 89 varian P 0,16 (+11,1 R/thn, 3,0/mg); varian a priori (PF 365 hari
    < 1,0 per strategi, w 0) P 0,59, 3/16 minus, terburuk -16, DD 30R, @0,8% DD 22,4%; X006 tetap @0,8%: DD 19,8%, +12,1%/thn,
    beruntun 10, 2/16 minus, P 0,63 — tetapi R/thn lebih buruk di 4/8 jendela (tidak konsisten) → bukan kandidat. Syarat blocker
    B2 (monitor lolos WF + P_rasio) dan persetujuan muka (a) BELUM terpenuhi → tidak ada yang dipasang.
  Tidak ada kandidat baru → MENU bayangan.py tidak berubah.
- Bank massal: keluarga X008 TOM (60 varian, 7 lolos inti.penantang lokal) di riset/xau/massal/keluarga_usulan.py — sesi XAU
  tidak berwenang menulis riset/massal/xau.py → perlu disalin pemilik/chat project agar jalan di saringan malam.
- Total ide XAU diuji: 63 (+8 saringan, +1 WF monitor). Saringan massal: 1.363 varian (25 Nov).

## 27 Nov 2026 — sesi dorong bersama pemilik (keluhan: live buruk sejak OCO diganti)
- Data Setra s.d. 27 Nov 02:00 UTC. Live sejak 2 Nov −0,1R/16 trade (ekspektasi ±+1R, sd ±4R → masih dalam derau). Kerugian dari MR (−4,9R/12), K6 +4,6R.
- OCO lama 22 thn −13,1 R/thn, DD 518R → TIDAK dikembalikan. Rezim-switch ke OCO (64 varian) & adaptif (16) semua P ≤ 0,26 (ide #91 gagal).
- Rezim X010 (ide #92) = kandidat: DD 52R→28R, P 0,88, bayangan +1,47R sejak 2 Nov. Masuk MENU bayangan. Usulan ke pemilik: pasang @0,5-0,7% (persetujuan; gerbang P 0,90 belum).
- Bank massal X009/X010 (248 varian) di keluarga_usulan.py.
- Lanjutan (arahan pemilik: adaptif per strategi, OCO = strategi ke-5): grid 240 lapisan adaptif (matikan strategi PF bergulir < ambang, aktifkan OCO bila PF ≥ ambang) → DD 52→32-41R, minus 6→4-5, tetapi frek 2,4/mg bila strategi dimatikan; WF P 0,35. Gabungan X010 + OCO adaptif 365h ≥ 1,2 (ide #93): +13,4 R/thn, DD 28R, P 0,83, sejak 2 Nov +9,8R → USULAN ke pemilik. Aturan bersama H ditambahkan (audit kinerja mingguan wajib beraksi).
- Optimasi P (#94): pengecilan KOMBO saat tren = penyebab untung 2015-21 turun; rezim hanya pada MR + SL KOMBO 2,0 → P 0,93 tanpa OCO, 0,87 dengan OCO; WF P 0,73-0,75. Dua versi masuk bayangan.
- **DIPASANG v2 (opsi 1 pemilik, 27 Nov 2026 11:33 WIB; berlaku sinyal Senin 30 Nov):** gold_bot.GoldV2 = mesin dasar (KOMBO SL 2,0) + bobot rezim MR/K6 + monitor PF strategi + OCO adaptif PF 365h ≥ 1,2. Acuan riset/xau/eksperimen/mesin_v2.py; replay IDENTIK Setra 484/484, Dukascopy 2015-26 2.858/2.858 (data 2004-26: 5.513/5.515, selisih lama libur tahun baru 2012/13 juga ada di bot lama). gold_v2.json = tabel ambang ER20 per tahun + bibit bayangan 450 hari. Migrasi state diuji kering (posisi SUS berjalan dilanjutkan, OCO bayangan hari ini tersimulasi). Target pemilik: v2 memenuhi T1-T10 per 31 Des.

## 30 Nov 2026 — Sesi riset Senin (REVIEW BULANAN; sesi XAU berikutnya Kamis 3 Des = Desember)
- **DATA (temuan utama):** harian 29 Nov menulis replay GAGAL (Setra BEDA 186). Dijalankan ulang: unduhan Setra sesi ini 8.170 candle
  (28 Nov 11.453) → BEDA 330. API Setra (unduhan riset DAN endpoint live tanpa start) tidak memuat sebagian besar candle Senin & Selasa
  di seluruh riwayat (23 Nov: 12,13,20-23 UTC; 24 Nov: 0-6, 21-23 UTC). Dukascopy 2015-26 IDENTIK 2.878/2.878 (harian 29 Nov), Setra
  lengkap 28 Nov IDENTIK 482/482 → mesin bot = riset; BEDA = lubang data. Dukascopy Nov tidak terjangkau dari sesi (connection reset)
  → eksperimen memakai bibit Dukascopy s.d. 31 Okt. Ide #97 (usulan teknis, blocker B-XAU-DATA).
- sebab_sl.py: acuan replay per versi (mesin lama KOMBO SL 1,5 sebelum 29 Nov 23:00 UTC, mesin_v2 sesudahnya). Dengan data bolong
  4/4 SL tercatat DATA; dengan data lengkap 28 Nov: 3 DATA (lubang Senin) + 1 CELAH (24 Nov MR BUY lawan tren, ATR rel 1,33 = pola #90).
- KINERJA (aturan H): live sejak 2 Nov 17 trade +0,98R kotor; minggu 23-27 Nov -3,92R (dalam ±2 sd). MR -4,91R/10 trade, rugi 4 minggu
  berturut → aksi: v2 (OCO adaptif aktif, MR 0,5× saat ER20 tinggi) mulai hari ini; #90 diuji (perlu-data) dan masuk bayangan.
  Bayangan data lengkap 28 Nov: v2 +16,6R (20) vs mesin dasar +4,4R vs live +1,0R. Bayangan sesi ini (data bolong) TIDAK dipakai.
- SKILL SNR tahap 2 putaran 3/3 (skill_snr_t2c.py, 108 varian di atas v2): BELUM LULUS. WF lewati di luar zona SWD j1,0 → 2/16 minus,
  DD 22R, runtun 10, P 0,57, 3,5/mg; 1,5× di lokasi P 0,72 tetap / 0,28 WF. KOMBO di zona swing jauh lebih baik, MR tidak.
  SNR tidak ditutup (T10) → X014 di bank massal.
- Keluarga baru (keluarga_usulan.py): X012 (#90 mitigasi MR, 20 varian; tetap P 0,83, WF 0,66 → perlu-data), X013 (#95 sesi London/fix
  sumber edge baru, 36 varian; WF P 0,34, FIX 2022-26 -0,31R/trade → gagal), X014 (#96 SNR-lokasi 132 varian, lokal 0 penantang; malam ini).
- Review bulanan v2 (review_1130.py, s.d. Okt 2026): 2005-26 4,6/mg, WR 46%, PF 1,21, +17,3 R/thn (+8,6%/thn @0,5%), DD 13,3%, runtun 15,
  minus 2005/06/13/14/18/21. 2025+: OCO = 84% trade (PF 1,19); MR PF 0,76, SUS 0,62; kuartal terburuk 2025 K3 -0,07 R/trade.
  Portofolio 3 bot tidak dijalankan (butuh unduhan crypto/Dukascopy; terakhir 20 Nov).
- Total ide XAU diuji: 70.

## 30 Nov 2026 — Ide #38c REVENGE di atas mesin v2 (semua mesin termasuk OCO) → DIPASANG LIVE (pemilik)
- Pemilik: revenge/susulan = aturan baku bot XAU apa pun mesinnya (OCO hari itu kena SL 08:00 tanpa tindak lanjut); boleh 2 posisi/hari.
- Data: Dukascopy 2015-Okt 2026 + Setra Nov 2026 (H1), biaya 0,40 USD, SL dicek sebelum TP. 951 SL nyata bisa di-revenge (jam ≤ 21:00).
- 24 varian lama (arah sama/balik × RSI2 × SL 1,5/3 × TP): semua menurunkan total 12 thn (baseline v2 +230,1R PF 1,21 DD 23,3 LS 10).
- Arah per strategi asal (pilih 2015-21): overfit (uji 2022-26 lebih buruk). Arah tren EMA200/EMA50/RSI2/kecepatan SL: lebih buruk.
- TERPILIH: berbalik, SL 4 ATR, TP 3R, keputusan di candle keputusan pertama yang close ≤ 15:00 WIB, bobot = trade asal:
  gabung 12 thn +231,8R PF 1,20 DD 22,7 LS 10, tahun minus hanya 2021 (baseline: 2018 & 2021); 2015-21 +71,7 / 2022-26 +160,1.
  Tetangga stabil (SL 5 ATR, TP 2-4R sama baiknya). Revenge sendiri: n 450, PF 1,02 (edge tipis) → WAJIB dioptimasi terus (ATURAN J).
- Replay bot = mesin_v2 (revenge) IDENTIK (12 thn + 3 potongan data). Hari ini (30 Nov) revenge seharusnya SELL 09:00 @3672,74.

## 3 Des 2026 — Sesi riset Kamis (riset biasa; sesi berikutnya Senin 7 Des, bulan sama)
- ALARM: (1) DATA Setra bolong 11 Nov → sudah diisi Dukascopy oleh #97; susun data sesi ini 11.484 Dukascopy + 360 Setra, 0 hari bolong.
  (2) KINERJA MR rugi 2 minggu (aturan H) → audit: kerugian dari mesin LAMA (s.d. 27 Nov). Di v2 OCO adaptif aktif SETIAP hari
  90 hari terakhir (64 trade OCO, 0 MR/KOMBO/K6/SUS) → MR live saat ini sudah 'dimatikan' oleh lapisan adaptif; MR PF 365h 0,76,
  180h 0,17. Aksi lain yang diuji: X014 (MR/KOMBO lokasi SNR) gagal. (3) SL sama ≥ 3: OCO 3 SL beruntun 30 Nov-2 Des (CELAH searah
  tren) → audit: OCO v2 WR 41%, peluang 3 SL beruntun 21%, runtun historis terpanjang 8; porsi SL OCO searah tren ATR rel 0,9-1,3
  historis 53% (R/trade +0,23) → normal, tidak di luar rentang. PF OCO 90h 1,36 / 365h 1,24 (ambang aktif 1,2 → dekat batas).
  Mitigasi diuji: SNR penghalang pada OCO (#104) → gagal. Tidak ada aksi live baru.
- Kesehatan (harian 2 Des 21:08): replay IDENTIK Setra 647/647 & Dukascopy 3.331/3.331; live minggu ini −3,56R, minggu lalu −3,92R.
- SKILL SNR tahap 2: X014 dinilai penuh (uji_1203.py; catatan proses: X014 ditandai 'sudah' 30 Nov sehingga saringan malam melewatinya)
  → WF P 0,26 GAGAL; cara pakai baru SNR-OCO (#104, uji_1203b.py) → paham terbukti di 2004-21 (zona lawan di depan menurunkan R/trade
  OCO −0,13) tetapi hilang 2022-26, WF P 0,30 GAGAL. SKILL SNR BELUM LULUS tahap 2 (5 cara pakai gagal). Tidak ditutup; skill 2 tidak dimulai.
- Edge baru #105 gap akhir pekan (X015): tidak ada edge mandiri → gagal. Revenge #106 (X017): parameter live stabil, WF P 0,07 → tetap.
- Saringan massal 2 Des: 300 varian X011, 77 penantang, signifikansi terbaik P 0,83 (tidak ada 'siap'). Bank: + X015, X016, X017.
- Total ide XAU diuji: 74.

## 3 Des 2026 — Sesi dorong T7/T1 (arahan direktur: lapisan keluar seperti crypto swing; target tidak dilonggarkan)
- Juara = LIVE v2 + revenge (mesin_v2.trades). Data 2005-26 @0,5%: PF 1,21, WR 46%, +9,3%/thn, DD 13,7% (29R), runtun 15, minus
  2018 (−0,0%) & 2021 (−5,0%) → gagal T1, T5, T7. @0,8% (B.8b): +14,9%/thn tetapi DD 21,3% → gagal T6. Sejak 2015: runtun 10, +10,0%/thn.
  Runtun 15 = SATU episode 18 Jun - 4 Jul 2007 (banyak rugi kecil TUTUP −0,06..−0,3R + SL), bukan pola 2015+.
- #107 (t7_keluar_xau.py): lapisan KUNCI/PARSIAL/jeda tanpa mengubah sinyal; revenge dihitung ULANG sesudah lapisan (kunci ≠ SL →
  tanpa revenge, ATURAN J), revenge ikut dilapis, anti-optimis (candle isi tidak dipakai, ambigu = terburuk, gap open tanpa batas,
  +0,02 R/keluar baru). Tanpa lapisan = juara IDENTIK (6.193 trade, selisih 0,0R).
- WF pra-registrasi (t7_keluar_wf_2026-12-03.py, 336 varian, skor (−minus, target lolos @0,8, −runtun, rasio), anchored 4 jendela):
  pilih ≤2017 & ≤2019 kunci 1,5/0,25 + jeda 4; ≤2021 & ≤2023 kunci 1,5/0,1. Disambung 2018-26 @0,5: PF 1,19 WR 48% +8,8%/thn
  DD 11,4% runtun 8 minus [2021] vs juara PF 1,18 WR 46% +9,0% DD 10,9% runtun 10 minus [2018, 2021]; @0,8 +14,0%/thn DD 17,8%
  (6/7, gagal T1) vs juara 6/7. P_rasio 0,525, P_R 0,373, stres −0,03 P 0,513 (PF stres 1,09) → GAGAL (< 0,70).
  Versi final kunci 1,5/0,1 data 2005-26: +9,4%/thn @0,5, DD 13,3%, runtun TETAP 15, minus [2021] (2018 jadi +1,7%).
- Sebab gagal (beda dengan crypto): edge XAU ±0,07 R/trade berasal dari keluar WAKTU 22:00 (pemenang besar sedikit). Kunci b ≤ 1 /
  parsial memotong pemenang: mis. kunci 0,5/0,25 runtun 8 tetapi rasio 0,11 (juara 0,64); parsial 0,25-0,5R memangkas %/thn 45-80%.
  k ≤ 0,1 setelah biaya 0,40/r0 justru rugi kecil. Jeda (3-8) menaikkan runtun di tempat lain (11-13) dan menurunkan %/thn.
- #108 (t1_monitor_bot_wf_2026-12-03.py, 57 varian): monitor PF tingkat bot + kunci → WF 2018-26 minus [2018, 2019, 2021],
  DD 38,8R, P_rasio 0,147 → GAGAL (overfit 2004-17).
- Bank: X018_ACAK_t7_keluar (60 varian acak/malam: b 0,3-2, k 0,1-0,75, p 0,25-2, jeda) — uji asap lokal 11 varian OK; belum ada
  varian lolos T7 tanpa membuang %/thn. Tidak ada perubahan live/bayangan.
- Sisa celah (jujur): T1 2021 (MR −15,8R, K6 −16,6R, SUS −8R; KOMBO +20,8R), T7 episode 2007, T5/T6 bersamaan (risiko 0,8% butuh
  DD ≤ 26R; sekarang 28-29R), T2 (WF P v2 0,73), T9, T10 SNR. Total ide XAU diuji: 76.

## 3 Des 2026 — Sesi dorong T7/T1 b (agen riset; target tidak dilonggarkan, T1 = 2015-2026)
- Mesin lapisan baru `eksperimen/lapis_t1t7_2026-12-03b.py` (tanpa lapisan = juara IDENTIK 6.193 trade, selisih 0,0R; 0,02 dtk/varian):
  kunci SAAT RUNTUN (#109), monitor edge per strategi dari trade bayangan (#110), bobot KOMBO; revenge dihitung ulang (ATURAN J).
- Data penuh (informasi, bukan seleksi): kunci saat runtun b 0,5 N 4-8 menurunkan runtun 15 → 8-9 tanpa memotong %/thn (pemenang
  22:00 tidak disentuh); monitor per strategi memindah tahun minus (365 h → 2021 saja; 180 h → 2018 saja); KOMBO 2× menghapus keduanya.
- WF1 pra-registrasi (`t1t7_wf_2026-12-03b.py`, 988 varian × risiko {0,5 0,65 0,8}, skor (−minus 2015+, target lolos, −minus lama,
  −runtun, rasio), anchored ≤2017/≤2019/≤2021/≤2023): pilihan mon 270-365 h + kunci N4 + KOMBO 1,25-2×. Disambung 2018-26 @risiko
  terpilih (0,5): PF 1,16 WR 46% +7,6%/thn DD 13,4% runtun 7 minus [2018, 2019, 2021] vs juara PF 1,18 +9,0% DD 10,9% runtun 10
  minus [2018, 2021]. P_rasio 0,077 · P_R 0,126 · stres P 0,167 → GAGAL. Versi final (≤2023) mon 365/1,0/0,5 + kunci 4/0,5/0,15 +
  KOMBO 2× terlihat 7/7 di 2005-26 (+11,2%/thn, DD 15,4%, runtun 8) = hasil seleksi IS, stres −0,03 → runtun 15, minus 2018/19/21.
- Temuan biaya: kunci k 0,15 kotor hanya bersih ±+0,04R (r0 kecil 2007, biaya 0,40 USD/r0) → di stres jadi rugi kecil lagi.
  #109b k BERSIH (level kunci = k + biaya). WF2 (`t7_kunci_runtun_wf_2026-12-03b.py`, 323 varian + monitor): disambung +11,1%/thn
  (risiko terpilih 0,65-0,8) DD 17,6% runtun 6 minus [2018, 2019, 2021], P_rasio 0,092 → GAGAL (monitor overfit lagi).
- WF3 kunci MURNI (`--tanpa-monitor`, 17 varian, pra-registrasi sebelum hasil): pilihan N4 b0,5/0,75 k0,1/0,2. Disambung 2018-26
  @0,5-0,65: PF 1,16 WR 47% +8,8%/thn DD 12,7% runtun 7 (juara 10) minus [2018 −0,2, 2019 −1,4, 2021 −5,7]; P_rasio 0,411,
  P_R 0,348, stres P 0,384 (PF stres 1,08). Final kunci 4/0,75/0,2 2005-26: runtun 10, minus [2021], +9,1%/thn, DD 14,3%.
  → T7 bisa dicapai lapisan ini di WF, tetapi versi tidak lebih baik dari juara (bukan kandidat). Tetangga b 0,5 stabil (runtun 8-9).
- Kesimpulan jujur: T1 2018-2021 TIDAK bisa diperbaiki dengan filter/monitor/bobot yang dipilih di masa lalu — 2018-21 adalah rezim
  tanpa edge untuk v2 (juara 2018-19 PF 1,01, 2020-21 PF 0,99). Butuh sumber edge baru yang positif di 2018-21 (mis. SNR × rezim,
  strategi rentang) — bukan lapisan. T5 @0,5 = 9,0-9,3%/thn; @0,8 (B.8b) DD 2005-26 21,3% (2015+ 17%) → T6 gagal di data penuh;
  syarat B2 (monitor lolos WF + P_rasio) belum terpenuhi → risiko tetap 0,5%. Tidak ada versi lolos T1-T9 → `versi_milestone` tidak
  diisi, bayangan tidak diubah. Keluarga X019_ACAK_kunci_runtun (60 varian/malam) di bank, uji asap 10 varian OK.
- Total ide XAU diuji: 78 (+#109, #110; varian sesi ini 988 + 323 + 17).

## 3 Des 2026 — Sesi dorong T1 c (agen riset; SUMBER EDGE BARU 2018-21, target tidak dilonggarkan, T1 = 2015-2026)
- Arahan direktur: lapisan/filter dari data lama overfit → cari MODUL baru di jendela 07:00-23:00 WIB yang tidak berkorelasi dengan
  MR/K6/KOMBO, gabung dengan kunci saat runtun #109b (T7) dan risiko 0,8% (T5) bila DD boleh. Aturan gabung pra-registrasi: modul =
  POSISI KEDUA (maks 2 posisi/hari; revenge v2 ≤ 15:00 WIB didahulukan; trade modul ikut runtun & kunci). Tanpa modul = juara IDENTIK.
- #111 bagian 1 (`edge_baru_2026-12-03c.py`, 24 varian, mandiri = informasi): LDN rentang Asia tembus/fade, NY momentum sesi London,
  USD arah EURUSD (proksi DXY, data 2015+) ikut/divergensi → SEMUA negatif setelah biaya 0,40 USD/r0 di 2005-17 dan/atau 2018-21
  (fade −0,1..−0,2 R/trade; USD ikut positif hanya 2022-26). Edge sesi intraday XAU habis oleh biaya.
- Bagian 2 (pra-registrasi ditulis setelah bagian 1 gagal, sebelum hasil): TREN N 20/60 negatif; **PDR ikut** (close 15:00 WIB di luar
  rentang hari UTC kemarin → searah, SL 1 ATR, tutup 23:00) POSITIF di 4 periode: +0,036/+0,189/+0,124/+0,209 R/trade
  (2005-14/15-17/18-21/22-26), ±1,2 trade/mg, korelasi harian v2 0,34; per tahun 2018 +10,8 · 2019 −16,2 · 2020 +14,0 · 2021 +22,2 R.
- WF pra-registrasi (`edge_baru_wf_2026-12-03c.py --bagian2`, 195 varian × risiko {0,5 0,65 0,8}, skor (−minus 2015+, target lolos,
  −runtun, rasio), anchored ≤2017/≤2019/≤2021/≤2023): pilihan ≤2017 & ≤2019 = kunci #109b saja (PDR kalah tipis di rasio), ≤2021 & ≤2023
  = PDR w0,5 + kunci 4/0,75/0,2 @0,65. Disambung 2018-26: PF 1,20 WR 46% **+13,9%/thn** DD 14,2% runtun 8 6,0/mg minus [2018 −0,2,
  2019 −1,4, 2021 −5,7] (6/7, gagal T1) vs juara +9,0% runtun 10 minus [2018, 2021] (5/7). **P_rasio 0,81, P_R 0,96**, stres P 0,79;
  WF stres +9,2%/thn DD 22,6% (gagal T1/T5/T6). Final (≤2023) 2015-26: +16,3%/thn @0,65, DD 14,7%, runtun 10, minus [2019 −2,2].
- Bagian 3 (grid PDR SL/buf/bobot × kunci, 76 varian; TERKONTAMINASI karena PDR dipilih setelah melihat 2018-26 → informasi saja):
  ≤2017 kini memilih PDR → 2018 +3,4 tetapi 2019 −2,8; WF disambung +10,9%/thn DD 14,0% runtun 9 minus [2019, 2021], P_rasio 0,867,
  stres 0,83 (WF stres 3/7). Final PDR SL 0,75 buf 0,25 w0,5 + kunci 3/0,5/0,2 @0,5: 2015-26 7/7 (+12,3%/thn, DD 9,9%, runtun 10)
  TETAPI 2019 tepat +0,0% dan stres −0,03 minus [2019, 2021] → hasil seleksi IS, BUKAN bukti milestone.
- Kesimpulan jujur: PDR = sumber edge baru pertama yang positif di 2018-21 dan menaikkan P_rasio WF dari 0,41 (#109b) ke 0,81-0,87,
  tetapi T1 di WF masih gagal (2021: v2 −5,7% dan PDR belum dipilih di jendela ≤2019; 2019: PDR sendiri −16R). Belum ada versi lolos
  T1-T9 → `versi_milestone` tidak diisi, bayangan tidak diubah, risiko tetap 0,5% (B2: P < 0,90). Keluarga X020_ACAK_pdr_posisi2
  (40 varian/malam: jam 07-10 UTC, SL, TP, buf, bobot, kunci) di bank; uji asap 6 varian OK (2 dtk).
- Total ide XAU diuji: 79 (+#111; varian sesi ini 24 + 8 mandiri, 195 + 76 WF).

## 3 Des 2026 — Sesi dorong T1 d (agen riset; MODUL KEDUA + REZIM + PDR sederhana; target tidak dilonggarkan, T1 = 2015-2026)
- Pra-registrasi ditulis SEBELUM hasil (docstring `eksperimen/edge_baru_2026-12-03d.py` & `edge_baru_wf_2026-12-03d.py`): 5 modul
  multi-hari default tetap (PWR pekan lalu, VCE kontraksi 5/20 → tembus 5 hari, ID inside day, GAP semalam ≥ 0,5 rentang harian,
  DON 20 hari), keputusan close 07 UTC (15:00 WIB, sesudah revenge), SL 1 ATR, tutup 23:00, posisi kedua (maks 2/hari, revenge
  didahulukan); rezim ex-ante (MR/K6 yang sudah dikecilkan ER20 v2 → faktor 0/1); kunci #109b; risiko {0,5 0,65 0,8}.
  Tanpa modul/rezim/kunci = juara IDENTIK (6.193 trade, selisih 0,000R).
- Mandiri (informasi, `edge_baru_2026-12-03d_mandiri.txt`): PWR +0,093 R/tr 2018-21 tetapi 2019 −13,4R & 2005-14 negatif; GAP 2019
  −14R; DON 2018-21 +0,52 R/tr (2019 +9R) tetapi 2005-14 −50R; ID/VCE positif semua era tetapi hanya 2-10 trade/thn; korelasi PDR 0,23-0,41.
- WF grid (216 varian × 3 risiko, skor target-dulu): ≤2017 ID w1 + MR=0 + kunci 4/0,5/0,1 @0,65; ≤2019 VCE w0,5 + K6=0 + kunci @0,65;
  ≤2021 & ≤2023 ID w1 + K6=0 + kunci 4/0,75/0,2 @0,65. Disambung 2018-26: PF 1,20 WR 47% **+13,2%/thn DD 14,6% runtun 7** 5,3/mg minus
  [2019 −3,5, 2021 −5,3] → T1 ✗, T3-T8 ✓. P_rasio **0,713** (P_R 0,91), stres P 0,85; WF stres PF 1,12 +7,8%/thn DD 25,5% minus
  [2018, 2019, 2020, 2021] → gagal T1/T5/T6 di stres. Final 2015-26 7/7 (+15,8%/thn DD 14,6%) tetapi 2019 +0,7 / 2021 +0,1 = tepi IS;
  stres −0,03 minus [2019, 2021] → bukan bukti.
- WF admisi (arah c, PDR/modul sederhana masuk bila mandiri t ≥ 2): PDR t +0,83/+0,69/+1,15/+1,24 di ≤2017/19/21/23 → tidak pernah
  masuk; disambung = rezim K6=0 + kunci: +10,8%/thn DD 13,8% runtun 7 minus [2018, 2019, 2021], P_rasio 0,535 → GAGAL. Jawaban jujur
  arah c: PDR sederhana TIDAK terpilih lebih awal oleh aturan yang wajar; edge PDR ≤2017 terlalu tipis (+0,06 R/tr).
- Arah b: rezim K6 = 0 saat ER20 > q80 (K6 tembusan terlambat di tren ekstrem) dipilih di 3/4 jendela grid dan 4/4 admisi → komponen
  paling stabil sesi ini, tetapi 2021 tetap −5%: kerugian 2021 bukan dari trade rezim tinggi saja.
- Arah d: risiko 0,65% terpilih; DD WF 14,6% normal tetapi 25,5% stres → syarat "DD ≤ 20% termasuk stres" GAGAL → risiko tetap 0,5% (B2).
- Kesimpulan: tidak ada versi lolos T1-T9 di WF jujur. Blocker utama tetap 2021 (v2 −5%/thn @0,5, tak satu modul pra-registrasi pun
  terpilih di jendela ≤2019 yang menutupnya) dan 2019 (PDR/PWR/GAP minus; modul yang positif 2019 — DON — rugi besar 2005-14 sehingga
  tidak mungkin dipilih jujur). `versi_milestone` tidak diisi, bayangan tidak diubah. Keluarga X021_ACAK_modul2_rezim (40 varian/malam)
  di bank; uji asap 6 varian OK (7 dtk).
- Total ide XAU diuji: 80 (+#112; varian sesi ini 6 mandiri, 216 × 3 WF grid + 12 × 3 WF admisi).

## 4 Des 2026 (CAPEX sore) tangga risiko YTD
- Pra-daftar `eksperimen/capex_2026-12-04_pradaftar.md` (ditulis sesudah hasil FX, sebelum XAU dijalankan). Skrip
  `eksperimen/tangga_ytd_xau_2026-12-04.py` (memakai `tangga()` FX yang sama), hasil `eksperimen/hasil_tangga_ytd_xau_2026-12-04.txt/.json`.
  Mesin dasar #112 final (v2 + revenge + ID w1 + K6=0 + kunci #109b @0,65); grid 16 tangga + dasar; WF anchored jendela #112, skor
  stres 0,03R × pengali.
- 2015-26: 0/16 varian tangga tanpa tahun minus (nominal). Tangga mengubah tahun tipis dasar (2019 +0,7, 2021 +0,1) menjadi minus
  (mis. 2021 −2,3..−5,2%) dan menurunkan %/thn ke 9,4-14,4%; di stres semua varian gagal T1 & T5 (7,0-9,6%/thn).
- WF: ≤2017 memilih tangga m0,4 b2 f5 nyata, ≤2019/21/23 memilih dasar. Disambung 2018-26 @0,65: PF 1,22 WR 47% +13,7%/thn DD 14,6%
  runtun 7 5,3/mg minus [2018 −1,7, 2019 −2,9]; stres PF 1,14 +8,6%/thn DD 19,5% minus [2018, 2019, 2021]. P_rasio 2018+ 0,88
  (stres 0,95). Catatan: mesin dasar #112 dipilih ≤2023, jadi jendela uji 2018-23 terkontaminasi (2021 +0,1 = tepi IS).
- Vonis: GAGAL (T1 nominal & stres, T5 stres, T9 < 0,90 nominal). Tangga ditutup untuk XAU; bayangan/live tidak diubah.

## 7 Des 2026 — Sesi rutin (Senin; mode riset biasa, sesi berikut 10 Des masih Desember)
- Kesehatan: rutinitas harian 6 Des 05:51 WIB OK (< 36 j) dan dijalankan ulang lokal 7 Des (sama): replay IDENTIK 647/647 & 3.335/3.335.
  Keputusan pemilik (Supabase owner_keputusan): tidak ada untuk XAU.
- **DATA #116 (temuan utama):** riwayat API Setra (unduh_xau.py, juga endpoint `limit=`) sejak Senin 19 Okt 2026 di hari kerja = harga
  Dukascopy 17 JAM LEBIH AWAL (median |selisih| $0,1-0,3 pada geser −17 j vs $15-100 pada geser 0; Minggu geser 0; Senin 00-16 UTC kosong
  = gejala #97). Hakim luar: spot 3.756 USD pukul 18:57 UTC 3 Des (Nation Thailand) = Dukascopy 3.755,8, Setra 3.663 → Dukascopy benar.
  Akibat di riset: 3 SL 'DATA' minggu lalu palsu, alarm pengawas korelasi −0,02 / selisih $47, bayangan LIVE v2 +15,24R palsu.
  Dengan xau.json = Dukascopy: 4 SL = CELAH OCO searah tren; bayangan LIVE v2 sejak 2 Nov +11,72R (33 trade, WR 42%); live v2 sejak 30 Nov
  = replay Dukascopy trade demi trade (entry ±0,3 USD, r0 ±0,3) kecuali revenge Senin 30 Nov 09:00 (+0,34R) yang tidak ada di live
  (Senin pagi = jam kosong Setra; dicatat). Bot live TIDAK terdampak. Usulan B-XAU-SETRA17 (file di luar wewenang): harian.py & pengawas
  memakai Dukascopy. Alat: `eksperimen/cek_setra_geser.py` (hasil_cek_setra_geser_2026-12-07.txt).
- KINERJA (aturan H): live minggu 30 Nov-4 Des 7 trade −3,48R (OCO 5: −4,22R; REV 2: +0,74R), minggu lalu −3,92R (mesin lama).
  Ekspektasi v2 ±+0,12 R/trade → +0,8R ± 6,9R (2 sd) → dalam rentang. Alarm MR rugi 2 minggu = mesin lama (MR tidak aktif di v2 sejak
  OCO adaptif aktif). OCO 4 SL beruntun: PF OCO 365 h 1,38 / 90 h 1,34 (≥ 1,2 tetap aktif); 370 episode runtun ≥ 4 sejak 2004 → normal.
  Mitigasi diuji #115 (X022_oco_konfirmasi, 12 varian buf/SL/impas) → 12/12 lebih buruk 2022-26 → ditolak.
- PENANTANG SIAP X021 IDw0,75 rezim(1,0) kunci(4;0,75;0,2) (P_semua 0,901 IS): = keluarga #112 yang WF-nya P_rasio 0,71. Data 2015-26
  @0,5: minus [2021 −0,9%], +11,6%/thn; stres −0,03: minus [2018 −0,3, 2019 −3,4, 2021 −5,0] → bukan kandidat, bayangan tidak diubah.
- T1 sumber edge baru #114 (pra-registrasi 14 varian + aturan admisi, `eksperimen/edge_fix_xag_2026-12-07.py`): FIX London SELL
  (L 2/3/4 j, SL 1/1,5) & PM BUY negatif di semua periode (t 2005-21 −3,6..−7,1); XAG fade (k 1/1,5/2) negatif 2018-21 (−0,06..−0,20
  R/trade). Admisi 0/14 → tanpa WF. Info: 'emas melemah menjelang fix' tidak cukup besar melawan biaya 0,40 USD/r0.
- Bedah 2021 juara v2: MR −7,9R, K6 −8,3R, SUS −4,0R, REV −0,2R, KOMBO +10,4R; rugi tersebar (Jun −8,4R, Agu −10,7R). K6 juga −5,8R
  (2018) / −6,8R (2019) — konsisten dengan rezim K6=0 yang terpilih stabil di #112, tetapi K6 +22R/thn 2022-24 sehingga mematikan K6
  tanpa sinyal ex-ante merusak OOS.
- KEUANGAN aturan 3: 4 sesi beruntun (3 Des c/d, 4 Des, 7 Des) tanpa target naik → usul ganti arah (blocker B-XAU-ARAH).
- Bank: + X022_oco_konfirmasi. SKILL SNR: tidak dikerjakan (prioritas T1 + data). Total ide XAU diuji: 82 (+#114, #115; #116 data).

## 10 Des 2026 — Sesi rutin (Kamis; mode riset biasa, sesi berikut Senin 14 Des masih Desember)
- Keputusan pemilik (Supabase owner_keputusan, 7 Des): B-XAU-ARAH SETUJU (sesi rutin berhenti memburu modul T1; fokus T2/T9 + kebenaran
  data; T1 lewat saringan malam) -> ditindaklanjuti (id 9 ditandai). B-XAU-SETRA17 SETUJU -> perubahan riset/harian.py & pengawas.py di
  luar wewenang sesi XAU; blocker jadi 'disetujui' (id 8 dibiarkan untuk sesi project).
- Kesehatan: rutinitas harian 9 Des 09:09 WIB OK (< 36 j): replay IDENTIK 654/654 & 3.338/3.338. Unduh Dukascopy sesi ini GAGAL (HTTP 429,
  proxy ws_closed) -> data Desember dari Setra. **#116 diperiksa ulang: geser 17 jam TIDAK ADA lagi** — riwayat Setra 1 Okt-30 Nov = Dukascopy
  di 52/52 hari (median < $2 pada geser 0), entry REV live 1/3/7/9 Des = open candle Setra geser 0. Riwayat Setra rupanya sudah diperbaiki
  penyedia; harian 9 Des (SL & bayangan) valid. Usulan B-XAU-SETRA17 tetap berguna sebagai pengaman (alarm geser).
- KINERJA (aturan H, wajib aksi): live v2 sejak 30 Nov 12 trade −7,38R (minggu 30 Nov-4 Des −3,48R; 7-9 Des −3,90R). OCO 8 trade: 7 SL +
  1 tutup −0,2R = 8 kalah beruntun; REV −0,56/+1,28/+0,10/−1,00. Replay (Dukascopy s.d. Nov + Setra Des) = live (+ REV 30 Nov +0,34 yang
  tak ada di live, sudah dicatat 7 Des). Ekspektasi 2022+ OCO+REV +0,089 R/trade (sd 1,34) -> 13 trade +1,2R ± 9,7R (2 sd): live di TEPI
  BAWAH rentang, belum di luar. Bayangan mesin dasar periode sama 7 trade +4,06R (KOMBO +3,31). PF OCO 365 h 1,39 / 90 h 1,28 -> tetap aktif.
  Runtun >= 8 saat OCO AKTIF belum pernah terjadi 2004-Nov 2026 (runtun_oco_2026-12-10.py; di semua OCO bayangan 59 episode, 20 trade
  sesudahnya −0,167 R/trade vs rata −0,078). Aksi diuji: #117 gerbang OCO lebih cepat (14 varian pra-registrasi, oco_gerbang_2026-12-10.py):
  WF memilih live 4/6 jendela, disambung 2015+ P_rasio 0,64 (stres 0,63), gerbang 90/180 h memperburuk (2023 minus) -> GAGAL. Tidak ada aksi
  live; disebut di laporan sebagai risiko yang dipantau.
- Mitigasi SL (ATURAN G): 4 SL 7 hari = CELAH OCO (3 searah tren, 3 kena <= 1 jam). oco_sl_cepat_2026-12-10.py: SL-cepat 5,7% semua OCO,
  naik di range >= 2 ATR (13-19%) tetapi R/trade di sana tidak konsisten; OCO LAWAN tren lebih buruk di kedua periode (−0,198/−0,025 vs
  −0,002/+0,181). #118 sisi lawan 0,5x/0x (oco_gerbang --searah): data penuh 0,5x sedikit lebih baik 2022+ (pasca-lihat), WF memilih live
  6/6 -> P 0,50 -> GAGAL. Keluarga X023_oco_gerbang (41 varian: gerbang x sisi lawan) ke bank malam; uji asap lokal 0 penantang (5 dtk).
- Penantang saringan malam 9 Des: 102 penantang, signifikansi teratas X021 IDw0,5 rezim(1,0) kunci(5;0,5;0,1) P 0,834 (OOS 0,783), X021
  DON+ID rezim(0,0) (0 minus IS, 2015-26 tanpa minus tetapi 2021 +0,2%) P 0,534 -> tidak ada 'siap' (>= 0,90), keluarga #112 sudah WF 0,71.
  Tidak ada kandidat baru; MENU bayangan tidak diubah.
- SKILL SNR tahap 2 putaran 5 (#119, skill_snr_t2e_2026-12-10.py): zona SWING x rezim range -> tanda selisih berbalik antar periode, GAGAL.
  SNR tahap 2 belum lulus (6 cara pakai). T10 = add-on (pemilik 3 Des).
- Total ide XAU diuji: 85 (+#117, #118, #119; varian 14 + 4 + 2 jenis zona).

## 14 Des 2026 — Sesi rutin (Senin; mode riset biasa, sesi berikut Kamis 17 Des masih Desember)
- Keputusan pemilik: `keputusan_owner.py` tanpa BOT_PUSH_TOKEN di sesi terjadwal (baca hanya lewat MCP Supabase di sesi project);
  status terakhir di status.json dipakai (B-XAU-ARAH setuju, B-XAU-SETRA17 setuju menunggu implementasi sesi project).
- Kesehatan: harian 13 Des 13:38 WIB (< 36 j): replay IDENTIK 659/659 & 3.343/3.343. Unduh Dukascopy sesi ini GAGAL (HTTP 429 /
  ws_closed, 10 menit) -> riset memakai bibit Dukascopy s.d. 30 Nov.
- **DATA #120 (temuan utama, alarm pengawas korelasi −0,03 / $34,88):** riwayat Setra kini bergeser +42 jam (Selasa-Jumat) dan +25 jam
  (Senin): entry REV live 1/3/7/9 Des = open Setra 42/25 jam kemudian (cocok ±0,002); cek_setra_geser 3-27 Nov selisih $6-190 pada geser
  0. Live Nov = Dukascopy (MR/KOMBO/SUS entry ±0,5 USD). Jadi 4 SL 'DATA' 7 hari, alarm korelasi, dan bayangan harian sejak 22 Nov
  PALSU; bot live tidak terdampak. Rutinitas harian (harian.py) memakai Setra 21 hari -> usulan B-XAU-SETRA17 diperkuat (pakai Dukascopy
  atau buang Setra yang geser), di luar wewenang sesi XAU.
- KINERJA (aturan H): live v2 sejak 30 Nov 16 trade −8,29R (OCO 10 trade −8,05R: 9 kalah + 1 tutup +0,15; REV 5 −0,24R). Minggu
  30 Nov-4 Des −3,48R; 7-11 Des −4,82R. Ekspektasi 2022+ OCO+REV (+0,089 R/trade, sd 1,34): +1,4 ± 10,7R (2 sd) -> live masih di dalam
  (batas bawah −9,3R). P(<= 1 menang dari 10 OCO, WR 0,38) ≈ 6%. PF OCO 365 h (seed bot + live) 1,38, 90 h 1,28 -> OCO tetap aktif;
  butuh ±22 kalah lagi agar gerbang 1,2 kembali ke mesin dasar. Aksi diuji #121 gerbang relatif OCO vs dasar: WF P 0,55 -> GAGAL.
- Mitigasi SL (ATURAN G): 5 SL 7 hari (4 OCO, 1 REV) — kategori sebenarnya CELAH OCO (bukan DATA, #120). Mitigasi OCO yang sudah diuji:
  #115 konfirmasi, #117 gerbang cepat, #118 sisi lawan, #121 relatif -> semua gagal WF. Keluarga X027_oco_relatif ke bank malam.
- T1 (saringan malam, B-XAU-ARAH): penantang 13 Des X011 0-minus diuji WF #122 -> P 0,095, GAGAL (keberuntungan seleksi 1/82).
  Sumber edge baru #123 momentum intraday (ikut & fade, 36 sel) negatif setelah biaya -> GAGAL.
- Penantang malam 13 Des: 104; signifikansi teratas X019 N7 P 0,866 (OOS 0,53), X021 DON+ID P_oos 0,908 (P_semua 0,764), X020 pdr2
  P_oos 0,903 (P_semua 0,72) — tidak ada 'siap'; semuanya keluarga yang sudah WF (#109b/#111/#112). MENU bayangan tidak diubah.
- SKILL SNR: tidak dikerjakan (T10 add-on; prioritas data + kinerja). Total ide XAU diuji: 89 (+#120 data, #121, #122, #123).

## 15 Des 2026 — Sesi direktur riset (Selasa; tugas Duet s.d. 31 Des, prioritas 1 XAU s.d. 22 Des 23:59 WIB)
- Aturan baru pemilik (15 Des): sesi hanya menulis riset/xau/ & riset/laporan/xau/, push ke claude/riset-xau-YYYY-MM-DD, tanpa agen,
  batas kredit harian. Keputusan pemilik di Supabase tidak dibaca (tanpa token di sesi ini); status.json dipakai.
- ALARM KINERJA (aturan H): live v2 sejak 30 Nov 18 trade −8,79R (OCO 11: 10 kalah + 1 tutup +0,15; REV 6). Tambahan sejak 14 Des:
  Sen 14 Des OCO −1, REV +0,50; Sel 15 Des OCO BUY masih terbuka. Ekspektasi 2022+ (+0,089 R/trade, sd 1,34): +1,6 ± 11,4R (2 sd)
  → batas bawah −9,8R; live 1R di atasnya. P(<= 1 menang dari 11 OCO, WR 0,38) ≈ 4%. Mitigasi OCO yang sudah diuji (#115/#117/#118/#121)
  semua gagal WF; sesi ini tidak menambah uji OCO baru (hemat kredit) → usulan ke pemilik: bila live v2 < −9,8R (di luar 2 sd), jeda OCO
  (mesin dasar) sampai PF OCO 90 h pulih ≥ 1,2 — butuh persetujuan (perubahan live).
- ALARM DATA (#120): penyaring siap pakai `eksperimen/setra_aman.py` (#124): per hari bursa, median selisih absolut close Setra vs
  Dukascopy (cadangan cache bot gold_cache.json) pada jam sama > $2 → hari Setra dibuang & diganti acuan; tanpa acuan → dibiarkan dan
  dicatat. Uji sintetis geser +42 j: tepat 1 hari dibuang; cache bot vs Dukascopy 6/6 hari Nov cocok (0 dibuang) → cache layak jadi
  cadangan saat unduh Dukascopy gagal (429). Pemasangan 3 baris di riset/harian.py = sesi project (blocker B-XAU-SETRA17).
- T1 sumber edge/risiko baru #125 X028 NFP (12 varian pra-registrasi, `massal/keluarga_usulan.py`, uji lokal 5 dtk; hari NFP diproksi
  dari range candle jam rilis di antara Jumat tgl 1-10 = kalender yang diketahui di muka; 273 hari):
  juara lokal 2015+ minus 2018 −0,9 · 2021 −3,8% (stres: 2018/2021/2023). A lewati hari NFP: IS minus 2→1, DD 2005+ 77→44R, PF 1,13→1,18,
  2015+ minus 2021 −2,8% (stres 2018/2019/2021); P_rasio 2005+ 0,896 · 2015+ 0,60 · OOS 2022+ 0,60 (R/thn 2015+ 20,2 vs 21,2 = lebih buruk).
  B tutup di candle rilis: 2021 −5,1%, P 0,89/0,53/0,60. D drift g1,0 SL1,0 kedua: P 0,91/0,62/0,62 tetapi 2015+ rasio lebih buruk, 2021 −5,0%.
  Kesimpulan: perbaikan datang dari 2005-14 (minus_lama, milestone 2027), bukan dari 2018/2021 → GAGAL untuk T1 2026; seleksi 1 dari 12
  → bukan kandidat. X028 masuk bank malam untuk konfirmasi.
- Bot lain: alarm FX (SUS rugi 2 mgg kecil −1,4R; 7 penantang siap) & intraday (modul B −3,2R/2 mgg; 3 penantang siap) = kinerja normal
  kecil, bukan gangguan live nyata → dikerjakan di sesi bot itu (aturan pindah bot pemilik).
- Total ide XAU diuji: 91 (+#124 data, #125 X028 12 varian).

## 17 Des 2026 — Sesi direktur riset 2 (Kamis WIB; tugas Duet, ±20 menit)
- Keputusan pemilik 15 Des 12:14 WIB (jawaban B-XAU-OCOJEDA): tidak ada perubahan live; jangan urus kinerja bot live, fokus riset,
  backtest, dan uji maju strategi baru yang bisa memperkuat atau menggantikan v2. Blocker ditutup; audit kinerja (aturan H) tidak lagi
  jadi prioritas sesi direktur.
- Saringan malam 16 Des: 485 varian, 113 penantang; X028 NFP sudah jalan, tidak masuk penantang teratas. Signifikansi 15-16 Des: tidak
  ada 'siap' (teratas X019 kunci-runtun P_semua 0,81, P_oos 0,51).
- #126 X029 ukuran terkelola volatilitas [lit Moreira-Muir 2017; Harvey dkk. 2018] (pra-registrasi 4 varian, data penuh, lokal):
  juara lokal 2015+ minus 2018 −0,9 · 2021 −3,8%. Semua varian memperburuk: 2018 −1,5..−2,4, 2021 −4,9..−5,9%; P_rasio 2005+/2015+/OOS
  N120: 0,59-0,62 / 0,67-0,68 / 0,79-0,82, N250: 0,47-0,50 / 0,43-0,45 / 0,49-0,51 → 2018/2021 adalah tahun vol RENDAH (bobot > 1).
  Cermin pasca-lihat (bobot naik saat vol tinggi, 2 varian, dihitung jujur sebagai seleksi): 2021 −1,7..−2,8% tetapi P 0,07-0,30 → GAGAL.
  Pelajaran: rugi 2018/2021 v2 bukan soal ukuran posisi per vol; konsisten dengan 'rezim tanpa edge' (MILESTONE 3 Des). X029 ke bank malam.
- Total ide XAU diuji: 92 (+#126, 6 varian).

## 17 Des 2026 b — Sesi direktur riset 3 (Kamis pagi WIB; tugas Duet, ±20 menit)
- Pemilik 17 Des 08:49 WIB: jalankan 2-3 sesi riset per hari. Sesi ini pengganti sesi 09:47.
- Post-mortem 2018/2021 (juara lokal, 2015+, R per tahun): mentah (tanpa biaya) 2018 +16,7R (K6 −1,4 · KOMBO +5,5 · MR +9,5 ·
  SUS +3,1), 2021 +2,9R (K6 −4,4 · MR −6,3 · KOMBO +12,1 · SUS +1,5). Bersih 2018 −1,9R, 2021 −7,6R → biaya 0,40 USD/r0 memakan
  18,6R / 10,5R. Tahun vol rendah = r0 kecil = biaya per R besar. 2021 tetap minus mentah di K6 dan MR (mean reversion gagal di 2021).
- #127 X030 lewati trade bila biaya/r0 > c (pra-registrasi 8 varian: c 0,04-0,10 x semua/K6): beberapa varian menghapus 2018/2021
  dari daftar minus tetapi 2023 menjadi minus (−3,2..−9,5%); P_rasio 2005+/2015+/OOS terbaik 0,72/0,41/0,24. Trade biaya > 0,08R:
  2018 −12,9R, 2021 −8,2R, tetapi 2015 +20,3, 2017 +19,9, 2023 +14,5 → tidak struktural. GAGAL. X030 ke bank malam.
- Total ide XAU diuji: 93 (+#127, 8 varian).

## 17 Des 2026 c — Sesi direktur riset 4 (Kamis sore WIB; tugas Duet, ±40 menit; arahan baru pemilik)
- Pemilik 17 Des 11:05 WIB: riset lebih mendalam, bebas ganti strategi/risiko/dll asalkan T1-T10 pasti (target tidak dilonggarkan).
  Live tetap tidak diubah; perubahan live hanya usulan.
- Jalur laba dalam tahun (juara lokal @0,5): 2018 puncak +3,5% → tutup −0,9%; 2021 puncak +5,0% → −3,8%; 2023 puncak +7,1% → +2,3%.
  Tahun minus lama (2005/06/13/14) tidak pernah naik > +1,4% (turun sejak awal).
- #128 KUNCI LABA TAHUN BERJALAN (ytd_kunci_2026-12-17c.py; grid pra-registrasi 36: R0 0,5-1,0 x L 2-6% x wlo 0-0,5):
  data penuh 2015+ 29/36 tanpa minus (pasca-lihat); terbaik 7/7 R0 1,0 L4 wlo0,25 (+10,6%/thn, DD 14,8%, stres 0 minus) P 0,64.
  WF-1 pra-registrasi (kunci inti, minus dulu): selalu R0 1,0 L2 wlo0 → 0 minus tapi +2,8%/thn, 0,6 trade/mgg, P 0,05 → GAGAL T5/T8.
  WF-2 (target lolos dulu; ditetapkan SETELAH WF-1, dicatat jujur): pilih R0 0,5 L6/L3 wlo0,5 → minus [2018 −0,9%], 2021 +2,1%,
  +8,1%/thn, DD 8,7%, runtun 10, P_rasio 0,65 → KANDIDAT (rentang 0,50-0,70). Uji tahan 2005-14: semua varian tetap 3-4 tahun minus.
- Pelajaran: kunci laba hanya menolong tahun "naik dulu lalu turun" (2018/2021); tidak menciptakan edge. Butuh dipadukan dengan
  sumber edge/risiko lain agar 2018 ≥ 0 dan T5 ≥ 10% di WF. Bank malam: X031_kunci_ytd (36 varian).
- Total ide XAU diuji: 94 (+#128).

## 18 Des 2026 — Sesi direktur riset 5 (Jumat dini hari WIB; tugas Duet, ±40 menit)
- Saringan malam 17 Des: X031 kunci-ytd masuk penantang (IS 0 minus, mis. R0 0,5 L3 wlo0,5 OOS 7/7). Signifikansi teratas: X021 modul2
  IDw0,5 rezim(1,0) P_semua 0,91 / P_oos 0,94 (14 Des, seleksi data penuh — bukan WF).
- #129 (ytd_modul2_wf_2026-12-18.py, pra-registrasi): basis 6 (rezim {(1,1),(1,0)} x ID {-, 0,5, 1,0}) x kunci-ytd 36 = 216 kombinasi,
  pilih per tahun uji dengan kriteria target dulu.
  Basis tanpa kunci 2015+: ID w0,5/1,0 menghapus minus 2018 (tinggal 2021), +10,9..+12,2%/thn.
  WF A anchored 2005..: selalu R0 1,0 L2 wlo0 → 0 minus tetapi +3,3%/thn, 1,2 trade/mgg, P 0,05 → GAGAL T5/T8.
  WF B bergulir 8 thn: 0 minus 2015+, PF 1,26, WR 47%, +12,8%/thn, DD 11,8%, runtun 10, 5,3/mgg = 7/7; P_rasio 0,676.
  Kepekaan (bukan seleksi) bergulir 6 / 10 thn: 7/7 tanpa minus, +13,1 / +12,9%/thn, P 0,58 / 0,65.
  Stres −0,03 R/trade: 2021 minus di semua jendela (6: −7,9%, 8: −5,8%, 10: −0,5%), %/thn stres 9,4-10,0%.
- Vonis: kandidat terkuat XAU sejauh ini (WF 7/7 pada biaya normal) tetapi BELUM lolos: stres T1 gagal, P_rasio < 0,90, T2 belum punya
  monitor edge. Langkah berikutnya: tahan stres 2021 (biaya per R: r0 kecil), monitor PF 12 bln, cek bayangan/Setra (T9).
- Total ide XAU diuji: 95 (+#129).

## 18 Des 2026 b — Sesi direktur riset 6 (Jumat pagi WIB; tugas Duet, ±40 menit)
- #130 (wf_stres_monitor_2026-12-18b.py): 216 kombinasi #129, riwayat seleksi WF dinilai SETELAH stres −0,03 R/trade (aturan ditetapkan
  setelah #129 gagal stres; uji tetap out-of-sample per tahun). Pilihan bergulir 8 thn: rezim (1,0) ID1,0 R0 1,0 L2-3 wlo0,25-0,5 (2015-22),
  lalu rezim (1,1) ID0,5/1,0 R0 0,5-1,0 L2-3 (2023-26).
  Bergulir 8: normal 0 minus, PF 1,28, WR 47%, +11,0%/thn, DD 11,1%, runtun 10, 5,3/mgg = 7/7; terendah 2023 +4,2, 2019 +4,5, 2021 +4,8.
  STRES: 0 minus (2021 +3,0, 2023 +2,8), +8,9%/thn, DD 14,0% = 6/7 (T5). P_rasio 0,656.
  Kepekaan: 6 thn 7/7 (stres 6/7, 8,9%), P 0,663; 10 thn 7/7 (stres 7/7, +10,6%), P 0,708.
- #131 monitor edge (PF tutup 365 hari < 1, min 10 trade → risiko x0,5): bergulir 8 DD 7,8% tetapi +9,9%/thn (T5 gagal tipis), stres 8,1%;
  10 thn 7/7 +11,8% (stres 6/7). Memotong ±10% trade. T2 belum lolos dengan bentuk ini.
- Vonis: #130 = kandidat terkuat: T1 tahan stres untuk pertama kali. Belum lolos: T5 stres < 10 (jendela utama), T9 P 0,66 (< 0,90), T2.
  Berikutnya: monitor T2 yang tidak memakan T5 (mis. pemicu lebih ketat atau hanya berlaku saat YTD < 0), cek bayangan/Setra untuk T9,
  dan bank #130 ke saringan malam bila waktu cukup.
- Total ide XAU diuji: 97 (+#130, #131).

## 18 Des 2026 c — Sesi direktur riset 7 (Jumat siang WIB; tugas Duet, ±30 menit)
- #132 (wf_monitor_risiko_2026-12-18c.py, pra-registrasi): monitor T2 wajib di tiap kombinasi {x0,5, x0,75} + R0 diperluas s.d. 1,25%,
  576 kombinasi, seleksi WF di riwayat stres. Bergulir 8: 0 minus normal & stres, PF 1,28, +9,8%/thn, DD 10,7%, runtun 10, 3,9 trade/mgg
  = 6/7 (T5), stres +7,5%; P 0,553. Bergulir 10: +6,5%/thn, 2,9 trade/mgg, 5/7, P 0,211 → GAGAL.
- Pelajaran: menu WF lebih besar memilih kunci wlo0 (berhenti trading setelah laba L%) karena paling rapi di riwayat, lalu T5/T8 jatuh di
  uji. Jangan perbesar grid; monitor T2 perlu bentuk yang tidak menambah pilihan (satu aturan tetap) di atas #130.
- Ide berikutnya (belum diuji): monitor T2 tetap x0,75 di atas #130 HARUS dipra-registrasi sebagai aturan tunggal sebelum dilihat
  (catatan: x0,5 sudah gagal tipis, jadi x0,75 dihitung pasca-hoc, bukan klaim); cek T9 bayangan/Setra untuk #130.
- Total ide XAU diuji: 98 (+#132).

## 18 Des 2026 d — Integrasi sesi push pemilik (Jumat sore WIB; #133, #134)
- Pemilik menjalankan sesi riset manual 18 Des sore (branch claude/push-riset-2026-12-18, tidak cocok pola workflow). Sesi direktur ini
  memeriksa angka utama terhadap hasil_push_2026_12_18_{c,p2_a}.txt (cocok) dan menyalin file baru; RAPOR/log/status branch itu lebih tua,
  jadi hanya baris RAPOR "18 Des (push)" yang ditambahkan.
- #133c (push_2026_12_18_c.py): #130 + monitor T2 #131 + risiko ex-ante per tahun dari DD latih (target 15%, batas 0,8%) → WF 2015+
  0 minus normal & stres, +13,4%/thn (stres 10,9%), DD 11,5% (stres 14,8%), runtun 10, 5,3/mgg = T1-T8 ✅ normal & stres. T9 ❌ P 0,70.
  Pilihan kombinasi per tahun identik dengan #130 sesi pagi (cek silang).
- #134 PDR dipilih WF: GAGAL (minus 2019, stres DD 26%, P 0,27).
- Vonis: versi XAU terbaik = #133c (T1-T8 lolos normal & stres, T9 belum). Jalan T9: uji maju bayangan (ATURAN B.4, pemilik boleh
  mempersingkat), Setra asli di sesi project, atau sumber edge tak berkorelasi (XAG lengkap/portofolio). Ide berikutnya mulai #135.
- Total ide XAU diuji: 100 (+#133, #134).
- 18 Des malam: pemilik MENOLAK mempersingkat uji maju #133c → uji maju penuh (>= 6 mgg, >= 20 trade) tidak selesai sebelum 31 Des; T9 2026 hanya lewat P_rasio >= 0,90. Blocker B-XAU-UJIMAJU133. Ide berikut mulai #135 (edge tak berkorelasi).

## 19 Des 2026 — Sesi direktur riset 8 (Sabtu dini hari WIB; sesi pengganti jadwal 01:47, tugas Duet, ±30 menit)
- #133c direproduksi persis (+13,4%/thn, DD 11,5%, P 0,699; stres +10,9%, DD 14,8%).
- #135a diagnosa (bukan klaim): sleeve sintetis tak berkorelasi, vol 0,5x #133c. P_rasio rata per Sharpe sleeve: 0,5 → 0,72; 1,0 → 0,88
  (benih 0,78-0,97); 1,5 → 0,96; 2,0 → 0,99. #133c sendiri Sharpe harian ±1,15. Artinya T9 butuh sumber edge BARU tak berkorelasi
  sekuat ±1-1,5 Sharpe — belum ada di 100 ide XAU (aturan tetap 07:00-23:00 membatasi).
- #135b rem DD (≥ 7,5% dari puncak → x0,5): GAGAL. Normal 7/7 +11,8% DD 10,0% tetapi P 0,60; stres minus 2018/2020/2021.
- Vonis: T9 XAU di 2026 sangat tidak mungkin lewat P_rasio; versi terbaik tetap #133c (T1-T8 ✅ normal & stres). Sisa jalan: XAG
  lengkap 2005-2026 (unduh_xag.py, butuh jaringan) sebagai calon sleeve; tanpa itu, status akhir XAU 22 Des = T1-T8 ✅, T9 ❌.
- Total ide XAU diuji: 102 (+#135, #135b).

## 19 Des 2026 b — Sesi direktur riset 9 (Sabtu pagi WIB; tugas Duet, ±25 menit)
- Data perak (unduh_xag.py, Dukascopy): host diblok proxy sesi ini → tidak bisa. Data Setra XAU juga tidak ada di repo (diberikan di Actions).
- #136 TOM (pergantian bulan, BUY 07-23 WIB, pra-registrasi + gerbang layar): rho juara +0,03/+0,04 (tak berkorelasi) tetapi Sharpe
  2005-14 −0,13, 2015-26 +0,38 → GAGAL layar (butuh ≥ 0,5 di kedua periode; #135a butuh ±1). Tidak diuji sebagai sleeve.
- Bahan status akhir XAU (22 Des), ide belum diuji: (1) XAG lengkap 2005-26 sebagai sleeve (butuh jaringan: sesi project/Actions);
  (2) #133c di data Setra asli (data bot); (3) uji maju #133c di bayangan ≥ 6 mgg & ≥ 20 trade (pemilik: tidak dipersingkat);
  (4) FOMC (butuh tabel tanggal; pengumuman jatuh di luar jendela 07-23 WIB).
- Total ide XAU diuji: 103 (+#136).

## 19 Des 2026 c — Sesi direktur riset 10 (Sabtu siang WIB; tugas Duet, ±20 menit)
- #137 pembalikan mingguan (pra-registrasi, gerbang layar #136): Sharpe 2005-14 −0,85, 2015-26 −1,10 → GAGAL; cermin momentum −0,52/+0,03.
- Pelajaran: trade harian 07-23 WIB tanpa filter hampir acak; biaya 0,40 USD (±0,04R pada skala ATR x4) memakan edge kecil apa pun.
  Sleeve T9 yang layak harus punya edge besar per trade atau sedikit trade; layar harian murah tidak menjanjikan.
- Total ide XAU diuji: 104 (+#137).

## 19 Des 2026 d — Sesi direktur riset 11 (Sabtu sore WIB; tugas Duet, ±30 menit)
- Saringan malam 19 Des: 484 varian, 116 penantang; "siap" hanya 2 lama (X021 ID, seleksi data penuh, P_oos 0,86-0,94). Tidak ada yang baru.
- #138 ensemble jendela 6/8/10 (pra-registrasi): 7/7 normal DAN stres (+13,8%/thn, stres 10,5%; DD 12,2/14,0%; runtun 10) tetapi
  P_rasio 0,692 (stres 0,724) → T9 gagal. Anggota P 0,62/0,72/0,66. Catatan: monitor di sini dihitung dari riwayat kombinasi sendiri
  (bukan deret WF sambungan) sehingga anggota N8 sedikit beda dari #133c (13,8% vs 13,4%, P 0,72 vs 0,70).
- Kesimpulan T9: variasi seleksi/risiko/ensemble di atas basis yang sama memberi P 0,65-0,75; butuh sumber edge baru (#135a).
- Total ide XAU diuji: 105 (+#138).

## 20 Des 2026 — Sesi direktur riset 12 (Minggu dini hari WIB; tugas Duet, ±20 menit, singkat)
- #139 Jumat-BUY: Sharpe 2005-14 +0,19, 2015-26 +0,38 → gagal layar. #140 pra-libur AS: +0,20 / +0,52 (8-9 trade/thn) → gagal layar.
- Semua ide kalender/musiman (#136, #139, #140) tak berkorelasi dengan juara tetapi Sharpe < 0,5; jauh dari kebutuhan #135a (±1).
- Total ide XAU diuji: 107 (+#139, #140).

## 20 Des 2026 b — Sesi direktur riset 13 (Minggu pagi WIB; tugas Duet, ±25 menit)
- #141 uji ketahanan #133c (pra-registrasi, bukan seleksi; pilihan per tahun tetap aturan #133c):
  acuan 7/7 +13,4%/thn DD 11,5%; −0,03R 7/7 +10,9%/thn DD 14,8%; −0,05R minus 2019 (−12,5%), +6,4%/thn, DD 27,1% (4/7);
  −0,08R 5 tahun minus (2/7). Batas risiko 0,7% 7/7 +12,7%; 0,6% 7/7 +11,6% DD 9,3% (stres 6/7, 9,4%).
  Sub-periode: 2015-18 +15,7%/thn P 0,69; 2019-22 +9,0%/thn (6/7) P 0,65; 2023-26 +15,7%/thn P 0,55.
- Vonis ketahanan (kriteria pra-registrasi): GAGAL di biaya −0,05R. Edge #133c tipis: perbedaan 0,02R/trade biaya memindahkan 2019 dari
  +6% ke −12,5% (kunci laba tahunan tidak aktif di tahun buruk, risiko penuh sepanjang tahun). Untuk laporan akhir: #133c layak hanya
  bila biaya nyata (spread + slip) ≤ 0,03R/trade; perlu cek biaya live Exness/Setra di sesi project sebelum usulan.
- Total ide XAU diuji: 108 (+#141).

## 20 Des 2026 c — Sesi direktur riset 14 (Minggu siang WIB; tugas Duet, ±25 menit)
- #142 seleksi tahan-biaya (pra-registrasi: riwayat seleksi + DD latih di −0,05R): WF memilih kunci laba ketat (L2-3, wlo0,25) tiap tahun.
  Normal 7/7 +10,2%/thn (2020 +1,3%), P 0,48; −0,03R 6/7 +8,0%; −0,05R 0 minus +6,2% (6/7); −0,08R 5 minus → GAGAL kriteria.
- Pelajaran: di basis XAU ini laba turun ±2,5%/thn per +0,01R biaya per trade; tidak ada pilihan WF yang tahan −0,05R sekaligus T5 ≥ 10%.
  Untuk laporan akhir: #133c tetap versi terbaik dengan syarat biaya nyata ≤ 0,03R/trade.
- Total ide XAU diuji: 109 (+#142).

## 20 Des 2026 d — Sesi direktur riset 15 (Minggu sore WIB; tugas Duet, ±20 menit)
- #143 SL lebar (pra-registrasi f = 1,5 utama): biaya rata 0,057/0,047/0,040 R/trade untuk x1,0/1,25/1,5, tetapi 2015-26 +10,6/+8,3/+7,5%/thn,
  2005-14 +6,2/+4,2/+3,5%; tahun minus tidak berubah; P_rasio vs juara 0,14-0,22 → GAGAL. Edge juara bergantung pada SL ketat.
- Total ide XAU diuji: 110 (+#143).

## 21 Des 2026 — Sesi direktur riset 16 (Senin dini hari WIB; tugas Duet, ±25 menit)
- #144 meta-labeling WF (pra-registrasi; logistik numpy, sklearn tidak terpasang): WR sinyal yang dilewati lebih rendah di 10/12 tahun
  (mis. 2018 0,31 vs 0,52), tetapi deret: PF 1,15, WR 51%, +4,8%/thn, DD 14,4%, 3,2 trade/mgg, minus 2023; stres minus 2020/21/23; P 0,10.
  GAGAL: label menang/kalah mengabaikan besar R; trade WR rendah (MR) membawa laba besar.
- Total ide XAU diuji: 111 (+#144).

## 21 Des 2026 b — Sesi direktur riset 17 (Senin pagi WIB; tugas Duet, ±15 menit)
- #145 meta-model target r (ridge WF, pra-registrasi): GAGAL — trade dilewati ber-r lebih tinggi di 8/12 tahun; minus 2018/2019/2021,
  +7,5%/thn, P 0,03. Bersama #144: fitur saat sinyal (RSI2, ATR, tren, jarak SL, biaya/R, strategi) tidak punya daya ramal untuk hasil
  trade juara di luar sampel → jalur penyaring berbasis model ditutup.
- Total ide XAU diuji: 112 (+#145).

## 21 Des 2026 — Audit live (perintah pemilik: "2 minggu kinerja sangat jelek") → OCO adaptif dimatikan
- Live v2 sejak 30 Nov: 22 trade −6,7R (OCO 15 trade −6,0R WR 20%, REV 7 trade −0,7R). Live = replay (harian IDENTIK).
- Akar: OCO adaptif memakai PF 365 hari (1,38-1,46) yang tertopang bulan tren 2025-26 → tidak bereaksi saat emas berbalik/menyamping.
- Uji pra-registrasi (/home/claude/kerja/oco_guard.py, data Dukascopy 2004-Nov + Setra Des): V0 2005+ +18,2 R/thn DD 29,0R minus 6 thn;
  penjaga 60h/30h/90h tidak mengubah Des (PF OCO 60 hari masih ≥ 1); OCO mati 2005+ +18,1 R/thn DD 29,0R PF 1,22 minus sama, sejak 30 Nov +2,4R.
- Aksi: OCO adaptif dimatikan (bot + mesin_v2), replay IDENTIK. Posisi OCO hari ini (21 Des) dibiarkan selesai sesuai aturan 23:00.
- Perbaikan pipa: unduh_xau.py tidak lagi menulis file kosong saat Setra gagal; harian melewati bayangan bila Setra gagal
  (21 Des pagi bayangan melaporkan "LIVE v2 +10,46R" palsu karena 21 hari terakhir hanya data pengisi).

## 21 Des 2026 b — Setra dihapus, harga disamakan dengan Exness (perintah pemilik)
- Kalibrasi Claude in Chrome: ekspor 1.213 candle H1 Bid XAUUSDc dari WebTerminal Exness (tvWidget.exportData). Selisih close
  Exness - sumber: Dukascopy +0,165 (n 888, p10/p90 -0,05/+0,33), Setra -0,03, Hyperliquid -1,44 (per minggu -0,56..-2,14), Yahoo GC=F -16,4.
- gold_bot: fetch_xau = Dukascopy + cadangan HL/Yahoo terkalibrasi + EXNESS_OFF 0,17; pesan/peringatan era Setra dihapus.
- Riset: unduh_xau.py kini menyusun xau.json dari Dukascopy (bibit repo + M1 harian + tick jam); harian.py tanpa Setra; pengawas cek
  kelengkapan Dukascopy. Uji jalan bot (salinan state, tanpa kirim): normal; Hyperliquid mengisi jam yang belum terbit (selisih vs Exness ±0,3).

## 21 Des 2026 c — Sesi direktur riset 18 (Senin sore WIB; tugas Duet, ±15 menit)
- #146 fix emas AM London (SELL 1 jam jelang fix): Sharpe −3,20/−3,11; cermin BUY −4,45/−2,80 → GAGAL layar (gerak 1 jam < biaya).
- KOREKSI JUJUR: #136 (19 Des) mengulang #86 TOM-BUY (26 Nov, gagal); cek duplikat di ide.md terlewat. Hasil keduanya konsisten (gagal).
- Total ide XAU diuji: 113 (+#146; #136 dihitung sebagai ulangan).

## 22 Des 2026 — STATUS AKHIR XAU (sesi direktur riset 19, Selasa dini hari WIB; batas 23:59 WIB)
- Vonis: XAU TIDAK lolos T1-T9 di 2026. Versi terbaik #133c lolos T1-T8 di WF 2015+ pada biaya normal dan stres resmi −0,03R
  (+13,4%/thn, stres 10,9%; DD 11,5/14,8%; runtun 10; 5,3/mgg; 0 tahun minus), T9 ❌ P_rasio 0,70 (stres 0,79; Feb 2025+ 0,64).
- Peringatan untuk usulan live: rapuh pada biaya −0,05R (2019 −12,5%, DD 27%); hanya layak bila biaya nyata ≤ 0,03R/trade (cek di sesi project);
  uji maju bayangan ≥ 6 mgg & ≥ 20 trade wajib (pemilik 18 Des: tidak dipersingkat).
- 15-22 Des: ide #124-#146 (23 ide); pencapaian utama T1/T2/T5/T7 di WF (#128 → #129 → #130 → #133c), T9 tidak tercapai.
- Ide belum diuji A-G ditulis di ide.md (bagian STATUS AKHIR). PINDAH ke FX mulai 23 Des 2026 (dicatat di RAPOR). XAU dilanjut hanya bila
  FX, crypto swing, dan intraday lolos T1-T9 sebelum 31 Des.


## 22 Des 2026 · push riset pemilik (XAU)
Rincian: riset/push_2026_12_22/LAPORAN.md (pra-daftar PRADAFTAR.md). G1-G7 (19 varian) gagal IS 2010-18; #133c rapuh di sumber data kedua; uji maju bayangan mulai 22 Des.
- Bagian 2 (bongkar total): XAU + PORT: belum lolos (runtun 16). Lihat riset/push_2026_12_22/LAPORAN.md bagian 2.

## 22 Des 2026 · T1-T8 (perintah pemilik)
XAU-T8 lolos T1-T8 dua sumber data @1,0%; #133c dipensiunkan (risiko nyata sampai 1,6%). Rincian: riset/push_2026_12_22/LAPORAN_T1T8.md.

- 22 Des 17:00 KOREKSI: HistData Feb-Jul 2023 cacat; setelah diperbaiki XAU-T8 6/7 di HistData (T7 runtun 12), 7/7 di Dukascopy.

- 22 Des 17:40: XAU-T8 dipilih ulang dgn data bersih, uji maju sejak 23 Des.
