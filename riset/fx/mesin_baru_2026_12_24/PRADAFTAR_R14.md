# PRA-DAFTAR R14 · Indeks saham AS di akun Cent, efek jam bursa — ditulis & di-push 25 Des 2026 (sesi 13:23) SEBELUM angka R14 apa pun

Hanya sebagai pelengkap TRIO (agenda R14). Instrumen: SPXUSD (US500) dan NSXUSD (USTEC), selalu keduanya.
**Yang TIDAK diulang** (sudah diuji push 22 Des): noise-area, dip RSI2/5 hari, posisi malam, IBS, 30 menit terakhir, pra-FOMC, siklus FOMC, awal bulan, pra-libur, Selasa balik, minggu opsi. ORB dulu hanya diuji di FX, belum di indeks. XAG & WTI tidak diuji di sini.
**Alasan ekonomi**
- A: pesanan yang menumpuk semalam dieksekusi bertahap sesudah bursa buka, jadi arah candle pertama berlanjut [Zarattini & Aziz 2023, "Can Day Trading Really Be Profitable?", QQQ 2016-23; arti jujur: UJI kita sudah dilihat penulisnya].
- B: pembeli ritel berebut di harga buka sehingga harga buka terlalu jauh, lalu balik di jam pertama [Berkman, Koch, Tuttle & Zhang 2012; Lou, Polk & Skouras 2019].
- C: selisih teknologi vs pasar luas yang melebar tanpa berita adalah tekanan pesanan sementara dan menutup lagi hari itu. Netral pasar, jadi mestinya tidak bergerak bersama TRIO.

## Data & biaya
- M5 HistData bid UTC; jam bursa dihitung dari zona America/New_York. Mulai ±Nov 2010 -> PILIH efektif 2011-2016 = 6 tahun.
- Hari dipakai bila ada candle 09:30 dan 15:55 NY dan >= 70 dari 78 candle sesi (setengah hari & libur terbuang).
- Biaya alat.spread dalam poin sekarang (US500 0,44; USTEC 1,23), dikenakan utuh ke harga 2011-16 = 2-5,5 bp. Ini sejalan dengan spread 2019-24 yang tercatat (3-5 bp), jadi tidak dikecilkan.

## 12 varian (tidak ada yang lain). Satu trade per hari per instrumen (C: satu per hari)
- **A CANDLE PEMBUKA**: arah = tanda(tutup − buka) rentang pembuka; masuk open M5 berikutnya; SL = ujung lawan rentang; dilewati bila jarak SL < 3x biaya; tanpa target; keluar 15:55 NY. Utama rentang 5 menit; tetangga 15 menit, 30 menit, rentang 5 menit keluar 12:00.
- **B BALIK GAP**: gap = harga 09:30 − harga 15:55 NY hari bursa sebelumnya; |gap| >= 0,30 ATR harian (atr0) -> lawan arah, masuk 09:35, SL 0,5 ATR, keluar 11:30. Tetangga: ambang 0,50; keluar 15:55; masuk 10:00.
- **C SELISIH USTEC-US500**: tiap 30 menit 10:30-14:30 NY, dev = ret USTEC sejak 09:30 − beta x ret US500 (beta dari return sesi 60 hari bursa sebelumnya); z = dev / sd dev di jam yang sama 60 hari sebelumnya. Titik pertama dengan |z| >= 1,5 -> lawan dev (USTEC 1 unit, US500 beta unit), masuk open candle itu, keluar 15:55, atau di open M5 sesudah rugi pada tutup M5 >= 1R. R = sd dev sesi penuh 60 hari. Biaya dua kaki. Tetangga: z 1,0; z 2,0; keluar sesudah 2 jam.

## Gerbang (sama dengan R13)
- Sharpe PILIH tertinggi dari 12. Lolos bila Sharpe >= 0,7, PF >= 1,15, >= 5 dari 6 tahun untung, >= 40 trade/tahun, rata-rata R stres (1,5x biaya) > 0, ketiga tetangga dalam huruf yang sama rata-rata R > 0.
- Lolos -> UJI dibuka satu kali untuk varian itu saja (syarat AGENDA.md no. 3). Gagal -> UJI tersegel. Tidak membalik arah, memilih instrumen, atau menambah saringan sesudah melihat hasil.

---
# HASIL R14 (PILIH Nov 2010-2016): GAGAL, 12 varian. UJI tidak dibuka.
| Keluarga | Sharpe utama · tetangga 1 · 2 · 3 | PF utama | thn untung (utama) | trade/thn |
|---|---|---|---|---|
| A candle pembuka | **−0,09** · −1,23 (15 mnt) · −1,10 (30 mnt) · −0,25 (s.d. 12:00) | 0,98 | 4/7 | 348 |
| B balik gap | −0,54 · −0,46 (0,50) · −0,65 (s.d. 15:55) · −0,98 (masuk 10:00) | 0,88 | 3/7 | 193 |
| C selisih USTEC-US500 | −3,15 · −4,61 (z1) · −1,64 (z2) · −3,94 (2 jam) | 0,36 | 0/6 | 66 |

- Semua 12 varian minus. Terbaik A 5 menit: −0,09, stres −0,68.
- A 5 menit sebelum biaya +0,18R per trade, tetapi biaya 0,19R menghabiskannya. Rentang 15 & 30 menit sebelum biaya cuma +0,01R, jadi efeknya hanya ada di satu setelan. Biaya tidak dikecilkan sesudah melihat hasil (dilarang pra-daftar). Spread asli 2011-16 di akun ini tidak diketahui.
- C rugi walau tanpa biaya (−0,07R): selisih teknologi vs pasar luas cenderung berlanjut hari itu. Arah tidak dibalik.
