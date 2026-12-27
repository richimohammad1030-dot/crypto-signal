# PRA-DAFTAR R25 · Harga komoditas -> mata uang pengekspor, mingguan — ditulis & di-push 27 Des 2026 (sesi 19:23) SEBELUM angka R25 maupun R26
**Alasan ekonomi**: harga ekspor naik -> pendapatan ekspor, investasi, dan suku bunga negara pengekspor naik berbulan-bulan sesudahnya; modal menyusul pelan. Kenaikan komoditas 3 bulan juga meramal untung carry (jual yen/franc, beli mata uang komoditas) [Bakshi & Panayotov 2013, JFE]. **Peringatan jujur**: Chen, Rogoff & Rossi 2010 menemukan arah sebaliknya lebih kuat (kurs meramal komoditas), dan Ferraro, Rogoff & Rossi 2015 menemukan hubungan harian terutama di hari yang sama. Jadi peluang gagal besar.
**Beda dari yang sudah gagal**: R13 = dalam hari, minyak & perak saja. R19/R20 memakai minyak hanya sebagai pengendali. OIL (22 Des) = minyaknya yang ditradingkan. Sudah dicek di ide.md, push 22 Des, dan saringan massal: belum ada yang mingguan.

## Data (sudah diunduh; yang dilihat baru kelengkapan & lonjakan harga komoditas, belum disandingkan dengan FX)
- Yahoo berjangka harian: tembaga HG=F, emas GC=F, gandum ZW=F, jagung ZC=F, kedelai ZS=F. Spot dari FRED: minyak WTI DCOILWTICO, gas DHHNGSP (tanpa sambungan kontrak).
- Sambungan kontrak hasil bumi terjadi pertengahan bulan (terlihat: jagung 15 Jul 2013 −27%): return hari bursa pertama pada/sesudah tanggal 15 tiap bulan = 0, dan return harian ketiganya dibatasi ±7%. HG & GC apa adanya. WTI di bawah $10 dianggap $10.
- Dipakai harga s.d. **Jumat** untuk keputusan Senin. Spot WTI/gas diumumkan FRED beberapa hari kemudian, tetapi harga pasarnya terlihat semua orang pada hari itu; pengaman ada di gerbang (uji telat 7 hari).

## Sinyal (tiap Senin 01:00 UTC; keluar Senin berikutnya 01:00 UTC; SL 3 ATR harian atr0; tanpa target; biaya alat.spread — sama dengan R22)
- m_k(n) = jumlah return log komoditas k selama n minggu / (simpangan baku return harian 250 hari x akar(5n)). Keranjang: AUD = rata(HG, GC), NZD = rata(ZW, ZC, ZS), CAD = rata(WTI, gas). DUNIA = rata ketiga keranjang.
- **A SENDIRI**: AUDUSD, NZDUSD, USDCAD, AUDJPY, NZDJPY, CADJPY: beli mata uang pengekspor bila keranjangnya sendiri > 0, jual bila < 0.
- **B DUNIA**: AUDJPY, NZDJPY, CADJPY, EURAUD, EURNZD, EURCAD, AUDCHF: beli sisi pengekspor bila DUNIA > 0, jual bila < 0.
- **C RELATIF**: AUDNZD, AUDCAD: beli mata uang yang keranjangnya lebih tinggi.

## 9 varian (tidak ada yang lain): A, B, C x n = 13 (utama, 3 bulan menurut makalah), 4, 26 minggu
## Gerbang (AGENDA.md)
Sharpe PILIH 2006-2016 tertinggi diambil. Lolos bila Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun untung, >= 40 trade/tahun, untung pada stres biaya, dua lama lain di huruf yang sama rata-rata R > 0, **dan tetap Sharpe >= 0,5 bila semua harga komoditas dipakai telat 7 hari**. Lolos -> UJI dibuka satu kali. Gagal -> UJI tersegel. Arah tidak dibalik, pasangan/komoditas/krisis 2008 tidak dibuang.

---
# HASIL R25 (PILIH 2006-2016): GAGAL. UJI tidak dibuka.
| Varian | Sharpe 13 · 4 · 26 minggu | PF terbaik | thn untung (terbaik) | telat 7 hari (13 · 4 · 26) |
|---|---|---|---|---|
| A sendiri (6 pasangan) | −0,26 · −0,12 · −0,13 | 0,97 | 5/11 | +0,18 · −0,21 · +0,03 |
| B dunia (7 pasangan) | +0,01 · +0,17 · **+0,42** | 1,12 | 9/11 | −0,20 · −0,63 · +0,52 |
| C relatif (AUDNZD, AUDCAD) | −0,32 · −0,56 · +0,07 | 1,02 | 4/10 | −0,39 · −0,26 · +0,08 |

- Terbaik B 26 minggu: Sharpe +0,42 (syarat 0,70), PF 1,12 (syarat 1,15), stres +0,35. Varian utama menurut makalah (13 minggu) nol: +0,01.
- Biaya kecil (0,007R), jadi bukan spread penyebabnya. Sinyalnya sendiri tidak meramal minggu depan.
- Pemeriksaan kode: bila harga komoditas minggu yang SAMA sengaja dibocorkan (n = 1 minggu), A menjadi +2,06 dan B +1,11. Arah kode benar untuk A dan B; komoditas dan mata uangnya memang bergerak bersama, tetapi di minggu yang sama. C tetap +0,12 walau dibocori (AUDNZD −0,39): keranjang hasil bumi bukan wakil yang baik untuk NZD (ekspor utamanya susu), jadi uji C lemah sejak awal.
- Data gas FRED bolong: CAD (dan DUNIA) kosong 18 minggu di 2006 dan 5 minggu di 2007. Tidak ditambal.
