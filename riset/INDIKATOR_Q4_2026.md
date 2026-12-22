# Indikator keberhasilan Q4 2026 · dikunci 22 Des 2026 20:26 WIB (disetujui pemilik) · dinilai 31 Des 2026
Bukan pengganti target awal: "keempat bot lolos T1-T9" tetap dilaporkan apa adanya (saat dikunci: 1 dari 4). Q4 berhasil bila 6/6 terpenuhi. Tidak boleh diubah.
1. Minimal satu bot LIVE lolos 9/9.
2. Skor versi terbaik keempat bot >= 31/36 setelah koreksi data.
3. Drawdown trade tutup tiap bot live di Q4 (1 Okt - 31 Des, R x risiko per trade) < 20%.
4. Semua selisih trade live vs backtest di keempat bot sudah dijelaskan sebabnya, dengan bukti.
5. Versi uji XAU-T8, FX M4, Swing K4 jalan tiap malam, setelan beku, syarat lulus tertulis.
6. 25 Des 2026: tidak ada sinyal XAU & FX, pesan MARKET LIBUR terkirim.
Profit sengaja bukan indikator (sisa 9 hari = keberuntungan).

# Syarat lulus uji maju XAU-T8 · dikunci sebelum trade pertama (uji maju sejak 23 Des 2026 00:00 WIB)
Semua wajib: >= 6 minggu DAN >= 30 trade tutup; total R bersih > 0; PF > 1,1; rugi beruntun <= 10; total R bersih lebih besar dari bot XAU live di periode yang sama
(keduanya dalam % modal pada risiko masing-masing). Setelan kandidat_xau_t8.json beku; penilaian tidak dimajukan. Gagal salah satu = tidak naik ke live.

# Catatan kemajuan
## No. 4 · TERCAPAI 22 Des 2026 (bukti)
| Bot | Yang dicek | Hasil |
|---|---|---|
| FX | 12 trade live sejak 20 Nov, mesin + candle yang dilihat bot | 12/12 trade sama. 7 "BEDA" di laporan malam = alarm palsu (alat cek tidak memakai cache bot, unduhan Des bolong). R NZDUSD 27 Nov beda: bug SL-ke-entry, diperbaiki 22 Des |
| Swing | 813 langkah (22 Okt-22 Des), 61 trade tutup, dari state live ke state live | 812 sama. 1 beda: 12 Des 15:00 PUMP, permintaan funding gagal dianggap "tidak positif" → order dibatalkan. 7 "tanpa pasangan" di laporan malam = jalur slot replay 2019, bukan bug |
| XAU | 465 langkah (Okt-22 Des), 51 trade, kode bot sesuai tanggalnya | 463 sama; harga 51/51 trade cocok pasar. 2 Nov: data Jumat bolong → sinyal BUY, mesin SELL (penyebab paling mungkin; live +0,89R). 18 Des: harga cadangan 0,11 USD di bawah low Exness → SL tercatat 2 jam lebih awal, hasil akhir sama −1R |
| Intraday | 26 trade live sejak 30 Okt | beda 0; hanya-replay 1 (ATOM 26 Nov, bug jendela funding, diperbaiki 29 Nov) |
Alat: riset/crypto/kesetaraan_langkah.py (tiap malam), riset/xau/kesetaraan_langkah.py (manual), riset/fx/harian_fx.py (diperbaiki).
DIPERBAIKI 22 Des malam (pemilik: oke): Swing mempertahankan order SELL lama bila data funding gagal diambil, maks 6 cek (24 jam). Intraday tidak diubah: funding gagal = sinyal short dilewati.
## No. 5 · TERCAPAI 22 Des: syarat XAU-T8 dikunci (di atas); FX M4 & Swing K4 sudah tertulis. Harus tetap jalan s.d. 31 Des.
## No. 6 · kode MARKET LIBUR baru benar-benar masuk main 22 Des ±20:40 WIB (commit 19:08 ternyata hanya memuat dokumentasi). Dinilai 25 Des.
