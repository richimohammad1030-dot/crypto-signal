# PRA-DAFTAR CAPEX 4 Des 2026 (sore) · FX · "Tangga risiko YTD"
Ditulis 08:45 UTC SEBELUM skrip dijalankan. Skrip: `riset/fx/eksperimen/tangga_ytd_fx_2026-12-04.py`.

## Hipotesis
T1 gagal di WF (2019) karena tahun tanpa edge diperdagangkan dengan risiko penuh. Manajemen risiko per tahun kalender (ex-ante):
tahun dimulai pada risiko rendah, naik ke penuh setelah penyangga YTD terbentuk, turun ke 0,25× bila YTD jatuh.

## Mesin dasar (tetap, tidak dioptimasi ulang)
Kandidat FX terbaik 3 Des (#27, versi KOREKSI bug parsial): juara live UTAMA+SUSULAN+LANJUT → lapis KELUAR b0,75/k0,4 +
parsial 50% @1,5R (`t7_keluar_fx.lapis`) → SUSULAN dilewati bila rng5 > q80 WF (`keluarga_usulan._wf`) → monitor PF pair 365 h < 1 → 0,5×.
Data H1 Dukascopy 7 pair 2015-2026 (`forex_major/data/`), spread asli Exness + 0,2 pip. M5 TIDAK dipakai (waktu CAPEX; disebut di hasil).

## Tangga (live-konsisten)
Untuk trade dengan entry t0: Y = P&L YTD (tahun kalender t0) dari trade yang SUDAH TUTUP (t1 < t0, tahun t1 = tahun t0), dalam R.
Status per tahun mulai NORMAL dengan pengali `mulai`.
- Y ≥ +b → pengali 1,0 (PENUH).
- Y ≤ −f → pengali 0,25 (TURUN), bertahan sampai Y ≥ −f/2, lalu kembali ke `mulai` (atau 1,0 bila Y ≥ b).
- Selain itu: `mulai` (atau 1,0 bila PENUH sudah pernah tercapai tahun itu dan Y > −f; PENUH tidak dicabut kecuali Y ≤ −f).
Ukuran Y (dimensi grid): `bay` = R bayangan (r × bobot monitor, TANPA pengali tangga; bot bisa menghitungnya dari trade sendiri)
atau `nyata` = R nyata (sudah dikali pengali tangga).
Grid terdaftar: mulai ∈ {0,4; 0,6} × b ∈ {2; 4} R × f ∈ {3; 5} R × ukur ∈ {bay, nyata} = 16 varian + mesin dasar tanpa tangga (pilihan 17).

## Biaya & stres
Stres −0,03R per trade dikali pengali tangga (biaya slip sebanding ukuran posisi); bobot monitor tetap dikurangi stres penuh
seperti skrip 3 Des (konservatif). Juga dilaporkan stres 0,05R (BANK.STRES) sebagai info.

## WF (berjangkar, jendela sama dengan 3 Des)
Pilih di 2015..a1, uji tahun berikut: (≤2018 → 2019-20), (≤2020 → 2021-22), (≤2022 → 2023-24), (≤2024 → 2025-26).
Skor pilih = (T8 ≥ 3/mgg keras, −tahun minus, target lolos, −runtun, rasio) pada stres 0,03R (tangga-skala).

## Kriteria (tidak dilonggarkan)
T1 tiap tahun ≥ 0 (WF stitch 2019-26, data penuh, nominal & stres 0,03) · T2 WF lolos + monitor · T3 PF > 1,1 (penuh & OOS 2023+;
Setra tidak diuji = n/a) · T4 WR ≥ 40% · T5 ≥ 10%/thn (risiko live 0,75%) · T6 DD ≤ 20% · T7 runtun ≤ 10 · T8 ≥ 3 trade/mgg ·
T9 P_rasio ≥ 0,90 vs juara live (2019+ dan 2023+, `signifikansi.banding`).
Laporan jujur: bila tangga hanya memindahkan masalah ke T5 (tahun tanpa edge kecil, tetapi rata-rata %/thn < 10), vonis GAGAL T5.
Lolos semua → "KLAIM — butuh auditor independen".
