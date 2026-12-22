# T1-T8 KEEMPAT BOT · 22 Des 2026 (pemilik: T9 = soal waktu; pastikan T1-T8)
Pra-daftar & hasil tiap putaran: `PRADAFTAR_4_T1T8.md`. Putaran hari ini: XAU 6 (X1-X5b + uji batas risiko), FX 11 (F1-F7, G1-G4).

| Bot | Versi | T1-T8 biaya normal | Stres | Status |
|---|---|---|---|---|
| Intraday | v3 + monitor + revenge + SZ1.5 (LIVE 21 Des) | LOLOS, DIHITUNG ULANG 22 Des (227 koin PIT, skrip 18 Des): +34,2R/thn, WR 63%, PF 1,31, runtun 9, DD tutup 12,3R, MTM maks 17,4R, 0 tahun minus | LOLOS, tipis (2025 +2,6R; MTM maks 19,7R) | live |
| Crypto swing | K4 @0,54% | LOLOS: +22,8%/thn, DD 8,4, runtun 10 (PIT 2022-26, dihitung ulang) | LOLOS (runtun 10) | bayangan |
| XAU | XAU-T8, risiko maks 1,0% | LOLOS di DUA sumber data | T5 9,0% (Dukascopy); HistData gagal T1, T5 | bayangan; risiko 1,0% DISETUJUI pemilik 22 Des (khusus XAU-T8) |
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

## FX babak 2 (G1-G4, setelah perintah "kerjakan sampai lolos"): tetap TIDAK lolos
- G1: SUSULAN kadaluarsa 21:00 WIB (dipilih dari 2010-18) -> OOS PF 1,18 -> 1,22, trade yang dibuang +0,01R. Berguna, tetapi 2023 tetap -28R.
- G2: 5 gaya 1/N: 4/7 di IS. G3: FX + noise US100 (+ dip indeks): 6/7 di IS, gagal hanya T7 (runtun 15). G4: batas searah USD x jeda, 18 kombinasi: 0 lolos.
- Terdekat: FX + noise US100 = +16-18%/thn, DD 11-12, 0 tahun minus DI 2011-18 (biaya normal; stres 4-5/7). OOS gabungan ini belum dibuka, jadi bukan klaim untuk 2019-26.
- Berhenti di sini sesuai pra-daftar: menambah kisi pada data yang sama hanya menghasilkan "lolos" karena kebetulan.
- Tabrakan target: dengan WR 48% dan >= 3 trade/mgg, peluang runtun <= 10 hanya +-50%. FX butuh mesin baru dengan WR >= 55%.

## FX babak 3 (H1-H12, mesin baru, sore 22 Des): lolos di data pilih, GAGAL di data uji
| H12 @0,75% (SUS 7 mayor TP 1R + dip US500/USTEC + noise USTEC ber-SL & rem) | 2011-18 (pilih) | 2019-26 (uji, dibuka sekali) |
|---|---|---|
| T1-T8 normal | 7/7 | 4/7 (T1, T5, T6 gagal) |
| %/thn · DD · runtun · WR | +17,7 · 9,3 · 10 · 55% | +9,0 · 22,4 · 10 · 56% |
| tahun minus | 0 | 2020 (-2,1), 2023 (-18,8), 2025 (-10,4) |
| Sharpe | 1,75 | 0,85 |
- Pembanding: mesin live yang ada tanpa lapisan revenge, 2019-26, M5, 0,75%: +9,7%/thn, DD 33,3, Sharpe 0,72. H12 menurunkan DD sepertiga pada laba setara, tetapi belum lolos.
- Temuan: SUSULAN tidak berlaku di 11 silang baru (+0,018R); balik silang & posisi malam indeks gagal; DIP US500/USTEC stabil (PF 1,64 di uji).
- Kenapa T1 berat: peluang 12 tahun berturut tanpa tahun minus = 0,13 pada Sharpe 1,0; 0,44 pada 1,5; 0,76 pada 2,0. FX sekarang +-0,85. Perlu Sharpe +-2, dua kali lipat lebih.
- Total rancangan FX hari ini 23 (F1-F7, G1-G4, H1-H12). FX berhenti di data ini.

## Akun Exness (dicek 22 Des di PA + pusat bantuan resmi)
Standard Cent MT5. Bebas swap untuk semua instrumen (Indonesia) -> skenario biaya swap XAU-T8 tidak berlaku selama status ini tetap. Indeks tersedia hanya USTECc, US500c, US30c; tidak ada DAX/FTSE/Nikkei/HSI/ASX
-> PORT 8 indeks tidak bisa dipasang di akun ini. Lot minimum 0,01 lot cent: sebelum XAU-T8 live, cek apakah risiko lot minimum emas masih <= 1,0% saldo.

## FX babak 4 (K1-K8, M1-M3; edge arus dana dari literatur + walk-forward otomatis): 6/7, T1 belum
| Uji 2019-26 @maks 0,75%/trade | %/thn | DD | tahun minus | T1-T8 |
|---|---|---|---|---|
| Mesin live (tanpa revenge) | +9,7 | 33,3 | - | gagal |
| H12 | +9,0 | 22,4 | 2020, 2023 (-18,8), 2025 (-10,4) | 4/7 |
| M1 (H12 + gotobi + akhir bulan + selisih saham) | +15,1 | 24,7 | 2023 (-18,8), 2025 (-0,6) | 5/7 |
| M2 (walk-forward otomatis, DD target 10) | +6,7 | 8,9 | 2023 (-2,9), 2025 (-0,4) | 5/7 |
| **M3 (M2 + 5 gaya, DD target 15)** | **+10,2** | **17,5** | **2023 (-9,0), 2025 (-2,0)** | **6/7 (T1)** |
(Skor /7 = T1, T3-T8; T2 terpenuhi di M2/M3 karena bobot walk-forward + monitor PF 365 hari.)
- Temuan terkuat: GOTOBI (BUY USDJPY 18:00 UTC -> 00:55 UTC pada tanggal 5/10/15/20/25/30): Sharpe 2,03 di 2011-18, 0,97 di 2019-26 (belum pernah dilihat), 7 dari 8 tahun untung; melemah 2023-26. Balik sesudah fixing: 0,82 / 0,85.
- Gagal: pasca-fix London, pra-fix ECB, kejutan data AS, 30 menit terakhir indeks, fix Tokyo harian, risiko menular ke yen; akhir bulan lolos IS tetapi gagal di uji.
- Kelemahan: tidak tahan stres biaya (+0,03-0,05R): M3 stres +2,3%/thn. Spread nyata USDJPY jam 01:00 & 07:55 WIB harus diukur dulu.
- 2023 & 2025 dilihat berkali-kali hari ini; versi apa pun yang "lolos" sesudah ini di data yang sama tidak bisa dipercaya. Bukti berikutnya harus dari data baru (bayangan).
