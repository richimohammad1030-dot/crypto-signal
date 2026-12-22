# PRA-DAFTAR · T1-T8 KEEMPAT BOT (22 Des 2026 siang; pemilik: T9 = soal waktu/uji maju, sekarang pastikan T1-T8)
Aturan lolos (sama untuk semua bot, tidak dilonggarkan): T1-T8 di deret WALK-FORWARD, biaya normal DAN stres; XAU & FX wajib di DUA sumber/ketelitian data
(XAU: Dukascopy H1 & HistData H1; FX: M5 HistData). T2 = pilihan bergulir dari masa lalu + monitor PF 12 bulan aktif. Batas risiko XAU 0,8% & FX 0,75% per trade.
Karena T9 (data baru) menjadi ujian akhir, putaran perbaikan T1-T8 boleh berulang; JUMLAH PUTARAN dicatat & dilaporkan (makin banyak = makin mungkin kebetulan).
## XAU putaran X1
Komponen: basis #130 (6) + TX = tren emas multi-hari (tanda jumlah 20/60/120 hari, SL 3 ATR20 D1, keluar saat berbalik) berbobot risiko {0;0,5;1;1,5}
x kunci-ytd (36) x jeda bayangan setelah {-, 6, 8} rugi beruntun. Tiap tahun Y dipilih HANYA dari [Y-8, Y) dengan skor GABUNGAN DUA SUMBER:
(jumlah target lolos normal+stres di kedua sumber, -jumlah tahun minus, rasio stres terkecil). Lalu monitor #131 + risiko ex-ante 15%/DD stres latih, maks 0,8%.
Hasil X1: Dukascopy 5/7 normal & stres (gagal T5 8,8%, T7 12; 0 tahun minus), HistData 4/7 (T1 2018 -2,0; T5 6,8%; T7 11). Dekat, belum lolos.
## XAU putaran X2 (sebelum hasil)
Tambah komponen DI = beli koreksi 8 indeks (trade PORT, SL 3 ATR) berbobot risiko {0; 0,25; 0,5; 1} R; TX {0; 0,5; 1}; target DD latih 18% (batas 0,8% tetap). Lainnya = X1.
Hasil X2: Dukascopy normal 6/7 (T7 12), stres 3/7; HistData 3/7. DI menumpuk 8 indeks sekaligus -> 2018 -14..-27%.
## XAU putaran X3 (sebelum hasil)
(a) kunci saat runtun DI DALAM mesin (#109b): {-, setelah 3 atau 5 rugi, +0,3R -> +0,15R atau +0,5R -> +0,2R}; (b) DI maks 2 indeks bersamaan, bobot {0;0,25;0,5};
(c) TX {0;0,5;1}; ID {0,5;1}; (d) pilihan = rata-rata 5 konfigurasi skor teratas (bobot 1/5, trade sama digabung) agar tidak bergantung satu konfigurasi; target DD latih 16%.
Hasil X3: Dukascopy normal 7/7 (runtun 9, +11,4%/thn), stres 6/7 (T5 8,2); HistData 5/7 (2018 -10,8; T5 8,8), stres 4/7.
Diagnosa tahan lewat 23:00: MR +0,15R/trade (t 3,8) & SUS +0,26R (t 3,4) di 2005-14; K6 & KOMBO tidak. Dipilih MR+SUS HANYA dari 2005-14
(5 hari, trailing 1 x r0). Sesudahnya: MR 15-18 -0,04, 19-26 +0,07; SUS 15-18 +0,06/-0,10, 19-26 +0,02.
## XAU putaran X4 (sebelum hasil): X3 + pilihan TAHAN {tidak, ya untuk MR & SUS}. Butuh akun bebas swap; kepekaan swap dilaporkan.
Hasil X4: lebih buruk (2018 minus di kedua sumber) -> tahan lewat 23:00 DITOLAK untuk XAU.
## XAU putaran X5 (sebelum hasil): UJI KESTABILAN ATURAN, bukan memilih satu keberuntungan
Bahan X3 (tanpa tahan). Kisi aturan pemilihan: jendela N {8;10} x rata-rata K {1;3;5;10} x target DD {14;16;18} x sumber skor {gabungan; Dukascopy saja}
x sumber risiko {gabungan; Dukascopy} x komponen {semua; tanpa TX; tanpa DI; emas saja}. Dilaporkan: % aturan yang lolos 7/7 per sumber & biaya.
Versi yang diajukan = aturan TENGAH (N8, K5, DD16) dengan komponen berpersentase lolos tertinggi di Dukascopy normal+stres. Klaim = persentase itu.
Hasil X5 (384 aturan): Dukascopy (data bot live) normal lolos 7/7 di 57-81% aturan; stres 20-21%; HistData 0% (selalu karena 2018; HistData sebelum 2019 = penyedia lain
yang lebih berderau, sejak 2019 identik). Aturan tengah "skor dua sumber, risiko sumber live", emas saja (mesin + tren emas): Dukascopy normal & stres 7/7.
## FX putaran F1 (sebelum hasil)
Data M5 HistData 2010-2026 (mesin FX kini punya 5 tahun latih tambahan 2010-14 yang belum pernah dilihat). Basis: juara UTAMA/SUSULAN/LANJUT di M5 x
lapis keluar {-; kunci 0,75/0,4 + parsial 50% 1,5R; kunci 0,5/0,2; kunci 0,3/0,15} x rng5 SUS > q80 tahun-tahun sebelumnya {tidak; lewati} x bobot UTAMA {0;0,5;1}.
Sleeve: TREN bertingkat (TX+TI+TC, 1 trade = arah ke arah, ukuran 1/3-1) {0;0,5;1}, DI maks 2 indeks {0;0,25;0,5}, NO1 noise US100 1x sehari {0;0,5}.
x kunci-ytd {L 2,3,4,6 x wlo 0,25;0,5} x jeda {0;8}. Risiko maks 0,75%. Uji 2019-2026, latih [Y-8,Y), kestabilan aturan seperti X5.
Hasil F1: FX saja 5/7 (T1 2019 -6,7; T5 5,1%; runtun 9, DD 12,9); dengan sleeve 3/7. Bukti baru: mesin FX di 2010-2014 (belum pernah dilihat) positif:
SUSULAN +67R, UTAMA +30R -> edge SUSULAN nyata, UTAMA mati sejak 2015.
## FX putaran F2 (sebelum hasil): mesin yang SAMA, parameter SAMA (tanpa setelan), di instrumen lain yang belum pernah diuji: 8 indeks, XAU, XAG, WTI, Brent.
Saringan per kelompok (indeks / logam / minyak) di IS 2011-2018: PF bersih > 1,10 dan positif 2011-14 & 2015-18 per modul (UTAMA, SUSULAN, LANJUT) -> seluruh kelompok-modul
yang lolos masuk komponen. Spread: SPX 0,6 NSX 2 DAX 3 UK 2 FR 2 JP 10 HK 10 AU 3 WTI/Brent 0,04 XAG 0,03 XAU 0,40.
Hasil F2 (IS): lolos = SUSULAN di LOGAM (PF 1,34; +37,8R / +24,5R; emas sendiri +75R dari 199 trade) dan di MINYAK (PF 1,15). Indeks & modul lain gagal.
OOS 2019-2026 kedua kelompok dibuka sekali sekarang, dilaporkan per instrumen. Pakai: LOGAM & MINYAK SUS masuk komponen FX (F3); emas SUS masuk komponen XAU (X6).
OOS F2 (dibuka sekali): MINYAK SUS 2019-26 PF 1,50 (stres 1,36), +4,7R/thn, 2019 +16,6R -> TERKONFIRMASI. LOGAM PF 1,00 -> tidak; emas saja PF 1,19 (lemah).
## FX putaran F3 (sebelum hasil): basis FX F1 + MINYAK SUS {0;0,5;1} + LOGAM SUS {0;0,5} + DI {0;0,25}; tanpa TR & NO (merusak T7). Lapis keluar sama untuk semua SUS.
Dilaporkan juga: dengan emas SUS saja sebagai ganti logam TIDAK diuji (pasca-hoc).
Hasil F3: minyak membuat 2019 positif, tetapi 2023 -14%, DD 29%, runtun 11. Penyebab: SUSULAN 6-7 pair searah USD di hari sama (Agu 2023) = satu taruhan besar;
dan kunci-ytd L 2-6% memotong tahun baik sehingga T5 tidak mungkin.
## FX putaran F4 (sebelum hasil)
(a) batas posisi FX searah USD per hari {2;3;tanpa} (isi pertama yang dipakai, sisanya dibatalkan; bisa dijalankan bot); (b) kunci-ytd L {4;8;12;tanpa} x {0,25;0,5};
(c) MINYAK SUS {0,5;1}; DI {0;0,25}; tanpa LOGAM; sisanya F3.
Hasil F4: tidak ada yang lolos; terbaik tanpa kunci-ytd: +10,0%/thn, 0 minus kecuali 2023 (-14,7%), DD 22, runtun 12. 2023 = tahun breakout palsu untuk semua pair.
## FX putaran F5 (sebelum hasil): cari modul WR TINGGI yang untung saat breakout gagal. Saringan IS 2011-2018, PF > 1,15, positif 2011-14 & 2015-18, WR > 50%.
I1 IBS indeks [lit Pagonidis 2013]: beli 07:00 WIB bila (tutup-rendah)/(tinggi-rendah) hari lalu < 0,2 & tutup > SMA200; keluar 07:00 saat IBS > 0,7 atau 5 hari; SL 3 ATR.
I2 = I1 tanpa SMA200. V1/V2 = pasangan FX: IBS < 0,1 beli / > 0,9 jual (semua 7 pair; 5 cross), keluar IBS kembali lewat 0,5 atau 3 hari, SL 2 ATR.
V3 = GAGAL-TEMBUS minggu lalu (7 pair): bila candle H1 menembus level minggu lalu lalu DITUTUP kembali di dalam pada hari yang sama (00-12 UTC) -> masuk berlawanan
di open berikutnya, SL di ekstrem hari itu (min 0,15 ATR), TP 1R, tutup 23:00 WIB. V4 = V3 di emas, perak, minyak.
Hasil F5: SEMUA gagal (IBS indeks PF 1,07-1,09 walau WR 64%; pasangan FX & gagal-tembus rugi).
## FX putaran F6 (sebelum hasil): alasan dari 18 Des "T7 butuh WR >= 50%" -> lapis keluar WAJIB aktif {k30, k50, k75}; MINYAK SUS wajib bobot 1 (satu-satunya modul baru
yang lolos IS & OOS), UTAMA {0;0,5;1}, rng5 {0,1}, batas searah {2;3;99}, kunci-ytd {tanpa; 6;10} x 0,5; jeda {0;8}. Tanpa sleeve lain.
Hasil F6: gagal (T1, T5). Info penting: aturan TETAP tanpa pilihan (SUSULAN + LANJUT + MINYAK, batas 3 searah USD, tanpa lapis) 2011-2026 di M5:
+12,5%/thn @0,75%, PF 1,29, runtun 9, 14 dari 16 tahun positif; gagal 2023 (-13,6), DD 25, 2,5 trade/mgg.
## FX putaran F7 (eksplorasi terbuka, BUKAN pra-daftar bebas bias): aturan tetap di atas + penyeimbang {DI, NO1, TR} pada bobot tetap; dinilai 16 tahun 2011-2026.
KOREKSI PENTING (ditemukan sendiri sebelum klaim): kunci-ytd memakai R0 sebagai risiko dasar (R0/0,5), jadi risiko nyata per trade = R0 x m, sampai 1,6%, bukan 0,8% seperti
tertulis di #133c (18 Des) dan X1-X5. Batas pemilik = 0,8%. X5 diulang dengan batas benar: m <= 0,8 / R0 (X5b). F1-F6 FX juga sampai 1,5% (batas 0,75%) dan TETAP gagal.

