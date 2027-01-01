# Jurnal riset · CRYPTO

Catatan setiap ide yang diuji: tanggal, ide, angka utama, keputusan. Ide yang gagal tidak diuji ulang
kecuali ada data baru yang relevan.

## 2026-10-20 · Fondasi
- **Backtest crypto** (Des 2019 - Okt 2026, 49 koin): 2222 trade, win rate 40%, +0,32R/trade, profit factor 2,0,
  drawdown terburuk 25,7R. Short lemah di 2024-2026 (+0,04R/trade) dibanding long (+0,38R).
- **Perbaikan data backtest:** arsip funding Binance belum ada untuk bulan berjalan, sehingga short bulan berjalan
  tersaring. Sekarang memakai funding Hyperliquid (sumber bot live) untuk periode tersebut.
- **Label conviction 4 faktor** (jarak SL, jarak dari EMA200, peringkat, tren BTC): HIGH +0,57R / +0,68R vs
  LOW +0,14R / -0,01R (2020-2023 / 2024-2026). HIGH > LOW di 7 dari 7 tahun. **Dipasang.**
- **Uji ML walk-forward** (4 model, 11 faktor, 2022-2026): selisih HIGH-LOW terbaik ML 0,31R vs label 0,52R.
  **Gagal** mengalahkan label. Diuji ulang otomatis setiap bulan.

## 2026-10-23 · Riset mingguan
- Data lengkap (49 koin). Juara: 2230 trade, +707R, DD 25,7R; rasio R/DD 21,8 (2020-2023) / 8,8 (2024-skrg).
  Replay gerbang no-op identik dengan backtest_crypto.py.
- **#1 Batas posisi searah** (N 4/5/6, varian slot & pos, replay penuh): rasio lama +2% s.d. +46%, baru -20% s.d. -50%,
  DD terburuk turun ke ±15R (slot) tetapi total R -29% s.d. -48%. **Gagal** (periode baru memburuk di semua varian).
- **#2 LOW conviction**: dilewati (replay penuh) rasio -3% / -5%; risiko setengah -1% / +13%, DD 22,9R. **Gagal**
  (tidak +10% di periode lama). Risiko setengah paling dekat lolos.
- Ide baru: #11 SELL LOW dilewati (SELL LOW -0,05R di 2024-2026), #12 batas searah khusus SELL.

## 2026-10-23 · Riset (chat) → dipasang 24 Okt 2026: versi v2
- Pembanding TSMOM 28/1 (Han, Kang & Ryu) long-only & long-short (11 varian, data sama, fee 0,06%/sisi + funding aktual):
  semua kalah dari juara, terutama 2024-skrg. Filter regime TSMOM untuk SELL (A-D) gagal di replay penuh.
- Aturan keluar (replay penuh, net): TP penuh 2-15R, SL impas, batas hold 10/15 hari **gagal**.
  **Cut-loss stagnan** (umur ≥ 2 hari & R < -0,2) **lolos**: rasio R/DD +28% / +39%, 5/6 tahun, tanpa 2% terbaik 2024-skrg -9,1R → +8,3R.
- **TP 25% di 1R** di atas stagnan: win rate 35,9% → 40,7%, Sharpe 1,74 → 1,81, MaxDD ekuitas -16,8% → -13,5% (risiko sama).
- Slot 3/5/7/8/10/12/15 (DD disamakan -16,8%): 10 slot optimal (CAGR 89%); 5 slot 50%.
- **Dipasang atas persetujuan pemilik**: 10 slot + stagnan + TP 25% di 1R, risiko default 1%
  (backtest net: CAGR ±109%, MaxDD -19,7%, 7/7 tahun untung). Replay engine baru identik dengan replay riset (2418 trade).
  baseline.json crypto dibuat ulang; LIVE_START crypto = 24 Okt 2026.

## 2026-10-30 · Review bulanan (Jumat terakhir Okt)
- Data 49 koin (HYPE dilewati backtest: 848 candle). Funding HL ADA/ETC tersimpan kosong oleh unduhan (gagal diam-diam),
  dilengkapi dengan `eksperimen/lengkapi_funding_hl.py`. JST/QNT/NIGHT tidak ada di Hyperliquid.
- Juara v2: 2424 trade, +641,2R, +0,265R/trade, DD 16,3R; rasio 26,9 (2020-2023) / 12,7 (2024-skrg).
  Replay `eksperimen/_replay.py` (gerbang no-op) identik dengan backtest_crypto.py.
- **#3 SELL searah BTC** (A: hanya saat BTC turun, B: blok saat BTC naik; replay penuh): rasio -37%/-40% (A), -8%/-21% (B),
  DD naik ke 23,8R / 17,2R. **Gagal**: SELL yang tersaring untung, slot terisi BUY lebih lemah.
- **#11 SELL LOW dilewati** (replay penuh): rasio -5% / -26%, total R -46R. Risiko 1/2: -1% / +4%. **Gagal**.
  Di mesin v2 SELL LOW +0,11R / +0,02R (tidak lagi negatif).
- Tinjau ulang #2 (LOW risiko 1/2) di v2: -2% / +4%, 4/6 tahun. Tetap gagal.
- Live vs backtest sejak 24 Okt: 6/6 trade tutup identik (+0,306R). Beda slot SUI (backtest) vs NEAR (live) berasal dari
  order HYPE di bot live (backtest tidak memuat HYPE). Bukan masalah eksekusi.
- Label: HIGH > MEDIUM > LOW (semua), HIGH > LOW 7/7 tahun. MEDIUM melemah 2025-2026 (+0,007R vs LOW +0,045R).
- ML walk-forward: label selisih 0,32R (5/5) vs ML terbaik 0,18R (3/5). Belum lebih baik.
- Ide baru: #19 risiko SELL 0,5%, #20 analisis MEDIUM melemah.

## 2026-10-30 · Fondasi riset diperkuat (chat bersama pemilik) · bias koin selamat
Aturan baru: `riset/ATURAN_BERSAMA.md`. Data koin sesuai masanya: `riset/unduh_pit.py` + `riset/pit.py`.
- **Juara v2, daftar tetap vs sesuai masanya** (195 koin termasuk delisting; mesin asli bot, order baru hanya di 50 besar bulan itu):
  semua +0,264R vs +0,208R, R/thn +93 vs +74, DD 16,3 vs 26,4R, rasio 5,69 vs 2,81 ·
  2020-2023 rasio 6,60 vs 3,41 · 2024-skrg R/thn +72 vs +52, DD 16,0 vs 15,3R, rasio 4,47 vs 3,37.
  Per tahun PIT: 2020 +134 · 2021 +98 · 2022 +34 · 2023 +92 · 2024 +92 · 2025 +21 · 2026 +32 (semua positif).
- Koin di luar daftar kini: 725 trade, +0,131R/trade (tetap positif). Trade yang dibuat saat koin BELUM 50 besar (daftar tetap):
  234 trade +0,257R. Bias datang terutama dari prioritas slot berdasarkan peringkat hari ini, bukan koin "mati".
- Kesimpulan: strategi tahan uji, tetapi ekspektasi jujur ±20-28% lebih rendah dan DD bisa ±26R. Angka PIT = patokan ekspektasi.

## 2026-11-06 · Riset mingguan
- Data 49 koin (HYPE dilewati backtest: data kurang). Funding HL bulan berjalan lengkap (kecuali JST/QNT/NIGHT, tidak ada di HL).
  Juara v2: 2435 trade, +641,7R, +0,264R/trade, DD 16,3R; rasio 26,9 (2020-2023) / 12,7 (2024-skrg).
- **Data baru: open interest Binance** (`eksperimen/unduh_oi.py`, arsip harian metrics → OI per jam, 49/49 koin).
  Arsip mulai Des 2021 untuk sebagian besar koin (BTC Sep 2020); 1796 dari 2435 trade juara punya OI 7 hari.
- **#4 OI naik vs turun** (gerbang replay penuh; OI tidak tersedia = izinkan): A OI 7 hari naik (semua) rasio -0%/-59%,
  B OI 7 hari naik (BUY saja) +0%/-55%, C tolak OI 7 hari < -10% +13%/-14% (2/6 tahun), D OI 3 hari naik +3%/-34%.
  Hanya 2022-2023: C +14%, lainnya -8% s.d. +1%. **Gagal** (periode baru memburuk di semua varian).
  Diagnostik tidak konsisten antar horizon: BUY OI 7 hari turun +0,31/+0,54R vs naik +0,23/+0,20R, tetapi OI 3 hari naik lebih baik.
- **#48 [lit] Risiko dikelola volatilitas BTC 30 hari** (Moreira & Muir 2017; ukuran saja, slot tetap): 1/vol rasio -14%/-16%,
  1/vol² -25%/-15%, vol > 1,25x median → 0,5: -9%/-0%, 1/vol batas 0,25-2: -8%/-19%. **Gagal**. Kuartil vol tertinggi
  buruk hanya di 2024-skrg (+0,04R), di 2020-2023 +0,35R.
- Tidak ada ide yang lolos tahap 1 → uji signifikansi dan data terkunci tidak dipakai. Ide baru: #49 (SELL 0,5% bila OI 7 hari turun).

## 2026-11-06 · TAHAP 0 "untung di semua tahun" (permintaan pemilik) → TIDAK LULUS → program TAMBAL-CELAH
- Skrip: `eksperimen/tahap0_semua_tahun.py` (biaya realistis di atas mesin asli), `eksperimen/tahap0_pit.py`, `eksperimen/celah_crypto.py`.
  Biaya REAL: entry stop / SL / stagnan taker 0,05% + slip 0,03%, TP 25% maker 0,02%, funding aktual per settlement
  (Binance, lalu HL setelah arsip habis). Rata-rata per trade: fee 0,019R, funding +0,014R (long +0,025R, short -0,002R);
  KONS (slip 0,10%) fee 0,035R. Nilai posisi per 1R median 10,3x.
- Juara v2 daftar tetap (tahun tutup), kotor → REAL: total 641,7 → 562,8R, DD 16,3 → 17,5R. Per tahun REAL
  2020 +112,5 · 2021 +120,3 · 2022 +50,1 · 2023 +102,8 · 2024 +113,5 · 2025 +25,6 · 2026 +40,8 (s.d. 5 Nov).
  Tanpa 2% trade terbaik per tahun: 74,5 · 62,1 · 24,6 · 41,1 · 26,5 · **-12,6** · 8,1 (global: 2025 -1,1R). KONS: 2025 -18,4R.
  Tahun buka (bukan tutup) memberi kesimpulan sama. Des 2019 (5 trade pemanasan) -2,8R, tidak dihitung tahun.
- Sesuai masanya (226 koin, REAL): total 432,7R, DD 30,8R; per tahun 106,8 · 93,6 · 25,3 · 81,6 · 81,9 · 17,5 · 26,1;
  tanpa 2% terbaik 2022 -1,4 · 2025 -10,0 · 2026 -2,6R. (Pemakaian review bias koin selamat, bukan uji ide.)
