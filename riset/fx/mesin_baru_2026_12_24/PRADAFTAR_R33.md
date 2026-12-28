# PRA-DAFTAR R33 · Hari libur satu pusat keuangan — ditulis & di-push 28 Des 2026 (sesi 19:23) SEBELUM angka hasil apa pun
**Dijalankan hanya bila R32 gagal di PILIH.**
**Alasan ekonomi**: saat bank di negara asal sebuah mata uang libur, pembuat harga utamanya tidak hadir. Pesanan biasa mendorong harga lebih jauh tanpa berita, lalu harga kembali saat mereka masuk lagi (premi penyedia likuiditas) [Grossman & Miller 1988, "Liquidity and Market Structure"]. Ini penalaran, bukan hasil makalah tentang libur di FX.
**Belum pernah diuji** (grep libur, holiday): N7 push 22 Des = indeks saham sebelum libur AS, pasar dan arah lain.

## Data
Kalender paket `holidays`: AS, Inggris (England), Jepang, Australia (NSW), Selandia Baru, Kanada (Ontario), Swiss (Zurich), zona euro (TARGET/ECB). Tiga pusat di gagasan AGENDA (AS, Inggris, Jepang) hanya memberi ±28 hari/tahun; karena itu dipakai pusat asal delapan mata uang, bukan hanya London/New York/Tokyo.
Dilewati: tanggal dengan >= 5 dari 8 pusat libur, 24 Des-2 Jan, dan hari dengan < 200 candle M5.

## Aturan: melawan gerak di hari libur H
Pasangan: mata uang yang pusatnya libur lawan USD; bila AS libur, ketujuh mayor. SL 1 x atr0, tanpa target, keluar 16:00 UTC (23:00 WIB). Biaya alat.spread. Satu tanggal = satu keputusan (rata-rata R pasangannya).
- **A di hari H**: gerak 00:00 -> M UTC, bila |gerak| >= g x atr0 masuk berlawanan di M, keluar 16:00. M {07:00; 12:00} x g {0,2; 0,4} = 4.
- **B sesudah H**: gerak penuh hari H, bila >= g masuk berlawanan hari kerja berikutnya 00:00 UTC. Pusat asal, g {0,2; 0,5} = 2. **Utama: g 0,2.**
- **C tiga besar**: seperti B, tetapi hanya libur AS/Inggris/Jepang dan selalu ketujuh mayor, g {0,2; 0,5} = 2. (Jumlah hari kemungkinan di bawah 40/tahun; bila begitu, gagal gerbang jumlah.)
Total 8. Pembanding (bukan varian): aturan B pada hari biasa.

## Gerbang (AGENDA.md), dihitung per keputusan
PILIH 2006-2016: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 keputusan/tahun, untung pada stres biaya, tetangga (huruf sama) juga untung. Lolos -> UJI dibuka satu kali. Gagal -> UJI tersegel. Arah tidak dibalik.

---
# HASIL R33 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
Pasar memang lebih sepi: rentang hari libur 0,58-0,89 ATR, hari biasa 0,91-0,94.
**Kekurangan rancangan**: tanggal yang tersedia hanya ±33/tahun, jadi gerbang 40 keputusan/tahun tidak mungkin lolos. Jumlah ini seharusnya dihitung sebelum pra-daftar. Putusan tidak bergantung pada itu: Sharpe dan PF juga gagal di semua varian.

| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| A 07:00 g 0,2 / 0,4 | +0,12 (+0,05) / -0,11 | 1,08 / 0,90 | 6 / 4 | 17 / 6 | +0,027 / -0,004 |
| A 12:00 g 0,2 / 0,4 | -0,18 / -0,21 | 0,90 / 0,86 | 5 / 3 | 23 / 13 | +0,003 / -0,001 |
| **B g 0,2 (utama)** / 0,5 | **-0,13** (-0,20) / -0,25 | 0,94 / 0,85 | 4 / 5 | 25 / 14 | +0,001 / -0,023 |
| C g 0,2 / 0,5 | -0,22 / -0,38 | 0,88 / 0,79 | 3 / 3 | 21 / 17 | -0,004 / -0,027 |

Gerak di hari libur tidak kembali lebih kuat daripada hari biasa secara merata: hanya A 07:00 g 0,2 yang sedikit lebih baik (+0,027 lawan -0,003R, 187 keputusan), dan tetangganya sudah minus.
