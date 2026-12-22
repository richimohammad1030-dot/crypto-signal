# Rutinitas harian XAU · Tue 22 Dec 2026 06:16 WIB
Dibuat otomatis oleh riset/harian.py (GitHub Actions). Sesi riset: baca ini, JANGAN ulangi langkahnya kecuali ada GAGAL.

### Unduh Dukascopy GAGAL (30.0 mnt)
```
WAKTU HABIS setelah 1800 detik
```

### Susun data XAU OK
Dukascopy 11802 candle sejak 1 Des 2024 (Setra tidak dipakai lagi)

### Gabung 2004-skrg OK (0.0 mnt)
```
138690 candle (lama 68237 + baru 70453)
```

### Replay kesetaraan (wajib IDENTIK) OK (0.0 mnt)
```
xau_replay.json: bot 552 trade vs riset 552 (KOMBO 62 MR 241 K6 106 SUS 68 OCO 0 REV 75) -> IDENTIK
xau_panjang.json: bot 3235 trade vs riset 3235 (KOMBO 419 MR 1269 K6 701 SUS 471 OCO 0 REV 375) -> IDENTIK
KESIMPULAN: mesin bot = riset baseline
```

### Penyebab SL 7 hari OK (0.0 mnt)
```
Trade 7 hari terakhir: 7 · SL: 3 · total +1.54R
- Fri 18 Dec 07:00 OCO SELL entry 3687.05 SL Fri 18 Dec 08:00 -1.00R → DATA: replay: tidak ada trade
- Fri 18 Dec 09:00 REV BUY entry 3705.04 SL Fri 18 Dec 17:00 -1.00R → DATA: replay: tidak ada trade
- Mon 21 Dec 07:00 OCO BUY entry 3676.40 SL Mon 21 Dec 09:00 -1.00R → DATA: replay: tidak ada trade
Ringkasan penyebab SL: DATA 3
Tindakan: NEWS = aman; LONJAKAN = catat; DATA & CELAH = wajib dianalisa di laporan (pola berulang -> ide baru).
```

### Bayangan (live vs menu) DILEWATI
Dukascopy gagal diunduh: data terbaru tidak lengkap, angka bayangan tidak sah.
