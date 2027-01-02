# Jurnal riset · FX MAJOR

## 20 Nov 2026 — riset awal & pemasangan (sesi bersama pemilik)
- Data: Dukascopy H1 2015-2026 (7 pair), M5 2020-2026 (4 pair), Setra H1 2025-2026. Spread asli Exness Standard Cent.
- Putaran 1: 8 kandidat klasik semua minus (spread konservatif). Putaran 2: N3 breakout level minggu lalu lolos.
- Putaran 3-4: level lain merusak edge; Senin dilewati memperbaiki; 7 pair (pilihan pemilik) → 3,1/mgg.
- Putaran 5-6: PENGISI & BALAS gagal; susulan gaya XAU (RSI2) gagal 0/192; SUSULAN "pasang ulang level" lolos 18/18.
- Putaran 7: optimasi bersama UTAMA+SUSULAN (11/12 thn), bot ke-3 LANJUT setelah TP lolos 2/108.
- Dipasang (uji maju ke chat pribadi): UTAMA + SUSULAN + LANJUT, risiko 0,75%. Belum mencapai: ≥ 4/mgg, tanpa tahun minus.

## 22 Nov 2026 — riset mingguan #1 (riset biasa)
- Rutinitas harian 21 Nov dibaca: replay IDENTIK (0 trade), tanpa SL. Juara direproduksi persis di skrip eksperimen (3 dtk/run).
- Saringan 10 ide (IS 2015-22): 4 sumber edge baru (level bulan lalu, range minggu berjalan, akhir bulan fix, momentum USD) PF 0,82-1,01;
  semua penambah frekuensi merusak edge. Uji penuh 3 teratas (13 tembus ulang, 14 pasang ulang BE, 15 BALAS palsu): semua gagal
  (OOS/Setra/M5). Data terkunci Setra sudah dipakai untuk ide 13, 14, 15.
- BALAS setelah SL: 3 definisi baru tanpa edge → tidak diusulkan. Tidak ada kandidat baru; MENU tetap. Total ide ±1.410.


## 27 Nov 2026 — sesi dorong bersama pemilik
- SNR tahap 0+1 LULUS (dimajukan). Tahap 2 putaran 1: bobot SUPDEM 0,5× kandidat (P 0,80-0,84).
- Edge baru: SUSULAN dilewati/0,5× bila range 5 hari > kuantil 80% WF (P 0,92; + SNR 0,95). OOS terkontaminasi (fitur dipilih setelah melihat 2023). Stres +0,05R: PF OOS juara 1,05.
- Bank massal: keluarga_usulan.py F008-F011 (146 varian, 91 penantang; teratas masih 2023 minus & runtun 13).

## 29 Nov 2026 — riset mingguan + REVIEW BULANAN November
- **Temuan data (blocker):** feed Setra FX tertinggal 12-20 jam dari harga nyata (per pair; korelasi 0,99-1,00 pada lag; jangkar ECB:
  Dukascopy 2,8 pip vs Setra 16 pip, Setra+15 jam 3,2 pip). Senin Setra 5-12 candle. Replay BEDA (4 live vs 9 replay, data Setra
  berubah antar unduhan). Trade live NZDUSD −3,32R = artefak. Validasi Setra 2025-26 (T9) batal. XAU Setra juga lag 18 jam (info).
- Mitigasi SL backtest: 749 SL = palsu ≤2 jam 34% · sempat untung lalu balik 32% · perlahan 30% · SL lalu TP 5%; 2 kategori teratas
  didominasi SUSULAN. F014 (SUSULAN s/d 22:00) kandidat → MENU; F013 (BE SUSULAN) ditolak.
- SNR tahap 2 put.2 (konfluensi di level) & put.3 (jarak zona, F012) gagal → sesi berikut definisi baru (sesi 3/3).
- Edge baru: nilai relatif pairs (F015) gagal. Saringan massal dijalankan lokal: 188 varian, 18 penantang (16 F012, 1 F014, 1 F013).