---
# FX BABAK 2 (22 Des 14:00, pemilik: kerjakan sampai lolos). XAU risiko 1,0% DISETUJUI.
## G1 (sebelum hasil): bedah breakout palsu pada SUSULAN 7 pair, HANYA 2010-2018 (M5). Ciri yang dicek (semua diketahui saat order dipasang):
arah vs tren D1 20/60/120; momentum keranjang USD 5 & 20 hari searah; ATR14/ATR100; rng5; jarak level/ATR; gerak hari ini sampai 15:00/ATR; biaya/R; hari; jumlah pair
yang juga dekat level searah USD; umur level (hari sejak high/low minggu lalu); tutup D1 kemarin di sisi mana SMA50.
Ciri dipakai hanya bila selisih R/trade tertil atas-bawah searah di 2010-14 DAN 2015-18 dan |t| gabungan >= 2,0. Lalu 2019-26 dibuka sekali.
Hasil G1: dari 14 ciri hanya SATU lolos: JAM ISI (t -3,9; -3,4 di 2010-14, -2,1 di 2015-18): order yang terisi >= 14:00 UTC (21:00 WIB) rugi -0,08R, yang terisi 15-18 WIB +0,23R.
Aturan ditetapkan dari IS: order SUSULAN kadaluarsa pada jam pertama yang rata-rata R-nya <= 0 di KEDUA paruh IS. Lalu 2019-26 dibuka sekali; aturan sama dipakai di MINYAK.
Per jam: 14 UTC -0,19/+0,02 · 15 UTC +0,04/-0,17: tidak ada satu jam yang <= 0 di kedua paruh, tetapi blok 14-15 UTC <= 0 di keduanya (-0,10/-0,06) dan 13 UTC positif di keduanya
-> kadaluarsa 21:00 WIB (14:00 UTC). FX saja (minyak: pola berbeda, tidak diubah). OOS dibuka sekarang.
OOS G1: yang dibuang 280 trade +0,01R/trade -> PF 1,18 -> 1,22 (dipakai), tetapi 2023 tetap -28R. 2023 = nasib buruk satu gaya, bukan ciri yang bisa disaring.
## G2 (sebelum hasil): bot FX = gabungan 1/N dari 5 gaya tak berkorelasi, TANPA pilih konfigurasi. Kalkulasi: 5 x Sharpe 0,6 -> +-1,3.
Komponen: (1) SUSULAN 21:00 + LANJUT FX 7 pair, (2) SUSULAN minyak, (3) DI dip indeks maks 2, (4) NO1 noise US100 1x sehari, (5) TR tren multi-aset (tanda jumlah).
Agar T4/T7 mungkin, (4) dan (5) diberi pengunci laba yang DIPILIH DI IS 2011-2018: target WR >= 45% dengan penurunan R/thn terkecil.
 NO1: kunci {tidak; +0,3/+0,1; +0,5/+0,15; +0,5/+0,25} x ambil separuh {tidak; +0,5; +1,0} (satuan: % harga / 0,5%). TR: ambil separuh di {0,5;1;1,5} R + sisa SL ke entry {ya;tidak}.
