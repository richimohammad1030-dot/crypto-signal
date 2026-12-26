# PRA-DAFTAR R20 · IKUT sisa gerak tanpa sebab umum, di pasangan yang BELUM dilihat — ditulis & di-push 26 Des 2026 (sesi 13:23), untuk dijalankan sesi 19:23

**Asal gagasan (jujur)**: R19 melawan sisa gerak AUDNZD, AUDCAD, NZDCAD dan rugi di 8 dari 8 varian (Sharpe −0,40 s.d. −1,35). Membalik arah di data yang sama DILARANG, karena arahnya sudah terlihat. Cara sah: uji arah "ikut" hanya di pasangan yang tidak memuat AUD, NZD, atau CAD (pola yang sama dengan R11 → R11B). Angka R20 belum pernah dihitung saat ini ditulis.
**Alasan ekonomi**: berita khusus satu negara diserap bertahap, sedangkan gerak karena faktor umum diserap cepat. Di saham, momentum atas sisa regresi lebih stabil daripada momentum mentah [Blitz, Huij & Martens 2011]. Momentum MENTAH di FX sudah gagal di proyek (R3, R5, F4); yang diuji hanya sisa-nya.

## Aturan = R19 huruf A dengan arah IKUT; tidak ada setelan baru
- 10 pasangan: EURUSD GBPUSD USDJPY USDCHF EURJPY GBPJPY CHFJPY EURGBP EURCHF GBPCHF (semua ada di akun Cent). Tidak memilih pasangan sesudah melihat hasil.
- 5 sebab umum harian: WTI (persen), VIX (log), yield 2 tahun AS (us_DGS2), yield 2 tahun Jerman (de_2y; pengganti Kanada karena CAD tidak ditradingkan), gerak rata-rata EUR, GBP, CHF, JPY lawan USD.
- Regresi 120 hari yang berakhir di D−N; z = jumlah sisa N hari / (simpangan baku × akar N), sama dengan r19.py. z >= ambang -> BELI pasangan, z <= −ambang -> JUAL. Masuk 07:00 UTC hari kerja berikutnya, keluar 07:00 UTC sesudah H hari kerja, SL 2 ATR harian, tanpa target, satu posisi per pasangan.
- **4 varian**: utama N10, ambang 1,0, H5; tetangga H10, N20, ambang 1,5.

## Gerbang (PILIH 2006-2016)
- **Varian utama** yang dinilai (bukan yang terbaik, karena arahnya lahir dari hasil R19): Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, rata-rata R stres > 0, dan ketiga tetangga rata-rata R > 0.
- Lolos -> UJI dibuka satu kali, varian utama saja, di 10 pasangan itu + AUDNZD + AUDCAD (12 pasangan akun Cent; daftar ini ditetapkan sekarang). Gagal -> arah "ikut sisa" DITUTUP, juga untuk AUDNZD/AUDCAD, dan UJI tersegel.

---
# HASIL R20 (PILIH 2006-2016, sesi 19:23): GAGAL. UJI tidak dibuka. Gagasan "ikut sisa" DITUTUP, juga untuk AUDNZD/AUDCAD.
| Varian | Sharpe (stres) | PF | thn untung | trade/thn |
|---|---|---|---|---|
| **utama** N10, 1,0, H5 | **−0,62** (−0,70) | 0,87 | 4/11 | 233 |
| H10 | −0,32 (−0,37) | 0,91 | 3/11 | 149 |
| N20 | −0,16 (−0,23) | 0,96 | 5/11 | 208 |
| ambang 1,5 | −0,50 (−0,55) | 0,86 | 4/11 | 118 |

- 8 dari 10 pasangan minus (EURUSD +0,050R, EURCHF +0,024R per trade); biaya hanya 0,010R, jadi arahnya yang tidak ada, bukan biayanya.
- Kesan R19 (sisa gerak berlanjut) tidak terulang di pasangan lain. Bila R19 waktu itu dibalik di data yang sama, hasilnya akan menipu. Arah R20 juga tidak dibalik.
