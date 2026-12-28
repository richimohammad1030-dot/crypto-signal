# PRA-DAFTAR R29 · Gabungan delapan sinyal lambat, dieksekusi sebagai trade harian 07:00–23:00 WIB — ditulis & di-push 28 Des 2026 (chat project) SEBELUM angka apa pun
**Alasan**: delapan keluarga makro/arus dana masing-masing terlalu lemah untuk lolos sendiri. Bila kesalahannya tidak saling berhubungan, rata-rata arah mereka lebih kuat daripada satu keluarga [prinsip kombinasi ramalan, Bates & Granger 1969]. Belum pernah diuji di proyek (yang pernah: ansambel lapisan pada mesin breakout yang sama, F020-F027).
**Beda penting**: posisi TIDAK menginap. Aturan pemilik: bot FX tutup semua 23:00 WIB. Keluarga aslinya menahan 1-13 minggu; di sini arahnya hanya dipakai memilih pasangan yang ditradingkan hari itu.

## Tanpa memilih pemenang
Semua keluarga berarah mingguan/harian ikut, termasuk yang rugi, masing-masing SATU varian utama menurut pra-daftarnya sendiri: R10 `A10/5`, R12 `A utama`, R17 `B utama`, R18 `A utama`, R21 `A utama`, R22 `A 12bln`, R25 `A 13mgg`, R26 `A tingkat`. Bobot sama. Tidak ada keluarga yang dibuang sesudah melihat hasil.

## Aturan
- Tiap hari kerja 00:00 UTC (07:00 WIB): dari tiap keluarga ambil posisi yang sudah terbuka (t0 <= saat itu < t1). Skor mata uang keluarga = jumlah arah (+1 dibeli, -1 dijual) / jumlah posisinya. Skor akhir = jumlah delapan keluarga.
- Urutkan 8 mata uang. Trade: peringkat 1 lawan 8 dan 2 lawan 7. Nilai seri -> urutan abjad. Selisih skor <= 0 -> tidak trade.
- Masuk open M5 00:00 UTC, SL 1 ATR harian (atr0), tanpa target, keluar 16:00 UTC (23:00 WIB). Biaya alat.spread.

## 4 varian (tidak ada yang lain)
V1 utama · V2 sama, tahan 24 jam (mengukur harga aturan tutup 23:00; tidak bisa dipasang) · V3 empat pasangan (1-8, 2-7, 1-7, 2-8) · V4 hanya bila selisih skor >= 1,0

## Gerbang (AGENDA.md)
PILIH 2006-2016, dinilai pada V1: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, untung pada stres biaya, V3 dan V4 rata-rata R > 0. Lolos -> UJI dibuka satu kali (pembukaan #2). Catatan: R22 sudah pernah dibuka di UJI (+0,28), jadi UJI R29 tidak sepenuhnya bersih. Gagal -> UJI tersegel. Arah tidak dibalik.

---
# HASIL R29 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | R sebelum biaya |
|---|---|---|---|---|
| V1 utama | -0,07 (-0,46) | 0,99 | 4/11 | +0,018 |
| V2 tahan 24 jam | -0,41 (-0,77) | 0,96 | 4/11 | +0,009 |
| V3 empat pasangan | -0,08 (-0,48) | 0,99 | 4/11 | +0,018 |
| V4 selisih >= 1 | -0,28 (-0,62) | 0,97 | 4/11 | +0,011 |

- Kelebihan sebelum biaya (+0,018R) habis oleh biaya (0,020R). Paruh pertama +0,36, paruh kedua -0,47.
- Menahan sampai besok tidak menolong, jadi aturan tutup 23:00 bukan penyebabnya.
- Arti: arah makro lambat tidak berguna untuk trade harian, juga bila digabung. Keluarga makro mingguan berikutnya (R23, R27, R28) turun prioritas; dahulukan sumber data yang belum pernah dipakai.
