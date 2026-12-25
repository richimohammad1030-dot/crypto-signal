# PRA-DAFTAR R17 · Kejutan kurs tengah yuan → AUD, NZD — ditulis & di-push 25 Des 2026 (sesi 19:23) SEBELUM angka R17 apa pun (dan sebelum angka R16 keluar)

**Bukan ulangan**: kurs tengah yuan belum pernah dipakai di proyek (dicek lewat grep).
**Alasan ekonomi**: bank sentral Tiongkok menetapkan kurs tengah USD/CNY tiap hari kerja 09:15 Beijing (01:15 UTC). Kurs yang lebih lemah dari yang disiratkan gerak dolar semalam = sinyal pelonggaran/pelemahan ekonomi Tiongkok → buruk untuk pengekspor ke Tiongkok (AUD, NZD). Bukti kuat hanya dari Agustus 2015 (devaluasi 11 Agu 2015 dan Januari 2016).
Dugaan jujur sebelum uji: angka terbit untuk semua orang di detik yang sama, dan sebelum 2015 kurs tengah hampir tidak membawa berita. Peluang lolos kecil.

## Data
- chinamoney.com.cn CcprHisNew, USD/CNY harian 2006-2016. Rencana bila sumber menolak sebelum lengkap: tulis "data tidak cukup"; tidak pindah masa.
- Juli 2008-Juni 2010 yuan dipatok, jadi kejutan ±nol: ada batas kejutan minimal 5 bp. Tahun tanpa trade tetap dihitung sebagai tahun TIDAK untung.
- **Kejutan** e = ln(fix hari ini / fix sebelumnya) − beta x D; D = return indeks USD (rata-rata USDJPY, −EURUSD, −GBPUSD, −AUDUSD) dari 01:15 UTC hari fix sebelumnya sampai 01:15 UTC hari ini (tutup candle M5 yang selesai sebelum 01:15). Beta & sd e dari 60 fix sebelumnya, tidak termasuk hari ini. z = e / sd. e positif = yuan lebih lemah dari dugaan.
- Pasangan selalu ketiganya, bobot sama, satu trade gabungan: AUDUSD, NZDUSD, AUDJPY. e positif → JUAL; negatif → BELI. Masuk open candle 01:20 UTC. SL 0,5 ATR (atr0). Tanpa target. Biaya alat.spread.

- Tambahan sebelum angka: AUDJPY 2012 bolong di sumber, jadi trade gabungan sah bila minimal 2 dari 3 pasangan ada harganya (2012 = AUDUSD + NZDUSD).
- Data fix 2006-2016 sudah lengkap: ±243 hari/tahun.

## 8 varian (tidak ada yang lain)
| Huruf | Utama | Tetangga 1 | Tetangga 2 | Tetangga 3 |
|---|---|---|---|---|
| **A KEJUTAN HARI INI** (\|e\| ≥ 5 bp) | \|z\| ≥ 1, keluar 08:00 UTC | \|z\| ≥ 1,5 | \|z\| ≥ 0,5 | keluar 24 jam |
| **B KEJUTAN 5 HARI** (jumlah e 5 fix terakhir / (sd x √5); jumlah ≥ 10 bp): bank sentral melepas perubahan sedikit demi sedikit, jadi arah berlanjut | \|z\| ≥ 1, keluar 24 jam | \|z\| ≥ 1,5 | \|z\| ≥ 0,5 | keluar 08:00 UTC |

## Gerbang (AGENDA.md)
- Sharpe PILIH (2006-2016) tertinggi dari 8. Lolos bila Sharpe ≥ 0,7, PF ≥ 1,15, ≥ 7 dari 11 tahun untung (tahun kosong = tidak untung), ≥ 40 trade/tahun dibagi 11 tahun, rata-rata R stres > 0, ketiga tetangga sehuruf rata-rata R > 0.
- Lolos → UJI dibuka satu kali untuk varian itu saja (data fix 2017-2026 baru diambil saat itu). Gagal → UJI tersegel. Tidak membalik arah, memilih pasangan, memilih masa (mis. hanya sejak 2015), atau menambah saringan sesudah melihat hasil.

---
# HASIL R17 (PILIH 2006-2016): GAGAL, 8 varian. UJI tidak dibuka.
| Huruf | Sharpe utama · tetangga 1 · 2 · 3 | PF utama | thn untung (utama) | trade/thn |
|---|---|---|---|---|
| A kejutan hari ini | −0,68 · −0,65 (z1,5) · −0,80 (z0,5) · −0,32 (24 jam) | 0,78 | 2/11 | 46 |
| B kejutan 5 hari | **+0,06** · −0,18 (z1,5) · −0,02 (z0,5) · −0,24 (08:00) | 1,02 | 5/11 | 66 |

- Data lengkap: 238-248 fix per tahun, jeda terpanjang 10 hari (libur Tiongkok).
- A rugi juga sebelum biaya (−0,02R): begitu angka terbit, AUD dan NZD tidak melanjutkan arah yang diduga. Arah tidak dibalik (balik pun hanya ±0,02R sebelum biaya, lebih kecil dari biaya 0,034R).
- B utama +0,040R sebelum biaya, habis oleh biaya 0,034R.
