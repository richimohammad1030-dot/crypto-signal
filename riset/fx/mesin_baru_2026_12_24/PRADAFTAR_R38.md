# PRA-DAFTAR R38 · Pedagang ritel Jepang di bursa Tokyo (Click 365) — ditulis & di-push 29 Des 2026 (sesi 19:23) SEBELUM angka hasil apa pun
**Alasan ekonomi**: ritel Jepang umumnya memegang beli mata uang asing lawan JPY dan membeli saat harga turun, menjual saat naik (cepat ambil untung, menahan rugi). Permintaan seperti itu menahan harga, jadi berita masuk bertahap dan gerak berlanjut [Grinblatt & Han 2005, JFE, saham]. Kebalikannya, saat posisi ditutup paksa mereka menjual bersama gerak; tekanan itu habis lalu harga kembali [Brunnermeier & Pedersen 2009, RFS]. Keduanya memberi satu arah: **melawan arus ritel**.
**Lawannya**: Click 365 hanya sebagian kecil pasar ritel Jepang dan pasar USD/JPY; semua orang bisa membaca angkanya pagi harinya. Harapan awal rendah.
**Anggapan yang bisa salah**: open interest naik = ritel menambah posisi BELI. Berkasnya hanya memberi jumlah total. Bila ritel sedang memegang jual, arah sinyal terbalik.
**Belum pernah diuji**: grep "Click 365", "tfx", posisi ritel di riset/ hanya menemukan usulan di AGENDA.

## Data
- tfx.co.jp PRT-010-CSV-003, satu berkas per hari bursa, 14 Agu 2008 - 30 Des 2016: 2.181 berkas terbaca, 6 tidak ada (semuanya 1 Januari). Isi masuk akal: 6 Mei 2010 open interest USDJPY turun 46% dalam sehari.
- Hari bursa D tutup 07:00 Tokyo D+1 (22:00 UTC D; 21:00 di musim panas AS), berkas terbit 05:45-07:05 Tokyo. Dipakai 00:00 UTC hari kerja berikutnya, ±2 jam sesudah terbit.
- Pasangan: USDJPY EURJPY GBPJPY AUDJPY NZDJPY. CHFJPY & CADJPY dibuang karena posisinya kecil (±1.000-7.000 kontrak); ZARJPY tidak ada di akun Cent.
- Pemanasan 80-250 hari, jadi **PILIH = 2009-2016 (8 tahun)**.

## Sinyal (hanya dari berkas bursa)
q = peringkat perubahan open interest (1 atau 3 hari) terhadap 250 hari sebelumnya. G = perubahan harga penutupan resmi / ATR 14 hari sebelum D.
Arah dasar: q <= u (ritel menjual) -> beli pasangan; q >= 1-u (ritel membeli) -> jual pasangan.
- **A** semua kejadian: {1 hari, 3 hari} x {20%, 10%} = 4. **Utama: A 1 hari 20%.**
- **B** ritel melawan gerak (|G| >= 0,5) -> ikut gerak: {20%, 10%} = 2.
- **C** ritel searah gerak (|G| >= 0,5; jual paksa atau mengejar) -> lawan gerak: {20%, 30%} = 2.
Total 8 varian. Masuk 00:00 UTC (07:00 WIB), SL 1 x atr0, tanpa target, keluar 16:00 UTC (23:00 WIB), biaya alat.spread. Satu hari = satu keputusan = rata-rata R pasangan yang memberi sinyal.

**Jujur soal perancangan**: usulan awal ("beli sesudah jual paksa") hanya terjadi 22 hari/tahun (ambang 20%, |G| >= 0,5), di bawah syarat 40. Karena itu aturannya diperluas menjadi "melawan arus ritel". Yang dilihat hanya JUMLAH kejadian, bukan hasil. Jual paksa saja (D) dihitung sebagai keterangan, tidak bisa dipilih.
Jumlah hari/tahun: A 212 / 142 / 216 / 145; B 140 / 98; C 43 / 56.
Pembanding (bukan varian): P ikut gerak >= 0,5 saat open interest biasa (30-70%); Q beli sesudah turun >= 0,5 saat open interest biasa. Bila sama kuat, data ritel tidak menambah apa-apa.

## Gerbang
AGENDA.md: Sharpe >= 0,7, PF >= 1,15, **>= 6 dari 8 tahun untung** (setara 7/11, dibulatkan ke atas), >= 40 keputusan/tahun, untung pada stres biaya, tetangga (huruf sama) juga untung. Dibawa: satu varian dengan Sharpe tertinggi yang lolos semua -> UJI dibuka satu kali (pembukaan #2). Gagal -> UJI tersegel, arah tidak dibalik.

---
# HASIL R38 (PILIH 2009-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| **A 1 hari 20% (utama)** | **-0,20** (-0,52) | 0,96 | 1/8 | 209 | +0,014 |
| A 1 hari 10% | +0,06 (-0,18) | 1,02 | 4/8 | 140 | +0,024 |
| A 3 hari 20% / 10% | -0,42 / -0,56 | 0,93 / 0,88 | 3 / 2 | 214 / 143 | +0,007 / -0,003 |
| B 20% (ritel melawan gerak -> ikut gerak) | -0,04 (-0,27) | 0,99 | 3/8 | 137 | +0,020 |
| B 10% | +0,36 (+0,17) | 1,10 | 6/8 | 96 | +0,041 |
| C 20% / 30% (ritel searah gerak -> lawan) | -0,43 / -0,63 | 0,85 / 0,80 | 4 / 3 | 43 / 56 | -0,018 / -0,032 |
| Keterangan D: beli sesudah jual paksa | -0,20 | 0,90 | 4/8 | 22 | -0,007 |
| Pembanding P: ikut gerak, open interest biasa | -0,50 | 0,86 | 2/8 | 74 | -0,013 |
| Pembanding Q: beli sesudah turun, open interest biasa | -0,02 | 0,99 | 4/8 | 33 | +0,017 |

- Usulan awal salah: sesudah jual paksa harga TIDAK kembali (-0,007R sebelum biaya).
- Separuh teori lain searah: saat ritel paling kuat melawan gerak, gerak berlanjut (+0,041R lawan -0,013R bila open interest biasa). Tetapi Sharpe +0,36 hanya separuh syarat, PF 1,10 < 1,15, dan tetangganya (20%) rugi. Tidak dibela, tidak disetel ulang.
