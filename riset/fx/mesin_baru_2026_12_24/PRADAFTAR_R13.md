# PRA-DAFTAR R13 · Aset lain menuntun FX dalam hari — ditulis & di-push 25 Des 2026 (sesi 13:23) SEBELUM angka apa pun

**Bukan ulangan**: R10 memakai yield harian; R9 memakai WTI/VIX harian sebagai fitur mesin belajar; F025 (yield intraday) tidak pernah diuji karena data tidak ada. Lead-lag M5 indeks/minyak -> FX belum pernah diuji di proyek.
**Alasan ekonomi**: selera risiko dunia dan harga minyak pertama kali dihargai di pasar indeks dan minyak AS; JPY/AUD dan CAD ikut karena lindung nilai, pelepasan carry, dan pendapatan ekspor. Informasi menyebar bertahap antarpasar [Hong, Torous & Valkanov 2007 "Do industries lead stock markets?"; Ferraro, Rogoff & Rossi 2015 minyak -> CAD harian]. Untung hanya mungkin saat FX **belum** menyusul, jadi sinyal memakai sisa gerak, bukan gerak pemimpin saja.
Dugaan jujur sebelum uji: pasar FX sangat cepat, jadi sisa gerak kemungkinan habis dalam menit. Peluang lolos kecil.

## Data
- M5 HistData bid UTC: SPXUSD, WTIUSD (mulai ±Nov 2010), FX. Beta butuh 60 hari -> trade PILIH efektif Feb 2011-Des 2016 = **6 tahun, bukan 11**.
- **Cek data wajib sebelum uji** (tidak menghitung untung): per tahun, geseran waktu (-120..+120 menit) dengan |korelasi| return M5 pemimpin vs FX terbesar harus 0. Kalau bukan 0, zona waktu salah = lead-lag palsu; tahun itu diperbaiki dengan geseran jam bulat bila jelas, atau dibuang. Dicatat di hasil.

## Aturan umum (A, B, C)
- Titik keputusan T: tiap 30 menit, 07:00-19:00 UTC, Senin-Jumat. Semua harga = tutup candle M5 terakhir yang selesai sebelum T; masuk di open M5 pada T.
- p = return log pemimpin W menit terakhir; f = return log FX di jendela sama. Bila candle pemimpin terakhir atau candle awal jendela lebih tua dari 15 menit -> tidak ada sinyal.
- Dari 60 hari kerja **sebelum** hari ini (semua titik T): sd p, beta = kov(f,p)/var(p), korelasi.
- Sinyal bila |p| >= z x sd, |korelasi| >= 0,30 dengan **tanda ekonomi yang benar**, dan FX belum menyusul: f searah harapan < 0,5 x |beta x p|.
- Arah = harapan (tanda ekonomi x tanda p). SL 0,5 ATR harian (atr0), tanpa target, keluar T+H jam. Satu posisi per pasangan; sinyal baru diabaikan selama terbuka. Biaya alat.spread.
- **A INDEKS -> JPY/AUD**: SPXUSD -> AUDJPY (+), USDJPY (+), AUDUSD (+).
- **B MINYAK -> CAD**: WTIUSD -> USDCAD (−), CADJPY (+).
- **C PERAK -> AUD/NZD**: XAGUSD -> AUDUSD (+), NZDUSD (+). Logam menuntun mata uang pengekspor komoditas [Chen & Rogoff 2003]. Aturan sama dengan A & B.

## 12 varian (tidak ada yang lain)
| Huruf | Utama | Tetangga 1 | Tetangga 2 | Tetangga 3 |
|---|---|---|---|---|
| A | W60 z2,0 H4 | W120 | z2,5 | H2 |
| B | W60 z2,0 H4 | W120 | z2,5 | H2 |
| C | W60 z2,0 H4 | W120 | z2,5 | H2 |

## Gerbang (AGENDA.md, disesuaikan ke data 6 tahun secara LEBIH KETAT)
- Diambil Sharpe PILIH tertinggi (dihitung sejak trade pertama). Lolos bila Sharpe >= 0,7, PF >= 1,15, **>= 83% tahun untung** (A & B: 5 dari 6; 7/11 hanya 64%), >= 40 trade/tahun, rata-rata R stres > 0, dan semua varian lain di huruf yang sama rata-rata R > 0.
- Lolos -> UJI dibuka satu kali untuk varian itu. Gagal -> UJI tersegel. Tidak membalik arah, memilih pasangan, atau menambah saringan sesudah melihat hasil.

**Amandemen 25 Des, sebelum angka apa pun dihitung**: C semula "sore New York -> Tokyo" (SPX 14:00-16:00 NY -> yen/AUD 00:00-06:00 UTC). Ternyata sangat mirip N5 RISIKO MENULAR (push 22 Des, gagal), jadi diganti perak -> AUD/NZD, yang memang disebut di antrean AGENDA.md. G2 PERAK LEAD (22 Des) menuju emas, bukan FX.

---
# HASIL R13 (PILIH s.d. 2016): GAGAL, 12 varian. UJI tidak dibuka.
| Keluarga | Sharpe utama · W120 · z2,5 · H2 | PF utama | thn untung (utama) | trade/thn |
|---|---|---|---|---|
| A indeks -> JPY/AUD | −0,29 · −0,11 · −0,16 · −0,61 | 0,93 | 3/6 | 151 |
| B minyak -> CAD | −0,97 · −0,72 · −0,70 · −1,59 | 0,74 | 1/7 | 95 |
| C perak -> AUD/NZD | −0,30 · **+0,03** · −0,30 · −0,21 | 0,92 | 3/8 | 120 |

- Terbaik C W120: +0,03, PF 1,01, 3/8 tahun; stres −0,19. Sebelum biaya A & C hanya ±+0,01-0,03R per trade (biaya 0,03R); B rugi walau tanpa biaya (−0,02R). Artinya FX yang "belum menyusul" memang tidak akan menyusul.
- Cek zona waktu (wajib): geseran 0 menit di semua tahun PILIH yang korelasinya terbaca; minyak-CAD 2014 terlalu lemah (0,05-0,07) untuk dibaca, geseran terbesar tetap 0 kecuali potongan 2 minggu Maret.
- **Cacat data ditemukan**: AUDJPY HistData 2012 hanya berisi 7-22 Okt (bolong di sumber). Tahun itu A berjalan tanpa AUDJPY; tidak ditambal. Berlaku juga untuk R1-R12 (satu dari 25-28 pasangan, satu tahun): tidak mungkin mengubah putusan gagal. WTIUSD sejak Des 2023 candle-nya jarang (hanya penting bila UJI dibuka).