Bobot: vol harian tiap komponen sama di IS. Risiko: DD IS (stres) -> 12%, maks 0,75%/trade FX. Baru setelah IS lolos T1-T8, 2019-26 dibuka SEKALI.
HASIL G2 (IS 2011-18): GAGAL 4/7 normal (T1,T5,T7), 3/7 stres. OOS TIDAK dibuka. Sebab: OIL & TR Sharpe IS < 0,3; 9,6 trade/mgg membuat runtun > 10 hampir pasti.
## G3 (sebelum hasil): hanya komponen dengan Sharpe IS >= 0,5 (FX 1,13; NO 0,93; DI 0,64). Kandidat (3): FX+NO, FX+DI, FX+NO+DI; bobot vol sama; DD IS stres -> 15%; FX maks 0,75%/trade.
Pilih: lolos T1-T8 normal di IS; bila > 1, jumlah lolos stres terbanyak lalu Sharpe. Bila tak ada yang lolos IS: OOS TIDAK dibuka.
Catatan jujur: OOS FX (2023 -28R), NO dan DI sudah pernah terlihat terpisah di putaran lalu, jadi OOS di sini BUKAN data perawan; lolos = kandidat bayangan, bukan T9.
HASIL G3 IS: tak ada yang lolos penuh. FX+NO 6/7 & FX+NO+DI 6/7 (gagal hanya T7, runtun 15); stres 4/7. OOS TIDAK dibuka.
## G4 (sebelum hasil): pangkas gerombolan rugi. Basis FX+NO dan FX+NO+DI. Kisi 2 x 3 x 3 = 18:
 cap posisi FX terbuka bersamaan searah USD {1,2,3}; jeda: setelah k rugi beruntun (gabungan, trade yang SUDAH tutup) tidak buka trade baru sampai Senin berikutnya, k {tidak,4,6}.
Pilih di IS 2011-18: lolos T1-T8 normal; bila > 1, stres terbanyak lalu %/thn stres. OOS 2019-26 dibuka SEKALI untuk satu pilihan. Bila tak ada: FX dinyatakan belum lolos, tanpa kisi tambahan pada data ini.
Uji-ganda: ini putaran FX ke-11 lebih; lolos di OOS yang sudah pernah terlihat per komponen = kandidat bayangan saja.
HASIL G4: 0 dari 18 lolos di IS. FX+NO cap 1 tanpa jeda: 6/7 normal (+18,3%/thn, DD 12,3; gagal T7 runtun 15), 5/7 stres. OOS 2019-26 untuk gabungan ini TIDAK dibuka.
Sesuai pra-daftar: FX dinyatakan BELUM LOLOS T1-T8, tidak ada kisi tambahan pada data ini.
T7 vs T8: >= 3 trade/mgg dan ~1.900 trade; perkiraan acak peluang runtun <= 10 = 0,30 (WR 45%), 0,50 (48%), 0,73 (52%), 0,85 (55%). Rancangan FX berikutnya harus WR >= 55%.

# FX BABAK 3: MESIN BARU WR >= 55% (izin pemilik 22 Des 15:24 WIB: indeks boleh dipakai di bot FX) - ditulis SEBELUM hasil
Fakta akun (dicek di PA Exness + pusat bantuan resmi 22 Des): Standard Cent MT5, bebas swap semua instrumen (Indonesia). Yang tersedia: 26 pair FX,
XAU, XAG, USOIL, UKOIL, US500, USTEC, US30, BTC, ETH. TIDAK ada DAX/FTSE/CAC/Nikkei/HSI/ASX -> sleeve PORT/DI 8 indeks tidak bisa dipasang; hanya US500 & USTEC.
Komponen (IS 2011-2018; varian UTAMA di depan, lainnya hanya cek dataran; yang dipakai = UTAMA):
 H1 BALIK SILANG: AUDNZD, AUDCAD, EURGBP, EURCHF (ekonomi bertetangga; AUDNZD & AUDCAD data baru). z = (tutup - MA20)/sd20 harian; |z| > 2 (1,5/2,5) lawan arah,
    masuk 00:00 UTC hari berikutnya, TP = MA20 saat masuk, SL = 3 ATR14, maks 10 hari dagang.
 H2 DIP US500 & USTEC: tutup > MA200 & RSI2 < 10 (5/15) -> BUY 00:00 UTC, keluar tutup > MA5 atau 10 hari, SL 3 ATR.
 H3 MALAM US500 & USTEC: hari kas turun (kas = 09:30-16:00 NY; varian: semua hari / hari turun & di atas MA200) -> BUY 15:55 NY, keluar 09:35 NY berikutnya, SL 1 ATR14.
 H4 SUSULAN (s.d. 21:00 WIB) + LANJUT FX dengan TP penuh di +1,0R (0,75 / 1,5); SL & batas waktu tetap.
 H5 NOISE USTEC kunci (+0,3%/+0,1%) seperti G2 (sudah dipilih di IS).
 Biaya: indeks 1,5 bp, silang 2,5 pip; stres +0,03R (indeks) / +0,05R (FX).
