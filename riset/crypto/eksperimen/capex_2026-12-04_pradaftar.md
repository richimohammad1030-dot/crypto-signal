# PRA-DAFTAR CAPEX crypto swing · 4 Des 2026 (sore) · ditulis ±08:43 UTC SEBELUM uji dijalankan

Disetujui pemilik (CAPEX Jumat 4 Des 2026). Data uji belum diunduh saat file ini ditulis (unduhan mulai 08:42 UTC, replay belum ada).

## 1. Konfigurasi (TETAP, tidak ada pemilihan apa pun setelah file ini)
- Mesin: `signal_bot.Engine` + revenge K2 (`revenge.pasang`, searah, STOP high/low 72 candle, W 3 hari, SL 8 ATR) +
  `k4.pasang` dengan **K4 = b0.15_k0.1_f0.25_cek_none** (kunci: MFE ≥ +0,15R → SL ke entry +0,1R, digeser di candle cek 4 jam;
  TP parsial 25% di +1R; tanpa jeda beruntun). Biaya REAL `tahap0_semua_tahun.add_costs`. Trade bayangan: tidak ada (tanpa jeda).
- **Skala risiko: 0,85% per trade** (= risiko 1% × 0,85), dipilih ex-ante dari DD stres K4 yang SUDAH dilaporkan 4 Des pagi
  (PIT 2022-26 & 2020-26: stres −0,03R DD 21,4% pada 1%), BUKAN dari hasil WF:
  batas teoretis 20/21,4 = 0,935; DD ekuitas (compounding) ≈ linear terhadap risiko → 0,85 memberi ruang ±9%
  (perkiraan stres DD ≈ 18,2%) untuk selisih data (tambalan Nov 2026, candle 4 Des) dan nonlinearitas. Tidak ada skala lain yang diuji.
  Konsekuensi yang sudah diketahui: PF, WR, runtun, P_rasio TIDAK berubah oleh skala (satuan R); hanya %/thn dan DD% yang berubah.

## 2. Data & semesta
- Utama: **PIT (daftar koin sesuai masanya, `pit.universe_fn`) 2022-2026** — sama dengan angka status K4. Bila unduhan PIT gagal/terlalu
  lama sebelum 09:25 UTC, utama = daftar bot 2020-2026 dan hal itu disebut terbuka.
- Pendamping: daftar koin bot (`signal_bot.COINS`) 2020-2026.
- Data: `riset/unduh_crypto.py` + `unduh_pit.py` (data.binance.vision), lalu `eksperimen/lengkapi_celah.py` (bug Nov 2026).

## 3. Aturan WF (tanpa memilih; jendela bergulir sesuai ATURAN_BERSAMA/PEMBAGIAN DATA, sama dengan k4_wf_2026-12-04.py)
| Jendela | Latih (gerbang) | Uji |
|---|---|---|
| W1 | 2020-2021 | 2022-2023 |
| W2 | 2020-2023 | 2024-2025 |
| W3 | 2020-2025 | 2026 (s.d. data terakhir) |
- Karena konfigurasi tetap, langkah "latih" = GERBANG: K4@0,85% harus lolos T1, T3-T7 nominal di tiap jendela latih (daftar bot;
  di PIT jendela latih mulai 2022 tidak tersedia → gerbang latih memakai daftar bot). Gagal gerbang = WF gagal (versi itu tidak akan terpilih).
- Uji: tiap jendela uji PF > 1,1 dan tanpa tahun minus (nominal) dan PF > 1,0 (stres); sambungan uji 2022-26 = angka klaim.
- **Catatan jujur yang sudah diketahui sebelum uji**: K4 dipilih 4 Des SETELAH melihat 2022-26 daftar bot, dan PIT 2022-26 sudah dipakai
  sekali (4 Des pagi). Jadi WF ini BUKAN bukti OOS independen; yang baru hanya skala risiko. Data benar-benar baru = bayangan/uji maju sejak 4 Des.

## 4. Kriteria lolos (semua harus terpenuhi di semesta utama 2022-26, NOMINAL dan STRES −0,03R/trade; tidak dilonggarkan)
| # | Kriteria |
|---|---|
| T1 | 0 tahun kalender minus (nominal & stres) |
| T2 | WF di atas lolos + monitor edge PF 12 bln < 1 terpasang (sudah ada di bot; tidak disimulasikan → hanya bisa menurunkan risiko) |
| T3 | PF > 1,1 (nominal & stres), juga OOS 2024-26 |
| T4 | WR ≥ 40% |
| T5 | ≥ 10%/thn pada 0,85% (tanpa compounding, `inti.nilai`) |
| T6 | DD ekuitas maks ≤ 20% pada 0,85% (nominal & stres) |
| T7 | kalah beruntun ≤ 10 (nominal & stres) |
| T8 | revenge K2 ikut dihitung; trade/minggu dilaporkan (aturan bot crypto, tidak ada minimum angka) |
| T9 | OOS 2024-26: PF > 1,1 & R/thn ≥ 0,7 × R/thn periode pembanding 2020-23 daftar bot (preseden K3*: OOS vs backtest versi itu sendiri); P_rasio vs juara dilaporkan (gerbang live 0,90, bukan gerbang T9) |
| Stres | semua T1, T3-T7 tetap lolos setelah −0,03R/trade |
Juga dilaporkan (bukan gerbang): tanpa 2% trade terbaik, per tahun, trade/minggu.
Vonis: lolos semua → "KLAIM — butuh auditor independen" (bukan milestone sebelum diaudit). Gagal satu → GAGAL, sebut target + penyebab.