## 3 Des 2026 — sesi dorong T7/T6/T1: manajemen keluar di atas juara (keputusan pemilik: lolos T1-T10 31 Des, target tidak dilonggarkan)
- Juara live (mesin saringan, H1 7 pair, risiko 0,75%): WR 42% PF 1,26 14,5%/thn DD 24,3% runtun 14, minus 2018 & 2023
  (stres 0,05R: minus 2018/2019/2023/2024, DD 31%). Runtun ≈ log(N·WR)/log(1/(1−WR)) → T7 butuh WR ±55%+.
- Lapisan keluar FX (`eksperimen/t7_keluar_fx.py`, versi FX t7_overlay): KUNCI +b R → SL +k R mulai candle berikutnya, PARSIAL f di
  +p R; candle isi & candle keluar asli DIABAIKAN, biaya keluar baru = spread asli + 0,02R. SUSULAN & LANJUT tetap (ATURAN J).
  Grid terdaftar 1.260 varian (KUNCI 9 × PARSIAL 7 × rng5 2 × monitor PF pair 2 × jeda 5).
- WF-1 (aturan seleksi terdaftar: skor stres = (−thn minus, target lolos, −runtun, rasio)): pilihan memakai monitor w0 + jeda →
  uji 2019-26 WR 48% DD 13,6% runtun 8 tetapi 2,2 trade/mgg (GAGAL T8) & minus 2019 + 2021; P_rasio 2019+ 0,68 · 2023+ 0,955. GAGAL.
- WF-2 (didaftarkan SETELAH melihat WF-1 → jendela uji sebagian terkontaminasi): + monitor w0,5 (frekuensi tetap), T8 syarat keras.
  Pilihan ≤2020, ≤2022, ≤2024 sama: **b0,75 k0,4 p1,5 f0,5 + rng5 SUSULAN q80 + monitor PF pair 365 h <1 → 0,5×, tanpa jeda**;
  ≤2018 memilih tanpa lapisan. Uji gabungan 2019-26: WR 47% PF 1,34 13,0%/thn DD 14,4% runtun 11 3,0/mgg, minus 2019 (−3,5%);
  juara: WR 41% PF 1,25 DD 22,6% runtun 14, minus 2023. P_rasio 2019+ 0,84 (stres 0,77) · 2023+ 0,97 (stres 0,96).
- Versi itu di data penuh: WR 49% PF 1,33 13,0%/thn DD 14,4% runtun 9 3,1/mgg, minus 2019 −1,0% (stres: −6,5%, DD 17,5%).
  OOS 2023+: 7/7 (stres 6/7: 8,1%/thn). Validasi M5 (4 pair 2020-26, mesin diulang di M5, parameter tetap): WR 58% vs 42%,
  DD 9,7R vs 22,4R, runtun 8 vs 21, P_rasio 0,93 (stres 0,91) → arah konsisten, H1 tidak optimis untuk lapisan ini.
