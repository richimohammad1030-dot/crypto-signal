# PRA-DAFTAR · WF berlabuh TETAP per jendela, skor TARGET-DULU + stres · 8 Des 2026 (sesi rutin Selasa)

Ditulis SEBELUM menjalankan grid hari ini (data diunduh ulang 8 Des ±03:05 WIB). Tidak diubah setelah melihat hasil.
Menjawab AUDIT_2026-12-03 tindakan #3 & #5: parameter kunci dipilih DENGAN mesin live-konsisten, konfigurasi TETAP per jendela,
bukan sambungan konfigurasi yang dilaporkan sebagai satu versi; stres −0,03R selalu dilaporkan.

## Mesin & ruang varian
- Mesin: `k4_mesin_2026-12-04.py` (signal_bot.Engine + revenge K2 hanya dari SL nyata + kunci/parsial/jeda DI DALAM mesin,
  masuk ulang, biaya REAL add_costs). Tidak ada perubahan kode mesin.
- Ruang varian = grid 4 Des persis (`grid`: 169 konfigurasi; b ∈ {0,15 0,2 0,3 0,4 0,5 0,75}, k ∈ {0,05 0,1 0,2 0,3} (k ≤ b),
  frac ∈ {0,25 0,625}, jeda ∈ {none, bay3, bay4, jam3h48}, kunci di candle cek) + b0 (K2 tanpa kunci). TIDAK ada varian baru.
- Semesta pemilihan: daftar koin bot (50). Risiko 1% (risiko live). Tahun = tahun WIB waktu keluar (inti.nilai).

## Jendela (berlabuh)
| jendela | latih (memilih) | uji (konfigurasi TETAP) |
|---|---|---|
| W1 | 2020-2021 | 2022-2023 |
| W2 | 2020-2023 | 2024-2025 |
| W3 | 2020-2025 | 2026 (s.d. data) |

## Skor target-dulu (dihitung HANYA pada data latih)
1. skor = jumlah target {T1,T3,T4,T5,T6,T7} lolos NOMINAL + jumlah lolos STRES −0,03R/trade (maks 12).
2. Seri → runtun kalah maks STRES lebih kecil → DD% STRES lebih kecil → rasio R/thn:DD nominal lebih besar.
3. Syarat tetangga (anti kebetulan): konfigurasi terpilih wajib punya ≥ 1 tetangga (beda satu langkah di b ATAU k, lain sama)
   dengan skor ≥ skor terpilih − 1; bila tidak, ambil peringkat berikutnya.

## Laporan wajib
- Per jendela: konfigurasi terpilih, angka uji nominal & stres (n, WR, PF, %/thn, DD%, runtun, tahun minus).
- Sambungan uji 2022-26 = bukti PROSEDUR (T2). Bila konfigurasi beda antarjendela → ditulis "campuran", BUKAN satu versi.
- VERSI MILESTONE = konfigurasi terpilih W3 (yang akan dipasang). Bukti OOS sebenarnya hanya 2026; angka 2022-25 versi itu = in-sample.
- T9 (definisi pra-daftar 4 Des, tidak diubah): sambungan uji OOS 2024-26 PF > 1,1 DAN R/thn ≥ 0,7 × R/thn 2020-23 konfigurasi
  W2 (latih) pada daftar bot. Informasi tambahan (bukan vonis): pembanding tanpa 2020.
- P_rasio vs juara v2 (2022+) nominal & stres.

## Vonis LOLOS (semua wajib)
a) Sambungan uji 2022-26: T1,T3-T7 lolos NOMINAL DAN STRES; tiap jendela uji PF > 1,1 nominal & > 1,0 stres, tanpa tahun minus.
b) T8 ≥ juara (trade/mgg) + revenge K2 ikut.  c) T9 lolos.
d) PIT (data terkunci, SEKALI, tanpa memilih): versi milestone 2022-26 T1,T3-T7 nominal; stres dilaporkan.
   Hanya dijalankan bila (a)-(c) lolos dan konfigurasi W3 belum pernah diuji di PIT (K4 = b0.15_k0.1_f0.25_cek_none sudah, 4 Des).
Gagal satu → VONIS GAGAL, tidak ada klaim; status.json versi_milestone tidak dinaikkan.

## TAMBAHAN (ditulis SETELAH vonis WF di atas = GAGAL, SEBELUM uji di bawah) · penantang malam CM013 dipindah ke mesin
Vonis WF tetap di atas: GAGAL (lihat hasil_wf_tetap_2026-12-08.log). Penantang malam CM013 (lapis pasca-proses) dipetakan ke mesin
live-konsisten (p1 → frac total = 0,25 + 0,75·f; jedaN → bayN; p≠1 dibulatkan ke 1R = pendekatan). Yang terbaik di mesin (IS 2020-23
nominal & stres T1,T3-T7 lolos; OOS 2024-26 juga) = **C1 = b0.75_k0.1_f0.5_cek_bay2** (asal: CM013 "b0.75 k0.1 p1.0 f0.33 jeda2").
BIAS: dipilih saringan malam dengan syarat OOS (PF>1,1) + dipilih sesi ini dari 4 padanan → 2024-26 BUKAN OOS bersih.
Uji tambahan yang dikunci sekarang (tidak memilih apa pun dari hasilnya):
1. Tetangga (daftar bot): b ∈ {0,6 0,75 1,0} × k ∈ {0,05 0,1 0,2} × jeda ∈ {bay2 bay3}, f 0,5 (18 konfigurasi). Syarat: ≥ 60% tetangga
   lolos T1,T3-T7 nominal 2020-23 DAN 2024-26 → dataran, bukan puncak sempit.
2. Bila (1) lolos: PIT SEKALI untuk C1 saja (+ juara PIT pembanding), 2022-26: T1,T3-T7 nominal; stres dilaporkan.
3. T8: trade/mgg C1 dilaporkan apa adanya (jeda bay membuat ±55% sinyal jadi bayangan). Karena frekuensi turun di bawah juara,
   C1 TIDAK diklaim lolos T8 pra-daftar (≥ juara) — keputusan definisi T8 crypto ("sesuai aturan bot") = pemilik.
Hasil maksimal = status `kandidat` (bayangan), BUKAN klaim milestone.
