# PRA-DAFTAR R11B · Aturan R11 B di bank sentral yang BELUM dilihat — ditulis & di-push 24 Des 2026 sebelum angka bank baru apa pun

**Alasan**: di R11 aturan "ikut reaksi 24 jam" untung di Fed, ECB, dan BoE, tetapi kurang dari 15 keputusan/tahun. Aturan itu dipilih SETELAH melihat PILIH tiga bank tersebut. Bank lain di 2006-2016 adalah bukti yang masih segar, sekaligus menambah jumlah keputusan secara sah.

## Aturan (dikunci, tidak ada yang disetel)
- Persis R11 B b0,25 H24: reaksi rata 4 pasangan dari 15 menit sebelum pengumuman s.d. 2 jam sesudahnya; |reaksi| >= 0,25 ATR -> ikut, tahan 24 jam (akhir pekan dilompati), SL 1 ATR, R = rata-rata 4 pasangan. Fed/ECB/BoE tetap memakai jam di R11.
- Bank baru: BoC (USDCAD CADJPY EURCAD GBPCAD), RBA (AUDUSD AUDJPY EURAUD GBPAUD), RBNZ (NZDUSD NZDJPY EURNZD AUDNZD), SNB (USDCHF GBPCHF CHFJPY AUDCHF; hanya rapat terjadwal, 15 Jan 2015 dan 6 Sep 2011 dibuang). BoJ tidak dipakai: jam pengumumannya tidak tetap.
- Tanggal dan jam resmi diambil dari situs bank masing-masing (jam berubah antar masa: dicek per masa). Bank yang jadwal resminya tidak bisa didapat = tidak dipakai, ditulis apa adanya SEBELUM angka dijalankan.

## Gerbang (dua-duanya wajib, PILIH 2006-2016)
1. Bank baru SENDIRI: >= 40 keputusan, rata-rata R stres > 0, PF >= 1,10, Sharpe >= 0,3. Bila gagal, R11 B dianggap kebetulan dan ditutup.
2. Semua bank digabung: Sharpe >= 0,7, PF >= 1,15, >= 7/11 tahun, >= 15 keputusan/tahun, stres untung, tetangga (H8, H72, b0,50) rata-rata R > 0.
- Lolos dua-duanya -> UJI 2017-2026 dibuka satu kali untuk semua bank digabung, aturan ini saja. Ini dihitung sebagai pembukaan keluarga R11 (R11 tidak punya pembukaan lain).

## Catatan jadwal (ditulis & di-push 24 Des, sesi 19:23, SEBELUM angka apa pun)
- **BoC: dipakai, 88 tanggal.** Siaran pers jadwal tahunan bankofcanada.ca (2006-08, 2010-16); 2009 dari siaran pers keputusan ("next scheduled date ... 3 March 2009") dan jadwal 2010. Jam 09:00 Ottawa s.d. 2012, 10:00 sejak 23 Jan 2013 (siaran pers 5 Des 2012).
- **RBA: dipakai, 105 tanggal.** rba.gov.au per tahun. Sejak Feb 2008 jam 14:30 Sydney di hari rapat. Sebelumnya jam 09:30 pagi berikutnya dan hanya diumumkan bila suku bunga berubah (Annual Report 2008, mr-07-22), jadi 2006-07 hanya 6 tanggal.
- **SNB: dipakai 2006-2010 saja, 20 tanggal.** Tanggal dari snb.ch; jam resmi per masa hanya ditemukan untuk 2000-2010 (SNB Working Paper 2020-01: 09:30 Zurich Juni & Desember, 14:00 Maret & September). 2011-2016 tidak dipakai karena jamnya tidak terbukti dari sumber resmi.
- **RBNZ: tidak dipakai.** Situsnya menolak dibaca otomatis; jadwal resmi tidak bisa didapat.
- Kode: `r11b.py`. ATR = ATR hari UTC saat masuk (pengumuman RBA 09:30 jatuh di hari UTC sebelumnya).
- Karena SNB/RBNZ terpotong, bila lolos dan UJI dibuka, bank yang dipakai tetap Fed+ECB+BoE+BoC+RBA (+SNB sejak jamnya terbukti dari sumber resmi); ditentukan sebelum membuka.

---
# HASIL R11B (PILIH 2006-2016): GAGAL gerbang 1. R11 B dianggap kebetulan dan DITUTUP. UJI tidak dibuka.
| Kelompok (b0,25 / 24 jam) | keputusan | Sharpe (stres) | PF | rata R stres | thn untung |
|---|---|---|---|---|---|
| **Bank baru sendiri** (BoC 44, RBA 48, SNB 7) | 99 | **−0,11 (−0,17)** | **0,91** | **−0,029** | 4/10 |
| Semua bank digabung | 259 (23,5/thn) | +0,73 (+0,65) | 1,49 | +0,077 | 7/11 |

- Gerbang 1 minta rata R stres > 0, PF >= 1,10, Sharpe >= 0,3: ketiganya gagal. Rata R per bank: BoC −0,056, RBA +0,008, SNB +0,017.
- Gabungannya lolos angka gerbang 2, tetapi hanya karena membawa Fed/ECB/BoE yang dipakai memilih aturan itu. Itu sebabnya gerbang 1 dibuat; hasil gabungan tidak dipakai.
- Tetangga bank baru: H8 Sharpe +0,13, H72 +0,28, b0,50 −0,01. Tidak ada yang mencapai 0,3.