- Status: kandidat (ide #27) → bayangan. MASIH GAGAL: T1 (2019 minus, IS), T7 di uji gabungan WF (11; jendela 2019-20), T8 tipis
  (3,0-3,1/mgg), T9 P 2019+ < 0,90, T10 SNR. Keluarga malam baru F016_ACAK_t7_keluar (60 varian/malam). Hasil: eksperimen/hasil_t7_keluar_fx_2026_12_03.txt.

## 3 Des 2026 (b) — agen riset FX: kunci ketat, T1 2019, aturan seleksi (3 putaran WF terdaftar, total 805 varian)
- Diagnosa 2019: juara 2019 +2,8R (UTAMA +4,8 / SUSULAN −2,4 / LANJUT +0,4; USDCHF −6,0R, USDCAD −2,0R). Kandidat #27 2019 −1,4R
  (UTAMA +1,2 / SUSULAN −3,0 / LANJUT +0,4) → lapisan keluar memotong pemenang 2019; SUSULAN = modul rugi. Spread/R median 2019 0,093
  = tertinggi 2015-26 (2015: 0,049); SUSULAN kuartil spread/R teratas ±impas (+0,02R/trade vs +0,14..0,19).
- Putaran 1 (`eksperimen/t7_kunci_ketat_fx_2026-12-03b.py`, 400 varian, skor stres 0,05R targets-first): KUNCI KETAT b0,3-0,5 k0,1-0,2
  TIDAK menang di FX (biaya keluar spread 0,05-0,10R + 0,02R membuat k ≤ 0,2 ≈ impas → di stres jadi kalah, runtun naik) — beda dengan
  crypto. Monitor per MODUL (pair×strat) / per strat tidak memperbaiki 2019. WF: ≤2018 tetap memilih "tanpa lapisan + rng5 + monitor
  pair" (0 tahun minus & 7/7 di 2015-18 stres) → uji 2019 −3,5%; gabungan 2019-26 WR 47% PF 1,32 12,1%/thn DD 14,4% runtun 11
  2,96/mgg, minus 2019; P_rasio 2019+ 0,75 · 2023+ 0,97. GAGAL T1, T7, T8, T9.
- Putaran 2 (`eksperimen/t1_biaya_sus_fx_2026-12-03b.py`, 405 varian, ide dari data penuh = TERKONTAMINASI): saringan BIAYA SUSULAN
  (spread/R > q75 tahun sebelumnya → 0,5×/lewat) + rng5 bobot 0,5 (frekuensi tetap). WF memilih persis sama dengan putaran 1 (saringan
  biaya tidak pernah terpilih) → hasil identik. GAGAL.
- Putaran 3 (`eksperimen/wf_tanpa_stres_fx_2026-12-03b.py`, kepekaan, ruang 805 varian yang sama, skor TANPA stres = definisi target
  asli): pilihan tiap jendela BERBEDA (≤2018 b0,75/k0,4/p1,5 + rng5 + monitor pair+modul; ≤2020 b1,0/k0,4/p1,5 + rng5 + pair+modul;
  ≤2022 b1,0/k0,4 tanpa parsial + rng5 + biaya 0,5× + pair+modul; ≤2024 b0,75/k0,4/p1,5 + rng5 0,5× + biaya 0,5×). Gabungan 2019-26:
  WR 47% PF 1,31 10,6%/thn DD 14,3% runtun 10 3,07/mgg, minus 2019 (−0,8%) → 6/7; stres: minus 2019/2021/2023/2025, PF 1,12.
  P_rasio 2019+ 0,61 (stres 0,38) · 2023+ 0,86 (0,76). GAGAL T1, T9; pilihan tidak stabil dan rapuh terhadap biaya.
- Kesimpulan: belum ada versi FX yang lolos T1-T9 di WF. Sumber gagal yang tersisa = 2019 (tahun volatilitas rendah, spread/R
  tertinggi) — semua varian lapisan/saringan/monitor di stres 0,05R tetap minus 2019, dan jendela ≤2018 (3,5 thn) tidak punya alasan
  memilih lapisan. Tidak ada versi baru ditambahkan ke bayangan; `versi_milestone` tidak diisi. Kandidat #27 tetap kandidat terbaik
  (data penuh 6/7, OOS 2023+ 7/7). Keluarga malam baru F017_ACAK_kunci_biaya (60 varian/malam). Ide diuji +805 → total ±2.900+.

## 3 Des 2026 (koreksi) · bug lapis T7
- Lapis FX (`eksperimen/t7_keluar_fx.py`, salinan lapis crypto) menghitung TP parsial dari harga SETELAH posisi ditutup kunci → angka #27 terlalu bagus. Diperbaiki (parsial hanya bila tersentuh sebelum candle keluar kunci). WF-2 ulang (`hasil_t7_keluar_fx_wf2_koreksi_2026-12-03.txt`): uji 2019-26 WR 43%, PF 1,28, +11,3%/thn, DD 16,4%, runtun 11, 2,9 trade/mgg, minus 2019 & 2023 → GAGAL T1/T7/T8; P_rasio 2019+ 0,51, 2023+ 0,89. Pilihan terakhir (kunci 1,0→0,4 + 50% @1,5R + rng5 + monitor pair w0) di data penuh: 7/7 target (0 tahun minus, runtun 9, DD 17,4%), tetapi itu pilihan in-sample, bukan bukti WF.

## 3 Des 2026 (c) · agen riset FX: SUMBER EDGE BARU untuk T1 (4 putaran terdaftar, ±3.150 varian)
- Pra-registrasi di docstring tiap skrip SEBELUM dijalankan; WF berjangkar (pilih ≤2018/20/22/24), skor stres 0,05R targets-first,
  spread asli, P_rasio vs juara live. Hasil: `eksperimen/hasil_*_2026-12-03c.txt`.
- Putaran 1 (`edge_tenang_fx`, 1.548 varian): modul TENANG (fade intraday rezim vol rendah di slot SUSULAN) + saklar biaya H3 +
  lapisan O0-O3. TENANG mandiri PF 0,63-0,74 di SEMUA tahun; M5 (4 pair 2020+) PF 0,74-0,81 = sama dengan H1 → tidak ada edge.
  WF gabungan 2019-26: WR 47% PF 1,34 11,3%/thn DD 13,7% runtun 9 tetapi 2,31/mgg & minus 2019 −2,0%; P 2019+ 0,72 · 2023+ 0,93. GAGAL.
- Putaran 2 (`sesi_mom_fx`, 396 varian, kebalikan TENANG = momentum sesi, TERKONTAMINASI sebagian): mandiri PF 0,35-0,73 di H1
  aturan candle isi terburuk. WF gabungan 1,93/mgg, minus 2019 & 2025, P 2019+ 0,29. GAGAL.
- Putaran 3 (`sesi_mom_jalur_fx`, gerbang ukuran terdaftar): MOS H1 jalur mesin PF 1,02-1,13 tetapi M5 PF 0,78-0,96 → 0/8 lolos,
  MOS DITUTUP. Pelajaran: untuk order stop intraday, H1 jalur OHLC mesin optimis ±20-30% PF vs M5 (sejalan dengan G.1).
- Putaran 4 (`wf_saklar_fx`, 1.192 varian = ruang F018): saklar ex-ante angka tetap (spread/R > C, vol < V) × bobot × modul ×
  lapisan. WF ≤2018 memilih "SUSULAN dilewati bila spread/R > 0,08" → uji 2019 +5,0% (pertama kali 2019 positif di WF) tetapi
  2,05/mgg & runtun 11; jendela berikut minus 2023 & 2025; gabungan PF 1,27, 2,29/mgg, P 2019+ 0,33 · 2023+ 0,17. GAGAL.
  0/1.192 varian tanpa tahun minus bahkan di data penuh.
- Kesimpulan jujur: belum ada versi FX yang lolos T1-T9 di WF. Saklar biaya memperbaiki 2019 HANYA dengan membuang SUSULAN
  (frekuensi turun di bawah 3/mgg = T8 gagal) dan memindahkan tahun minus ke 2023/2025. Edge intraday berjangkar open 07:00
  (fade maupun momentum) tidak ada setelah spread (M5). `versi_milestone` tidak diisi, MENU tidak diubah.
  Keluarga malam baru F018_ACAK_saklar_rezim (60 varian/malam).
- Arah berikut yang belum diuji (usulan): edge LINTAS HARI yang tidak bergantung spread/R kecil — mis. SL lebih lebar (0,5-0,8 ATR)
  untuk SUSULAN pada spread/R > 0,08 alih-alih melewatinya (frekuensi T8 tetap, biaya/R turun), atau sumber frekuensi baru
  (pair tambahan likuid: EURJPY/GBPJPY/EURGBP — perlu data & persetujuan pemilik karena daftar pair = aturan pemilik).


## 3 Des 2026 (d) · agen riset FX: PAIR TAMBAHAN untuk T8 (keputusan pemilik 3 Des), 420 varian WF terdaftar
- Data: H1 Dukascopy 2015-2026 EURJPY, GBPJPY, EURGBP, AUDJPY, EURCHF (workflow fx-data, kelimanya lengkap). Spread cross = asumsi
  ritel konservatif (repo belum punya spread asli): 2,0 / 3,2 / 1,6 / 2,0 / 2,2 pip; stres +0,05R. Batas UTAMA 2/hari tetap; batas
  "searah USD" hanya untuk pair ber-USD (7 major tetap identik dengan mesin live: 2.099 trade, +228,57R).
- Pra-registrasi di docstring `eksperimen/pair_tambah_fx_2026-12-03d.py`: himpunan pair (semua / JPY3 / EUR3 / tunggal / PILIH-WF
  = cross dengan PF stres > 1 di jendela pilih) × lapisan O0/K1/K2 (#27) × saklar biaya SUSULAN ex-ante (lewat / SL dilebarkan,
  LANJUT dihitung ulang) × rng5; monitor PF pair 365 h → 0,5× selalu (T2). Hasil: `eksperimen/hasil_pair_tambah_fx_2026-12-03d.txt/.json`.
- Temuan utama: edge breakout level minggu lalu TIDAK ada di cross. PF bersih per pair (run +5): EURJPY 0,92 · GBPJPY 1,06 ·
  EURGBP 0,99 · AUDJPY 0,84 · EURCHF 0,54 (major 0,90-1,60). Kotor tanpa spread 0,80-1,28; spread ×0,6 masih ≤ 1,14 → bukan
  sekadar asumsi biaya. Menambah cross = menambah trade tanpa edge (+5 semua: UTAMA 2018-20 & 2023-24 minus besar).
- WF (skor stres terdaftar): ≤2018 memilih +EURGBP + SUSULAN lewat 0,08 + rng5; ≤2020/22/24 memilih 7 major + SUSULAN lewat 0,08
  (tanpa lapisan). Gabungan uji 2019-26: WR 39% PF 1,29 9,6%/thn DD 14,8% runtun 13 2,41/mgg, minus 2019/2023/2025 (stres PF 1,13,
  DD 21,7%). P_rasio vs juara 2019+ 0,46 (stres 0,45) · 2023+ 0,51. Target: T3 ✅ T6 ✅; T1 T4 T5 T7 T8 T9 ❌ → T2 ❌.
- Kepekaan skor tanpa stres: memilih +EURGBP/+GBPJPY dengan K1 + saklar → 2,78/mgg, minus 2019/2023/2025, P 2019+ 0,28. GAGAL.
- M5 (4 major 2020-26, pilihan terakhir tetap): PF juara 1,30 vs kandidat 1,35; P_rasio M5 0,74 (stres 0,62); H1 0,39 → tidak lolos.
- Kesimpulan jujur: konflik T1 vs T8 TIDAK bisa diselesaikan dengan 5 cross ini (tanpa edge). Tidak ada versi lolos T1-T9 di WF;
  `versi_milestone` tidak diisi; MENU tidak diubah. Catatan blocker untuk nanti: harian_fx.py (bayangan) hanya memakai FL.PAIRS &
  fetch Setra/Dukascopy 7 major dan MENU tidak bisa memuat lapisan/monitor — pair baru perlu perluasan alat bayangan.
  Keluarga malam baru F019_ACAK_pair_tambah (60 varian/malam). Arah berikut: frekuensi BER-EDGE dari major sendiri (mis. SUSULAN
  kedua di level lain / UTAMA maks 3 posisi bila pair bebas — batas pemilik, perlu persetujuan).

## 4 Des 2026 (CAPEX sore) tangga risiko YTD
- Pra-daftar SEBELUM jalan: `eksperimen/capex_2026-12-04_pradaftar.md`. Skrip `eksperimen/tangga_ytd_fx_2026-12-04.py`, hasil
  `eksperimen/hasil_tangga_ytd_fx_2026-12-04.txt/.json`. Mesin dasar = #27 KOREKSI (b0,75/k0,4 + 50% @1,5R + rng5 SUSULAN + monitor PF
  pair w0,5), H1 Dukascopy 7 pair (M5 tidak dipakai: waktu). Tangga live-konsisten: pengali dari P&L YTD trade yang sudah tutup
  sebelum entry; grid 16 (mulai 0,4/0,6 × b 2/4R × f 3/5R × ukur bayangan/nyata) + dasar; WF berjangkar, skor stres 0,03R (stres
  dikali pengali tangga).
