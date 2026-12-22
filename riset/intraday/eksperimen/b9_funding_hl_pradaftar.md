# Pra-daftar B9 · sumber funding syarat B-short (22 Des 2026, ditulis SEBELUM data HL historis diunduh & dihitung)
Keputusan pemilik: B9 setuju (Ruang Owner id 7, 13, 14) + paket K6 opsi (b) 18 Des: RISET mengikuti sumber bot live (Hyperliquid). Bot live TIDAK diubah.
Opsi (a) tidak dipakai: fapi.binance.com menolak lokasi server (451); batas itu tidak diakali lewat alamat lain.

Fakta: bot live = rata-rata funding HL (t-72j, t], perlu >= 24 nilai; tidak ada nilai -> tidak short. Riset selama ini = Binance dulu, HL cadangan.
Data HL mulai 12 Mei 2023. Sebelum itu Binance = satu-satunya pengganti (proxy).

Definisi (hanya syarat arah short; biaya funding, aturan lain, SZ1.5, dan I-51 tidak disentuh):
- D0 lama : Binance dulu, HL cadangan (angka 22 Des: +34,2R/thn, 0 tahun minus).
- D1 utama: HL bila >= 24 nilai; kalau tidak ada, Binance.
- D2 ketat: sejak 12 Mei 2023 persis live (HL atau tidak short); sebelum itu Binance.

Aturan putusan (tidak dilonggarkan): Intraday tetap "lolos T1-T8" hanya bila D1 DAN D2 lolos T1-T8 pada harga nominal, versi live SZ1.5 + I-51, daftar koin PIT.
Bila salah satu gagal: target itu ditandai gagal di dashboard dan dilaporkan ke pemilik; tidak ada penyetelan ulang parameter di sesi ini. Stres S1-S3 dilaporkan apa adanya.
Paritas: replay sejak 1 Nov 2026 memakai D2; harapan SKY 17 Nov & MORPHO 24 Nov hilang dari "hanya replay".
Data HL diambil untuk semua kandidat short koin semesta PIT (dan 2 hari sebelumnya untuk kunci per koin); di luar itu Binance (tidak pernah jadi trade).

# HASIL (22 Des 2026, setelah pra-daftar c841d1c0) · LOLOS: D1 dan D2 lolos T1-T8
| | D0 lama (Binance dulu) | D1 HL dulu (dipasang di riset) | D2 ketat = live |
|---|---|---|---|
| R/thn · PF · WR | 34,2 · 1,313 · 63,2% | 34,1 · 1,311 · 63,1% | 33,9 · 1,311 · 63,0% |
| Tahun minus (nominal / S1-S3) | 0 / 0 | 0 / 0 | 0 / 0 |
| Runtun · DD majemuk · MTM maks | 9 · 11,8% · 17,4R | 9 · 11,8% · 17,4R | 9 · 11,8% · 17,4R |
| Trade/mgg minimum | 5,9 | 5,9 | 5,9 |
| Tahun terlemah di stres S1-S3 | 2025 +2,6R | 2023 +4,8R | 2023 +2,9R |
| 2026 | +26,4R | +20,0R | +20,5R |
- Tanda funding HL vs Binance berbeda pada 687 dari 2.671 keputusan yang punya kedua data (26%): short yang diambil berganti (D2: 91 hilang, 84 baru), hasil totalnya hampir sama.
- Paritas sejak 30 Okt: live 26 trade, beda 0, hanya-replay 1 (ATOM 26 Nov = bug jendela 72 jam, diperbaiki 29 Nov). SKY 17 Nov & MORPHO 24 Nov hilang.
- replay_intraday 2025-sekarang: bot = backtest 668/668, revenge 4/4.
- Dipasang: backtest_intraday.funding_avg72 (HL dulu; sejak 25 Okt 2026 persis live), riset/data/funding_hl_72j.json.gz (Mei 2023 - Des 2026),
  unduh_crypto.py (HL sejak 25 Okt, ulang saat kena batas, status per koin di funding_hl/_status.json). Bot live tidak diubah.
- CATATAN Crypto Swing: cek kesetaraan hariannya sudah HL dulu, tetapi backtest panjang (pit.py, backtest_crypto.py) masih Binance dulu. Belum diuji ulang.
