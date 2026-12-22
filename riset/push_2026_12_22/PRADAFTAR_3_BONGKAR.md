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
