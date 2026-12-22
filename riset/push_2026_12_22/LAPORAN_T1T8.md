# T1-T8 KEEMPAT BOT · 22 Des 2026 (pemilik: T9 = soal waktu; pastikan T1-T8)
Pra-daftar & hasil tiap putaran: `PRADAFTAR_4_T1T8.md`. Putaran hari ini: XAU 6 (X1-X5b + uji batas risiko), FX 11 (F1-F7, G1-G4).

| Bot | Versi | T1-T8 biaya normal | Stres | Status |
|---|---|---|---|---|
| Intraday | v3 + monitor + revenge + SZ1.5 (LIVE 21 Des) | LOLOS, DIHITUNG ULANG 22 Des (227 koin PIT, skrip 18 Des): +34,2R/thn, WR 63%, PF 1,31, runtun 9, DD tutup 12,3R, MTM maks 17,4R, 0 tahun minus | LOLOS, tipis (2025 +2,6R; MTM maks 19,7R) | live |
| Crypto swing | K4 @0,54% | LOLOS: +20,6%/thn (ketat +19,7%), DD 8,1, runtun 10 (PIT 2022-26, funding Hyperliquid seperti live; lama +22,8%) | KOREKSI: GAGAL T1 (2025 -0,8% / -3,8%) | bayangan |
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

## FX babak 5 & 6 (M4-M9) + KOREKSI DATA (22 Des sore)
**Cacat data:** HistData 20 Feb - Jul 2023 kehilangan 30-55% candle sejak +-10 UTC di semua instrumen. Diganti tick resmi Exness (beda harga median 0,1-0,6 bp). Skrip: tick_m5.py, sambung_2023.py. Semua hasil 2023 sebelum ini tidak sah.
**Koreksi XAU-T8:** Dukascopy tetap 7/7 (+12,7%/thn, DD 11,3, runtun 9). HistData yang sudah diperbaiki 6/7: T7 gagal (runtun 12). Klaim "lolos di dua sumber" dicabut; konfigurasi 2026 dipilih dengan data cacat -> perlu dipilih ulang.
**Validasi edge FX di 2001-2010 (belum pernah disentuh):** SUSULAN TP1 Sharpe 1,64 (WR 61%), gotobi 1,05, balik gotobi 1,48.
**Spread asli akun Cent:** EURUSD 0,9 GBPUSD 1,1 USDJPY 1,05 AUDUSD 1,15 NZDUSD/USDCAD 1,7 USDCHF 1,3 pip; US500 0,54 bp, USTEC 0,40 bp (2019-24 jauh lebih mahal: 3-5 bp).
| Versi | HistData 2015-26 | Harga+spread Exness 2015-26 | Gagal |
|---|---|---|---|
| **M4 (terbaik)** | +14,9%/thn, DD 16,1, runtun 10, 2023 -2,4, 2025 -2,2 | +14,1%/thn, DD 16,1, runtun 10, 2023 -3,0, 2025 -2,9 | T1 |
| M6 | T1 LOLOS (0 tahun minus), runtun 21 | - | T7 |
| M8 (tumpukan indeks dilarang) | 2023 -7,6, runtun 12 | 2023 -6,9 | T1, T7 |
| M9 (metode kunci XAU-T8) | 0/24 aturan | 0/24 aturan | T1, T5 |
- T1 di M6 lolos karena beberapa gaya menumpuk posisi beli indeks di 2023 (tahun saham bagus), bukan karena edge; begitu tumpukan dibatasi, 2023 kembali -7%.
- Stres biaya M4: +4,6%/thn (HistData), +3,7%/thn (Exness), T1 T3 T5 T6 T7 gagal.
- Pencarian dihentikan: +-35 rancangan. Satu versi lagi yang "lolos" di data ini tidak bisa dibedakan dari kebetulan.

## Pemasangan bayangan (disetujui pemilik 22 Des 17:06)
**Cacat data ke-2:** GRXEUR ("DAX") HistData 15 Jun 2020 - 3 Des 2023 berisi Euro Stoxx 50; diganti DE30 Exness. Hanya memengaruhi K5/K6. M4 final 2015-26: HistData +15,1%/thn, Exness +14,3%/thn, DD 16,1, runtun 10, tetap 6/7 (T1: 2023 -2,5/-2,5; 2025 -2,4/-3,1).
**FX M4** -> `riset/fx/bayangan_m4.py` + `riset/fx/eksperimen/kandidat_fx_m4.py/.json`, dipanggil `riset/harian.py` tiap malam (hasil: riset/harian/fx.md, fx_m4.json). Harga & spread = tick akun Cent Exness.
 Paritas dengan mesin riset Jan-Nov 2026: 263 trade, semua sama kecuali 1 (arsip Exness GBPUSD kosong 30-31 Mar 2026). Bobot 2026 & 2027 dibekukan.
 Periode yang tidak pernah dipakai merancang (14 Nov - 21 Des 2026): 21 trade, WR 38%, **-3,22%**, DD 3,5% (live sejak 20 Nov: 12 trade, -1,90%). Terlalu sedikit untuk vonis; tidak dihitung sebagai uji maju.
 SYARAT LULUS UJI MAJU (ditetapkan 22 Des, sebelum data): sejak 23 Des, minimal 60 trade tutup DAN 8 minggu; total > 0, PF > 1,1, DD <= 10%, dan %-hasil lebih baik dari bot live di periode sama. Tidak ada penyetelan di tengah jalan.
**XAU-T8:** setelan 2026 & 2027 dipilih ulang dengan data bersih (aturan pilih sama; setelan lama berhasil direproduksi persis dgn data lama). 4 dari 5 setelan 2026 tetap. Uji maju dihitung ulang sejak 23 Des.