- Data penuh: 0/16 varian tangga tanpa tahun minus, bahkan nominal. 2019 tetap minus (−1,1..−3,7% vs dasar −2,8%); semua varian
  menurunkan %/thn ke 6,4-9,9% (T5 ❌) dan di stres 0,03 menambah tahun minus baru (2018, 2021, 2023, 2025). Sebab: tangga
  "beli mahal" — tahun yang untung awal lalu rugi akhir (2018/2021/2023) kini rugi dengan risiko penuh setelah menang kecil
  dengan risiko rendah; tahun tanpa edge (2019) tetap minus karena skala tidak mengubah tanda.
- WF: keempat jendela memilih DASAR (tangga tidak pernah terpilih). Stitch 2019-26 (= dasar): WR 48% PF 1,30 11,3%/thn DD 14,3%
  runtun 9 2,96/mgg, minus 2019 (−2,8%); stres 0,03: PF 1,20 7,9%/thn DD 16,0%, minus 2019 (−6,1%). P_rasio vs juara 2019+ 0,62
  (stres 0,54) · 2023+ 0,91 (stres 0,91).
- Vonis: GAGAL. Tangga YTD hanya memindahkan masalah ke T5 (dan T1 tahun lain di stres). Hipotesis ditutup; tidak ada versi
  milestone, MENU & bot live tidak diubah.

