# T1-T8 KEEMPAT BOT · 22 Des 2026 (pemilik: T9 = soal waktu; pastikan T1-T8)
Pra-daftar & hasil tiap putaran: `PRADAFTAR_4_T1T8.md`. Putaran hari ini: XAU 6 (X1-X5b + uji batas risiko), FX 7 (F1-F7).

| Bot | Versi | T1-T8 biaya normal | Stres | Status |
|---|---|---|---|---|
| Intraday | v3 + monitor + revenge + SZ1.5 (LIVE 21 Des) | LOLOS (bukti 18 Des, tidak dihitung ulang hari ini) | LOLOS, tipis di 2025 | live |
| Crypto swing | K4 @0,54% | LOLOS: +22,8%/thn, DD 8,4, runtun 10 (PIT 2022-26, dihitung ulang) | LOLOS (runtun 10) | bayangan |
| XAU | XAU-T8, risiko maks 1,0% | LOLOS di DUA sumber data | T5 9,0% (Dukascopy); HistData gagal T1, T5 | bayangan, butuh izin risiko |
| FX | - | TIDAK lolos | TIDAK | - |

## XAU-T8 (emas saja: mesin live + ID + kunci saat runtun + revenge/susulan + tren emas multi-hari; rata-rata 5 konfigurasi pilihan WF)
| Risiko maks nyata | Dukascopy | HistData | aturan yang lolos di Dukascopy |
|---|---|---|---|
| 0,8% (batas sekarang) | 6/7: +9,6%/thn (T5), DD 7,3, runtun 9 | 6/7: +7,9% (T5), DD 7,2, runtun 9 | 50% |
| **1,0%** | **7/7: +12,2%, DD 10,4, runtun 9** | **7/7: +10,4%, DD 9,0, runtun 9** | **90%** |
| 1,2% | 7/7: +12,6%, DD 12,7 | 6/7 (runtun 12) | 96% |
0 tahun minus 2015-2026 di kedua sumber pada 0,8-1,2%. T2: pilihan bergulir + monitor PF 365 hari. T8: 5,6 trade/mgg, revenge & susulan ada.
Tren emas menginap: bila akun kena swap, biaya maks 0,6%/thn.
KOREKSI: #133c (18 Des) dilaporkan berisiko 0,46-0,8%, padahal risiko nyata per trade sampai 1,6% (R0 x m) -> melewati batas pemilik. Dengan batas 0,8% yang benar:
normal 7/7 (+11,9%), stres T5 gagal (9,1%). Karena rapuh di sumber data kedua, #133c digantikan XAU-T8.

## FX: tidak lolos, dan bukan karena kurang setelan
- 2.592 gabungan komponen yang dipilih dengan MELIHAT seluruh hasil pun: 0 yang lolos T1-T8, baik dihitung sejak 2011, 2015, maupun 2019 (maks 6/7).
- Penyebab: 2023 (breakout palsu di semua pair, -9 s.d. -20% di hampir semua versi). Modul UTAMA nyaris tanpa edge sejak 2015.
- Temuan baik: SUSULAN positif di 2010-14 (belum pernah dilihat, +67R) -> edge nyata; aturan sama di MINYAK lolos IS (PF 1,15) dan OOS (PF 1,50).
- Versi tetap SUSULAN + LANJUT + MINYAK (UTAMA 0,5-1x tidak dipakai), batas 3 searah USD, 2015-26 di M5: 0,6% -> +10,1%/thn, DD 20,8, runtun 9, 11 dari 12 tahun
  positif (2023 -10,9), 2,4 trade/mgg. Lebih baik dari live (+9,1% & DD 33,6 @0,75%), tetapi gagal T1, T6 (tipis), T8. Dipilih setelah melihat hasil.
- Gagal hari ini: IBS indeks, balik pasangan FX, gagal-tembus mingguan, batas searah USD, kunci-ytd, sleeve tren/noise/dip.
Butuh: satu sumber edge baru yang untung di tahun breakout palsu (2023) dengan WR >= 50%.
