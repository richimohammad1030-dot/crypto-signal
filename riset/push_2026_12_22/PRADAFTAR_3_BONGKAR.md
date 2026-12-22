# PRA-DAFTAR putaran 3 · BONGKAR TOTAL (22 Des 2026, pemilik: "bongkar semuanya dan membuat baru, dibebaskan") — ditulis sebelum hasil
Yang dilepas (hanya di riset): wajib tutup 23:00 WIB, instrumen, gaya. Yang TETAP: T1-T9 & gerbang apa adanya, sinyal 07:00 WIB (keputusan
di candle D1 yang sudah tutup, masuk 00:00 UTC), stres biaya, IS 2010-2018, OOS 2019-2026 dibuka SEKALI.
Alasan: putaran 1 menunjukkan biaya masuk-keluar tiap hari memakan ±0,8 Sharpe; tahan beberapa hari = biaya per R jauh lebih kecil.
Instrumen baru (ada di Exness): US500, US100, DE40, UK100, FR40, JP225, HK50, AUS200, WTI, Brent, XAG, 5 cross.
Biaya bolak-balik (bp harga): idx US 1,5 · DE/UK/FR 2,5 · JP/AU/HK 5 · minyak 6 · XAG 12 · XAU $0,40 · FX = pip spread; cross 2,5 pip.
Menginap: XAU & indeks bebas swap di Exness (perlu dicek di akun pemilik) -> hasil utama TANPA swap untuk XAU/indeks, dan kepekaan
DENGAN swap (long -6%/thn, short -1%/thn). FX/minyak/XAG selalu kena swap: selisih bunga (FRED) - 1,5%/thn; minyak/XAG -4%/thn dua arah.
Sleeve (harian, vol-target per instrumen, bobot sama antar instrumen; semua parameter TETAP, tanpa grid):
B1 TREN: rata tanda return 20/60/120 hari. B1x XAU · B1i 8 indeks · B1f 7 major+5 cross · B1c minyak+XAG
B2 DIP: long bila close > SMA200 & RSI2 < 10; keluar close > SMA5 atau 10 hari. B2x XAU · B2i 8 indeks. (cermin short hanya B2x)
B3 CARRY FX: long 3 mata uang bunga tertinggi / short 3 terendah vs USD-keranjang, bobot bulanan.
B4 NOISE-AREA indeks intraday (sesi kas AS 09:30-16:00 NY, cek tiap 30 menit, lebar 1,0, tutup akhir sesi) US500 & US100.
B5 AKHIR-BULAN indeks: long hari dagang terakhir s.d. ke-3 bulan baru (8 indeks) [lit McConnell & Xu 2008].
Saringan IS: Sharpe bersih >= 0,60 dan positif 2010-14 & 2015-18 -> SEMUA yang lolos dibuka OOS sekali dan SEMUANYA dipakai (tanpa pilih).
Gabungan: tiap sleeve lolos diberi risiko vol sama (vol dihitung IS); lalu dinilai T1-T9 level trade.

---
# PUTARAN 4 (setelah melihat IS putaran 3 & OOS B4 saja; OOS sleeve lain BELUM pernah dibuka)
Hasil put. 3: hanya B4 lolos (IS +0,61, OOS +0,56) -> nyata tetapi kecil. Ide berikut = DIVERSIFIKASI, bukan mencari satu edge kuat.
P4.1 PORT: semua sleeve non-valas dengan Sharpe IS > 0,25 digabung bobot vol SAMA, tanpa pilih/bobot optimasi:
     B1x tren XAU, B1i tren indeks, B1c tren minyak+perak, B2i dip indeks, B4 noise indeks. Dibuka OOS SEKALI, apa pun hasilnya.
     Lolos bila Sharpe OOS >= 0,8 dan DENGAN swap >= 0,6.
P4.2 Bot FX baru = P3-M5 (WF, apa adanya) + PORT, kontribusi vol sama (vol diukur IS), risiko total ex-ante: DD stres IS -> 15%.
P4.3 XAU: v2 live dengan trade K6 & SUS TIDAK ditutup 23:00 (tahan maks 5 hari dagang, SL mengikuti 1 x r0 dari harga terbaik H1, TP dihapus);
     MR/REV tetap. Satu varian. IS 2005-2018: harus menaikkan R/thn DAN rasio R/DD di IS, baru dibuka 2019+.
P4.4 Crypto: peluang uji maju K4 mencapai 40 trade pada 31 Des dihitung dari laju historis (info, bukan uji).

