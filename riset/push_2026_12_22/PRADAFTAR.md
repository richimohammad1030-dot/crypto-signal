# PRA-DAFTAR · push riset 22 Des 2026 (sesi pemilik) — ditulis & di-push SEBELUM hasil dilihat

Tujuan: SUMBER EDGE BARU untuk menutup T9 (XAU, crypto) dan T2/T9 (FX). Bukan tambalan. Target & gerbang tidak diubah.
Data baru (belum pernah dipakai di proyek): HistData M1 2010-2026 (XAUUSD, XAGUSD, 7 major, UDXUSD, SPXUSD, WTIUSD; bid, jam EST tetap
= UTC-5), FRED (DGS2, DGS10, DFII10), CBOE (VIX, GVZ), CFTC COT legacy, kalender FOMC (federalreserve.gov).

## Aturan umum
- Jendela trade XAU & FX: masuk >= 07:00 WIB (00:00 UTC), semua tutup 23:00 WIB (16:00 UTC). Senin-Jumat.
- Hasil harian dinyatakan dalam R: r = arah x (keluar - masuk) / (k x ATR) - biaya/(k x ATR). Tanpa urutan candle ambigu:
  bila ada SL, dicek di M5, SL dulu.
- Biaya bolak-balik: XAU $0,40; FX pip spread Exness +0,2 (EUR 1,0 GBP 1,2 JPY 1,2 AUD 1,1 NZD 1,6 CAD 1,8 CHF 1,5).
- Data eksternal hanya yang sudah terbit saat masuk: yield/VIX/GVZ bertanggal <= H-2 kerja (H-1 untuk VIX/GVZ, tutup 21:15 UTC H-1);
  COT (posisi Selasa, terbit Jumat 15:30 ET) dipakai mulai Senin berikutnya.
- PILIH (IS) = 2010-2018. UJI (OOS) = 2019-2026, dibuka SEKALI hanya untuk yang lolos saringan.
- Saringan IS: Sharpe harian bersih (x akar 252) >= 0,70 DAN positif di 2010-14 dan 2015-18. Varian per hipotesis maks 3
  (tertulis); yang dibawa ke uji = varian TENGAH/utama, bukan terbaik, kecuali disebut.
- Lolos uji OOS: Sharpe OOS >= 0,50 dan PF > 1,1; lalu sleeve digabung ke #133c / P3 dengan bobot vol 0,5x (dihitung IS) dan dinilai
  T1-T9 lengkap normal + stres. P_rasio >= 0,90 tetap wajib.

## XAU
G1 NOISE-AREA [lit Zarattini, Aziz & Barbon 2024]: batas = open 00:00 UTC x (1 +/- rata |gerak dari open| jam yang sama 14 hari);
   cek tiap 30 menit 01:00-15:00 UTC; tembus atas BUY / bawah SELL; keluar bila kembali ke dalam batas (cek 30 menit) atau 16:00.
   Lebar 1,0 (utama) / 0,75 / 1,25. k x ATR = 0,5 ATR14 D1.
G2 PERAK LEAD: di 07:00 UTC, z = (ret XAG sejak 00:00 / vol60) - (ret XAU / vol60); |z| > 1,0 (utama; 0,5/1,5) -> XAU searah z s/d 16:00.
G3 REAL-YIELD: tanda -(perubahan 5 hari DFII10), 00:00-16:00 (3/5/10 hari).
G4 VIX-SPIKE: VIX naik > 1 sd (60 hr) kemarin -> BUY XAU 00:00-16:00 (0,5/1/1,5 sd).
G5 COT: tanda perubahan 4 minggu net noncommercial/OI emas -> ikut, Senin-Jumat (1/4/13 mgg).
G6 USD LEAD-LAG: 07:00 UTC, residu emas terhadap keranjang USD (7 pair) sejak 00:00; |z|>1 -> emas kembali (lawan residu) s/d 16:00.
G7 FOMC: BUY 00:00-16:00 di hari FOMC dan H-1 (jadwal), satu varian. (Sedikit trade: hanya info + kontribusi.)

