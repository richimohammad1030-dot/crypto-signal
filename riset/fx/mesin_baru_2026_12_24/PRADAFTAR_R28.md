# PRA-DAFTAR R28 · Premi risiko varian saham AS — ditulis & di-push 29 Des 2026 (sesi 19:23) SEBELUM angka hasil R38 maupun R28
Dijalankan **hanya bila R38 gagal di PILIH**.
**Alasan ekonomi**: VIX kuadrat dikurangi gejolak saham yang benar-benar terjadi = bayaran untuk menanggung ketakutan. Bila bayaran itu tinggi, mata uang yang ikut menanggung risiko memberi imbal hasil lebih tinggi sesudahnya. Londono & Zhou (IFDP 1068, 2012; JFE 2017): sesudah premi naik, dalam 1 bulan USD cenderung **naik terhadap JPY** dan **turun terhadap mata uang Eropa**. Arah di sini diambil dari makalah itu (diperiksa di naskah Federal Reserve), bukan dari data proyek.
**Lawannya**: makalah memakai masa yang sebagian sama dengan PILIH, jadi lolos PILIH saja bukan bukti baru; efeknya bulanan sedangkan mesin harus tutup di hari yang sama, sehingga biaya dibayar tiap hari. Delapan sinyal lambat lain (R29) kalah oleh biaya. Harapan awal rendah.
**Bukan ulangan**: F6 push 22 Des memakai lonjakan VIX sehari untuk menjual AUD NZD CAD; di sini tingkat premi (VIX dikurangi varians nyata), arahnya berlawanan, pasangannya lain.
**Mengapa bukan yang lain**: R39 datanya berhenti Jun 2025, jadi tidak bisa dipasang; R36, R27, R23 mingguan/bulanan.

## Data
VIX harian (FRED VIXCLS), S&P 500 harian (Yahoo ^GSPC, sejak 2004). Premi hari D = VIX^2/12 - jumlah kuadrat 22 perubahan harian terakhir (persen). Keduanya diketahui sesudah bursa AS tutup (21:00 UTC); dipakai 00:00 UTC hari kerja berikutnya. Q = peringkat terhadap 250 hari bursa sebelumnya.

## Aturan
Masuk 00:00 UTC (07:00 WIB), SL 1 x atr0, tanpa target, keluar 16:00 UTC (23:00 WIB), biaya alat.spread. Satu hari = satu keputusan = rata-rata R keranjang (minimal 2 pasangan).
- Keranjang **J**: beli USDJPY EURJPY GBPJPY. Keranjang **E**: beli EURUSD GBPUSD, jual USDCHF.
- **A** satu arah: Q >= 1-u -> beli keranjang. **B** dua arah: ditambah Q <= u -> jual keranjang.
- u = 33% atau 20%. Total 2 x 2 x 2 = 8 varian. **Utama: B 33% J.**
Jumlah hari/tahun (dihitung dulu): A 82 / 51, B 169 / 106.
Pembanding (bukan varian): beli keranjang tiap hari.

## Gerbang (AGENDA.md)
PILIH 2006-2016: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun, >= 40 keputusan/tahun, untung pada stres biaya, tetangga (satu setelan berbeda) juga untung. Dibawa: satu varian Sharpe tertinggi yang lolos semua -> UJI dibuka satu kali. Gagal -> UJI tersegel. Arah tidak dibalik.

---
# HASIL R28 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe (stres) | PF | tahun untung | keputusan/tahun | R sebelum biaya |
|---|---|---|---|---|---|
| **B 33% J (utama)** / E | **+0,01** (-0,18) / -0,06 (-0,21) | 1,00 / 0,99 | 6 / 5 | 168 | +0,015 / +0,009 |
| B 20% J / E | +0,01 / -0,24 | 1,00 / 0,94 | 6 / 4 | 105 | +0,014 / -0,000 |
| A 33% J / E | -0,49 / -0,37 | 0,87 / 0,90 | 3 / 4 | 81 | -0,014 / -0,009 |
| A 20% J / E | -0,34 / -0,41 | 0,89 / 0,86 | 5 / 4 | 51 | -0,012 / -0,018 |
| Pembanding: beli tiap hari J / E | -1,00 / -0,72 | - | 2 / 2 | - | - |

- Premi tinggi tidak menaikkan mata uang Eropa atau menurunkan JPY keesokan harinya (A minus sebelum biaya). Untung kecil di B seluruhnya dari sisi jual saat premi rendah, dan habis oleh biaya (0,012-0,014R).
- Ini hasil untuk trade harian 07:00-23:00 WIB. Klaim makalah tentang 1 bulan tidak diuji di sini.
