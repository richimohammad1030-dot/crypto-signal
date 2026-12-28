# PRA-DAFTAR R32 · Volume kontrak berjangka mata uang (CME) — ditulis & di-push 28 Des 2026 (sesi 19:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: volume memberi tahu apakah gerak kemarin membawa informasi. Dua pendapat, dua-duanya meramal pembalikan tetapi pada syarat yang berlawanan:
- **Volume rendah -> balik** [Cespa, Gargano, Riddiough & Sarno 2022, RFS "Foreign Exchange Volume"; data CLS, 31 pasangan, 6 tahun]: pembalikan esok hari lebih kuat bila volume di bawah biasanya. Ini bukti langsung di FX, jadi dipakai sebagai varian utama. (Halaman yang dibaca tidak menyebut hasil setelah biaya.)
- **Volume tinggi -> balik** [Campbell, Grossman & Wang 1993, saham]: gagasan semula di AGENDA.
**Belum pernah diuji**: volume bursa tidak pernah dipakai di proyek. Induknya, pembalikan lintas 1 hari TANPA volume (F3, push 22 Des), gagal. Jadi volume harus menambah sesuatu; harapan awal rendah.

## Data
- Yahoo 6E 6B 6J 6A 6C 6S 6N =F, hanya **volume** harian (harga dari HistData spot, bebas loncatan ganti kontrak). Sudah dicek sebelum menulis ini (hanya volume): terisi ±252 hari/tahun 2006-2016; anjlok 3 dan 2 hari kerja sebelum Rabu ke-3 Mar/Jun/Sep/Des karena ganti kontrak.
- V = ln(volume) − ln(median 20 hari sebelumnya). Hari ganti kontrak (−5 s.d. +1 hari kerja dari Rabu ke-3) tidak memberi sinyal dan tidak masuk median. Mata uang dipakai bila median >= 1.000 kontrak.
- Gerak G = (tutup − buka hari D, UTC, spot) / atr0, searah mata uang asing lawan USD. Hari D selesai 24:00 UTC; bursa tutup 21:00/22:00 UTC. Masuk hari kerja berikutnya 00:00 UTC (07:00 WIB).
- Pemeriksaan sebelum hasil: V harus paling berkorelasi dengan rentang spot di hari yang sama (bukan esoknya). Bila tidak, tanggal bergeser dan sinyal digeser satu hari lebih lambat.
- V_sisa = V dikurangi b x ln(rentang hari itu / atr0), b dari 250 hari sebelumnya (Cespa: yang meramal adalah volume di luar volatilitas).

## Aturan: selalu melawan gerak kemarin
Masuk 00:00 UTC, SL 1 x atr0, tanpa target, keluar 16:00 UTC (23:00 WIB). Biaya alat.spread.
- **A silang**: dari 7 mata uang, ambil 3 dengan volume paling rendah; beli yang G-nya paling lemah, jual yang paling kuat (dua-duanya lawan USD). {V, V_sisa} x {keluar 16:00, tahan 24 jam} = 4. **Utama: V, 16:00.** Varian 24 jam tidak bisa dipasang tanpa izin pemilik; hanya bila 16:00 juga lolos.
- **B volume rendah**: tiap mayor, V <= −{0,15; 0,30} dan |G| >= {0,25; 0,50} = 4.
- **C volume tinggi**: tiap mayor, V >= {0,25; 0,50} dan |G| >= {0,5; 1,0} = 4.
Total 12. Pembanding (bukan varian, tidak bisa dipilih): aturan yang sama pada volume lawannya.

## Gerbang (AGENDA.md)
PILIH 2006-2016: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, untung pada stres biaya, tetangga (satu setelan berbeda, huruf sama) juga untung. Dibawa: satu varian dengan Sharpe tertinggi yang lolos semua -> UJI dibuka satu kali (pembukaan #2). Gagal -> UJI tersegel. Arah tidak dibalik.

---
# HASIL R32 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
Tanggal volume benar: V berkorelasi 0,47-0,69 dengan rentang spot hari yang sama, 0,08-0,21 dengan esoknya.

| Varian | Sharpe (stres) | PF | tahun untung | trade/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| **A V, 16:00 (utama)** | **-0,55** (-0,90) | 0,95 | 4 | 444 | +0,003 |
| A V_sisa, 16:00 | -1,02 (-1,36) | 0,91 | 1 | 435 | -0,007 |
| A V / V_sisa, 24 jam | -0,27 / -0,57 | 0,97 / 0,94 | 5 / 2 | 444 / 435 | +0,008 / 0,000 |
| B -0,15, g 0,25 / 0,5 | -0,13 / -0,21 | 0,98 / 0,94 | 6 / 5 | 250 / 108 | +0,009 / +0,001 |
| B -0,30, g 0,25 / 0,5 | -0,12 / -0,18 | 0,97 / 0,92 | 5 / 6 | 119 / 46 | +0,008 / -0,002 |
| C +0,25, g 0,5 / 1,0 | -0,87 / -1,15 | 0,81 / 0,67 | 3 / 3 | 201 / 95 | -0,031 / -0,075 |
| C +0,50, g 0,5 / 1,0 | -0,58 / -0,62 | 0,79 / 0,72 | 2 / 2 | 60 / 36 | -0,042 / -0,063 |

- Volume rendah: pembalikan esok hari praktis nol sebelum biaya (paling besar +0,009R lawan biaya 0,015R).
- Volume tinggi: gerak besar justru **berlanjut**, bukan berbalik (keempat varian C minus sebelum biaya, -0,031 s.d. -0,075R). Pola ini searah dengan Cespa dkk, tetapi arahnya baru terlihat di data ini. Arah tidak dibalik; membaliknya di masa yang sama bukan bukti. Lihat R35 di AGENDA.
- Data Yahoo sebelum 2005 tidak berisi volume (dicek), jadi tidak ada masa lebih awal untuk memeriksanya.