## 6 Des 2026 · sesi terjadwal (OPEX, tanpa agen): alarm + WF ANSAMBEL
- Replay: BEDA di harian 5 Des = palsu. Dengan file repo + `fx_cache.json` 7/8 IDENTIK; sisa NZDUSD 27 Nov selisih 0,07R (era Setra).
  `harian_fx.py` fetch tanpa cache bot → usulan (bukan bagian MENU).
- BUG MESIN: `riset_putaran4._exit_be` mengabaikan sisa candle pemicu BE (SL asli bisa tertembus di candle itu) dan tidak cek gap di
  candle pertama sesudahnya → R < −1 (live NZDUSD 27 Nov −3,32R; Dukascopy −3,25R; backtest 7 trade UTAMA −7R, tidak di 2019). Usulan.
- Alarm F012 siap: WF jujur di kolam malam asli (benih 2026120406, +250): ansambel 2023 −8,3% DD 20,3% runtun 14 P 0,72; GAGAL.
- WF ANSAMBEL top-10 (`eksperimen/wf_ansambel_fx_2026-12-06.py`, 810 varian, monitor wajib, T8 ≥ 3 syarat keras di jendela pilih):
  uji 2019-26 WR 45% PF 1,33 11,9%/thn DD 13,6% runtun 11 3,17/mgg, minus 2019 −2,1%; P 2019+ 0,78 · 2023+ 0,92; stres minus
  2019/2023/2025. Argmax: 2,96/mgg, 2019 −3,5%. → T8 ✅ di WF pertama kali; T1/T7/T9 ❌. SUSULAN 2019 −5,1R, jam isi tanpa pola.
