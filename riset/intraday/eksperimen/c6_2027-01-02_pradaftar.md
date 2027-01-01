# Pra-daftar 01-C6 · 2 Jan 2027 (ditulis SEBELUM angka dilihat)

Sumber angka rencana "PF 1,33 → 1,42" tidak ditemukan di repo (clone dangkal, tidak ada skrip/log yang menghasilkannya).
Maka aturan ditafsirkan ulang di sini dan diuji apa adanya, tanpa mencari parameter.

Dasar: juara v3 `backtest_intraday.run` (daftar koin bot = signal_bot.COINS, CAP 3, PEND 3). Versi live (I-51 + SZ1.5) tidak dimodelkan di sini.
Varian (tetap, tanpa pilihan):
- R1  modul B (pagi) hanya koin peringkat 1-25 (order B koin peringkat > 25 tidak dikirim; portofolio disimulasikan ulang).
- R2  B-short bobot 0,5x (bobot pasca-trade, slot tidak berubah).
- R3  keluar non-SL (WAKTU/RSI) memakai order LIMIT di close candle keluar: terisi di candle berikutnya bila harga menyentuhnya
      (long: high >= limit; short: low <= limit) dengan biaya maker; bila tidak tersentuh, keluar market di close candle berikutnya (taker).
- C6 = R1 + R2 + R3.
Ukuran: PF, R/thn, DD tutup, kalah beruntun, tahun minus, 2020-23 vs 2024-skrg, stres biaya taker 0,10% / maker 0,04%.
Lolos (masuk bayangan): PF C6 > PF juara di KEDUA periode (2020-23 dan 2024-skrg) DAN R/thn tidak turun > 15% DAN tidak ada tahun minus baru.
Catatan anti-optimis: R3 bisa optimis (antrean limit, seleksi merugikan); R1/R2 memangkas trade sehingga PF naik secara mekanis — yang dinilai juga R/thn.
