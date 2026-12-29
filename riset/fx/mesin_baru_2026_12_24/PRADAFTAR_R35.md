# PRA-DAFTAR R35 · Ikut gerak besar bervolume tinggi di pasangan silang — ditulis & di-push 29 Des 2026 (sesi 13:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: volume tinggi berarti gerak membawa informasi pribadi, dan informasi itu masuk ke harga bertahap, jadi gerak berlanjut [Llorente, Michaely, Saar & Wang 2002, RFS, saham; searah dengan Cespa dkk 2022, RFS, FX: pembalikan melemah bila volume tinggi].
**Asal arah (jujur)**: arah ini terlihat dari kegagalan R32 C pada 7 mayor 2006-2016 (sebelum biaya -0,075R bila dilawan). Karena itu mayor TIDAK dinilai lagi. Aturan dikunci dari R32 C lalu diperiksa di pasangan silang. Dua percobaan dengan pola sama (R11B, R20) gagal; harapan rendah.
**Batas bukti**: pasangan silang tidak bebas dari mayor (EURGBP = EURUSD / GBPUSD). Maka dihitung juga sinyal "bersih": hari ketika kedua kaki lawan USD TIDAK memberi sinyal R32 C (V >= 0,25 dan |G| >= 1).

## Data
Volume CME harian 7 mata uang (`r32.py unduh`), V per mata uang persis seperti R32 (ln volume / median 20 hari, hari ganti kontrak dibuang). Pasangan: 18 silang yang ada di akun Cent (tanpa USD; CADCHF, NZDCAD, NZDCHF tidak ada di akun Cent). V silang = rata-rata V dua kakinya. G = (tutup - buka hari D UTC) / atr0 pasangan silang itu sendiri.

## Aturan (terkunci)
- **Utama**: V silang >= 0,25 dan |G| >= 1,0 -> ikut arah G. Masuk hari kerja berikutnya 00:00 UTC (07:00 WIB), SL 1 x atr0, tanpa target, keluar 16:00 UTC (23:00 WIB). Biaya alat.spread.
- Tetangga (hanya untuk melihat kestabilan, tidak bisa dipilih): T1 V >= 0,50; T2 |G| >= 0,5; T3 kedua kaki V >= 0,25 (bukan rata-rata). Total 4 varian.
- Pembanding (bukan varian): aturan utama pada V silang <= -0,25. Bila lanjutannya sama kuat, volume tidak menambah apa-apa.

## Gerbang
Gerbang PILIH AGENDA.md untuk varian **utama saja** (Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun, >= 40 trade/tahun, untung pada stres biaya, ketiga tetangga untung), **ditambah**: bagian sinyal bersih juga untung sesudah biaya. Lolos -> UJI dibuka satu kali (pembukaan #2). Gagal -> UJI tersegel dan "volume CME" DITUTUP di kedua arah.

---
# HASIL R35 (PILIH 2006-2016): GAGAL. UJI tidak dibuka. "Volume CME" DITUTUP di kedua arah.
| Varian | Sharpe (stres) | PF | tahun untung | trade/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| **Utama V 0,25, g 1,0** | **+0,09** (-0,04) | 1,03 | 7 | 151 | +0,034 |
| - bagian bersih (kedua mayor tidak memberi sinyal) | -0,13 (-0,23) | 0,94 | 4 | 44 | +0,011 |
| - bagian tidak bersih | +0,15 (+0,06) | 1,07 | 7 | 107 | +0,043 |
| T1 V 0,50 | +0,05 (-0,01) | 1,03 | 6 | 41 | +0,034 |
| T2 g 0,5 | +0,10 (-0,10) | 1,03 | 6 | 357 | +0,033 |
| T3 dua kaki | +0,17 (+0,08) | 1,09 | 8 | 89 | +0,048 |
| Pembanding: V RENDAH (<= -0,25), g 1,0 | +0,31 (+0,22) | 1,24 | 8 | 20 | +0,075 |

- Lanjutan di pasangan silang hampir seluruhnya pinjaman dari mayor: bagian bersih minus sesudah biaya.
- Pembanding volume rendah malah berlanjut lebih kuat. Jadi volume tidak menjelaskan lanjutannya; teorinya tidak didukung. Pembanding itu tidak boleh dijadikan mesin (hanya 20 trade/tahun, dan Sharpe-nya pun di bawah syarat).
- Untung kecil terkumpul di paruh kedua (-0,58 lalu +0,66).
