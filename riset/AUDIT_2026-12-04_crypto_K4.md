# AUDIT INDEPENDEN · 4 Des 2026 (sore) · crypto swing K4 (b0.15_k0.1_f0.25_cek_none) + revenge K2 @ risiko 0,85%

Auditor independen (CAPEX disetujui pemilik 4 Des 2026). Waktu kerja 09:32-09:50 UTC; CPU dibagi, jadi replay penuh TIDAK dijalankan ulang.
Objek: `riset/crypto/log.md` ("4 Des 2026 (CAPEX sore)"), `eksperimen/capex_2026-12-04.py`, `capex_2026-12-04_pradaftar.md`,
`hasil_capex_2026-12-04.log`, `eksperimen/k4.py`, `eksperimen/k4_mesin_2026-12-04.py`, `revenge.py`, `tahap0_semua_tahun.add_costs`,
`riset/pit.py`, `riset/massal/inti.py`, `signal_bot.py`, data `/tmp/data`.

## Yang diverifikasi
- **Reproduksi angka**: dari CSV replay (`/tmp/capexb/{pit,bot}/b0.15_k0.1_f0.25_cek_none.csv`, identik dengan `/tmp/cx_crypto/out/*_k4/`)
  dengan hitungan independen (bukan `inti.nilai`): PIT 2022-26 n 2934, PF 1,51 / stres 1,26, DD 12,9% / stres 18,5%, runtun 10/10,
  per tahun stres {2022: 5,9; 2023: 42,7; 2024: 18,1; 2025: 2,0; 2026: 24,1}%. Daftar bot: PF 1,59/1,33, DD 11,2/13,6%, runtun 9. **Sama persis dengan log.**
- **Stres −0,03R** diterapkan per trade (`capex_2026-12-04.py:21`) — benar. T1 per tahun kalender (WIB, `inti.tahun`, menurut waktu keluar) — benar.
- **Look-ahead: tidak ditemukan.**
  - Candle: hanya candle yang sudah close (`k4_mesin:45` `r[5] < now`, r[5] = close_time ms); candle terakhir 4 Des 08:00 UTC.
  - Funding filter SELL: `_replay.funding_fn` rata-rata funding `(t−72j, t]` (≤ waktu buka candle cek) — tidak memakai masa depan.
  - PIT: snapshot CMC tanggal 1 tiap bulan dipakai untuk bulan itu (`pit.py:43-48`); koin delisting (LUNA, FTT, UST, LUNC) ikut dan
    SEMUA koin top-50 PIT 2022-26 punya file candle (0 hilang) → tidak ada bias koin selamat terselubung.
  - K4: MFE hanya dari candle SETELAH candle isi (`k4.py:47`), kunci digeser di candle cek setelah close, aktif candle berikutnya;
    mesin asli cek SL dulu, gap → keluar di open. Kunci hanya menaikkan SL (`k4.py:24`).
- **Konsistensi mesin**: K4 + K2 dijalankan DI DALAM `signal_bot.Engine` (urutan slot sesuai peringkat, maks 10 slot, stagnan, trailing,
  TP 25% di +1R) — perbaikan AUDIT_2026-12-03 #1/#3 (pasca-proses, parsial setelah kunci, masuk ulang) sudah benar. Keluar kunci tidak
  memicu revenge (R ≥ ~+0,1R > −0,9R). TP1_FRAC = 0,25 sama dengan bot, jadi `add_costs` (dipanggil setelah replay) memakai porsi benar.
- **Celah November**: `lengkapi_celah.py` menambal dari data-api.binance.vision (candle spot NYATA, sumber sama dengan arsip), bukan interpolasi.
  Cek ulang: 0 celah H1 sejak 1 Nov 2026 di semua 227 file. Nov 2026 = 59 trade, +15,9R (≈ separuh R 2026) → hasil 2026 sangat
  bergantung pada tambalan ini; sumbernya sah.

