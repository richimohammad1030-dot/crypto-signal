# PRA-DAFTAR R11 · Jadwal bank sentral (Fed, ECB, BoE) — ditulis & di-push SEBELUM angka apa pun dijalankan (24 Des 2026, sesi 13:23 WIB, sesudah R10 gagal di PILIH)

**Alasan ekonomi**: (A) sebelum keputusan, pemegang mata uang itu menanggung risiko kejutan dan minta dibayar; setelah lindung nilai dilepas arus berbalik [Mueller dkk 2017; Lucca & Moench 2015]. (B) kejutan keputusan diserap bertahap karena dana besar bergerak lambat. (D) perubahan yield di hari keputusan menuntun harga beberapa hari/minggu [Neuhierl & Weber, "monetary momentum"].
**Belum pernah diuji di FX proyek ini** (FOMC hanya diuji di XAU, US500/USTEC).

## Data & jadwal (diketahui jauh hari)
- Fed: rapat terjadwal dari fomc_YYYY.htm (judul "Meeting", bukan "Conference Call"), hari terakhir rapat. ECB: tanggal konferensi pers (halaman ECB per tahun). BoE: tanggal rapat di mpcvoting.xlsx. Rapat darurat (mis. 8 Okt 2008) dibuang.
- Jam lokal memakai zona waktu asli (ikut DST). Batas aman sebelum pengumuman: Fed 12:15 New York (2011-12 ada yang jam 12:30), ECB 13:30 Frankfurt, BoE 11:45 London. Jam reaksi selesai: Fed 16:00 New York, ECB 16:00 Frankfurt, BoE 14:00 London.
- Pasangan: Fed EURUSD GBPUSD AUDUSD USDJPY; ECB EURUSD EURGBP EURJPY EURAUD; BoE GBPUSD EURGBP GBPJPY GBPAUD. Semua pasangan ditradingkan sekaligus (1 keputusan = 4 trade yang bergerak bersama; risiko dibagi 4, jadi R dilaporkan per keputusan = rata-rata 4 pasangan).

## 11 varian (tidak ada yang lain)
- **A SEBELUM**: jual mata uang bank itu L jam sebelum batas aman, keluar di batas aman. SL 1 ATR. Utama L24; tetangga L12, L48 (akhir pekan dilompati: mundur ke hari kerja).
- **B IKUT REAKSI**: reaksi = rata-rata gerak mata uang itu (satuan ATR, 4 pasangan) dari batas aman s.d. jam reaksi selesai; |reaksi| >= b -> ikut arahnya, masuk di jam reaksi selesai, keluar H jam kemudian (akhir pekan dilompati). SL 1 ATR. Utama b0,25 H24; tetangga b0,25 H8, b0,25 H72, b0,50 H24.
- **D IKUT YIELD**: perubahan yield 2 tahun mata uang itu di hari keputusan; |perubahan| >= q x simpangan baku harian 250 hari -> naik = beli mata uang itu, masuk hari kerja berikutnya 07:00 UTC, keluar setelah H hari kerja. SL 2 ATR. Utama q0,5 H10; tetangga H5, H20, q1,0 H10.

## Gerbang (AGENDA.md, keluarga jadwal bank sentral)
- Dari 11 varian diambil Sharpe PILIH (2006-2016) tertinggi, dihitung dari ketiga bank digabung. Lolos bila: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 15 **keputusan** per tahun, rata-rata R stres > 0, semua tetangga langsungnya rata-rata R > 0.
- Lolos -> UJI 2017-2026 dibuka satu kali untuk varian itu saja. Gagal -> UJI tetap tersegel. Tidak ada pemilihan bank atau pasangan setelah melihat hasil.

---
# HASIL R11 (PILIH 2006-2016): GAGAL GERBANG (jumlah keputusan). UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | thn untung | keputusan/thn |
|---|---|---|---|---|
| A24 / A12 / A48 | −0,33 / −0,24 / +0,07 | 0,86 / 0,90 / 1,03 | 5 / 5 / 6 | 31 |
| **B 0,25/24 jam** | **+1,00 (+0,94)** | **2,04** | **9/11** | **14,5 (syarat 15)** |
| B 0,25/8 jam | +0,58 | 1,54 | 7/11 | 14,5 |
| B 0,25/72 jam | +0,38 | 1,30 | 9/11 | 14,5 |
| B 0,50/24 jam (Sharpe tertinggi) | +1,10 (+1,07) | 2,95 | 8/11 | 7,5 |
| D 0,5/10 · 0,5/5 · 0,5/20 · 1,0/10 | +0,33 · +0,42 · +0,54 · +0,21 | 1,20 · 1,26 · 1,36 · 1,18 | 6 · 7 · 9 · 7 | 19 · 19 · 19 · 10 |

Semua angka memakai tanggal BoE yang sudah dibetulkan.
- Putusan: pra-daftar mengambil Sharpe tertinggi (B 0,50/24): 7,5 keputusan/tahun -> gagal. Varian utama B 0,25/24 pun 160 keputusan/11 tahun = 14,5 -> gagal. Syarat tidak dilonggarkan.
- Perbaikan tanggal sesudah putaran pertama: BoE yang tercatat Rabu -> Kamis (hari pengumuman), 10 Mei 2010 ditambahkan. B 0,25/24 sebelum/sesudah: +1,01/+1,00, jumlah tetap 160. Dua varian teratas dan putusan tidak berubah.
- Info B 0,25/24 (bukan dasar memilih): untung di ketiga bank (Fed +0,09R, ECB +0,23R, BoE +0,09R), t 3,6, tanpa 5 trade terbaik +16,8R dari +24,4R, telat masuk 15 menit tetap +0,91.
- Kejujuran ukuran: ±2,2R setahun. Pada risiko 0,75% itu ±1,7%/tahun: pelengkap kecil, bukan mesin yang bisa memenuhi T5/T8 sendirian.