- Celah: bukan koin (40/49 koin positif, tanpa 8 koin terbaik tiap tahun tetap positif; 2025 hanya 25/44 koin positif)
  melainkan ekor: 2% trade terbaik = 34-80% R tahunan, 149% di 2025. 2025: BUY +0,15R, SELL 0,00R, MEDIUM -0,05R,
  trade untung rata-rata 0,95R (tahun lain 1,1-1,4R), bulan terburuk Jan -13,2 / Agu -11,8R. ER 20 hari saat entry tidak
  berpola (kuartil 0,17-0,29R).
- **#52 [lit] Efficiency Ratio Kaufman 20 hari ≥ 0,15/0,20/0,25/0,30/0,35** (gerbang replay penuh, R REAL): total 276-399R
  (juara 563), tahun minus tanpa 2% = 1-3 (juara 1), 2025 tanpa 2% -12,1 s.d. -34,1R, 2024 ikut minus. **Gagal**.
- **#53 [lit] ADX(14) harian Wilder ≥ 15/20/25/30**: total 210-488R, tahun minus 0-2, tanpa 2% minus 2 (2025 & 2026). **Gagal**.
  Rasio lama juga turun di semua 9 varian (11,8-20,9 vs 22,5) → tidak ada ambang yang dipilih.
- Total ide crypto yang pernah diuji: ±15 (9 di ide.md termasuk #52, #53, + ±6 kelompok uji fondasi/v2; varian putaran ini: 9). Ide baru: #54 TP lebih awal/lebih besar, #55 strategi pelengkap
  mean-reversion (edge berbeda) untuk tahun berombak.

## 2026-11-06 · Keputusan pemilik: syarat Tahap 0 = setiap tahun R bersih REAL >= +1R → LULUS → program OPTIMASI
- Pemilik menetapkan syarat "semua tahun positif" = tiap tahun kalender R bersih REAL >= +1R (versi "tanpa 2% terbaik" tidak lagi syarat).
- Juara v2: terburuk 2025 +25,6R (daftar tetap), +17,5R (sesuai masanya), +19,7R (KONS) → **LULUS**. PROGRAM UTAMA di PROSEDUR
  diganti menjadi OPTIMASI (syarat penantang: tiap tahun >= +1R, DD naik <= 25%, P >= 0,90, pilih 2020-2023 / uji 2024-skrg).
- Risiko dipantau: peluang tahun minus (bootstrap trade tiap tahun, 20.000x) 2025 9,4% · 2026 1,8% · 2022 0,2% · lainnya 0%.
  Skrip: `tahap0_semua_tahun.py` kini mencetak baris SYARAT dan peluang tahun minus (`lulus`, `p_minus`).
- #54 dan #55 tetap antri, kini sebagai jalur optimasi (a, e).

## 2026-11-11 · UPDATE dari riset XAU (pemilik): evaluasi, siklus Jumat, pembagian data, arah riset, kurikulum skill
- **Evaluasi bot live v2** (`eksperimen/evaluasi_live.py`, daftar tetap, R bersih REAL, data s.d. 10 Nov): 2.435 trade 2020-skrg,
  355/thn, win 40,8%, RR 2,68, PF 1,85, +0,233R/trade, +82,6R/thn, DD 17,5R, kalah beruntun maks 25, bulan positif 60%.
  2020-2023 +0,29R/trade PF 2,07 vs 2024-skrg +0,17R PF 1,58. Tahun minus: tidak ada (terburuk 2025 +25,6R, PF 1,23).
  BUY +0,32R/trade (PF 2,14) vs SELL +0,12R (PF 1,45); SELL minus di 2021 (-0,7R) & 2025 (-0,9R), BUY minus di 2022 (-6,6R).
  41/49 koin positif. DD terdalam 17,5R (1 Okt → 9 Nov 2024, pulih 26 Nov 2024, 56 hari); di bawah puncak terlama 142 hari
  (24 Des 2024 → 15 Mei 2025). Biaya 0,032R/trade = 12% edge kotor (2025: 22%). Ekuitas risiko 1% majemuk (posisi paralel
  diabaikan): CAGR ±120%, MaxDD 16,2%.
- **Peluang tahun minus** (Φ(-rata/simpangan) R tahunan, cara log XAU 10 Nov): daftar tetap 2020-25 rata +87,5, sd 39,6 → 1,4%;
  sesuai masanya 2018-25 rata +72,2, sd 30,6 → 0,9%; iid per trade 0,23%. **Bila edge tetap di level 2025-skrg (28-36R/thn) → ±18%/thn.**
- **Kesehatan live vs replay** (`riset/crypto/sebab_sl.py`): sejak v2 (24 Okt) live 24 trade -1,33R kotor, replay 25 trade -1,95R.
  Replay lama (funding Binance) beda tanda funding di POL/ALGO → 6 trade live tanpa pasangan; replay funding HL-dulu (sumber bot)
  → 3 (sisa = slot posisi HYPE live yang tidak ada di replay). Bukan bug bot; alat riset diperbaiki (#60), #63 antri.
- **Penyebab SL 7 hari** (5-11 Nov): 12 trade -0,86R, SL 2: XLM SELL 4 Nov (DATA: tidak ada di replay, efek slot HYPE),
  UNI BUY 5 Nov (LONJAKAN 4,7 ATR, BTC 5,2 ATR = pasar). Tidak ada CELAH berulang (28 hari).
- **Bayangan** (`riset/crypto/bayangan.py`) sejak 24 Okt: v2 -1,95 · tanpa stagnan -1,79 · tanpa TP25 -2,19 · v1 -1,96 ·
  SELL 0,5% -2,11 · LOW 1/2 -1,40R kotor; live -1,33R. Terlalu sedikit untuk menilai (butuh ≥ 4-8 minggu).
- **LANGKAH 1 data konfirmasi** (`eksperimen/unduh_lama.py`, `tahap0_lama.py`): spot Binance Agu 2017 - Sep 2019 + snapshot CMC
  bulanan (60 koin ber-data, sesuai masanya; BCC/VEN duplikat dibuang). Vonis APA ADANYA Nov 2017 - Nov 2019:
  A aturan bot persis: 2017 +4,5 · 2018 **-1,9** · 2019 +51,5R (hanya BUY: arsip funding belum ada → SELL terblokir).
  B SELL diizinkan bila funding tak diketahui: 2018 +81,2 (SELL +83,0R, 117 trade) · 2019 +87,9R, +0,35R/trade, DD 16,8R.
  C daftar bot sekarang (bias): 2018 -1,5 · 2019 +56,4R. Kesimpulan: edge tren terkonfirmasi di data baru termasuk bear 2018;
  2018 minus di A = artefak data funding, bukan strategi. 2017-2019 kini sudah dipakai (ikut walk-forward).
- **Walk-forward** (`eksperimen/_wf.py`): sistem dasar juara v2 sesuai masanya 2018-skrg 2.974 trade +614,5R DD 24,2R; per tahun
  2018 +81 · 2019 +90 · 2020 +83 · 2021 +95 · 2022 +34 · 2023 +100 · 2024 +80 · 2025 +15 · 2026 +37R. Tidak ada tahun < +1R.
- **Kurikulum skill SNR** (`riset/crypto/KURIKULUM.md`, `eksperimen/skill_snr.py`): tahap 0 definisi mesin selesai (4 jenis zona,
  tanpa melihat masa depan); tahap 1 PAHAM Jumat 13 Nov.
- PROSEDUR: SIKLUS JUMAT, PEMBAGIAN DATA, ARAH RISET ditambahkan. Ide baru #60-#63. Catatan penomoran: XAU memakai #52-#59 pada
  10 Nov sementara crypto #52-#55 (6 Nov) — nomor bentrok; rujukan crypto tetap di log/ide crypto, penomoran baru mulai #60.

## 2026-11-13 · RISET MINGGUAN (siklus Jumat) · #54 TP sebagian · #67 SL impas setelah TP1 · skill SNR tahap 1
- Mode: riset mingguan (Jumat berikutnya 20 Nov masih November; review bulanan = 27 Nov). Data: unduh_crypto (49 koin + 177 koin
  tambahan sesuai masanya), unduh_pit (snapshot CMC 86 bulan), unduh_lama (112 bulan, 60 koin ber-candle sebelum Okt 2019).
  Sistem dasar `_wf.py` direproduksi persis (+614,5R, DD 24,2R, 2.975 trade 2018-skrg).
- **Kesehatan**: sejak v2 (24 Okt) live 24 trade -1,33R vs replay 25 trade -1,95R kotor; 3 trade live tanpa pasangan (ZRO, NEAR, XLM SELL)
  = sama dengan 11 Nov (efek slot HYPE, #63). Tidak ada trade tutup sejak 10 Nov; 10 posisi SELL terbuka (slot penuh: BTC ETH BNB XRP ZEC
  ENA HYPE PUMP DOT WLD). 100 run workflow terakhir (12 Nov) semua sukses; state diperbarui tiap 2 jam. Tidak ada temuan DATA baru.
- **Penyebab SL 7 hari**: 5 trade +1,23R, SL 0, cut-loss stagnan 1 (TAO SELL -0,23R). Tidak ada CELAH berulang (28 hari, semua P >= 0,11).
  kejadian.json tidak ditambah (tidak ada SL minggu ini).
- **Bayangan** (data s.d. 10 Nov, sama dengan minggu lalu karena tidak ada trade baru): v2 -1,95 · tanpa stagnan -1,79 · tanpa TP25 -2,19 ·
  v1 -1,96 · SELL 0,5% -2,11 · LOW 1/2 -1,40R kotor; live -1,33R. Akumulasi 3 minggu, belum bisa menilai.
- **#54 TP sebagian** (`eksperimen/ide54_67_keluar.py`, walk-forward berlabuh sesuai masanya, R bersih REAL, replay penuh):
  10 varian + juara: porsi {25, 33, 50}% × jarak {0,75; 1,0; 1,5}R, dan bertingkat 25%@1R + 25%@2R / @3R.
  Rata 2020-skrg R/thn (DD): juara 63,4 (24,2) · 25%@1,5R 65,0 (26,0) · 33%@1R 60,4 (23,1) · 50%@1R 54,1 (20,8) · 50%@1,5R 57,4 (24,3) ·
  25+25%@2R 56,5 (22,7) · 25+25%@3R 59,8 (22,9). Rasio lama 2020-23 / baru 2024-skrg: juara 12,9 / 6,6; tidak ada varian >= +10% di keduanya.
  WF memilih 25%@1,5R di keempat jendela → uji tersambung 2020 +84,9 · 21 +98,4 · 22 +36,4 · 23 +101,9 · 24 +81,5 · 25 +17,1 · 26 +35,3R;
  R/thn +1,7 tetapi DD +7%; signifikansi P_R 0,93, **P_rasio 0,16** → **GAGAL**. Tetangga (33%@1,5R) lebih rendah dari juara.
  Temuan sampingan: porsi TP besar menurunkan ketergantungan ekor (tanpa 2% terbaik 123 → 148-166R) dan simpangan R tahunan 35 → 26,
  peluang tahun minus Φ 2,6% → 1,1-1,2% (50%@1R, 25+25%@2R), tetapi R/thn -11 s.d. -15% → bukan optimasi; dicatat sebagai #68 (pilihan pemilik).
  Catatan biaya bertingkat: fee maker & porsi funding memakai porsi TP1 0,25 (sedikit konservatif).
- **#67 (ide baru) SL pindah ke impas / -0,5R setelah TP1**: impas R/thn 60,9, DD 20,4R (-16%), rasio lama 15,3 (+19%) baru 6,1 (-8%),
  tanpa 2% 104 vs 123R; -0,5R R/thn 63,3, DD 23,0, rasio +4% / +3%. WF memilih juara di 2021 & 2023, -0,5R di 2019 & 2025;
  P_rasio 0,36 → **GAGAL** (SL 8 ATR yang lebar memang perlu ruang; impas memotong tren yang sempat koreksi).
- **Skill SNR tahap 1 PAHAM** (`eksperimen/skill_snr_tahap1.py`, 11 koin sejak 2017-18): **LULUS untuk PERIODE & SWING-D1** dengan efek
  kebalikan teori klasik — level lebih sering DITEMBUS dari level acak (PERIODE pantul 31-34% vs 36-37%, P >= 0,97 di 4 sel; SWING-D1
  P >= 0,90, tipis di 2017-19 resistance 0,904). Cocok dengan intraday (11 Nov) dan dengan edge breakout bot. SWING-H4, BULAT: tidak/sangat
  kecil; SD pantul hanya 2020-26 (belum). Berikutnya tahap 1b (lanjutan setelah tembus) & tahap 2 di walk-forward.
- Total ide crypto yang pernah diuji: ±17 (ditambah #54, #67); varian dinilai putaran ini: 12 + juara. Ide baru: #67 (gagal), #68 (antri, prioritas 3).
  Penomoran: XAU sudah memakai #64-#66 → crypto lanjut #67.
- Strategi bot: tidak ada perubahan. Tidak ada kandidat penantang.

## 2026-11-20 · RISET MINGGUAN (siklus Jumat) · #61 filter funding SELL · #69 piramida · skill SNR tahap 1b
- Mode: riset mingguan (Jumat berikutnya 27 Nov masih November → 27 Nov = REVIEW BULANAN). Data s.d. 19 Nov: unduh_crypto 50 koin
  (tanpa gagal) + 177 koin tambahan sesuai masanya, unduh_pit 86 bulan, unduh_lama. Sistem dasar `_wf.py`: 2.978 trade 2018-skrg
  +617,0R, DD 24,2R; 2026 kini +39,6R (minggu lalu +37).
- **Kesehatan**: sejak v2 (24 Okt) live 28 trade +1,29R kotor vs replay 29 trade +2,14R kotor (+1,68R bersih). 5 trade live tanpa pasangan:
  ZRO, NEAR, XLM (lama), HYPE SELL 9-13 Nov (+0,26R, koin tidak di replay) dan **SOL SELL 14-18 Nov (+0,61R, baru)**; replay tanpa pasangan
  live: JUP, FIL, SUI, TAO (lama), **DOGE SELL fill 6 Nov (+1,38R) & ETC SELL fill 12 Nov (+0,97R)**. Dicek waktu fill replay: DOGE & ETC terisi
  saat slot live penuh (live memegang posisi rantai HYPE/XLM/NEAR, HYPE 9-13 Nov); SOL live terisi 14 Nov tepat setelah slot HYPE kosong,
  sementara slot replay sudah penuh oleh DOGE & ETC → rantai slot HYPE (#63), bukan bug data. Workflow 100 run terakhir (19 Nov) semua sukses.
- **Penyebab SL 7 hari** (13-19 Nov): 4 trade +2,62R (HYPE, ZEC, XRP, SOL; semua SL trailing di untung), SL 0, stagnan 0. Tidak ada CELAH
  berulang (28 hari, semua P >= 0,11). kejadian.json tidak ditambah.
- **Bayangan** (data s.d. 18 Nov, ±3,5 minggu): v2 +1,68R bersih (kotor +2,14) · tanpa stagnan +2,92 · tanpa TP25 +1,46 · v1 +2,78 ·
  #19 SELL 0,5% -0,34 · LOW 1/2 +2,28R; live +1,29R kotor. Masih terlalu sedikit (butuh 4-8 minggu).
- **#61 filter funding > 0 untuk SELL** (`eksperimen/ide61_69.py`, WF sesuai masanya, replay penuh, ambang per 8 jam, HL × 8):
  juara (> 0) R/thn 2020-skrg 63,7 DD 24,2 · MATI 60,9 / 28,3 (rasio lama 11,0 vs 12,9, baru 4,6 vs 6,7; 2022 +25, 2026 +11 vs +40) ·
  > -0,01% 58,9 / 31,0 · > -0,003% 61,3 / 31,8 · > +0,003% 63,4 / 31,4 · > +0,01% 60,1 / 25,1 (SELL 441 vs 1.122; 2022 +10, 2026 +7).
  WF memilih juara (≤2019), >+0,01% (≤2021), >+0,003% (≤2023), MATI (≤2025) → uji tersambung R/thn 53,6, 2022 +9,6, 2026 +11,3;
  P_R 0,04, **P_rasio 0,11 → GAGAL**. Filter funding tetap berguna (terutama 2022 & 2026); ambang 0 sudah di puncak (tetangga lebih buruk).
  Catatan: 2018 SELL bagus terjadi tanpa arsip funding (diizinkan di semua varian) → tidak menguji filter di 2018.
- **#69 (ide baru, [lit] piramida Turtle, C. Faith "Way of the Turtle" 2007)**: tambah f × ukuran awal saat posisi mencapai +L R (stop order,
  ikut SL trailing, tanpa slot baru; biaya taker+slip & funding porsi tambahan). R/thn (DD): +25%@2R 69,1 (25,9) · +50%@2R 74,5 (27,6) ·
  +25%@3R 66,3 (25,7) · +50%@3R 68,9 (27,1). Tambahan terpicu di 20% trade (@2R; trade itu rata +2,05R). WF memilih +50%@2R di 4 jendela:
  2020 +98 · 21 +121 · 22 +22 · 23 +125 · 24 +96 · 25 +8,8 · 26 +52R; R/thn +10,8 (P_R 0,97) tetapi DD +14%, **P_rasio 0,56 → GAGAL**
  (rasio R/DD 18,9 vs 18,4 = setara menaikkan risiko). Ditandai: memperburuk 2025 (+8,8 vs +15,5) dan ketergantungan ekor (tanpa 2% terbaik
  44 vs 126R), simpangan R tahunan 35 → 50.
- **Skill SNR tahap 1b** (`eksperimen/skill_snr_tahap1b.py`): lanjutan 1/3/5 hari setelah tembus level nyata vs acak. **BELUM**: tembusan
  level nyata tidak diikuti lanjutan lebih besar dari tembusan level acak (PERIODE tembus atas 2020-26 +0,15 vs +0,21 ATR D1, P 0,01;
  SWING-D1 hanya 2017-19 tembus atas P 0,95; sel lain 0,03-0,95 tidak konsisten). Lanjutan = arus tren umum, bukan sifat level.
  Berikutnya tahap 2 (ii) SL di balik level & (iii) prioritas slot (KURIKULUM.md).
- Total ide crypto yang pernah diuji: ±19 (ditambah #61, #69); varian dinilai putaran ini: 9 + juara. Ide baru: #69 (gagal).
- Strategi bot: tidak ada perubahan. Tidak ada kandidat penantang.

## 2026-11-24 · RISET (PERCEPATAN, Selasa) · skill SNR tahap 2 putaran 1 · #55 RSI(2) · saringan 10 varian
- Mode: riset biasa (sesi crypto berikutnya Jumat 27 Nov masih November → 27 Nov = REVIEW BULANAN). Kesehatan/SL/bayangan DIBACA dari
  `riset/harian/crypto.md` (Sen 23 Nov 05:03 WIB, ±22 jam, semua OK) — tidak dijalankan ulang.
- Data: unduh_crypto 50 koin + 177 tambahan (tanpa gagal), unduh_pit 86 bulan, unduh_lama 112 bulan. Sistem dasar `_wf.py`: 2.987 trade
  +629,9R, DD 24,2R; 2026 kini +52,6R (20 Nov +39,6): replay menutup 7 SELL besar (BTC ETH BNB DOT ENA LTC ZEC) 23 Nov 13:00 UTC di SL
  trailing, total ±+11R bersih.
- Skrip `eksperimen/sesi_2026_11_24.py` (satu skrip saringan, 10 varian + juara; saringan = periode pilih 2018-2021 saja):
  | varian | R/trade | R/thn | DD | rasio | catatan seluruh periode |
  |---|---|---|---|---|---|
  | juara | 0,292 | 87,2 | 16,8 | 20,8 | +630R DD 24,2 |
  | S1 SL di balik SWING-D1 | 0,236 | 75,7 | 42,4 | 7,1 | +733R DD 45,2 |
  | S2 SL di balik PWL/PWH | 0,175 | 50,4 | 9,9 | 20,4 | +364R |
  | S3 SL 8 ATR digeser ke pivot 6-11 ATR | 0,278 | 83,1 | 20,9 | 15,9 | +614R |
  | S4 prioritas slot tembus PWH/PWL | 0,307 | 93,6 | 14,5 | **25,7** | +615R, 2026 +20 |
  | S5 prioritas slot tembus PDH/PDL | 0,288 | 87,0 | 15,2 | **22,8** | +606R, 2026 +26 |
  | S6 filter pivot lawan ≤ 1 ATR D1 | 0,261 | 64,2 | 15,9 | 16,2 | +327R |
  | S7 filter pivot lawan ≤ 2 ATR D1 | 0,293 | 51,4 | 11,5 | 17,9 | +256R |
  | R1 RSI2 10/90 + juara | 0,202 | 83,1 | 18,4 | 18,0 | RSI2 mandiri -49R |
  | R2 RSI2 beli<10 + juara | 0,246 | 88,6 | 16,9 | 21,0 | RSI2 mandiri -8R |
  | R3 RSI2 5/95 + juara | 0,241 | 86,3 | 17,8 | 19,4 | RSI2 mandiri -23R |
- Tahap B (WF penuh + signifikansi 2020-skrg): **prioritas slot (S4/S5)** WF memilih juara (≤2019) lalu S4 di 3 jendela → 2020 +83 · 21 +95 ·
  22 +33 · 23 +94 · 24 +79 · 25 +15 · 26 +20R; R/thn 59,9 vs 65,6, DD 26,2 vs 24,2, P_R 0,10, **P_rasio 0,12 → GAGAL (#79)**.
  P(tahun minus) 2026 13% vs 0,4%. **#55 RSI(2) (sumber edge baru)**: WF memilih R2 di 2 jendela → R/thn 63,6 vs 65,6, P_rasio 0,36 → **GAGAL**;
  korelasi bulanan -0,3 s.d. -0,4 dengan juara (lindung nilai bagus) tetapi edge sendiri negatif setelah biaya (win 61-62%, rugi besar).
- SKILL SNR tahap 2 putaran 1: **BELUM** (semua cara pakai gagal/disaring: #79, #80, #81). Putaran 2 (27 Nov): trailing ke balik SWING-D1 baru
  & strategi mandiri tembus PWH/PWL (portofolio terpisah).
- Total ide crypto yang pernah diuji: ±23 (+ #55, #79, #80, #81); varian dinilai sesi ini: 10 + juara (saringan), 3 ke tahap B.
- Tidak ada kandidat → MENU bayangan tidak berubah. Strategi bot: tidak ada perubahan. Tidak ada usulan pasang.

## 2026-11-27 · REVIEW BULANAN (sesi terakhir November) · MILESTONE T7 · skill SNR tahap 2 putaran 2
Skrip: `eksperimen/runtun_sl.py`, `sesi_2026_11_27_t7.py` (keluarga CM005-CM008), `sesi_2026_11_27_t7wf.py` (WF T7),
`sesi_2026_11_27.py` (SNR putaran 2). Keluarga baru `massal/keluarga_usulan.py` (CM005-CM008, ±100 varian replay mesin asli).
- Kesehatan/SL/bayangan dari riset/harian/crypto.md (26 Nov 07:41, OK). Review: live 40 trade +14,3R vs backtest 43 trade +14,6R
  kotor sejak 24 Okt; selisih = rantai slot (HYPE, ZRO masih terbuka live). SL baru setelah laporan harian: ZEC SELL & JST BUY 26 Nov (-1R, ada di replay).
- **Analisis runtun/SL (ATURAN G)**: 2020-skrg kalah = 743 stagnan (-272R) · 550 rugi kecil trailing (-228R) · 171 SL penuh (-172R).
  20 runtun >= 11, isinya ±55% stagnan, tersebar 5-12 hari (klaster harian maks 6); dihitung per hari pun runtun 15 → T7 bukan
  masalah satu hari pembalikan, tetapi WR 40% × ±350 trade/thn. Jalan keluar: struktur keluar (trade yang sempat untung jangan berakhir rugi).
- **#91 TP sebagian awal**: TP67%@0,3-0,4R → WR 62-66%, runtun 9 (IS & OOS, juga sesuai masanya), 7/7 target. WF (aturan pilih T7)
  memilih TP67%@0,4R 4/4 jendela: 2020-26 +38,7%/thn PF 1,54 DD 13,8% runtun 9 vs juara +66,2%/thn PF 1,65 DD 21,9% runtun 18.
  P_rasio 0,64 → **kandidat** (MENU bayangan K1). Biaya: R/thn -42%; stres +0,03R → 2025 minus. Tetangga (0,25-0,4R × 67-75%) semua runtun 9.
  Limit 'lewat 0,02R' (TP0,67@0,3R): R/thn -6%, tetap 7/7.
- **SNR tahap 2 putaran 2 BELUM**: trailing di balik SWING-D1/PWL (T1-T4) dan TP di pivot lawan (T5) gagal; T3 WF P_rasio 0,20 (2022 -3,7R).
  Strategi mandiri tembus PWH/PWL disaring (korelasi +0,63/+0,75 dengan juara). Putaran 3 (Selasa 1 Des) = definisi baru: SNR dipakai
  pada kandidat #91 (TP sebagian di level lawan yang dekat, 0,25-0,6R) dan level timeframe lain.
- Review bulanan: label HIGH > MEDIUM > LOW masih benar seluruh periode, tetapi 2025-26 MEDIUM +0,03R < LOW +0,06R (urutan rusak di
  rezim baru). ML WF: label 4 faktor tetap terbaik (selisih HIGH-LOW 0,33R vs model 0,05-0,17). Bias koin selamat: sesuai masanya
  2020-26 +457R vs daftar tetap +582R (-21%), DD 24,2 vs 17,5R. Tanpa usulan pasang.

## 2026-12-01 · RISET (Selasa) · ATURAN J revenge · SKILL SNR tahap 2 putaran 3 · T7 struktural
- Mode: riset biasa (sesi crypto berikutnya Jumat 4 Des masih Desember). Alarm: `riset/crypto/alarm.json` BELUM ADA (pengawas belum menulis
  untuk crypto) → dicatat, tidak ada alarm untuk ditangani. Kesehatan/SL/bayangan DIBACA dari riset/harian/crypto.md (Sen 30 Nov 05:54 WIB,
  ±21 jam, semua OK). Bayangan dijalankan ulang hanya untuk memasang K2 (data s.d. 30 Nov): BASELINE 43 trade +12,91R bersih, LIVE 42 trade +14,08R kotor.
- KINERJA (aturan H, jurnal live): minggu ini (24 Nov-1 Des) 4 trade -2,17R (SL ZEC SELL & JST BUY, stagnan ZRO -0,25 & NIGHT +0,08; keempatnya
  label LOW) · minggu lalu 13 trade +17,33R · sejak live 24 Okt 42 trade +14,08R, runtun live maks 8. Ekspektasi 4 trade × ±0,26R = +1R, ±2 sd ±6R
  → dalam rentang. Tidak ada rugi ≥ 2 minggu / SL sama ≥ 3 kali → tidak wajib aksi. SL 7 hari 2 CELAH (BUY LOW BTC lawan P 0,02, 1 kejadian; bukan berulang).
- Data: unduh_crypto 50 koin, unduh_pit 86 bulan + 177 koin tambahan, unduh_lama — tanpa gagal. Sistem dasar `_wf.py`: 2.991 trade +627,6R, DD 24,2R
  (2026 +50R).
- Mekanik baru `eksperimen/revenge.py` (menambal sementara Engine.close/step_fill_exit/step_check; berlaku di daftar tetap & _wf): REVENGE setelah SL
  penuh (R ≤ -0,9; opsi + stagnan) selama W hari, STOP di level PD/PW (SNR) atau high/low 72 candle (non-SNR), SL k ATR, pengelolaan juara, slot biasa,
  tanpa berantai; harga yang sudah lewat level = tidak ada order (G.4). Juga batas posisi searah dan jeda per koin.
- Saringan `sesi_2026_12_01.py` (10 varian, daftar tetap, periode pilih 2020-21):
  | varian | rev n / R | 20-21 R/thn | DD | IS PF / %thn / runtun | OOS PF / %thn / runtun |
  |---|---|---|---|---|---|
  | juara | - | 116,4 | 9,7 | 2,07 / 96 / 25 | 1,63 / 67 / 19 |
  | R1 balik PD k8 W3 | 58 / -5,0 | 114,5 | 9,7 | 2,02 / 94 / 25 | 1,56 / 61 / 19 |
  | R2 balik PW k8 W3 | 14 / +0,8 | 114,6 | 9,4 | 2,05 / 95 / 23 | 1,60 / 64 / 19 |
  | R3 balik 72 k8 W3 | 68 / -10,2 | 114,6 | 10,1 | 2,00 / 93 / 23 | 1,55 / 61 / 19 |
  | R4 balik PD k4 W3 | 59 / -7,6 | 113,4 | 9,7 | 1,99 / 93 / 26 | 1,56 / 62 / 19 |
  | R5 balik PD tanpa funding | 63 / -7,4 | 114,5 | 9,7 | 2,01 / 94 / 25 | 1,55 / 60 / 19 |
  | R6 searah PD k8 W3 | 78 / +14,1 | 115,6 | 8,7 | 2,01 / 94 / 23 | 1,59 / 64 / 19 |
  | R7 balik PD +stagnan | 268 / -0,5 | 122,7 | 9,0 | 2,02 / 97 / 25 | 1,48 / 55 / 15 |
  | S1 searah maks 6 | - | 88,7 | 8,7 | 2,03 / 70 / 18 | 1,39 / 34 / 22 |
  | J1 jeda koin 3h | - | 111,3 | 9,7 | 2,03 / 93 / 25 | 1,52 / 57 / 21 |
- Tahap B `sesi_2026_12_01_wf.py` (WF sesuai masanya, 11 varian revenge SEARAH + juara, ±23 dtk/replay): keluarga SNR PD/PW → pilihan PW W5 ×3,
  PW W2 → R/thn 66,3 vs 66,1, DD 24,6 vs 24,2, **P_rasio 0,47 → #99 GAGAL (SNR putaran 3 BELUM)**. Keluarga non-SNR 72 → W5 ×3, W3 → R/thn 68,0,
  DD 25,7, P_R 0,83, **P_rasio 0,67 → #100 KANDIDAT** (2022 29,2 vs 33,5 = arah tidak konsisten penuh; dicatat). Tetap 72 W3 (info, dipilih
  saringan): R/thn 71,2, DD 23,9, P_rasio 0,89, revenge 30 trade +22,5R WR 57%, stres +0,03R PF 1,56. Semua aturan pilih: runtun 18 = juara
  (revenge tidak mengobati T7). P(tahun minus) 2025 14,1% vs 20,5% juara (72 W3).
- T7: batas searah (#101) & jeda koin (#102) disaring. Kesimpulan jujur: belum ada jalan selain TP cepat yang menurunkan runtun; sisa arah di status.json.
- Keluarga malam baru `massal/keluarga_usulan.py`: CM010 revenge (42 varian, searah PD/PW/72 × W × k × stagnan + balik PW), CM011 T7 struktural (9),
  CM012 SNR bobot risiko konfluensi (30, putaran 4).
- MENU bayangan: K2 revenge searah 72 W3 (sejak 1 Des). Blocker B3 (keputusan pemilik soal revenge, ATURAN J). Total ide crypto diuji: ±33
  (+ #98-#102); varian dinilai sesi ini 10 (saringan) + 11 (WF). Strategi bot: tidak ada perubahan.

## 3 Des 2026 · sesi dorong milestone (bersama pemilik)
- T2: monitor edge 365 hari tingkat bot (PF trade tutup < 1,0, min 20 trade → risiko 0,5) DIPASANG di `signal_bot.py` (pra-setuju pemilik 25 Nov, syarat B3). Bukti: saringan juara 2018-26 monitor tidak pernah aktif (0/2424 trade), P_rasio 0,50 semua & OOS = netral; varian per strategi/180 hari LEBIH BURUK (P 0,45 / 0,01) → tidak dipakai. Live: PF 365 hari 1,43 (53 trade) → faktor 1,0. Hanya mengubah ukuran posisi pribadi + notifikasi saat status berubah.
- T7 (pemilik: target tidak dilonggarkan): akar masalah = matematis (runtun terpanjang ≈ log(N·WR)/log(1/(1−WR)) → WR 41% & ±2.400 trade ⇒ ±13) + kerugian berkelompok. Manajemen keluar + jeda (ide 104) menembus runtun 9 di semua periode tetapi WF belum stabil. CM013 dipasang di saringan malam.
- **TEROBOSAN T7**: kunci profit KETAT (+0,2R) menaikkan WR ke ±76% → runtun 6 (matematika runtun teratasi). Dengan K2 revenge: WF 2022-26 lolos T1, T3-T9, P_rasio 1,00. Profit nominal turun (61 vs 69%/thn) — sesuai keputusan pemilik 3 Des (target dulu). K3 masuk bayangan.py hari ini. Sisa: T10 SNR + konfirmasi PIT + bayangan; pemasangan live tetap lewat persetujuan pemilik.

## 3 Des 2026 · agen riset SNR (T10) — SNR sebagai acuan keluar di atas K3 · skill SNR tahap 2 putaran 5
Skrip `eksperimen/skill_snr_keluar_2026-12-03.py` (hipotesis/grid/aturan pilih dikunci di docstring SEBELUM run), keluaran
`eksperimen/hasil_skill_snr_keluar_2026-12-03.log` + `.json`. Data: /tmp/data (crypto_k2.csv = K2 daftar bot, sama dengan bukti K3).
- **BUG lapisan T7 (penting, semua bot yang memakai `riset/massal/t7_overlay.py`)**: `lapis()` mencari sentuhan parsial +p R di SELURUH
  jalur trade asli, juga SETELAH kunci +k R sudah menutup posisi → parsial dihitung pada harga yang terjadi sesudah posisi tutup.
  Dicek: kunci saja = identik (164,3R), parsial saja ≈ identik (427,8 vs 424,8R), gabungan berbeda di 756/2.418 trade, +318R.
  K3 yang dihitung benar (K3*, mesin skrip ini: stop dicek dulu, parsial hanya sebelum keluar) = semua periode WR 75%, PF 1,45,
  +21%/thn, DD 10,2%, runtun 6, 0 tahun minus; OOS PF 1,29, +15%/thn. WF uji 2022-26 K3* +19,4R/thn DD 10,0R vs juara live
  +69,3R/thn DD 17,2R → P_rasio K3* vs juara 0,17 (bukan 1,00). T1/T3-T7 tetap lolos (T5 ±19-21%/thn ≥ 10%), tetapi angka
  versi milestone K3 (PF 2,33, +61%/thn, DD 8%) TERLALU OPTIMIS. bayangan.py k3() dan CM013 memakai lapis() yang sama → perlu
  diperbaiki (file bersama riset/massal; di luar wilayah agen ini — usulan ke direktur/pemilik).
- **SNR putaran 5a** (20 varian: PD/PW/SW/ALL × A δ0/δ0,1, B, AB, C): PD/PW tidak pernah ada di depan harga (entry crypto swing = tembus
  72 candle → PD/PW sudah di belakang). PD/PW A/B/AB = K3* persis; PD/PW C = K3* tanpa parsial (P tetap 0,95-0,96 — efek "tanpa parsial
  50% di +1R", BUKAN SNR; plasebo jarak acak memberi angka identik). SW/ALL (pivot D1 di depan) merusak: P tetap 0,06-0,35.
- **SNR putaran 5b** (didaftarkan setelah 5a, sebelum run; 8 varian D = SL sebelum kunci di balik level yang BARU ditembus − buf):
  PD D buf0,1 DD 10,2 → 7,8%, runtun 7, P tetap 0,706; lainnya 0,16-0,52.
- **WF (29 calon, aturan pilih K3)**: SW-B dipilih 3/3 jendela (0 tahun minus di periode pilih vs K3* 1) → uji 2022-26 R/thn 14,8 vs 19,4,
  DD 9,2 vs 10,0R → **P_rasio 0,117, stres 0,053 vs K3*; vs juara live 0,089 → SNR BELUM LULUS tahap 2 (T10 crypto belum)**.
- Pasca-hoc (bukan keputusan): "K3 tanpa parsial" (kunci 0,2 + jeda 3) P tetap 0,96 vs K3* — kandidat perbaikan K3 non-SNR, wajib WF sendiri.
- Keluarga malam baru `massal/keluarga_usulan.py` **CM014_ACAK_snr_keluar** (40 varian acak/putaran, mesin sim() yang benar), smoke-test OK.
- Tidak ada kandidat baru → bayangan.py tidak diubah. Bot live tidak diubah.
- **KOREKSI (3 Des, siang)**: angka K3 sebelumnya (PF 2,33-2,48, +61-66%/thn, P_rasio 1,00) SALAH — bug di `t7_overlay.lapis`: TP parsial dihitung dari harga SETELAH posisi ditutup kunci (ditemukan agen SNR, sudah diperbaiki). Angka benar: K3* (K2 + kunci b0,2 k0,2 + 50% @ +1R + jeda3) semua periode WR 75%, PF 1,45, +20%/thn, DD 10,2%, runtun 6, 0 tahun minus. WF ulang (270 varian, skor target-dulu): uji 2022-26 WR 75%, PF 1,55, +25%/thn, DD 10,7%, runtun 6, 0 tahun minus; OOS 2024+ +26%/thn (tidak di bawah backtest). P_rasio vs juara 0,34 (stres 0,09): lebih buruk secara rasio → BUKAN usulan live (gerbang live 0,90), tetapi memenuhi T1, T3-T8 milestone (pemilik: target dulu). T9 dinilai dari OOS vs backtest versi itu sendiri.
- **K3* PIT (data terkunci, ATURAN B.3; `eksperimen/k3_pit_replay_2026-12-03.py` + `k3_pit_wf_2026-12-03.py`)**: K3* (b0,2 k0,2 + 50% @1R + jeda3, TIDAK disetel ulang) pada daftar koin sesuai masanya: WR 74%, PF 1,25, +12%/thn, DD 11,0%, runtun 6, 0 tahun minus → T1, T3-T8 TETAP LOLOS. Catatan: T5 tipis (+12%/thn; OOS 2024+ +9%/thn), P_rasio vs juara PIT 0,12 (rasio lebih buruk; bukan usulan live). Sensitivitas (info saja, DILARANG dipakai memilih karena data terkunci): b0,25 k0,1 → PF 1,48, +25%/thn, runtun 6. Pemilihan parameter ulang hanya lewat WF data daftar bot / saringan malam CM013.

## 4 Des 2026 · RISET (Jumat) · versi milestone LIVE-KONSISTEN (K4) · bug data Nov 2026
- Mode: riset biasa (sesi crypto berikutnya Selasa 8 Des, masih Desember). Alarm crypto: kosong (info: minggu lalu +12,72R, minggu ini -1,60R).
- **BUG DATA (penting)**: semua koin bolong 31 Okt 23:00 → 1 Des 00:00 UTC (721 jam). Sebab: `riset/unduh_crypto.py` mengambil arsip bulanan
  (Nov 2026 belum terbit, 404) lalu API hanya sejak awal bulan berjalan. Akibat sejak 1 Des: kesehatan harian "replay 9 trade vs live 46",
  SL live dicap DATA, bayangan & saringan malam tanpa November. Tambal: `eksperimen/lengkapi_celah.py` (dipanggil otomatis di sebab_sl.py &
  bayangan.py). Setelah tambal: replay 47 trade +11,9R vs live 46 +12,4R kotor (8 beda = rantai slot) → KESEHATAN OK. Perbaikan unduh_crypto.py
  (file bersama) = blocker B4 (menunggu). Juara daftar tetap 2026: +43,4R (bolong) → +56,1R (lengkap).
- KINERJA: minggu ini 5 trade -1,60R (SL AAVE SELL CELAH MEDIUM BTC searah, P 0,21 · AERO SELL LONJAKAN 3,0 ATR; 2 stagnan), minggu lalu +12,7R;
  ekspektasi 5 × 0,26 = +1,3R ± 6R → dalam rentang. Tidak ada kategori SL ≥ 3 kali → tidak wajib aksi.
- **K4 (ide #113)**: kunci profit/parsial/jeda DI DALAM mesin (`eksperimen/k4.py`, grid `k4_mesin_2026-12-04.py`, nilai `k4_wf_2026-12-04.py`,
  keluaran `hasil_k4_2026-12-04.log`). Kunci digeser di candle cek 4 jam (mekanisme trailing bot live; versi per-H1 tidak lebih baik: runtun 11).
  169 varian daftar bot (±10 dtk/replay).
  - WF TETAP (pra-daftar: pilih 2020-21, tidak diubah 2022-26): skor1 → b0,75 k0,05: uji WR 46%, PF 1,61, DD 20,8% ❌, runtun 13 ❌. 10 teratas IS 0/10 lolos uji.
  - Skor2 (pasca-hoc, ditambah margin T7 di bawah stres): b0,2 k0,1 f0,625 jeda-bayangan3 → DD 21,3% ❌, runtun 11 ❌; 10 teratas 6/10 lolos uji.
  - WF bergulir skor2 (campuran 3 konfigurasi keluarga b0,15-0,2 k0,1 — BUKAN satu versi): 2022-26 PF 1,56, +42%/thn, DD 12,8%, runtun 10, 0 minus;
    stres runtun 14 ❌. P_rasio vs juara 0,43.
  - K4 = b0,15 k0,1 f0,25 tanpa jeda (inti keluarga; dipilih setelah melihat uji → bukan bukti OOS): bot 2022-26 WR 68%, PF 1,59, +46%/thn, DD 13,1%,
    runtun 9; stres PF 1,33, DD 15,8%, runtun 9; tanpa 2% terbaik PF 0,99. Tetangga: b0,2 k0,1 stres DD 20,5%; b0,15 k0,05 stres runtun 20 (dataran sempit).
  - **PIT (data terkunci, sekali, tanpa memilih)**: K4 2022-26 WR 67%, PF 1,51, +40%/thn, DD 15,0%, runtun 10, 0 minus; stres PF 1,26, DD 21,4% (T6 ❌),
    runtun 10; tanpa 2% terbaik PF 0,92. Juara PIT: PF 1,48, DD 26,9%, runtun 22. WF bergulir diterapkan ke PIT: PF 1,50, DD 14,8%, runtun 8; stres DD 16,9%, runtun 10.
  - Vonis jujur: versi live-konsisten JAUH lebih baik dari K3e audit (runtun 11, 2025 minus) tetapi BELUM lolos milestone secara ketat (WF tetap gagal;
    K4 pasca-hoc; T6 PIT stres 21,4%; T7 tepat di batas). K4 → MENU bayangan (ganti K3). versi_milestone di status.json diperbarui (lolos T6/T9 = false).
- Penantang malam (CM013/CM014, lapis pasca-proses): BUKAN bukti milestone. Padanan mesinnya (b0,5-0,75 k0,05-0,2 f0,625 jeda-bayangan) runtun IS 11-14
  (lapis: 7-8) → saringan malam keluarga lapis terlalu optimis untuk T7. Usulan: keluarga malam berikutnya memakai `eksperimen/k4.py` (mesin).
- T10 SNR tidak dikerjakan (add-on). Total ide crypto diuji: ±35 (+#113); varian dinilai sesi ini 169 + 6 (h1/PIT).

## 4 Des 2026 (CAPEX sore) · K4 PRA-DAFTAR @ risiko 0,85% · live-konsisten, data penuh + WF + stres −0,03R
- CAPEX disetujui pemilik (Jumat 4 Des). Pra-daftar DITULIS SEBELUM uji: `eksperimen/capex_2026-12-04_pradaftar.md` (satu konfigurasi:
  K4 = b0.15_k0.1_f0.25_cek_none + revenge K2; skala risiko **0,85%** dipilih ex-ante dari DD stres PIT 21,4% pagi ini, batas 20/21,4 = 0,935;
  aturan WF = gerbang latih 2020-21/-23/-25 + uji 2022-23/2024-25/2026; T9 = OOS 2024-26 PF > 1,1 DAN R/thn ≥ 0,7 × R/thn 2020-23 daftar bot).
  Tidak ada skala/konfigurasi lain yang diuji (varian dinilai: 1 + juara pembanding).
- Data diunduh ulang (data.binance.vision, 08:42-08:55 UTC): daftar bot 50 koin + PIT 226 koin, `lengkapi_celah.py` (bug Nov 2026). Replay
  identik dengan pagi (bot n 4119 +362,0R; PIT n 4175 +319,9R). Skrip `eksperimen/capex_2026-12-04.py`, keluaran `eksperimen/hasil_capex_2026-12-04.log`.
- **PIT 2022-26 @0,85% (utama)**: WR 66,9%, PF 1,51, +34,0%/thn, DD 12,9%, runtun 10, 0 minus, 11,4 trade/mgg.
  Stres −0,03R: WR 61,5%, PF 1,26, +18,9%/thn, **DD 18,5%** (T6 ✅, sesuai perkiraan ex-ante ±18,2%), runtun 10, 0 minus (2025 hanya +2,0%).
  Jendela uji: 22-23 PF 1,56 / stres 1,32 · 24-25 PF 1,40 / stres 1,15 · 2026 PF 1,63 / stres 1,37 → semua OK. P_rasio vs juara 0,70 (stres 0,22).
- Daftar bot 2022-26 @0,85%: PF 1,59, +39,3%/thn, DD 11,2%, runtun 9; stres PF 1,33, DD 13,6%, runtun 9. Gerbang latih 3/3 LOLOS. P_rasio 0,60 (stres 0,08).
- **T9 GAGAL (aturan pra-daftar)**: OOS 2024-26 R/thn PIT 35,5 (bot 40,7) < 0,7 × 61,0 (2020-23 daftar bot) = 42,7. Penyebab utama: edge per trade
  menurun sejak 2024 (R/thn OOS = 0,58× periode 2020-23; tanpa 2% trade terbaik PF 0,92 → profit bergantung pada ekor). Skala risiko tidak bisa
  memperbaiki T9 (satuan R). (Info, BUKAN vonis: terhadap PIT 2022-26 sendiri rasio 0,89.)
- **VONIS: GAGAL (T9)**. T1, T3-T7 lolos nominal & stres (T6 kini lolos berkat 0,85%; T7 = 10 tepat di batas), T2 WF lolos, T8 11,4/mgg + K2.
  Catatan jujur tetap: K4 dipilih setelah melihat 2022-26 dan PIT sudah dipakai pagi ini → angka ini bukan OOS independen.
- Usulan berikutnya (konkret): T9 hanya bisa dibuktikan di data BARU → pra-daftar sekarang uji maju bayangan K4@0,85% sejak 4 Des dengan
  ekspektasi PIT OOS ±0,06R/trade (35,5 R/thn ÷ ±590 trade/thn) dan ambang tertulis; paralel, keluarga malam di mesin k4.py yang menyerang
  penurunan R/trade 2024+ (mis. monitor edge PF 12 bln disimulasikan DI DALAM mesin) — dinilai dengan aturan pra-daftar yang sama.
  Perubahan risiko 1% → 0,85% = usulan untuk pemilik (ATURAN E.5), tidak dipasang.

## 4 Des 2026 (CAPEX sore b) · BEDAH penurunan T9 K4 + pra-daftar 2 perubahan · live-konsisten + WF + stres −0,03R
- Skrip/hasil: `eksperimen/capex_2026-12-04b_bedah.py` → `hasil_capex_2026-12-04b_bedah.log`; pra-daftar `eksperimen/capex_2026-12-04b_pradaftar.md`
  (09:28 UTC, sebelum uji); uji `hasil_capex_2026-12-04b.log` (skrip `capex_2026-12-04.py` tanpa perubahan). Data /tmp/data dipakai ulang.
  K4 bot dijalankan ulang (identik byte); K4 PIT + juara memakai CSV CAPEX siang di /tmp/cx_crypto (n 4175, +319,9R = sama log) karena
  run PIT pertama terbunuh OOM (memori dibagi dengan agen lain).
- **BEDAH (tanpa memilih parameter)**, dekomposisi dR/thn = frekuensi + mutu (R/trade):
  - Daftar bot 60,9 → 40,5 R/thn (−20,4): modul utama −19,7 (mutu −25,1, frekuensi +5,4); revenge K2 −0,7 (kecil). Long −11,1, short −9,3
    (short: lebih sering 214→298/thn tapi R/trade 0,084→0,029). Per keluar: SL penuh lebih sering 45→59/thn (−13,6), TP/trail long lebih
    kecil 2,21→1,89R (−8,8); kunci +2,0, stagnan +1,5 (bukan penyebab).
  - PIT 54,1 → 35,3 (−18,8): utama −17,3 (mutu −15,0); TP/trail ≥0,5R LEBIH JARANG 53→44/thn (−16,0, R/trade sama 1,77); SL penuh −5,5.
    **Peringkat koin**: 1-10 stabil (R/tr 0,104→0,110, −0,5 R/thn); 11-25 −10,5 (0,098→0,036) dan 26-50 −6,9 (0,023→−0,038) → ±93% penurunan
    PIT ada di koin peringkat 11-50. Short R/trade 0,065→0,027 (−7,9).
  - Ringkas: penurunan = **R/trade turun (bukan frekuensi)**, terkonsentrasi di koin peringkat 11-50 & sisi short; pemenang besar makin jarang.
- **Rezim (info, definisi T9 TIDAK diubah)**: R/thn per tahun PIT 2020 +95,9 (BTC +303%) · 2021 +27,0 · 2022 +25,4 · 2023 +67,8 · 2024 +39,0 ·
  2025 +19,7 · 2026 +48,5. Daftar bot 2020 +84,4. Pembanding 2020-23 dibesarkan oleh 2020 (bull): tanpa 2020, bot 2021-23 = 52,7 → 0,7× = 36,9
  (OOS bot 40,5 akan lolos, PIT 35,3 = 0,96× ambang). Jadi T9 gagal SEBAGIAN karena 2020 luar biasa, tetapi R/trade OOS tetap < 2021-23
  bot (0,065 vs 0,090). Keputusan definisi = pemilik.
- **Uji pra-daftar** (aturan = capex_2026-12-04_pradaftar.md; semesta utama PIT):
  - V1 K4+bay3: bot T9 LOLOS tipis (40,0 vs 39,7) tetapi **PIT T9 GAGAL** 36,5 < 0,7×56,7 = 39,7; PIT stres T7 GAGAL (runtun 12).
    PIT 2022-26 PF 1,59 (stres 1,33), DD 11,0% (stres 15,1%). P_rasio vs K4 PIT 0,90 (stres 0,96), vs juara 0,84 (stres 0,45).
  - V2 K4+jam3h48: **GAGAL** T9 (PIT 32,4 < 37,1; bot 35,6 < 37,1). P_rasio vs K4 PIT 0,58.
- **VONIS: GAGAL (T9)** untuk K4, V1, V2. Tidak ada klaim.
  BIAS (jujur): V1/V2 dipilih setelah melihat bedah yang memuat OOS 2024-26 dan sudah ada di grid pagi (K4 'none' dipilih dari grid itu) →
  P_rasio V1 vs K4 0,90 TIDAK bisa diklaim; paling jauh catatan untuk bayangan. Perubahan ke-3 (filter koin peringkat 11-50 / short) tidak
  diuji (butuh kode mesin baru; juga akan dipilih dari OOS = bias).
- Usulan: (1) pemilik memutuskan apakah pembanding T9 memakai 2020-23 penuh (rezim 2020); (2) uji maju bayangan K4 (+V1 sebagai
  pembanding bayangan) dengan ekspektasi ±0,06R/trade; (3) hipotesis struktural untuk data BARU: edge hanya bertahan di koin top-10.

## 8 Des 2026 · RISET (Selasa) · WF TETAP target-dulu (live-konsisten) · penantang CM013 di mesin
- Mode: riset biasa (sesi crypto berikutnya Jumat 11 Des, masih Desember). Alarm: hanya blocker B4. Ruang Owner: B4 **DISETUJUI** pemilik
  (#4, 4 Des) — tetapi `riset/unduh_crypto.py` di luar wilayah tulis sesi crypto → status blocker `disetujui`, implementasi oleh direktur/sesi
  ber-wilayah riset/ (keputusan belum ditandai ditindaklanjuti). Data riset tetap ditambal `lengkapi_celah.py` (36.000 candle, 50 koin).
- Harian (7 Des 05:57 WIB, < 36 jam, OK): kesehatan live 47 trade +11,8R vs replay 48 +11,3R (8 beda = rantai slot/HYPE). KINERJA: minggu lalu
  −2,21R (6 trade), minggu ini 0 trade; ekspektasi ±7×0,26 = +1,8R ± 6R → dalam rentang. SL 7 hari: AAVE SELL CELAH (SELL MEDIUM BTC searah 2/12,
  P 0,18), AERO SELL LONJAKAN 3,0 ATR; BUY LOW BTC lawan 1/3 (P 0,06, hanya 1 SL) → tidak ada kategori berulang ≥ 3 / ≥ 2 dgn P < 0,10 → aksi tidak wajib.
  Bayangan sejak 4 Des: K4 3 trade −0,20R vs juara 1 trade −0,61R (terlalu dini).
- Data diunduh ulang 8 Des (50 koin, s.d. 7 Des) + tambal celah. K4 replay n 4126 +362,6R (4 Des: 4119 +362,0R) → konsisten.
- **#114 WF TETAP target-dulu (pra-daftar `eksperimen/wf_tetap_2026-12-08_pradaftar.md`, ditulis sebelum grid)**: grid 169 K4 (tanpa varian baru) di mesin
  live-konsisten, daftar bot, risiko 1%, skor = T1,T3-T7 nominal + stres (maks 12), seri runtun/DD stres, syarat tetangga. Skrip
  `eksperimen/wf_tetap_2026-12-08.py`, hasil `eksperimen/hasil_wf_tetap_2026-12-08.log`.
  - W1 (latih 20-21) b0.2_k0.1_f0.625_bay3 → uji 22-23 PF 1,62, DD 12,2%, runtun 9; stres PF 1,39, runtun **14**.
  - W2 (latih 20-23) b0.15_k0.1_f0.625_bay4 → uji 24-25 PF 1,50, DD 8,2%, runtun 10; stres PF 1,24, runtun 11.
  - W3 (latih 20-25) b0.15_k0.1_f0.625_jam3h48 → uji 2026 PF 1,29, +24%/thn, runtun 9; stres PF **1,08**, +6,8%/thn (T3/T5 stres ❌).
  - Sambungan 2022-26 (CAMPURAN 3 konfigurasi): WR 67,6%, PF 1,50, +37,0%/thn, DD 12,2%, runtun 10, 0 minus; stres PF 1,26, DD 14,5%, runtun 14 ❌;
    tanpa 2% terbaik PF 1,12, 2026 minus. T9 OOS 24-26 32,8 R/thn < 0,7×48,5 = 33,9 ❌ (info tanpa 2020: ambang 30,7). P_rasio vs juara 0,39 (stres 0,05).
  - Versi W3 sendiri 2022-26 (in-sample): PF 1,43, DD 11,9%, runtun 9; stres PF 1,19, DD 19,6%, runtun 9.
  - **VONIS: GAGAL** (a: stres T7 & jendela 2026; c: T9). PIT TIDAK dijalankan (aturan pra-daftar). Bias: ini selektor ke-3 pada grid yang sama (skor1/skor2 4 Des).
- **#115 Penantang malam CM013 → mesin** (pra-daftar tambahan, ditulis setelah vonis #114, sebelum uji): 4 padanan; terbaik C1 b0.75_k0.1_f0.5_bay2
  (IS & OOS T1,T3-T7 nominal+stres; OOS PF 1,68, runtun 9, 4,4 trade/mgg). Tetangga 18 konfigurasi: 4/18 lolos (22% < 60%) — semua gagal di T7
  (runtun 11-14) → puncak sempit, GAGAL, tidak ke PIT. Unduhan PIT dimulai lalu dihentikan (tidak dipakai; data terkunci tidak tersentuh).
- Pelajaran: di mesin live-konsisten T7 (runtun ≤ 10) adalah kendala pengikat — keluarga kunci longgar & ketat sama-sama berayun 9-14 antar tetangga/
  jendela; dan edge 2026 di bawah stres tipis (PF 1,08-1,22). Kenaikan target sah: 0. Varian dinilai sesi ini: 169 + 1 juara + 4 + 18 = 192.
- T10 SNR tidak dikerjakan (add-on). MENU bayangan tidak diubah (K1 pembanding, K2, K4). Total ide crypto diuji: ±37 (+#114, #115).

## 11 Des 2026 · RISET (Jumat) · #116 mode runtun · konfirmasi ulang K4 @0,85% (data baru, PIT tanpa memilih)
- Mode: riset biasa (sesi crypto berikutnya Selasa 15 Des, masih Desember). Alarm: kosong (alarm.json 10 Des). B4 tetap `disetujui`, menunggu
  direktur (tambalan `lengkapi_celah.py` aktif; hari ini 0 candle perlu ditambal — arsip Nov sudah terbit).
- Harian (10 Des 13:28 WIB, < 36 jam, OK): kesehatan live 54 trade +15,0R vs replay 55 +14,6R kotor (7 beda = rantai slot/HYPE). 7 hari: 8 trade +2,62R,
  0 SL, 0 stagnan. Kelompok 28 hari: tidak ada yang berulang (BUY LOW BTC lawan 1/3, P 0,06, hanya 1 SL) → aksi tidak wajib.
  Bayangan: K1 13 trade +0,10R (juara periode sama +0,82R) · K2 8 trade +2,83R (juara +2,55R) · K4 9 trade +1,06R (juara 3 trade +0,16R).
- Data diunduh ulang 11 Des (50 koin + PIT 227 koin, s.d. 10 Des). HYPE kini cukup panjang untuk replay (koin 50, sebelumnya 49) → rantai slot berubah.
  K4 m116_mesin identik byte dengan k4_mesin asli (n 4126, +371,9R; 8 Des +362,6R: selisih = data baru Des + HYPE).
- **#116 mode runtun (pra-daftar `eksperimen/m116_pradaftar_2026-12-11.md`, ditulis sebelum kode jalan)**: TP 67% @ +0,4R (#91) hanya saat S ≥ ambang.
  A fill S≥3 (256 posisi), B fill S≥5 (41), C semua posisi S≥3 (391). Daftar bot 2022-26 @0,85%: nominal sama dengan K4 (PF 1,62-1,63, runtun 9) tetapi
  **stres runtun 11 untuk ketiganya** (K4: 9) → syarat (1) GAGAL. P_rasio vs K4 0,74 / 0,23 / 0,89. **VONIS: GAGAL**, tidak ke PIT, tidak ada ambang lain.
  Penyebab: posisi yang ambil 67% di +0,4R lalu kena SL penuh = −0,06R (tetap kalah), dan kunci K4 sudah menangkap trade yang sempat untung.
- **Konfirmasi ulang K4 @0,85% (versi pra-daftar 4 Des, TANPA pemilihan; data baru)**:
  - Daftar bot 2022-26: WR 67,8%, PF 1,62, +40,9%/thn, DD 11,2%, runtun 9; stres PF 1,36, DD 13,6%, runtun 9; jendela 22-23/24-25/2026 OK (stres PF 1,48/1,27/1,32).
    T9 OOS 24-26 43,8 R/thn ≥ 0,7 × 61,0 = 42,7 → LOLOS tipis (4 Des: 40,7).
  - **PIT 2022-26** (data terkunci, sekali): WR 67,0%, PF 1,54, +36,0%/thn, DD 12,9%, runtun 10, 0 minus; stres PF 1,29, +20,8%/thn, DD 18,5%, runtun 10.
    Jendela 22-23/24-25/2026 PF 1,56/1,40/1,80 (stres 1,32/1,15/1,52) OK. T8 11,4/mgg ≥ juara 6,8. Tanpa 2% terbaik PF 0,93 (bergantung ekor).
    **T9 OOS PIT 39,3 R/thn < 42,7 → GAGAL** (4 Des 35,5; celah 7,2 → 3,4 R/thn). Info: terhadap PIT 2020-23 sendiri (54,1 → 37,9) lolos.
  - Kenaikan berasal dari data baru (trade yang tutup 4-10 Des + HYPE), bukan seleksi; tetap terlalu sedikit untuk vonis. Tidak ada klaim milestone.
- Penantang malam CM013 (10 Des, lapis pasca-proses → bukan bukti): 8 dipindah ke mesin (padanan seperti 8 Des): 4/8 lolos T1,T3-T7 nominal+stres IS & OOS,
  tetapi semua 4,1-5,7 trade/mgg (< juara 7,1; jeda-bayangan membuang ±55% sinyal) dan dipilih dengan syarat OOS → tidak dinaikkan.
- MENU bayangan tidak diubah (K1, K2, K4). T10 tidak dikerjakan (add-on). Varian dinilai: 3 (#116) + K4 ulang + 8 padanan CM013 = 12. Total ide ±38.
- Skrip/hasil: `eksperimen/m116.py`, `m116_mesin_2026-12-11.py`, `m116_nilai.py`, `hasil_m116_2026-12-11.log`.

## 15 Des 2026 · RISET (Selasa) · #117 DD mark-to-market K4 (wajib audit #3) · konfirmasi K4 · padanan CM013
- Mode: riset biasa (sesi crypto berikutnya Jumat 18 Des, masih Desember). Alarm: kosong (alarm.json 14 Des). B4 tetap `disetujui`, menunggu
  direktur (tambalan `lengkapi_celah.py` aktif; hari ini 0 candle perlu ditambal, 228 file).
- Harian (14 Des 13:46 WIB, < 36 jam, OK): kesehatan live 55 trade +15,74R vs replay 56 +15,25R kotor (7 beda = rantai slot/HYPE). 7 hari: 8 trade
  +3,93R, 0 SL, 0 stagnan (2 minggu tanpa SL). Kelompok 28 hari tidak berulang (BUY LOW BTC lawan 1/3 P 0,06, 1 SL). Bayangan: K1 14 trade +0,61R
  (juara +1,52R) · K2 9 trade +3,53R (juara +3,25R) · K4 11 trade +2,51R (juara 4 trade +0,86R).
- Temuan administrasi: AUDIT_2026-12-04_crypto_K4.md (auditor independen 4 Des sore) sudah ada — status.json masih menulis "menunggu audit".
  Diperbaiki. Dari 5 "wajib diperbaiki", #3 (DD mark-to-market) belum pernah dikerjakan → fokus sesi ini.
- **#117 DD MTM (pra-daftar `eksperimen/m117_pradaftar_2026-12-15.md`, ditulis sebelum kode)**: `m117_mesin_2026-12-15.py` = salinan k4_mesin + kolom
  harga (n/R sama: bot n 4128 +372,4R), `m117_mtm.py` menghitung ekuitas tiap jam dengan posisi terbuka.
  | @0,85% | DD tutup nominal / stres | DD MTM nominal / stres |
  | K4 PIT 2022-26 | 12,9% / 18,5% | 17,1% / **23,2% ❌** |
  | K4 daftar bot | 11,2% / 13,6% | 15,7% / 17,7% ✅ |
  | juara v2 daftar bot | 13,9% / 15,5% | 18,3% / 19,7% (@1%: 20,5% / 22,0%) |
  Penyebab selisih: profit mengambang besar yang dikembalikan trailing (puncak Jun 2026 ±+16R mengambang pada 9 posisi short → dasar Agu 2026),
  bukan rugi mengambang (terburuk satu jam −2,6R PIT). **VONIS T6-MTM @0,85%: GAGAL** (PIT stres). Risiko ±0,73% → PIT stres MTM 20% (T5 tetap
  ±+17,8%/thn stres) = USULAN pemilik, disetel dari data yang sama (in-sample, seperti 0,85%).
- **Konfirmasi K4 @0,85% (tanpa memilih, data s.d. 14 Des)**: daftar bot PF 1,62, +40,9%/thn, DD 11,2%, runtun 9; stres PF 1,36, runtun 9; T9 43,8 ≥ 42,7
  LOLOS tipis. PIT PF 1,54, +35,9%/thn, DD 12,9%, runtun 10; stres PF 1,29, DD 18,5%, runtun 10; jendela 3/3 OK; **T9 PIT 39,2 < 42,7 GAGAL** (tetap).
  (m116_nilai mencetak "LOLOS" untuk PIT karena memakai pembanding PIT sendiri 54,1 → 37,9 = info, bukan aturan pra-daftar 4 Des.)
- **Uji maju T9** dipradaftar (bagian C): dinilai ≥ 40 trade K4 bayangan / 29 Des; lolos bila R bersih/trade ≥ 0,042 dan R ≥ juara − 2R.
  Saat ini 11 trade, +0,23R/trade → terlalu dini.
- **#118 penantang CM013 malam 14 Des → mesin** (6 padanan): semua T8 ❌ (4,2-5,6 trade/mgg < 7,1), 4/6 juga T7 ❌. Tidak dinaikkan.
- MENU bayangan tidak diubah (K1 pembanding, K2, K4). T10 tidak dikerjakan (add-on). Varian dinilai: K4 ulang ×2 + MTM 3 versi + 6 padanan = 11.
  Total ide crypto ±40. Skrip/hasil: `eksperimen/m117_*.{md,py}`, `hasil_m117_2026-12-15.log`.

## 18 Des 2026 — Sesi push pemilik (sore), diintegrasikan sesi direktur
- File: push-2026-12-18.md, eksperimen/push_2026_12_18_* (+ hasil log). Risiko ex-ante dicek di hasil_push_2026_12_18.log (cocok: 0,674% 2022, 0,541% 2023+).
- Aturan risiko R-WF17 (ex-ante): min(0,85; 17% / DD MTM stres latih) → K4 @0,54%. WF 2022-26: T1-T8 ✅ (stres ✅; PIT stres 2025 +1,3% tipis),
  PF 1,54, WR 67%, +23%/thn (stres +13%), DD MTM stres 15,5%, runtun 10, 11,4/mgg. T9 ❌ PIT 39,0 < 42,7.
- Uji maju K4 (pra-daftar 15 Des): 11 trade +2,28R vs juara 6 trade +1,19R; R/trade ✅, R ≥ juara − 2R ✅, ≥ 40 trade ❌ (10 dari 11 dibuka
  4-5 Des, efektif 2-3 pengamatan). Target 40 trade tidak tercapai 29 Des (±Jan-Feb).
- P2.2 filter umur listing F365: GAGAL. Usulan pemilik: risiko K4 0,54% (tidak dipasang).
- 18 Des malam: pemilik SETUJU risiko K4 0,54% (R-WF17). Blocker B-CRYPTO-R054: disetujui, menunggu pemasangan (sesi project).

## 22 Des 2026 · push riset pemilik (CRYPTO)
Rincian: riset/push_2026_12_22/LAPORAN.md (pra-daftar PRADAFTAR.md). C1-C5 + C1E (14 varian) gagal IS 2020-23; OOS tidak dibuka.
- Bagian 2 (bongkar total): P6: ensembel jendela gagal; T48 pasca-hoc lewat semua angka (tidak dihitung); WF 7 varian: T9 PIT 41,6 ≥ 41,4 ✅, daftar bot 38,8 ❌. Lihat riset/push_2026_12_22/LAPORAN.md bagian 2.

- 22 Des malam: K4 diuji ulang dengan funding Hyperliquid (sumber bot live). T1-T8 normal tetap lolos, klaim stres dicabut (2025 minus), T9 PIT 32,4 < 44,1. Riset (pit.py, backtest_crypto.py, _replay.py) kini Hyperliquid dulu. Rincian: eksperimen/k4_funding_hl_pradaftar.md.

- 22 Des malam: signal_bot.py: funding gagal diambil != tidak positif. Order SELL lama bertahan maks 6 cek (FUND_GAGAL_MAKS). Uji: kasus PUMP 12 Des benar, K4 & v2 backtest identik, 155 langkah live beda 0.

- 24 Des: risiko bot live crypto swing 1,0% → 0,8% (pemilik). Sebab T6: DD backtest 23,3% pada 1%. Strategi, order, dan sinyal tidak berubah; hanya ukuran posisi. Saringan massal ikut RISIKO 0,8.

## 26 Des 2026 · sesi direktur (pagi) — PINDAH dari FX ke crypto swing (pilihan pemilik 26 Des 08:45 WIB)
- Sesi 23-25 Des dilewati: menunggu pilihan pemilik (FX vs crypto). FX: pencarian dihentikan sesi 22 Des, M4 di bayangan.
- Host data crypto (Binance data, Hyperliquid) diblok di sesi Duet → eksperimen mesin tidak bisa dijalankan di sini; jalur = saringan malam.
- #119 dipradaftar (eksperimen/m119_pradaftar_2026-12-26.md), keluarga malam CM015: SELL dibuang / bobot 0,25 / dibuang sejak 12 Mei 2023.
  Alasan: funding HL → SELL +0,012R/trade < biaya stres 0,03R → T1 stres 2025 gagal. PASCA-HOC (dipicu temuan 22 Des), bukan klaim.
- Uji maju K4 (dashboard 23 Des): 20/40 trade, +0,41R (0,02R/trade < 0,042 syarat) vs live −0,82R periode sama. Tidak bisa dinilai 29 Des.

## 26 Des b (sesi direktur, siang)
- Aturan baru pemilik 26 Des: riset tidak berhenti menunggu jawaban; hanya bot live/risiko/target menunggu izin.
- #120 (T6) dipradaftar (eksperimen/m120_pradaftar_2026-12-26.md): keluarga malam CM016 memutar MESIN K4 (revenge K2 + kunci, funding HL) di Actions
  lalu bobot w = 1/(1+a·max(0,n−m)) menurut posisi searah terbuka saat isi. Setara mesin (ukuran saja). Juga menghasilkan 'K4 dasar' di saringan malam.
- T7 (runtun tepat 10): grid b/k/frac/jeda sudah habis (#113/#114/#116/#118). Ide T7 baru belum ada; bobot #120 tidak mengubah runtun.

## 26 Des c (sesi direktur, sore) — hasil saringan malam 26 Des 05:31Z
- CM016 jalan (mesin K4 di Actions OK). K4 dasar daftar bot: IS PF 1,87 +49%/thn DD 9,1% runtun 9 · OOS PF 1,49 +32% DD 11,2% runtun 9, stres PF 1,24, 0 tahun minus.
- #120 GAGAL (aturan 1 m120): DD turun (a0,5 m2: IS 6,9%, OOS 9,2%) tetapi OOS/IS %/thn 0,60 < 0,7. Bobot memotong OOS lebih banyak. Tidak dilanjutkan ke MTM PIT.
- #119 CM015 (juara v2) jalan tetapi angka tidak tampil (hanya 20 teratas dilaporkan). Diganti CM017: #119 di mesin K4 + tulis rincian ke massal/cm017-TGL.md (runtun & DD normal/stres, R/thn IS vs OOS, per tahun).

## 27 Des (sesi direktur, dini hari) — hasil CM017 (saringan 26 Des 18:31Z)
- Mesin K4 daftar bot funding HL: 4.137 trade, 11,3/mgg, runtun 10 normal / 11 stres (r−0,03<0), DD 14,9R / 17,7R, IS 48,8 R/thn, OOS 40,0 (0,82), 0 tahun minus 2020+ normal & stres.
- #119 GAGAL aturan 1: SELL w0 → 2022 −3R (stres −10R), runtun 7; SELL 0,25 → 2022 stres −3R. SELL dibuang sejak HL = info (OOS/IS 0,65).
- #120 a0,5 m2 di basis R: DD stres 17,7 → 15,2R, OOS/IS 0,75 (basis R) vs 0,60 (basis %/thn saringan). Putusan tetap GAGAL (aturan pra-daftar memakai laporan saringan).
- PERINGATAN T7: runtun stres K4 di daftar bot = 11 > 10 (klaim 'stres 10' dari PIT). Perlu dicek definisi stres runtun yang dipakai klaim PIT. #121 (CM018) membedah runtun ≥ 8.

## 27 Des b (sesi direktur, pagi)
- Uji maju K4 (riset/harian/crypto.md 26 Des 23:47 WIB): 22 trade +0,51R (0,023R/trade) vs juara 14 trade −1,62R. Penilaian 29 Des disiapkan; < 40 trade = terlalu dini.
- Koreksi 27 Des: T7 resmi (k4_funding_hl_nilai.py → inti.nilai) dihitung mulai 2022-01-01; runtun stres 11 di CM017 dihitung 2019-26. Tanggal runtun dicek di cm018.

## 27 Des c (sesi direktur, sore) — hasil CM018 (#121)
- 7 runtun stres ≥ 8 di K4 daftar bot (2021-11 ×2, 2023-02 [11], 2024-03, 2025-06 [10], 2026-05, 2026-10). 5/7 SELL 70-100%; 7-9 koin per runtun.
- KOREKSI ATAS KOREKSI pagi: runtun stres 11 ada di Feb 2023 → DALAM jendela resmi 2022+. T7 stres di daftar bot GAGAL (11 > 10); PIT 10 (klaim lama) tetap tipis.
- #122 dipradaftar (ide.md): maks SELL terbuka 3/5, jeda SELL 72 jam setelah 2/3 SELL kalah → CM019 (tulis cm019-TGL.md dgn runtun 2022+).

## 28 Des (sesi direktur, dini hari) — hasil CM019 (#122)
- K4 dasar 2022+: runtun 10/11. Maks 3 SELL: 6/8, OOS/IS 0,91, DD stres 17,1R, tetapi 2022 +12R normal / −1R stres → GAGAL (tahun minus). Maks 5: 8/10 → GAGAL (aturan ≤ 9). Jeda SELL 72j (k 2/3): 10-11/11, DD naik → GAGAL.
- #123: N dipilih WF bergulir (CM020). Pasca-hoc parsial, ditulis jujur.

## 28 Des b (sesi direktur, sore) — hasil CM020 (#123)
- WF memilih N=4 (2022, 2024-26) dan 5 (2023). Jahitan 2022-26: runtun 8/10 stres, 0 tahun minus normal & stres, 9,9/mgg, DD stres 16,8R. K4 dasar 10/11.
- LOLOS aturan saringan #123. Batas: pasca-proses (slot bebas tidak diisi), hanya daftar bot, runtun stres tepat 10. #124 = batas DI MESIN + WF (CM021).
- Bila #124 lolos: validasi PIT 2022-26 @0,54% C1/C2 + DD MTM butuh sesi project (data PIT tak ada di saringan malam). Usulan live butuh izin pemilik.

## 29 Des 2026 (sesi direktur, dini hari) — PENILAIAN UJI MAJU K4 + hasil CM021
- Uji maju K4 (riset/harian/crypto.md 28 Des 23:46 WIB): 24 trade +0,26R (0,011R/trade), juara 17 trade −2,25R. Putusan pra-daftar: TERLALU DINI (< 40). T9 tetap ❌. eksperimen/k4_ujimaju_penilaian_2026-12-29.md.
- #124 (batas SELL di mesin, N dipilih WF): GAGAL — WF pilih 2023:N6 → runtun stres 11. N tetap 3/4/5: runtun stres 9/10/10, 0 tahun minus normal & stres → info pasca-hoc; #125 usulan uji maju N=4 mulai 2027.

## 29 Des b (sesi direktur, pagi) — KOREKSI hitungan OOS/IS di file cm017/cm019/cm020/cm021
- _rinci membagi R IS dengan 5 tahun (2019 sebagian ikut) → IS terlalu kecil, OOS/IS terlalu besar. Diperbaiki (IS = 2020-23).
- Angka benar dari tabel per tahun: K4 dasar IS 61,0 R/thn, OOS 40,0 → 0,66 (< 0,7, sejalan dgn T9 resmi gagal). #122 maks 3: IS 48,3, OOS 35,2 → 0,73 (info, #122 tetap gagal krn 2022 stres).
- Putusan #119/#120/#122/#123/#124 TIDAK berubah (aturannya memakai tahun minus, runtun, atau laporan saringan, bukan rasio _rinci).

## 31 Des 2026 — LAPORAN AKHIR 2026 (sesi direktur)
- Ringkas semua bot ditulis di riset/laporan/crypto/riset-2026-12-31.txt. Lolos T1-T9: intraday (versi live). XAU-T8 & crypto K4: T1-T8 dekat, T9 lewat uji maju. FX M4: T1 gagal.
- Uji maju K4 (riset/harian/crypto.md 30 Des 23:47 WIB): 28 trade +0,27R, juara 19 trade −2,99R → masih terlalu dini.
- 31 Des sore (penutup): status semua bot tidak berubah sejak laporan akhir pagi. Routine riset harian selesai; routine lama per bot menunggu keputusan pemilik.

## 1 Jan 2027 — sesi terjadwal
- K4 @0,54% live. 01-C2 tercapai: R-WF17 latih s.d. 31 Des -> daftar bot 23,6R, PIT 31,4R -> 0,54% tetap (PIT tidak diunduh ulang).
- Uji maju bayangan K4: 32 trade -0,39R vs juara -3,97R. 0 SL 7 hari.