## Vonis per target (semesta utama PIT 2022-26 @0,85%)
| Target | Vonis | Catatan |
|---|---|---|
| T1 0 tahun minus | **LOLOS-DENGAN-CATATAN** | Stres 2025 hanya +2,0% (≈ +2,4R dari ~590 trade) — sisa margin sangat tipis; tanpa 2% trade terbaik: 2023, 2025, 2026 minus. |
| T2 WF + monitor | **LOLOS-DENGAN-CATATAN** | Gerbang latih & 3 jendela uji lolos, tetapi K4 dipilih setelah melihat 2022-26 dan PIT sudah dipakai pagi ini → BUKAN OOS independen (diakui di pra-daftar). |
| T3 PF > 1,1 | **LOLOS-DENGAN-CATATAN** | Nominal 1,51 / stres 1,26 / OOS stres 1,22. Edge bergantung ekor: tanpa 2% terbaik PF 0,92 (OOS 0,88). |
| T4 WR ≥ 40% | **LOLOS** | 66,9% / stres 61,5%. |
| T5 ≥ 10%/thn | **LOLOS** | +34,0% / stres +18,9%. |
| T6 DD ≤ 20% | **LOLOS-DENGAN-CATATAN** | 18,5% stres (margin 1,5 pp). Skala 0,85% ex-ante terhadap uji INI (pra-daftar konsisten: 21,4×0,85 ≈ 18,2 → 18,5), tetapi diturunkan dari DD data PIT 2022-26 YANG SAMA = penyetelan risiko in-sample agar lolos T6. DD juga dihitung dari urutan trade TUTUP (lihat bug #1). |
| T7 runtun ≤ 10 | **LOLOS-DENGAN-CATATAN** | 10 = tepat di batas (nominal & stres). |
| T8 trade/mgg + K2 | **LOLOS** | 11,4/mgg; revenge K2 ikut (26 trade PIT). |
| T9 OOS vs pembanding | **GAGAL** | R/thn OOS 35,5 < 42,7 (PIT); 40,7 < 42,7 (daftar bot). Terkonfirmasi. |
| Stres semua | LOLOS-DENGAN-CATATAN | lihat T1, T6, T7. |

**Vonis keseluruhan: GAGAL (T9)** — sama dengan klaim; angka T1-T8 tereproduksi persis dan tidak ada look-ahead, tetapi empat target lolos di tepi batas.

## Bug / masalah ditemukan
| # | Lokasi | Masalah | Dampak |
|---|---|---|---|
| 1 | `riset/massal/inti.py:86-87` | DD ekuitas dihitung dari R trade yang TUTUP diurutkan waktu keluar; hingga 10 posisi terbuka bersamaan (terukur: maks 10) dan rugi mengambang tidak dihitung. Hari terburuk stres = −2,76R realisasi. | DD 18,5% kemungkinan meremehkan DD mark-to-market; dengan margin 1,5 pp, T6 belum aman. **Sedang.** |
| 2 | `signal_bot.py` (seluruh file; grep: tidak ada revenge/kunci/MFE) | K2 revenge dan K4 kunci profit BELUM ada di bot live; yang teruji = mesin riset yang ditambal (`revenge.pasang`, `k4.pasang`). | Klaim "live-konsisten" baru berlaku untuk mesin; implementasi live belum ada/teruji. **Besar untuk go-live.** |
| 3 | `riset/crypto/eksperimen/k4.py:20-25,77` | Kunci dipasang di candle cek walaupun close sudah DI BAWAH level kunci (long) → SL di atas harga pasar. Backtest keluar di open berikutnya (wajar), tetapi di bursa stop seperti itu ditolak/langsung terpicu. | 72% trade PIT (2118/2934) keluar di kunci → eksekusi live harus punya jalur "tutup market" yang setara. **Sedang.** |
| 4 | `capex_2026-12-04.py:23-25` | `tanpa_top` membuang semua trade ≥ nilai potong (ikut yang seri), bukan tepat 2%. | Kecil, hanya laporan. |
| 5 | data `/tmp/data/funding` | Funding Binance berakhir 30 Nov 16-20 UTC; 1-4 Des filter SELL memakai cadangan Hyperliquid dan biaya funding = 0. | Kecil (2 trade isi sejak 1 Des, −0,76R). |
| 6 | `riset/unduh_crypto.py` (klines_recent, dicatat `lengkapi_celah.py:2-6`) | Bug celah bulan lalu belum diperbaiki di sumber; tambalan lokal saja. | Replay/kesehatan berikutnya bisa kehilangan bulan lagi. |

## Wajib diperbaiki sebelum K4 boleh jadi kandidat live
1. **T9 harus lolos di data BARU** (uji maju bayangan K4@0,85% sejak 4 Des dengan pra-daftar), bukan di 2022-26 lagi.
2. Implementasikan K4 (MFE ≥ +0,15R → SL entry+0,1R di candle cek) dan K2 di `signal_bot.py`, termasuk jalur "harga sudah lewat level kunci → tutup market",
   lalu buktikan replay bot live = CSV `k4_mesin` (trade-per-trade) di periode yang sama.
3. Hitung DD mark-to-market (ekuitas per jam dengan posisi terbuka) dan pastikan stres ≤ 20% pada 0,85%; bila tidak, risiko diturunkan lagi
   (keputusan pemilik, ATURAN E.5).
4. Perbaiki `unduh_crypto.klines_recent` (mulai dari candle terakhir arsip) dan lengkapi funding Binance s.d. data terakhir.
5. Laporkan terbuka bahwa 0,85% disetel dari DD in-sample dan T1/T6/T7 lolos di tepi batas (stres 2025 +2,0%, DD 18,5%, runtun 10).