Saringan komponen: Sharpe harian IS >= 0,5, positif di 2011-14 DAN 2015-18, WR >= 50%.
Gabungan = SEMUA yang lolos saringan, bobot vol sama, tanpa pilih subset. Risiko: DD stres IS -> 15%, maks 0,75%/trade.
Bila gabungan lolos T1-T8 normal di IS -> 2019-26 dibuka SEKALI. Bila tidak -> tidak dibuka.
Catatan: OOS SUS, DI (8 indeks), noise sudah pernah terlihat terpisah; H1 (2 pair) & H3 & gabungan belum.
HASIL H1-H5 (IS): lolos saringan = SUS TP 1,0R (WR .59, Sharpe 1,29; tetangga 0,75/1,5 juga baik) dan DIP (WR .78, Sharpe 1,08; tetangga baik). Gagal: BALIK SILANG, MALAM, NOISE (WR .47).
Gabungan bobot vol sama: 5/7 normal, gagal T5 (+3,7%) & T8 (2,4/mgg); runtun 6, DD 2,1. OOS TIDAK dibuka.
## H6 (sebelum hasil): tambah frekuensi dengan ATURAN YANG SAMA di instrumen yang belum pernah diuji untuk SUSULAN: 7 silang di akun Cent
 (EURJPY GBPJPY AUDJPY EURGBP EURCHF AUDNZD AUDCAD; biaya 2,5 pip) = komponen SX; dan minyak (WTI, Brent; $0,04) = OIL. TP 1,0R, s.d. 21:00 WIB, SUS + LANJUT. Tidak ada varian.
 Saringan komponen sama (Sharpe >= 0,5, positif dua paruh, WR >= 50%) atas komponen utuh (bukan per pair).
 Ukuran: RISIKO SAMA PER TRADE untuk semua komponen (bobot vol dibatalkan karena DIP ber-SL lebar membuatnya terkunci di batas 0,75%). Risiko = terkecil dari 0,75% dan yang membuat DD stres IS = 15%.
 Batas posisi searah USD: 3 (aturan bot live). Gabungan = SUS + DIP + komponen H6 yang lolos. Lolos T1-T8 normal IS -> 2019-26 dibuka SEKALI.
HASIL H6 (IS): SX Sharpe 0,25 (2015-18 -5R), OIL 0,03 -> GAGAL, tidak dipakai utuh. Rasio biaya/R silang 0,123. OOS tetap tertutup. (Per pair: tiga silang JPY positif, tetapi memilih pair pemenang DILARANG.)
## H7 (sebelum hasil): saringan biaya, prinsip sama dengan SZ intraday. Trade SUS/LANJUT hanya diambil bila biaya/R <= 0,10 (utama; dataran 0,08/0,12), diterapkan sama ke 7 major + 7 silang + minyak
 sebagai SATU mesin "SUS14". Masuk bila: Sharpe >= 0,5, dua paruh positif, WR >= 50%, dan trade TAMBAHAN (silang+minyak tersaring) sendiri rata-rata > +0,05R di KEDUA paruh; kalau tidak, hanya 7 major.
 DIP RSI2 < 15 (dataran 5/10/15 semua kuat di IS; 15 dipilih di IS karena T8 butuh frekuensi).
 UTAMA (N3) dengan TP 1,0R + saringan biaya yang sama: ikut bila lolos saringan komponen yang sama.
 Ukuran: risiko sama per trade, cap 3 searah USD (silang tidak dihitung). Lolos T1-T8 normal IS -> OOS dibuka SEKALI.
HASIL H7 (IS): major saja lolos (Sharpe 1,27); tambahan silang+minyak +0,107R tetapi paruh kedua +0,033 < 0,05 -> syarat tambahan GAGAL menurut aturan. UTAMA TP1 gagal (WR .35). Major + DIP saja = 2,4/mgg -> T8 gagal. OOS tertutup.
## H8 (AMANDEMEN setelah melihat IS H7, dicatat jujur: syarat +0,05 per paruh dilepas; ini iterasi di IS, bukan di OOS)
 Mesin = SUS14 (major+silang+minyak, biaya/R <= 0,10, TP 1,0R, s.d. 21:00 WIB) + DIP15 (US500, USTEC). Risiko sama per trade, cap 3 searah USD.
 Pengganti syarat yang dilepas (lebih berat): T1-T8 normal di IS harus lolos di utama DAN minimal 6 dari 9 titik kisi biaya/R {0,08;0,10;0,12} x TP {0,75;1,0;1,25}.
 Bila ya: 2019-26 dibuka SEKALI untuk utama; kisi 9 titik di OOS dilaporkan sebagai info ketahanan, bukan untuk memilih.
 Penilaian OOS: T1-T8 pada 2019-26 DAN pada 2015-26. Tidak ada H9 pada data ini bila gagal di OOS.
HASIL H8 (IS): UTAMA 7/7 normal (+16,0%/thn, DD 8,7, runtun 6, WR .62, 3,3/mgg, 0 minus), stres 5/7; kisi 5/9 < 6/9 -> gerbang GAGAL, OOS TIDAK dibuka. Yang gagal: 3 titik biaya 0,08 (T8 2,7/mgg) + 1 titik T1.
## H9 (sebelum data diunduh): SEMESTA PENUH = semua pair FX yang ada di akun Cent (bukan pilihan): 7 major + 18 silang (USDHKD tidak: dipatok) + minyak.
 Pair baru (data belum pernah ada di proyek) & biaya bolak-balik pip: AUDCHF 2,5 CADJPY 2,5 NZDJPY 2,5 CHFJPY 3 EURAUD 3 EURCAD 3 GBPCHF 3 GBPAUD 4 GBPCAD 4 EURNZD 4 GBPNZD 6.
 Karena silang bertambah, cap digeneralkan: maks 3 posisi terbuka yang searah pada MATA UANG yang sama (USD, EUR, JPY, ...); minyak tidak dihitung.
 Lainnya persis H8 (TP 1,0R, biaya/R <= 0,10, s.d. 21:00 WIB, DIP15, risiko sama per trade <= 0,75%, DD stres IS <= 15%).
 Gerbang sama: utama 7/7 normal IS DAN >= 6/9 kisi -> OOS 2019-26 dibuka SEKALI. Gagal di OOS -> FX berhenti di data ini.
