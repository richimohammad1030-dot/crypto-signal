# PRA-DAFTAR CAPEX 4 Des 2026 (sore b) · ditulis 09:28 UTC, SEBELUM uji varian

Dasar: bedah `hasil_capex_2026-12-04b_bedah.log` (daftar bot K4@0,85%). Penurunan R/thn 60,9 -> 40,5 (-20,4) hampir seluruhnya MUTU
per trade modul utama (dMutu -25,1; frekuensi justru +5,4). Per tipe keluar: SL penuh LEBIH SERING (45 -> 59/thn, -13,6 R/thn;
short -9,0) dan TP/trail lebih kecil (long 2,21R -> 1,89R, -8,8). Kunci/stagnan/revenge tidak menjelaskan penurunan.

Perubahan (maks 3; hanya yang bisa dijalankan DI DALAM mesin live-konsisten k4_mesin_2026-12-04.py tanpa kode baru, karena batas waktu):
1. V1 = K4 + jeda `bay3` (setelah 3 kalah beruntun order baru jadi bayangan sampai satu bayangan menang).
   Alasan struktural: SL penuh yang lebih sering & berkelompok = rezim tidak cocok; jeda membatasi kerugian kluster.
2. V2 = K4 + jeda `jam3h48` (setelah 3 kalah beruntun, 48 jam tanpa order baru). Alasan sama, mekanisme lebih sederhana untuk live.
(Perubahan ke-3 — mis. filter short / pelebaran trail long — TIDAK diuji: butuh kode mesin baru, tidak cukup waktu.)

Aturan lulus = SAMA dengan capex_2026-12-04_pradaftar.md (risiko 0,85%, stres -0,03R, gerbang latih 2020-21/-23/-25,
jendela uji 22-23/24-25/2026, T9 = OOS 2024-26 PF > 1,1 DAN R/thn >= 0,7 x R/thn 2020-23 daftar bot VARIAN itu sendiri). Semesta utama PIT.

PENGAKUAN BIAS (jujur): kedua perubahan dipilih SETELAH melihat bedah yang memuat data OOS 2024-26, dan keduanya sudah ada di grid
k4_mesin pagi ini (K4 'none' dipilih dari grid itu) -> hasil apa pun TIDAK bisa diklaim sebagai bukti independen; paling jauh 'kandidat'.