---
# Hasil put. 4 & PUTARAN 5 (ditulis sebelum hasil put. 5)
Hasil: PORT Sharpe IS 0,72 / OOS 0,75 (tanpa swap), 0,39 / 0,48 (dengan swap) -> ambang internal P4.1 (0,8 / 0,6) TIDAK tercapai tipis, tetapi tidak
menurun dari IS. P4.2 (P3-M5 + PORT, harian): P 2019+ 0,969 · 2023+ 0,994 (stres 0,887 / 0,967), +16,2%/thn, 2019 -1,6%, DD 25,8% -> T9 lolos, T1 & T6 belum.
OOS PORT kini SUDAH terbuka -> semua perbaikan berikut = kontaminasi tingkat-2, keputusan hanya dari IS (2011-2018).
P5.1 PORT-T (level trade, bisa dijadikan sinyal): tren = tanda jumlah(20/60/120), ukuran dikunci saat masuk, keluar saat berbalik, SL 3xATR20 D1;
     dip & noise = trade alaminya. Ukuran sleeve = vol sama di IS.
P5.2 ENSEMBEL parameter (tanpa memilih): tren 3 set {10/40/100, 20/60/120, 40/90/200}; dip ambang {5,10,15}; noise lebar {0,75;1;1,25}, rata-rata.
     Dipakai hanya bila Sharpe IS >= PORT dasar.
P5.3 Risiko total ex-ante per tahun uji Y: 14% / DD stres (harian, semua data s.d. akhir Y-1, min 2015-06), batas 1x bobot awal tahun sebelumnya x1,25.
P5.4 T7: aturan yang sudah dipakai proyek (kunci saat runtun): setelah k=5 rugi beruntun, posisi multi-hari berjalan yang untung >= +0,5R ditutup separuh
     di 07:00 berikutnya (biaya penuh). k tetap.
Penilaian T1-T9 lengkap 2019-2026 normal+stres, P_rasio vs mesin live M5.

Hasil P5.1/5.2 (IS saja): PORT level trade IS 0,59; ensembel 0,46 -> ensembel TIDAK dipakai (aturan P5.2). Trade 685/thn, WR 30-37% kecuali DIP 70%.
P5.5 (ditulis sebelum hasil): WF berjangkar seperti P3. Per jendela, dari 32 himpunan sleeve {TX,TI,TC,DI,NO} x bobot vol {0,5;1} x kunci-runtun
{tidak; k=5} dipilih HANYA di masa latih: skor = (jumlah target lolos normal + stres, -tahun minus normal+stres, rasio stres). Risiko = 14% / DD stres latih
(maks 1%/R). XAU sama, dasar = mesin live v2 (bukan #133c), latih mulai 2011, uji per tahun 2015-2026. FX: jendela P3 (latih mulai 2015).

---
Hasil P5: level trade menurunkan PORT (IS 0,59). FX + PORT (w = 1/akar5): P 2019+ 0,81 harian / 0,92 trade tutup, 2023+ 0,97/0,99; tetapi 2019 & 2023 minus,
+6,8%/thn, runtun 15. XAU + PORT: 1 thn minus (2019 -0,6), +8,6%/thn, runtun 16, P 0,46-0,82. WF pilih sendiri: tidak lolos. T7 & T4 bentrok dengan diversifikasi.
# PUTARAN 6 · CRYPTO (sebelum hasil)
Hipotesis: parameter K4 (jendela tembus 480 jam dst.) dipilih di 2020-23 -> R/thn 2020-23 terangkat bias seleksi, OOS tidak -> T9 tampak menurun.
ENS3: tiga buku K 240/480/960 jam (risiko 1/3 masing-masing, slot 10 per buku, aturan K4 lain sama), TANPA memilih. T9 dihitung aturan 4 Des apa adanya.
T7 dihitung dari semua trade buku; info: digabung per koin. Kepekaan (info): trailing 48/96, SL 6/10.

---
Hasil P6: ENS3 GAGAL (rasio 0,63; runtun 28). Kepekaan: trailing 48 jam (T48) kebetulan melewati semua angka T1-T9 normal & stres (PIT 40,3 >= 39,8;
bot 40,1), tetapi itu dilihat SETELAH OOS, 1 dari 6 kepekaan, margin 0,3-0,5 R/thn -> BUKAN lolos.
# P6.2 (aturan ditulis sebelum pilihan dihitung): apakah T48 terpilih TANPA melihat masa depan?
WF berjangkar aturan #114: 7 varian (K4, K240, K960, T48, T96, S6, S10); latih 2020-21 / 2020-23 / 2020-25 -> uji 2022-23 / 2024-25 / 2026.
Skor latih = jumlah target T1,T3-T7 lolos (bot+PIT, normal+stres, risiko 0,54%), seri: runtun stres maks terkecil, lalu DD stres terkecil, lalu R/thn PIT terbesar.
Lolos hanya bila deret WF: T1,T3-T7 normal+stres lolos DAN T9: R/thn 2024-26 PIT & bot >= 0,7 x R/thn 2020-23 daftar bot varian yang terpilih di latih s.d. 2023.