- Pasca-hoc ansambel SEMUA 810: data penuh tanpa minus (2019 +0,2%), runtun 10, 3,48/mgg, tetapi stres 0,03 minus 4 thn, P 2019+ 0,55.
- Keluarga malam: F020 FIX-USD (8 tetap; cek cepat tanda tidak konsisten IS/OOS), F026 ACAK ansambel (40/malam).

## 9 Des 2026 · sesi terjadwal (OPEX, tanpa agen): alarm + WF F026/jeda/LINTAS
- Ruang Owner: fx-be-bug & fx-harian-cache DISETUJUI, tetapi file terlarang untuk sesi riset → blocker `disetujui`, perlu pemasangan dari chat project.
- Replay offline (repo + fx_cache, `eksperimen/replay_cache_fx_2026-12-09.py`): 7/8 IDENTIK; BEDA harian (GBPUSD/USDCHF SUS 1 Des) palsu.
- Alarm F012 siap (snr0.25/1.5 SUS+N3 vol…, benih asli 2026120600): WF GAGAL (peringkat 84 di ≤2018; ansambel 2023 −7,2%, runtun 14, P 0,79/0,87).
- (a) WF F026 (240 ansambel, 6 benih malam): penantang #2026120817-21 peringkat 172/117/60/24 = bias seleksi. ARGMAX 2019 −2,7%; ANSAMBEL5 2019 −0,3%,
  runtun 11, 3,40/mgg, P 2019+ 0,69 · 2023+ 0,83. (b) + jeda beruntun 5-8 (1.200): ARGMAX runtun 9 tetapi 2,99/mgg; ANSAMBEL5 2019 −2,4%.