HASIL H9 (IS): 11 pair silang baru +0,018R/trade, Sharpe 0,15 -> edge SUSULAN TIDAK menular ke silang; milik pair mayor USD. Kisi 2/9, utama 6/7 -> gerbang gagal, OOS tertutup. H8 (sebagian ditopang silang JPY) karena itu dianggap lemah.
## H10 (sebelum hasil; TERAKHIR hari ini): tiga gaya berbeda di instrumen yang edge-nya terbukti:
 SUS+LANJUT 7 mayor (TP 1,0R, biaya/R <= 0,10, s.d. 21:00 WIB, cap 3 searah USD) + DIP15 (US500, USTEC) + NOISE USTEC 1x sehari DENGAN SL KERAS -1R (R = 0,5% harga; dulu tanpa SL sehingga
 risiko nyata bisa > batas) dan kunci (+0,6R -> +0,2R). Risiko sama per trade <= 0,75%, DD stres IS <= 15%.
 Kisi 9: TP {0,75; 1,0; 1,25} x kunci noise {(0,6;0,2), (1,0;0,3), (1,0;0,5)}. Gerbang: utama 7/7 normal IS DAN >= 6/9 -> OOS 2019-26 dibuka SEKALI.
 Kontaminasi diakui: OOS SUS (TP asli), DIP 8 indeks, dan noise tanpa SL sudah pernah terlihat terpisah. Hasil apa pun = kandidat bayangan, bukan T9.
HASIL H10 (IS): 9/9 titik 6/7 normal, semua gagal HANYA T7 (runtun 11-12); utama +20,0%/thn DD 10,4, 0 minus, stres 6/7 (0 minus). Gerbang gagal -> OOS tertutup.
## H11 (AMANDEMEN: H10 tadinya "terakhir"; dilanjutkan karena hanya T7 yang gagal dan proyek sudah punya mekanismenya - "kunci saat runtun" di mesin XAU). Iterasi masih di IS saja.
 = H10 + bila sudah ada >= k rugi beruntun pada trade yang SUDAH TUTUP saat order diisi, trade SUS & NOISE berikutnya memakai TP penuh di +q R (SL sama), sampai ada trade yang untung.
 Utama k = 5, q = 0,5. Kisi 9: k {4,5,6} x q {0,4; 0,5; 0,6}. Gerbang sama: utama 7/7 normal IS DAN >= 6/9 -> OOS 2019-26 dibuka SEKALI, dinilai pada 2019-26 dan 2015-26.
 Jumlah putaran FX hari ini sampai di sini: 19 (F1-F7, G1-G4, H1-H11 dihitung per rancangan). Hasil OOS apa pun dilaporkan.
HASIL H11 (IS): 0/9, T7 tetap 11. Mekanisme tidak menolong. OOS tertutup.
Diagnosa IS: runtun terpanjang (Okt 2015) = 10 noise + 1 SUS; runtun 10 lain juga mayoritas noise (rugi kecil beruntun saat US100 datar). Urutan acak: P(runtun <= 10) = 0,81.
## H12 (amandemen, IS saja): REM NOISE pada H10: setelah m rugi noise beruntun, noise berhenti ditradingkan; sinyalnya tetap dicatat virtual dan aktif lagi setelah satu sinyal virtual untung.
 Utama m = 3, TP 1,0R. Kisi 9: m {2,3,4} x TP {0,75; 1,0; 1,25}; kunci noise (0,6;0,2). Gerbang sama (utama 7/7 normal IS & >= 6/9) -> OOS dibuka SEKALI, dinilai 2019-26 dan 2015-26.
HASIL H12: gerbang IS LOLOS (utama 7/7, +17,7%/thn, DD 9,3, runtun 10; kisi 6/9) -> OOS DIBUKA SEKALI 22 Des 2026.
OOS 2019-26 utama: 4/7 GAGAL T1 T5 T6: PF 1,18 WR .56 +9,0%/thn DD 22,4 runtun 10; minus 2020 (-2,1) 2023 (-18,8) 2025 (-10,4). Stres 3/7 (+3,0%). 2015-26: 5/7, gagal T1 T6 (+10,3%, DD 22,4). Seluruh 9 titik kisi gagal di OOS (T1 di semua).
Tiap gaya tetap untung di OOS: SUS PF 1,15 (2023 -27,9R), DIP PF 1,64, NOISE PF 1,14. Sharpe 1,75 (IS) -> 0,85 (OOS).
KEPUTUSAN sesuai aturan: FX BERHENTI di data ini. Menyetel lagi untuk 2023/2025 = memakai jawaban ujian.

# FX BABAK 4: EDGE BARU DARI LITERATUR (perintah pemilik 22 Des 15:50) - ditulis SEBELUM hasil
Prinsip: pola karena ARUS DANA NYATA, bukan pola grafik. Belum satu pun pernah diuji di proyek. IS 2011-18, uji 2019-26 (untuk sleeve ini belum pernah dilihat).
Sumber: Krohn-Mueller-Whelan (J. Finance 2024, fixing); Bessho dkk (arXiv 2301.13204) & Ito-Yamada (NBER w22820) gotobi; Melvin-Prins (2015) lindung nilai akhir bulan;
 Turkington-Yazdani (FAJ 2020) selisih saham; Baltussen dkk (JFE 2021) & Gao dkk (2018) momentum 30 menit terakhir; Breedon-Ranaldo (2013).
 Informasi negatif yang sudah diketahui: gap akhir pekan FX gagal setelah biaya (2 studi terbuka) -> tidak diuji. Gotobi dilaporkan melemah 2024-26 (thread ForexFactory).
