# PRA-DAFTAR push 18 Des 2026 · putaran 2 · filter umur listing ≥ 365 hari (K4 @0,541%)

Ditulis SEBELUM mesin dengan filter dijalankan (hanya tanggal listing yang sudah diunduh & dicek konsistensinya). Tidak diubah setelah hasil.

## Definisi T9 yang berlaku (aturan 4 Des, log.md baris 341/349)
T9 LOLOS bila OOS 2024-01-01..sekarang: PF > 1,1 DAN R/thn ≥ 0,7 × R/thn 2020-2023 **varian yang sama pada DAFTAR BOT** (2026 dihitung
351/365 thn). Pembanding yang sama dipakai untuk PIT dan daftar bot. Putaran 1: pembanding 61,1 → ambang 42,7; PIT 39,0 ❌, bot 43,8 ✅.
(Baris "T9 ... 0,7 × 54,1 = 37,9 LOLOS" di keluaran m116_nilai untuk PIT = pembanding PIT-sendiri → INFO, bukan aturan.)

## Tanggal listing (sumber BENAR, bukan candle pertama data riset yang mulai Okt 2019)
`push_2026_12_18_p2_listing.py`: candle harian pertama pair <KOIN>USDT dari data-api.binance.vision (/api/v3/klines startTime=0) =
tanggal pair USDT dibuka di Binance spot; cadangan arsip data.binance.vision (bulan paling awal). Hasil 228/228 koin dari API, 0 konflik
(tidak ada tanggal listing > candle pertama data riset). Batas: listing pair USDT, bukan umur koin di pasar lain; simbol yang dipakai ulang
(mis. LUNA) mengikuti histori Binance (LUNA = 2020-08-21, sesuai data riset).

## Aturan filter F365 (satu kali, tanpa varian ambang)
Di mesin `m117_mesin_2026-12-15.py` (dibungkus `push_2026_12_18_p2_f365.py`): pada candle cek, koin TANPA posisi terbuka yang umur
listing-nya < 365 hari pada saat itu TIDAK boleh membuka order baru (order tertunda dibatalkan). Posisi terbuka dikelola seperti biasa.
Live bisa dipasang (tanggal listing diketahui saat itu). Berlaku SAMA untuk: K4 (b0.15_k0.1_f0.25_cek_none + revenge K2) dan juara v2
(TANPA_REVENGE, b0_k0), di daftar bot dan PIT, untuk SELURUH 2020-2026 (jadi pembanding T9 2020-23 ikut berubah — tidak dipilih-pilih).

## Penilaian (risiko 0,541% = usulan putaran 1; juga R-WF17 dihitung ulang dari CSV terfilter)
1. m116_nilai @0,541 untuk bot & PIT: T1, T3-T8 nominal+stres, jendela, P_rasio 2022+ vs juara terfilter.
2. T9 menurut definisi di atas (pembanding = K4-F365 daftar bot 2020-23), PIT dan bot.
3. T6 MTM: push_2026_12_18_risiko_wf.py pada CSV F365 (WF jahit + risiko tetap).
4. Gerbang anti-akal-akalan (wajib, selain T1-T9): (a) R/thn OOS 2024-26 PIT F365 ≥ R/thn OOS PIT tanpa filter (39,0) — T9 tidak boleh
   lolos HANYA karena pembanding turun; (b) P_rasio 2022+ K4-F365 vs juara-F365 ≥ 0,90 (ATURAN B.2); (c) T5 stres ≥ 10%/thn.
Vonis: `lolos` hanya bila 1-4 semua lolos di PIT DAN daftar bot. T9 lolos tetapi (a) gagal → "lolos aturan, ditolak (akal-akalan)".
Lainnya → `gagal`/`perlu-data` sesuai B.2. Data PIT terpakai untuk ide ini (sekali). Tidak ada run ulang dengan ambang lain.