## FX (portofolio 7 major, bobot sama, risiko per pair 1/7)
F1 YIELD-MOM: tanda perubahan 5 hari DGS2 -> USD searah di 7 pair, 00:00-16:00 (3/5/10).
F2 NOISE-AREA per pair, aturan G1 (lebar 1,0; 0,75/1,25).
F3 REVERSAL LINTAS 1 HARI: return kemarin (16:00-16:00 UTC) tiap mata uang vs USD dikurangi rata; beli 2 terlemah, jual 2 terkuat,
   00:00-16:00 (peringkat 1/2/3 kaki).
F4 MOMENTUM LINTAS 20 HARI: beli 2 terkuat jual 2 terlemah (10/20/60 hari).
F5 COT: tanda perubahan 4 mgg net noncommercial/OI per mata uang -> ikut (1/4/13).
F6 VIX: VIX naik > 1 sd kemarin -> jual AUD NZD CAD, beli JPY CHF (0,5/1/1,5).
F7 REVERSAL SESI ASIA: di 07:00 UTC lawan gerak 00:00-07:00 bila |z60|>1, s/d 16:00 (0,5/1/1,5).

## CRYPTO (pelengkap K4, daftar koin PIT; PILIH 2020-2023, UJI 2024-26)
Unit R = 3 x ATR14 D1; biaya 0,10% bolak-balik + slip 0,05%/sisi + funding nyata. Rebalans harian 00:00 UTC, maks 10 posisi.
C1 MOMENTUM LINTAS MINGGUAN [lit Liu, Tsyvinski & Wu 2022]: long 5 teratas / short 5 terbawah return 28 hari, tahan 7 hari (14/28/56).
C2 REVERSAL LINTAS 1 HARI: long 5 terlemah / short 5 terkuat kemarin, tahan 1 hari (1/3/5 kaki... utama 5).
C3 FUNDING LINTAS: short 5 funding 7-hari tertinggi / long 5 terendah, tahan 7 hari (3/7/14).
C4 KOIN MUDA: short koin umur listing 30-365 hari di daftar PIT, long BTC senilai sama, tahan 7 hari (180/365/540).
Saringan: Sharpe IS >= 0,8 dan positif tiap tahun 2021-23. Lolos -> T9 K4+sleeve di aturan 4 Des
   (R/thn OOS PIT >= 0,7 x R/thn 2020-23 daftar bot, PF>1,1) + T1,T3-T8 normal+stres.

## VALIDASI (bukan pencarian; hasil dilaporkan apa adanya walau memburuk)
V1 mesin juara FX di M5 HistData 7 pair 2015-2026 -> hitung ulang P3 (T1-T9).
V2 #133c XAU: kandungan bias candle H1 vs M5 HistData.
V3 T9 dengan definisi harfiah MILESTONE_2026 ("hasil OOS tidak jauh di bawah backtest") dihitung berdampingan sebagai INFO;
   gerbang yang dipakai tetap P_rasio >= 0,90. Perubahan definisi = hak pemilik.

---
# PUTARAN 2 (ditulis setelah saringan putaran 1; kontaminasi tingkat-2, HANYA pada data IS — OOS belum dibuka untuk apa pun)
Catatan putaran 1: 14 hipotesis XAU/FX dan 4 crypto, varian utama SEMUA gagal saringan. C1 varian 14 hari lolos tetapi varian utama (28) gagal
-> menurut aturan C1 GAGAL. Zona waktu HistData ternyata bukan EST tetap (s.d. 2018 DST AS, 2019+ DST Eropa) -> dikoreksi sebelum uji.
C1E MOMENTUM LINTAS ENSEMBEL: rata-rata 4 buku (7/14/21/28 hari), bobot sama, TANPA memilih; aturan lain = C1.
C5 MAX/LOTRE [lit Bali, Cakici & Whitelaw 2011]: short 5 koin dengan return harian maksimum 28 hari tertinggi, long 5 terendah, tahan 7 hari.
Saringan sama (Sharpe IS >= 0,8, positif 2021-23). Yang lolos dibuka OOS SEKALI, lalu digabung ke K4 bobot 0,5 dan dinilai T1-T9.
