# PRA-DAFTAR R16 · Lelang obligasi pemerintah AS → USD — ditulis & di-push 25 Des 2026 (sesi 19:23) SEBELUM angka R16 apa pun

**Bukan ulangan**: R10 memakai yield harian, R11 jadwal bank sentral, F020 jam fixing. Jadwal & hasil lelang belum pernah dipakai di proyek (dicek lewat grep ide.md dan push 22 Des).
**Alasan ekonomi**: dealer wajib menyerap obligasi baru, jadi menjual/melindungi nilai sebelum lelang: yield naik menjelang lelang lalu turun sesudahnya, dalam hari dan beberapa hari di sekitarnya [Lou, Yan & Zhang 2013 "Anticipated and Repeated Shocks in Liquid Markets", RFS; Fleming & Liu, "Intermediation and Price Discovery in the Treasury Auctions", NY Fed]. USD terhadap mata uang berbunga rendah biasanya searah yield AS, jadi USD diduga naik menjelang lelang lalu turun sesudahnya.
Dugaan jujur sebelum uji: efek di yield hanya 2-3 bp, jadi di kurs mungkin hanya beberapa pip dan bisa habis oleh biaya. Peluang lolos kecil.

## Data
- fiscaldata.treasury.gov auctions_query (dicek hari ini): Note & Bond nominal, tanpa TIPS dan tanpa bunga mengambang; jam tutup dari kolom closing_time_comp; kosong -> 13:00 New York. ±70 tanggal lelang/tahun sejak 2009, ±38 tahun 2006-2008.
- Tanggal & jam diumumkan 1-8 hari sebelumnya; lelang yang diumumkan di hari yang sama dibuang. Bid-to-cover terbit beberapa menit sesudah tutup.
- Pasangan selalu ketiganya, bobot sama, satu trade gabungan per kejadian: USDJPY (+), USDCHF (+), EURUSD (−). Tanda = arah saat "beli USD". Bila lebih dari satu lelang di hari yang sama = satu kejadian (jam tutup terakhir, z rata-rata).
- Kontrol: jendela A dan B yang sama di semua hari kerja TANPA lelang.

## 12 varian (tidak ada yang lain). Jam New York; masuk open M5; SL dalam ATR harian atr0; tanpa target; biaya alat.spread
| Huruf | Utama | Tetangga 1 | Tetangga 2 |
|---|---|---|---|
| **A JELANG**: beli USD, keluar tepat di jam tutup lelang T. SL 0,5 ATR | masuk T−4 jam | masuk T−20 jam (semalam) | utama, hanya tenor ≥ 7 tahun |
| **B SESUDAH**: jual USD masuk T+5 menit. SL 0,5 ATR | keluar 16:55 | keluar T+24 jam | utama, hanya tenor ≥ 7 tahun |
| **C HURUF V**: per gugus lelang (jarak antar tanggal ≤ 3 hari kalender = satu gugus): beli USD dari N hari kerja sebelum lelang terakhir gugus sampai T, lalu jual USD T+5 menit sampai N hari kerja sesudahnya. SL 1,5 ATR. Kaki beli paling cepat 00:00 UTC sehari sesudah pengumuman lelang terakhir itu; bila jadi < 24 jam, dilewati | N = 5 | N = 3 | N = 2 |
| **D HASIL**: z = (bid-to-cover − rata 6 lelang sebelumnya bertenor sama) / sd 12 lelang sebelumnya (minimal 6). Permintaan lemah (z negatif) → yield naik → beli USD; kuat → jual USD. Masuk T+10 menit. SL 0,5 ATR | \|z\| ≥ 0,5, keluar 16:55 | keluar T+24 jam | \|z\| > 0 |

Tenor pembukaan ulang (9 tahun 10 bulan dsb.) dibulatkan ke 10 dan 30 tahun; 6 tahun x bulan → 7. Jam akhir pekan tidak dihitung (r11.geser).

## Gerbang (AGENDA.md)
- Sharpe PILIH (2006-2016) tertinggi dari 12. Lolos bila Sharpe ≥ 0,7, PF ≥ 1,15, ≥ 7 dari 11 tahun untung, ≥ 40 trade/tahun, rata-rata R stres (1,5x biaya) > 0, kedua tetangga sehuruf rata-rata R > 0. Untuk A dan B juga: rata-rata R hari lelang > hari kontrol.
- "≥ 7 tahun" punya ±36 kejadian/tahun, jadi ia hanya tetangga, tidak bisa lolos sendiri.
- Lolos → UJI dibuka satu kali untuk varian itu saja (AGENDA.md no. 3). Gagal → UJI tersegel. Tidak membalik arah, memilih pasangan/tenor, atau menambah saringan sesudah melihat hasil.

---
# HASIL R16 (PILIH 2006-2016): GAGAL, 12 varian. UJI tidak dibuka.
| Huruf | Sharpe utama · tetangga 1 · 2 | PF utama | thn untung (utama) | trade/thn |
|---|---|---|---|---|
| A jelang | −0,26 · −0,95 (20 jam) · −0,16 (≥ 7 thn) | 0,92 | 5/11 | 62 |
| B sesudah | −0,62 · **+0,36** (24 jam) · −0,46 (≥ 7 thn) | 0,80 | 2/11 | 62 |
| C huruf V | −0,12 · −0,00 (N3) · −0,11 (N2) | 0,96 | 5/11 | 46 |
| D hasil lelang | −0,30 · +0,01 (24 jam) · −0,39 (z0) | 0,87 | 3/11 | 38 |

- Terbaik B 24 jam: Sharpe +0,36 (stres +0,24), PF 1,13, 8/11 tahun, +0,043R per trade (kontrol −0,031R). Gagal: Sharpe < 0,70, PF < 1,15, dan tetangga B lain minus.
- Sebelum biaya hampir semua varian −0,03..+0,03R. A jelang memang di atas kontrol (−0,016R vs −0,054R), tetapi tetap minus. Efek lelang di yield tidak sampai menjadi gerak kurs yang bisa diambil.
- Tidak dilanjutkan: "B ditahan lebih lama" atau "B 24 jam saja" = memilih varian sesudah melihat hasil.