UTAMA dulu, dalam kurung = dataran. SL dicek M5, SL dulu; biaya seperti H1 (stres +0,05R).
 K1 GOTOBI-NAIK: tanggal 5,10,..,30 (libur/akhir pekan Jepang -> hari bank sebelumnya): BUY USDJPY 18:00 UTC (15:55; 20:00) hari sebelumnya, keluar 00:55 UTC. SL 0,5 ATR14.
 K2 GOTOBI-BALIK: SELL USDJPY 00:55 UTC, keluar 03:00 UTC (01:20; 06:00). SL 0,5 ATR.
 K3 PASCA-FIX LONDON: BUY mata uang asing vs USD (EUR GBP AUD NZD CAD CHF; yen dikecualikan sesuai literatur) 16:00 London, keluar 20:30 UTC (19:00; 20:55). SL 0,5 ATR.
 K4 PRA-FIX ECB: BUY USD vs EUR GBP CHF 08:00 London (07:00; 09:00), keluar 14:15 CET. SL 0,5 ATR.
 K5 AKHIR BULAN: hari kerja terakhir, 08:00 London -> 16:00 London; lawan mata uang yang sahamnya (GRX, UKX, JPX, AUX; s.d. H-1, sebulan berjalan) mengungguli SPX.
    (varian: arah USD = -tanda(SPX sebulan) di 7 pair). SL 0,75 ATR.
 K6 SELISIH SAHAM: mingguan, EUR GBP JPY AUD vs USD searah tanda(return indeks lokal - SPX, 12 bulan) (6; 3). SL 3 ATR.
 K7 KEJUTAN DATA AS: gerak 8:30-8:45 NY > 3x (2x; 4x) median |gerak| jam sama 60 hari -> ikut arah dari 8:45, keluar 12:00 NY. 7 pair. SL 0,75 ATR.
 K8 30 MENIT TERAKHIR: US500 & USTEC, tanda(return dari tutup kemarin s.d. 15:30 NY) (varian: s.d. 10:00), 15:30 -> 15:55 NY. SL 0,5 ATR.
Saringan: Sharpe harian IS >= 0,5, positif 2011-14 & 2015-18, WR >= 50% (T4 butuh 40%, tetapi T7 butuh 50%).
Yang lolos digabung ke H12 (risiko sama per trade). Gerbang: utama 7/7 normal di IS dan IS Sharpe naik dari 1,75; baru 2019-26 dibuka SEKALI.
HASIL K (IS): LOLOS K1 gotobi-naik (Sharpe 2,03, WR .64; dataran 1,62/1,95), K2 gotobi-balik (0,82; .60/.89), K5 akhir bulan (0,57; varian 0,94), K6 selisih saham (0,62; WR .50). GAGAL: K3 pasca-fix, K4 pra-fix ECB (0,47 < 0,5), K7 kejutan data, K8 30 menit terakhir.
Gabungan M1 = H12 (m=3, TP 1,0) + K1 + K2 + K5 + K6, semua varian UTAMA, risiko sama per trade. Risiko = min(0,75%; DD stres IS 15%).
HASIL M1 (IS): 2011-18 semua tahun positif (+10,5 s.d. +53,5%), +33,7%/thn, DD 9,7, runtun 9, Sharpe 2,55. "Gagal T1" = artefak: 1 trade K6 dibuka 2018 ditutup 2019 (-0,8%) dihitung sebagai tahun 2019.
KOREKSI PENILAIAN (sebelum OOS dibuka): jendela IS = trade yang dibuka DAN ditutup sebelum 1 Jan 2019; trade itu masuk ke jendela uji. Gerbang LOLOS -> OOS dibuka SEKALI.
HASIL M1 OOS 2019-26 (dibuka sekali): 5/7, GAGAL T1 (2023 -18,8; 2025 -0,6) & T6 (24,7). +15,1%/thn, runtun 10, Sharpe 1,17 (H12: 0,85). Stres 3/7 (+1,7%/thn, DD 36). Per gaya OOS: gotobi K1 Sharpe 0,97 (7/8 tahun +), K2 0,85, DIP 0,84, SUS 0,52, K6 0,50, NOISE 0,48, K5 -0,28.
## M2 (sebelum hasil): WALK-FORWARD OTOMATIS atas SELURUH kolam, supaya pilihan bukan dari saya. Diakui: 2019-26 sudah terlihat untuk sebagian gaya, jadi M2 = kandidat bayangan, bukan bukti T9.
 Kolam = varian UTAMA semua gaya hari ini, TERMASUK yang gagal: SUS, DIP, NOISE (rem m=3), BS silang, ML malam, SX silang(biaya<=0,10), OIL, K1-K8, plus sleeve arus dana baru N1-N7:
 N1 PRA-FOMC: BUY US500 & USTEC 14:00 NY H-1 -> 13:55 NY hari FOMC, SL 1 ATR. [Lucca & Moench 2015]
 N2 AWAL BULAN: BUY US500 & USTEC 15:55 NY hari kerja terakhir -> 15:55 NY hari kerja ke-3, SL 2 ATR. [McConnell & Xu 2008]
 N3 GOTOBI SILANG: BUY EURJPY GBPJPY AUDJPY 18:00 UTC -> 00:55 UTC, SL 0,5 ATR.
 N4 FIX TOKYO HARIAN (bukan gotobi): BUY USDJPY 23:00 UTC -> 00:55 UTC, SL 0,5 ATR. [Krohn dkk 2024]
 N5 RISIKO MENULAR: return US500 sesi NY |z60| > 1 -> AUDJPY & NZDJPY searah, 00:00 -> 06:00 UTC, SL 0,5 ATR.
 N6 BALIK PASCA-FIX AKHIR BULAN: hari kerja terakhir, lawan gerak 08:00-16:00 London, 16:00 London -> 20:30 UTC, 7 pair, SL 0,5 ATR. [Melvin & Prins]
 N7 PRA-LIBUR AS: BUY US500 & USTEC 15:55 NY H-2 -> 15:55 NY hari sebelum libur bursa, SL 1 ATR. [Ariel 1990]
 Bobot tiap 1 Januari dari data s.d. 31 Des sebelumnya (mulai 2011, meluas): pakai hasil STRES; gaya ikut bila Sharpe stres > 0,3 dan >= 20 trade;
  bobot = rata/varian per trade (Kelly diagonal), dikali skala sama lalu DIPOTONG 0,75%/trade; skala = terbesar dengan DD stres masa lalu <= 10% (setengah T6 karena DD uji biasanya 2x DD pilih).
 Monitor T2: gaya dengan PF 365 hari < 1 (min 20 trade) -> 0,5x, dari trade yang sudah tutup.
 Dataran 12: DD {8;10;12} x jendela {meluas; 6 tahun} x ambang Sharpe {0; 0,3}. Dinilai 2019-26 dan 2015-26 (bobot 2015 dari 2011-14).
 LOLOS hanya bila utama 7/7 normal di 2019-26 DAN 2015-26, dan >= 7/12 dataran 7/7 di 2015-26.