- (c) LINTAS F012-top10 0,5 + F026-top5 0,5 (pra-registrasi; tahun gagal kedua keluarga berbeda): 2019 +1,8%, 2023 −1,9%, WR 45% PF 1,31 11,8%/thn
  DD 15,4% runtun 12 3,40/mgg, P 2019+ 0,84 · 2023+ 0,95; stres 0,05 minus 2019/2021/2023. Kontaminasi tingkat-2 diakui. Tidak lolos.
- Keluarga malam F027_ACAK_lintas (40/malam). MENU & versi_milestone tidak diubah. M5 tidak dijalankan (tidak ada yang lolos WF).

## 13 Des 2026 · sesi terjadwal (OPEX, tanpa agen): alarm F027 siap + audit SUSULAN (aturan H) + #40/#41
- Ruang Owner id 11: fx-bayangan-ansambel DISETUJUI (harian_fx.py di luar MENU → di luar izin sesi; blocker `disetujui`). id 5/6/10 tetap belum terpasang.
- Alarm DATA (7 pair kurang candle 1 hari): sementara — data unik per jam kini ≥ 20 di semua hari bursa 12 hari terakhir (Jum 11 Des 22 candle; cache baru masuk 12 Des 10:09 UTC, setelah pengawas jalan).
- Replay offline (repo + fx_cache): 11/12 IDENTIK; sisa NZDUSD 27 Nov (era Setra + bug BE). "replay None" di harian = palsu (cache).
- Aturan H: SUSULAN rugi 2 minggu beruntun (−0,52R · −0,92R). Laju dasar 21% minggu; P(7 trade ≤ −1,44R) = 0,25 → dalam rentang. Aksi diuji: saklar mingguan (#43) ditolak (OOS memburuk);
  SUSULAN-NFP (#41) ditolak di WF; lapisan #27 di periode live (bayangan offline): SUS −1,44 → −0,88R, total −2,52 → −1,95R.
- WF jujur F027 (280 varian, 7 benih): 7 penantang siap = bias seleksi; ARGMAX 2023 −3,6%; ANSAMBEL5 2019 −0,7%, runtun 11, P 0,69/0,83. F026 ANSAMBEL5 9 Des direproduksi persis.
- #40 STOP-HARIAN: tidak ada pengelompokan rugi intrahari (≤2018) → WF tidak membantu T7.
- Keluarga malam F028_ACAK_nfp (20/malam). MENU & versi_milestone tidak diubah. M5 tidak dijalankan (tidak ada yang lolos WF).

## 18 Des 2026 — Sesi push pemilik (sore), diintegrasikan sesi direktur
- File: push-2026-12-18.md, eksperimen/push_2026_12_18_* (+ hasil). Angka utama dicek terhadap hasil_push_2026_12_18_p6_mesin.txt (cocok).
- Putaran 1: KUNCI AKTIF saat runtun = 7/9 (T7 11, T9 P 0,81). Putaran 2 filter biaya/R: GAGAL. Putaran 3 P3 = filter SUSULAN rng5 (dipilih WF)
  + kunci aktif: H1 0 minus, PF 1,36, +12,4%/thn, DD 13,6%, runtun 10, 3,05/mgg, P 2019+ 0,886 / 2023+ 0,976 = 7/9 (T2, T9 ❌).
- Putaran 4 monitor edge di aliran akhir: %/thn turun, gagal. Putaran 5 cadangan cross: gagal (4/9).
- Putaran 6 validasi M5 (4 pair 2020+): angka TURUN, 5/9 s.d. 7/9, 2023 −0,5% bila trade tanpa padanan dibuang, P 2019+ 0,73-0,85.
- Vonis: belum ada versi FX lolos T1-T9 di WF. P3 = kandidat bayangan (perlu-data). Sisa jalur: sumber edge baru, bukan tambalan filter.


## 21 Des 2026 — Harga FX disamakan dengan Exness (perintah pemilik)
- Kalibrasi Claude in Chrome: ekspor H1 Bid WebTerminal Exness (EURUSDc dst., 300 candle) vs Dukascopy BID fx_cache (297-298 candle tumpang tindih).
- Median Exness - Dukascopy (pip): EURUSD -0,2 · GBPUSD -0,1 · USDJPY -0,3 · AUDUSD 0 · USDCAD -0,2 · USDCHF -0,3 · NZDUSD -0,3 (p10/p90 dalam ±0,6 pip).
- fx_bot.ke_exness: geseran konstan per pair sebelum mesin; cache & riset tetap Dukascopy mentah (indikator/R tidak berubah).

## 22 Des 2026 · push riset pemilik (FX)
Rincian: riset/push_2026_12_22/LAPORAN.md (pra-daftar PRADAFTAR.md). F1-F7 (21 varian) gagal IS 2010-18; P3 4/9 di M5; usulan risiko/jeda ke pemilik (B-FX-RISIKO).
- Bagian 2 (bongkar total): FX + PORT (portofolio multi-aset) dan WF-nya: belum lolos. Pemilik 22 Des: risiko live tetap 0,75%; fx-be-bug DIPASANG. Lihat riset/push_2026_12_22/LAPORAN.md bagian 2.

## 22 Des 2026 · T1-T8 (perintah pemilik)
F1-F7 gagal; edge SUSULAN terkonfirmasi di 2010-14 & minyak; penghalang 2023. Rincian: riset/push_2026_12_22/LAPORAN_T1T8.md.

G1-G4 (22 Des siang): gagal; terdekat FX + noise US100 6/7 di IS (T7 runtun 15). SUSULAN kadaluarsa 21:00 WIB membaik di OOS (PF 1,22), belum diusulkan live.

22 Des sore: H1-H12 mesin baru WR >= 55% (SUS TP 1R + dip US500/USTEC + noise ber-SL & rem). IS 7/7, OOS 4/7 -> gagal. Rincian LAPORAN_T1T8.md. Silang tidak punya edge SUSULAN.

22 Des 16:00: K1-K8 + M1-M3. Terbaik M3 6/7 (T1 gagal). Rincian & tabel di LAPORAN_T1T8.md; data trade data/fx_kolam_m3.json.gz.

22 Des 17:00: M4-M9. Terbaik M4 6/7 di dua sumber (T1). Cacat HistData 2023 ditemukan & diperbaiki. Rincian LAPORAN_T1T8.md.

22 Des 17:40: M4 dipasang di bayangan harian (uji maju 23 Des). Cacat data DAX diperbaiki. Syarat lulus di LAPORAN_T1T8.md.

23 Des 01:50 (sesi direktur, tugas Duet; pindah dari XAU yang batasnya 22 Des 23:59): #44 kunci laba tahunan (grid 24, wlo ≥ 0,25, dipilih WF di riwayat stres) di atas P3 H1 → GAGAL: +8,0%/thn, 2019 tetap −2,3%, P 2019+ 0,38 (P3 ulang: 2019 −1,7%, P 0,877 — beda kecil dari 18 Des karena data/cache baru). Setelah itu terbaca hasil sesi 22 Des (P3 runtuh di M5 nyata, M4 terbaik 6/7 di bayangan, pencarian di data yang sama dihentikan). Data M5/HistData/tick Exness tidak ada di sesi Duet → riset FX berikutnya dari sesi ini terbatas pada H1 Dukascopy yang sudah terbukti menyesatkan.


3 Jan 2027 03:18 WIB (sesi terjadwal Minggu): R48 arus asing Taiwan -> AUD/NZD GAGAL di PILIH (8 varian, terbaik utama Sharpe +0,36, PF 1,11, 6/11 thn). Data FinMind cocok TWSE di 2 tanggal sampel. UJI tersegel (pembukaan tetap 1 dari 6). Harian fx.md 2 Jan 23:40 OK semua (replay IDENTIK, bayangan M4 & TRIO jalan, penyebab SL tidak ada kategori >= 3). Saringan massal: penantang F012/F017/F026 = keluarga lama ACAK (bias seleksi, 13 Des), tidak dinilai ulang. Berikutnya R49.