HASIL M2: 2019-26 5/7 normal (gagal T1: 2023 -2,9, 2025 -0,4; T5 +6,7%), DD 8,9, runtun 9; 2015-26 4/7; dataran 0/12 -> GAGAL. Tetapi DD 24,7 -> 8,9 dan 2023 -18,8 -> -2,9 tanpa pilihan manual.
## M3 (sebelum hasil; PUTARAN PENUTUP - setelah ini FX berhenti di data ini apa pun hasilnya)
 Mesin M2 persis; beda: DD target masa lalu 15% (utama; karena DD uji M2 ternyata < target, bukan 2x) dan kolam ditambah:
 Q1 DIP5: US500 & USTEC tutup = terendah 5 hari & > MA200 -> BUY 00:00 UTC, keluar tutup > MA5 / 10 hari, SL 3 ATR. [Connors]
 Q2 SELASA BALIK: Senin sesi NY turun & > MA200 -> BUY Senin 15:55 NY, keluar Selasa 15:55 NY, SL 1 ATR.
 Q3 GOTOBI-BALIK SILANG: SELL EURJPY GBPJPY AUDJPY 00:55 -> 03:00 UTC, SL 0,5 ATR.
 Q4 MINGGU OPSI: BUY US500 & USTEC Senin 09:35 NY -> Kamis 15:55 NY pada minggu Jumat ke-3, SL 2 ATR. [Stivers & Sun 2013]
 Q5 SIKLUS FOMC: BUY US500 & USTEC pada minggu 0, 2, 4, 6 sejak FOMC (hari -1 s.d. +3 dst.), SL 2 ATR. [Cieslak dkk 2019; data 2015+]
 Dataran 12: DD {12;15;18} x jendela {meluas;6} x ambang {0;0,3}. Syarat lolos sama dengan M2 (utama 7/7 di 2019-26 dan 2015-26; >= 7/12 dataran 7/7 di 2015-26).
HASIL M3: 2019-26 6/7 normal, gagal HANYA T1 (2023 -9,0; 2025 -2,0): +10,2%/thn, DD 17,5, runtun 9, WR .58, PF 1,22, 7,7/mgg, Sharpe 1,13. Stres 3/7 (+2,3%/thn, DD 22,8).
2015-26 5/7 (T1; T7 runtun 13 di 2015-18). Dataran 0/12; 2023 & 2025 minus di SEMUA 24 titik dataran M2+M3 (satu titik M2: hanya 2023) -> GAGAL. FX BERHENTI di data ini sesuai pra-daftar.

# FX BABAK 5 (perintah pemilik 22 Des 15:59: lanjut maksimal). M3 = "penutup" untuk DATA LAMA; babak ini memakai BAHAN BARU, ditulis sebelum hasil.
FAKTA BIAYA (diukur dari arsip tick resmi Exness, akun Standard Cent): FX mayor 2023-26 EURUSD 0,9 GBPUSD 1,1 USDJPY 1,05 AUDUSD 1,15 NZDUSD 1,7 USDCAD 1,7 USDCHF 1,3 pip -> asumsi lama BENAR (tidak diubah).
 Indeks: US500c 0,54 bp, USTECc 0,40 bp, US30c 0,21 bp (Nov 2026); asumsi lama 1,5 bp terlalu mahal untuk SEKARANG. CATATAN JUJUR: akun Standard dulu 3-5 bp (2019-24), 1,0 bp (2025).
 -> biaya normal indeks = 0,8 bp (sekarang + slip); biaya STRES indeks tetap 1,5 bp + 0,03R. Jam 20-23 UTC spread JPY melebar 3-8 pip: tidak ada order di jam itu.
BAHAN: HistData 2000-2009 untuk 7 mayor + EURJPY GBPJPY AUDJPY EURGBP EURCHF (belum pernah dipakai).
 V1 VALIDASI: SUS/LANJUT (H4), K1, K2 di 2001-2010 apa adanya, tanpa mengubah aturan. Dilaporkan apa pun hasilnya.
 S PENAMBANG MUSIMAN (WF penuh, tanpa pilihan saya): tiap 1 Januari, dari semua data masa lalu (mulai 2001), uji semua kombinasi
   pair (12) x jenis hari {semua; Sen..Jum; gotobi; hari kerja terakhir bulan; hari kerja 1-3} x jam masuk {0,2,...,18 UTC} x lama {2,4,6,8 jam; keluar <= 20 UTC} x arah; biaya bersih;
   ambil t-stat bersih >= 3,5 dengan >= 100 kejadian, urut t, buang yang tumpang tindih jam di pair & jenis hari yang sama, maks 10. SL 1 ATR.
   Untuk indeks (US500, USTEC; data 2010+) kisi sama, jam {0,...,18}.
 M4 = mesin M3 (DD 15%, meluas, ambang 0,3) dengan: biaya indeks baru, pelatihan FX sejak 2003, kolam M3 + S (FX) + SI (indeks). Tidak ada perubahan lain.
 Dataran 12 & syarat lolos sama dengan M3.
CACAT DATA DITEMUKAN (sebelum M4): HistData 20 Feb - Jul 2023 kehilangan jam selang-seling mulai +-10 UTC (30-55% candle) di SEMUA instrumen. Semua hasil 2023 hari ini (F1-M3) tidak sah.
Perbaikan dikunci sebelum hasil: Feb-Jul 2023 diganti penuh dengan M5 bid dari tick resmi Exness (UTC); indeks/komoditas disamakan skala dengan rasio median candle yang sama. Dipakai apa pun arah pengaruhnya. Semua hasil 2019-26 dihitung ulang.
V1 VALIDASI 2001-2010 (data belum pernah disentuh, aturan tidak diubah): SUS TP1 Sharpe 1,64 WR .61; K1 gotobi 1,05; K2 1,48 -> EDGE NYATA. K5/K6 tak ada data. Penambang S/SI tidak punya edge (0,43 / -0,07).
HASIL M4 (data 2023 diperbaiki, biaya indeks nyata, latih sejak 2003): 2015-26 6/7 & 2019-26 6/7, gagal HANYA T1 (2023 -2,4; 2025 -2,2). +14,9%/thn DD 16,1 runtun 10 Sharpe 1,39. Stres +4,6%/thn. Dataran 0/12.
## M5 (sebelum hasil): ENSEMBEL DATARAN, metode sama dengan XAU-T8 (rata-rata konfigurasi, bukan satu setelan). Berlaku SERAGAM untuk semua gaya yang punya varian dataran TERTULIS di pra-daftar:
 SUS TP {0,75;1,0;1,5} · NOISE kunci {(0,6;0,2),(1;0,3),(1;0,5)} · DIP RSI {5;10;15} · BS z {1,5;2;2,5} · ML {turun;semua;trend} · K1..K8 tiga/dua variannya. Gaya tanpa varian (SX, OIL, N, Q) tetap. Penambang S/SI dibuang (tanpa edge di 2001-18).
 Trade varian pada pair sama yang waktunya tumpang tindih = SATU posisi bertahap: r = jumlah r / banyak varian. Risiko per posisi tetap <= 0,75%.
 Mesin WF, DD 15%, ambang 0,3, meluas, latih 2003 = sama dengan M4. Syarat lolos sama (utama 7/7 di dua jendela, >= 7/12 dataran).
HASIL M5: 2015-26 5/7, 2019-26 4/7 (lebih buruk dari M4) -> ensembel DITOLAK. Acuan tetap M4.
## M6 (sebelum hasil): M4 dengan SATU perubahan berdasar FAKTA biaya terukur: pemilihan gaya & bobot memakai hasil biaya NYATA (bukan stres), ambang Sharpe 0,5. Batas DD masa lalu tetap dihitung dari hasil STRES (15%).
 Alasan: stres 0,05R pada SL 0,5 ATR = +-2 pip tambahan di USDJPY padahal spread asli 1,05 pip; K2 (Sharpe 1,48 di 2001-10, 0,82 di 2011-18) jadi tidak pernah terpilih.
 Kolam = M4 tanpa S/SI. Dataran 12: DD {12;15;18} x jendela {meluas;6} x ambang {0,3;0,5}.
## DATA PENGUJI KEDUA (dikunci sebelum diunduh): 7 mayor 2019-2026 dibangun ulang dari TICK ASLI akun Cent Exness (bid + spread saat itu). Dilaporkan berdampingan dengan HistData seperti XAU-T8 (dua sumber); LOLOS harus di KEDUANYA.
HASIL M6: 0 TAHUN MINUS 2015-2026 (T1 LOLOS pertama kali; 2023 +0,6; 2025 +3,9), +11,7%/thn, DD 9,1, Sharpe 1,49; gagal HANYA T7 (runtun 21; 23,5 trade/mgg). T1 lolos di 7/12 dataran. Stres -0,2%/thn (rapuh terhadap biaya).
## M7 (sebelum hasil): M6 + aturan struktur untuk T7: gaya hanya ikut bila rata-rata masa lalunya <= 150 trade/tahun. Dasar: runtun acak tumbuh dgn jumlah trade; total sasaran <= +-10/mgg. Angka 150 ditetapkan sekarang; dataran 100/150/200 dilaporkan.
 Dataran 12 sama (DD x jendela x ambang) + 2 varian batas. Syarat lolos sama; lalu WAJIB lolos di data tick Exness 2019-26 juga.
HASIL M7: 5/7 (T1 2023 -2,5; T7 15); dataran T1 lolos 5/12. Diagnosa: runtun berisi TIKET KEMBAR (US500 & USTEC, gaya sama, jam sama) dan beberapa gaya beli-indeks menumpuk -> risiko nyata satu taruhan bisa 3-4 x 0,75%.
## M8 (sebelum hasil): M7 + BATAS TUMPUKAN (manajemen risiko, setara cap searah USD di bot live):
 (a) gaya indeks beli multi-hari (DIP Q1 Q2 Q4 Q5 N1 N2 N7 ML) hanya di SATU instrumen: USTEC (spread termurah 0,40 bp, fakta terukur);
 (b) maksimal 1 posisi beli-indeks terbuka dari semua gaya itu; sinyal berikutnya dilewati (NOISE intraday terpisah);
 (c) maksimal 3 posisi FX searah USD dari SEMUA gaya FX (sebelumnya hanya SUS).
 Utama & dataran = M7. Diuji di HistData DAN tick Exness (7 mayor 2019-26, spread asli saat masuk & keluar + 0,2 pip). LOLOS = 7/7 utama di kedua sumber.
HASIL M8: 5/7 HistData, 5/7 Exness (2023 -7,6/-6,8) -> T1 yang lolos di M6 sebagian besar berasal dari menumpuk posisi beli indeks di tahun saham bagus, BUKAN edge. Data Exness (tick asli, 7 mayor) cocok dgn HistData (beda median 0,2-0,6 bp);
 SUS 2023: -21,1R HistData vs -22,2R Exness -> rugi 2023 NYATA. M4 di Exness: 6/7 (2023 -2,4; 2025 -2,4), sama dgn HistData.
## M9 (sebelum hasil): metode PERSIS XAU-T8 (disetujui & dipakai pemilik): jeda + kunci-laba-tahun-berjalan + monitor, setelan dipilih walk-forward, rata-rata 5 konfigurasi teratas.
 Basis (8): keluaran WF M4 {DD 12, 15} x {ambang 0; 0,3} x {tanpa / dengan batas tumpukan M8}; x jeda {0; 8} x KUNCI (daftar XAU apa adanya).
 Pilih tiap 1 Jan dari 8 tahun terakhir (normal + stres), 5 teratas, DD target 16, risiko nyata <= 0,75%/trade. Setelan dipilih dari HistData lalu DITERAPKAN SAMA di Exness.
 Dataran = 24 aturan XAU: lihat balik {8;10} x teratas {1;3;5;10} x DD {14;16;18}. LOLOS = utama 7/7 normal di kedua sumber (2015-26 dan 2019-26) DAN >= 60% aturan lolos di kedua sumber.
 Bila gagal: SELESAI. Tidak ada M10 pada data sejarah ini; varian berikutnya yang "lolos" = kebetulan karena jumlah percobaan.
KOREKSI: uji "Exness" untuk M4/M8 di atas keliru: variabel EXT tertimpa, sehingga harga masih HistData dan hanya spread yang Exness. Diulang dengan harga Exness (hasil di bawah); M9 baru dijalankan sesudahnya.
HASIL M9: 0/24 aturan lolos (T1 & T5 gagal di semua; 2023 -5,5 s.d. -8,9) -> FX SELESAI di data sejarah ini. Terbaik tetap M4: 6/7 di HistData dan di harga+spread asli Exness, gagal hanya T1.
DAMPAK KE XAU: sumber kedua XAU-T8 (HistData) juga cacat Feb-Jul 2023. Setelah diperbaiki dgn tick Exness XAUUSDc: Dukascopy 7/7 (+12,7%/thn, DD 11,3, runtun 9), HistData 6/7 (T7 runtun 12; +11,5%, DD 11,1). Klaim "lolos di dua sumber" DICABUT.
