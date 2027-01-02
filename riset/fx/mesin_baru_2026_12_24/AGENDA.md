# Agenda pencarian mesin FX — batas 31 Desember 2026

Permintaan pemilik (24 Des 2026): mesin FX baru dicari dulu dan ditargetkan ketemu sebelum 31 Des 2026; sesudah itu baru uji maju Kuartal 1 2027.

**"Ketemu" artinya**: satu mesin — berdiri sendiri, atau TRIO + pelengkap yang sah — lolos **T1–T8 pada 2015–2026** dengan biaya akun Cent, dan tetap PF > 1,1 pada stres biaya. T9 dibuktikan lewat uji maju Q1 2027. Target tidak dilonggarkan. Kalau tidak ada yang lolos, tulis apa adanya.

## Titik awal
- TRIO (`trio.py`): +10,9%/thn, DD 16,9%, Sharpe 1,47, WR 57%, 4,2 trade/minggu. **Gagal T1** (2023 −12,5%) dan **T7** (rugi beruntun 11, batas 10). Sudah uji bayangan sejak 24 Des.
- Yang dicari: sumber untung yang **tidak bergerak bersama TRIO** (korelasi bulanan |r| < 0,2), paling sedikit ±1 trade/minggu.
- R1–R9 dan semua baris di `riset/fx/ide.md` sudah gagal: jangan diulang, juga dengan nama lain.

## Aturan (berlaku tiap sesi)
1. **Pra-daftar dulu**: tulis aturan lengkap di `PRADAFTAR_<kode>.md` (sinyal, jam, stop, target, jumlah varian ≤ 12, alasan ekonomi), commit **dan push** sebelum menjalankan angka apa pun.
2. **PILIH 2006–2016** untuk memilih varian; **UJI 2017–2026** hanya dibuka bila gerbang PILIH lolos: Sharpe ≥ 0,7, PF ≥ 1,15, ≥ 7 dari 11 tahun untung, ≥ 40 trade/tahun (keluarga jadwal bank sentral: ≥ 15/tahun), masih untung pada stres biaya, dan varian tetangga juga untung.
3. **Lolos UJI** (pelengkap sah): Sharpe ≥ 0,5, PF ≥ 1,10, ≥ 7 dari 10 tahun untung, untung pada stres biaya, |korelasi bulanan dengan TRIO| < 0,2. Satu kali buka per keluarga; catat di `BUKA_UJI.md`.
4. Pelengkap **tidak boleh dipilih, disetel, atau dibela karena hasilnya di 2023**. Hasil 2023 dilihat hanya lewat `trio.mesin_akhir()`.
5. Data makro dipakai **setelah terbit**: suku bunga hari D dipakai paling cepat 00:00 UTC D+1 (Jepang/Australia boleh D 12:00 UTC); COT (posisi Selasa, terbit Jumat) dipakai mulai Senin.
6. Biaya selalu dari `alat.spread` (sudah termasuk selip). Simulasi memakai `alat.sim`/`alat.trade`; entry di open M5 sesudah sinyal.
7. Hasil terlalu bagus (Sharpe UJI > 1,5) = curigai bocor data; periksa ulang sebelum ditulis.

## Antrean keluarga (satu per sesi, dari atas)
| Kode | Keluarga | Data (`$FXD/sumber`) | Gagasan |
|---|---|---|---|
| R10 | Selisih suku bunga 2 tahun antarnegara | us_DGS2, de_2y/eu_2y, jp_all, ca_2y, uk_kurva, au_2y, ch_yield | Perubahan selisih 5–20 hari menuntun arah pasangan; tahan 1–5 hari |
| R11 | Jadwal bank sentral | fomc_*.htm (+ECB bila perlu) | Gerak sebelum/sesudah keputusan yang jadwalnya sudah diketahui |
| R11B | Aturan R11 B di bank yang belum dilihat | jadwal BoC, RBA, RBNZ, SNB (perlu diambil) | SELESAI, gagal (lihat Status) |
| R12 | Posisi trader besar (COT) | cot_*.zip | Posisi spekulan ekstrem → arah mingguan |
| R13 | Aset lain menuntun FX dalam hari | m5 SPXUSD, NSXUSD, WTIUSD, XAGUSD | Indeks → JPY/AUD, minyak → CAD, saat FX belum menyusul |
| R14 | Instrumen lain di akun Cent | m5 SPXUSD, NSXUSD, XAGUSD, WTIUSD (HistData ±2010+; PILIH 2011–2016) | Efek jam/hari yang dikenal di indeks saham; hanya sebagai pelengkap mesin |
| R16 | Lelang obligasi AS (tambahan 25 Des) | API fiscaldata.treasury.gov (auctions_query, terbuka, sejak 2006; akses sudah dicek) | Dealer harus menyerap obligasi baru: yield naik sebelum lelang dan turun sesudahnya [Lou, Yan & Zhang 2013]. Apakah USD/JPY ikut? Jadwal diumumkan berhari-hari sebelumnya. Belum pernah diuji di proyek |
| R17 | Kurs tengah yuan harian (tambahan 25 Des) | chinamoney.com.cn CcprHisNew (akses dicek Jan 2016; kelengkapan sebelum itu BELUM dicek) | Kejutan kurs tengah bank sentral Tiongkok ±01:15 UTC -> AUD/NZD/JPY di sesi Asia. Bila data mulai terlalu telat untuk PILIH, tulis 'data tidak cukup', jangan pindah masa |
| R18 | Arus modal mingguan investor Jepang (tambahan 25 Des) | mof.go.jp week.csv (akses dicek: mingguan sejak Jan 2005, terbit Kamis 08:50 Tokyo) | Pembelian obligasi & saham luar negeri oleh investor Jepang berlangsung berminggu-minggu -> USDJPY/EURJPY/AUDJPY minggu berikutnya. Belum pernah diuji di proyek |
| R19 | Nilai relatif mata uang komoditas (tambahan 25 Des) | m5 AUDNZD, AUDCAD, NZDCAD | Tiga mata uang dengan pendorong mirip; selisih yang melebar tanpa sebab umum menutup lagi dalam 1-3 minggu. Beda dari R1 (menit) dan R6 (satu hari). Cek dulu ide.md dan push 22 Des |
| R20 | Ikut sisa gerak tanpa sebab umum (tambahan 26 Des) | m5 10 pasangan tanpa AUD/NZD/CAD; us_DGS2, de_2y, WTI, VIX | Lanjutan sah R19 di pasangan yang belum dilihat (pola R11 -> R11B). Aturan terkunci di PRADAFTAR_R20.md; skrip tinggal menyalin r19.py |
| R21 | Pendanaan dolar jangka pendek (tambahan 26 Des) | FRED FINCPN (commercial paper keuangan, mingguan) | SELESAI, gagal (lihat Status) |
| R22 | SELESAI, gagal. Selisih kinerja saham antarnegara (tambahan 26 Des; tertulis 'belum pernah diuji', ternyata sudah: K5/K6 push 22 Des) | HistData GRXEUR, UKXGBP, JPXJPY, AUXAUD, SPXUSD (halaman GRXEUR & JPXJPY menjawab; kelengkapan BELUM dicek, kemungkinan mulai akhir 2010 -> PILIH 2011-2016) | Investor global menyeimbangkan lagi: saham satu negara naik lebih banyak -> mata uangnya dijual [Hau & Rey 2006], paling kuat jelang akhir bulan [Melvin & Prins 2015]. Beda dari #19 (arah dari FX, bukan saham) |
| R23 | Kas pemerintah AS (tambahan 26 Des) | FRED WTREGEN & WALCL (mingguan, akses dicek) | Kas pemerintah naik = dolar tersedot dari bank -> USD kuat. Mirip R21; saldo sebelum 2008 kecil, jadi masa PILIH efektif pendek. Prioritas rendah |
| R24 | Jatuh tempo opsi 10:00 New York (tambahan 26 Des) | m5 pasangan mayor | Harga tertahan dekat angka bulat sampai jam potong opsi, lalu lepas. Beda dari angka bulat di babak 1 (tanpa jam potong); cek dulu PRADAFTAR.md. Hati-hati biaya |
| R25 | SELESAI, gagal. Harga komoditas -> mata uang, mingguan (tambahan 27 Des) | Yahoo Finance GC=F, HG=F, CL=F, NG=F, ZW=F harian (akses Yahoo dicek untuk indeks saham, komoditas BELUM dicek) | Perubahan harga komoditas beberapa minggu/bulan menuntun mata uang pengekspor (AUD NZD CAD) lawan pengimpor (JPY CHF EUR) [Chen, Rogoff & Rossi 2010; Bakshi & Panayotov 2013]. Beda dari R13 (dalam hari). Awas sambungan kontrak berjangka |
| R26 | SELESAI, gagal. Kemiringan kurva suku bunga (tambahan 27 Des) | us_DGS2/DGS10, jp_all, uk_kurva, ch_yield, ca/au (10 tahun BELUM dicek) | Selisih yield 10 tahun − 2 tahun antarnegara meramal arah mata uang [Ang & Chen 2010; Chen & Tsang 2013]. Beda dari R10 (perubahan yield 2 tahun) |
| R27 | SELESAI, gagal. Kurs riil murah/mahal (tambahan 27 Des malam) | FRED RBxxBIS (BIS, kurs riil bulanan, 8 mata uang sejak 1994; akses dicek) | Mata uang yang kurs riilnya jauh di bawah rata-rata 5 tahunnya kembali pelan [Asness, Moskowitz & Pedersen 2013; Menkhoff dkk 2017 "Currency Value"]. Belum pernah diuji di proyek (grep: PPP, REER, kurs riil kosong). Awas: angka BIS bisa direvisi dan terbit ±pertengahan bulan berikutnya |
| R28 | SELESAI, gagal. Premi risiko varian AS (tambahan 27 Des malam) | us_VIXCLS + m5 SPXUSD / Yahoo ^GSPC | VIX kuadrat dikurangi varians nyata = imbalan takut; bila tinggi, USD melemah terhadap mata uang lain 1-4 minggu berikutnya [Londono & Zhou 2017, JFE]. Beda dari F6 (tingkat VIX): cek dulu PRADAFTAR push 22 Des |
| R29 | SELESAI, gagal. Gabungan delapan sinyal lambat, trade harian 07:00-23:00 WIB (28 Des, chat project) | hasil r10 r12 r17 r18 r21 r22 r25 r26 | Lihat Status |
| R30 | SELESAI, gagal. Arus tick (tambahan 28 Des) | tick HistData sejak 2006 (`unduh_tick.py`, ±10 menit untuk 11 tahun); arsip Exness baru mulai sekitar 2016 | Lihat Status |
| R31 | SELESAI, gagal. Ikut reaksi rilis data AS 08:30 New York (28 Des) | tanggal rilis ALFRED (`release/downloaddates?rid=..&ff=txt`, curl tanpa -A) | Lihat Status |
| R32 | SELESAI, gagal. Volume kontrak berjangka mata uang (tambahan 28 Des) | Yahoo 6E=F (akses dicek: volume harian terisi 2006-2016); 6B 6J 6A 6C 6S 6N BELUM dicek | Gerak harian dengan volume besar = pedagang butuh likuiditas, cenderung berbalik; volume kecil = tidak [Campbell, Grossman & Wang 1993]. Volume bursa asli, belum pernah dipakai di proyek. Trade keesokan harinya 07:00-23:00 WIB. Awas: volume dipakai setelah bursa tutup, dan loncat saat ganti kontrak |
| R33 | SELESAI, gagal. Hari libur satu pusat keuangan (tambahan 28 Des) | kalender libur AS, Inggris, Jepang (jpholiday + aturan tanggal; BELUM dicek) | Saat London, New York, atau Tokyo libur, pasar tipis dan harga mudah terdorong tanpa berita; geraknya kembali. Beda dari N7 push 22 Des (indeks saham sebelum libur AS). Awas jumlah: ±35 hari/tahun, dekat batas 40 |
| R34 | DATA TIDAK CUKUP (29 Des). Rilis data Inggris, Kanada, Australia (tambahan 28 Des) | kalender ONS kosong untuk 2006-2016; arsip harian StatCan baru sejak 2012; ABS menjawab 503 | Lanjutan sah R31 di jadwal yang belum dilihat: sesudah rilis data AS harga justru condong kembali, tetapi sebelum biaya hanya ±0,05R lawan biaya ±0,04R. Harapan rendah; hanya bila antrean lain habis |
| R35 | SELESAI, gagal. Ikut gerak besar bervolume tinggi (tambahan 28 Des malam) | volume CME (`r32.py unduh`), pasangan silang tanpa USD | Volume tinggi = gerak membawa informasi, jadi berlanjut [Llorente dkk 2002, saham; searah Cespa dkk 2022, FX]. **Arah ini terlihat dari kegagalan R32 C di PILIH**, jadi tidak boleh dinilai di 7 mayor 2006-2016. Pola R19 -> R20: aturan dikunci (V >= 0,25, gerak >= 1 ATR, keluar 23:00 WIB) lalu diperiksa di pasangan silang dengan volume dua kakinya. Awas: pasangan silang tidak sepenuhnya bebas dari mayor; tulis berapa sinyal yang tumpang tindih. R11B dan R20 dari pola yang sama dua-duanya gagal |
| R36 | SELESAI, gagal. Pertumbuhan open interest (tambahan 28 Des malam) | cot_*.zip (kolom open interest, sudah diunduh) | Open interest naik = uang baru masuk dan harga belum mencerminkannya [Hong & Yogo 2012, JFE]. Beda dari R12 (arah posisi spekulan). Mingguan, jadi menginap: prioritas rendah |
| R37 | SELESAI, gagal. Berita koran: risiko geopolitik & ketidakpastian kebijakan (tambahan 29 Des) | GPRD harian (matteoiacoviello.com), USEPUINDXD (FRED) | Lihat Status |
| R38 | SELESAI, gagal. Pedagang ritel Jepang di bursa Tokyo, Click 365 (tambahan 29 Des) | tfx.co.jp/kawase/document/PRT-010-CSV-003-YYYYMMDD.CSV: harian per pasangan (USDJPY EURJPY GBPJPY AUDJPY dst.), kolom terakhir volume & open interest, swap. Akses dicek: arsip mulai 14 Agu 2008, jadi PILIH = 2009-2016 (8 tahun; syarat tahun untung >= 6 dari 8 ditulis di pra-daftar) | Ritel Jepang membeli saat JPY menguat; bila kerugian menumpuk, posisi ditutup paksa: open interest anjlok bersama harga. Tekanan jual paksa habis -> harga kembali [Brunnermeier & Pedersen 2009, RFS]. Sinyal dari hari D, trade D+1 07:00-23:00 WIB. Data posisi ritel belum pernah dipakai di proyek. Awas: open interest = jumlah total, bukan beli/jual terpisah; ±2.100 berkas kecil, unduh pelan; hitung jumlah kejadian SEBELUM menulis ambang |
| R39 | Modal dealer besar (tambahan 29 Des) | zhiguohe.net He_Kelly_Manela_Factors_daily (berkas ada s.d. Jun 2025; isi BELUM dicek; **data berhenti, jadi mesinnya tidak bisa dipasang**) | Modal dealer turun -> kemampuan menanggung risiko turun -> imbalan memegang mata uang berisiko naik [He, Kelly & Manela 2017, JFE]. Bergerak lambat dan menginap: prioritas rendah |
| R40 | TIDAK LAYAK (30 Des, tanpa angka hasil). Hari Fed membeli obligasi (tambahan 29 Des malam) | markets.newyorkfed.org/api/tsy/all/results/summary/search.json?startDate=..&endDate=.. (akses & jumlah dicek: hari beli 2009: 109, 2010: 63, 2011: 166, 2012: 172, 2013: 212, 2014: 147; hampir kosong 2006-2008 dan 2015-2016) | Fed membeli obligasi 10:15-11:00 New York pada jadwal yang diumumkan sebelumnya; uang baru masuk ke dealer -> USD melemah dan aset berisiko naik di jam itu. Kebalikan arus R16 (lelang). Awas: PILIH hanya 2009-2014 (6 tahun, syarat tahun untung >= 4 ditulis di pra-daftar); hampir tiap hari terjadi sehingga perlu pembanding hari tanpa pembelian; jadwal bulanan harus dianggap diketahui lebih dulu (yang di API adalah hasilnya); di musim dingin lelang selesai tepat 23:00 WIB, jadi masuk sebelum lelang |
| R41 | SELESAI, gagal. Ketakutan ekor saham AS (tambahan 29 Des malam) | cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv (sejak 1990) dan VVIX_History.csv (sejak Mar 2006); akses dicek | Harga perlindungan terhadap jatuhnya saham naik saat VIX belum bergerak = pelaku besar membeli perlindungan diam-diam -> JPY/CHF menguat sesudahnya. Beda dari F6 dan R28 (tingkat VIX dan premi varians), tetapi satu rumpun: harapan rendah |
| R42 | SELESAI, gagal. Tegangnya pendanaan dolar dari poin swap harian (tambahan 29 Des malam) | kolom swap di berkas Click 365 (`r38.py unduh`, sejak Agu 2008) dikurangi selisih bunga resmi AS-Jepang | Biaya meminjam dolar lewat pasar valas di atas bunga resmi = dolar langka -> USD menguat [Du, Tepper & Verdelhan 2018, JF; Avdjiev dkk 2019]. Beda dari R21 (jumlah commercial paper mingguan): ini harga, harian. Awas: poin swap akhir pekan/libur memuat beberapa hari sekaligus; kualitas data BELUM dicek |
| R43 | Bayaran gejolak mata uang (tambahan 30 Des) | FRED EVZCLS (gejolak tersirat opsi EUR/USD, harian Nov 2007 - 11 Mar 2025; akses dicek. **Data berhenti Mar 2025, jadi mesinnya tidak bisa dipasang** kecuali ada pengganti; BPVIX/JYVIX di CBOE ditolak 403) | Mata uang yang perlindungannya murah dibanding gejolak nyatanya cenderung menguat [Della Corte, Ramadorai & Sarno 2016, JFE]. Hanya satu pasangan. Prioritas rendah |
| R44 | SELESAI, gagal. Hari Bank Jepang (BOJ) membeli obligasi (tambahan 30 Des malam) | boj.or.jp/en/statistics/boj/fm/ope/m_release/YYYY/ (berkas bulanan; daftar dicek: lengkap 2003 - Nov 2026, jadi ada di kesepuluh tahun UJI). Format berganti: htm 2002-2009, pdf 2010 - Mei 2013, zip Jun 2013-2016, xlsx sesudahnya. Hanya satu berkas xlsx yang sudah dibuka: tabel pembelian obligasi ada; **htm, pdf, zip BELUM dicoba dibaca** | BOJ mengumumkan pembelian obligasi pemerintah sekitar 10:10 Tokyo (08:10 WIB) di hari tertentu: uang baru masuk dan yield tertahan -> JPY melemah; jumlah dipotong dari pembelian sebelumnya -> JPY menguat. Harian, bisa ditutup 23:00 WIB. Beda dari R40 (Fed, tahun UJI kurang) dan R11/R11B (keputusan suku bunga). Awas: jam pengumuman belum dicek ke sumber; hampir tiap hari sejak 2013 sehingga perlu pembanding hari tanpa pembelian; uji PEMBACA berkas dulu, hitung jumlah hari per tahun, baru tulis pra-daftar |
| R45 | SELESAI, gagal. Posisi dealer, manajer aset, dan dana spekulatif terpisah (tambahan 30 Des malam) | CFTC Traders in Financial Futures: fin_fut_txt_2006_2016.zip (akses dicek, terbuka) + fut_fin_txt_YYYY.zip | Laporan lama (R12, F5) mencampur manajer aset dengan dana spekulatif. Manajer aset pelan dan searah berminggu-minggu; dana spekulatif mudah dipaksa keluar. Mingguan dan serumpun R12/R36: harapan rendah |
| R46 | SELESAI, gagal. Laporan persediaan minyak AS, Rabu 10:30 New York (tambahan 30 Des malam) | EIA (akses BELUM dicek) + m5 WTI, USDCAD, CADJPY | Kabar persediaan mengubah harga minyak dalam menit; CAD lebih lambat karena tidak semua pedagang mata uang memantaunya. Beda dari R13 (gerak minyak tanpa jadwal). Awas: ±52 kejadian/tahun, WTI baru mulai Nov 2010 sehingga PILIH pendek; reaksi rilis data (R31) dan minyak -> CAD (R13) sama-sama gagal: harapan rendah |
| R47 | SELESAI, gagal. Bursa saham Tiongkok tutup -> AUD/NZD (31 Des malam) | Yahoo 000001.SS, ^HSI | Lihat Status |
| R48 | SELESAI, gagal (3 Jan 2027). Arus asing harian di bursa Taiwan | twse.com.tw rwd/en/fund/BFI82U?type=day&dayDate=YYYYMMDD&response=json: beli bersih investor asing per hari. Akses dicek: 2006 dan 2026 menjawab; satu dari empat permintaan berjeda 3 detik mendapat halaman blokir, jadi unduh jauh lebih pelan dan ulangi yang gagal. Kelengkapan BELUM dicek | Investor asing masuk dan keluar dari saham Asia berhari-hari berturut-turut; arus masuk = selera risiko naik -> AUD/NZD menguat, JPY melemah. Angka terbit sore waktu Taipei (jam persis BELUM dicek), jadi trade D+1 07:00-23:00 WIB. Harian dan bisa ditutup 23:00. Beda dari R18 (arus investor Jepang, mingguan) dan R38 (ritel) |
| R49 | Simpanan obligasi bank sentral asing di Fed (tambahan 31 Des malam) — **berikutnya** | FRED WSEFINTL1 dan WMTSECL1, mingguan sejak Des 2002 s.d. sekarang (akses dicek) | Simpanan naik = bank sentral asing baru membeli dolar untuk menahan mata uangnya, lalu menukar sebagian ke EUR/AUD/JPY; simpanan turun = dolar dijual. Belum pernah dipakai. Mingguan, jadi satu rumpun dengan R21/R23: harapan rendah |
| R50 | Persediaan obligasi dealer utama AS (tambahan 31 Des malam) | markets.newyorkfed.org/api/pd (daftar seri terbuka, 1.539 seri; definisi seri berganti beberapa kali, sambungannya BELUM dicek) | Persediaan dealer penuh = kemampuan menanggung risiko habis -> dolar lebih mahal dipinjam -> USD menguat. Pengganti R39 karena datanya masih terbit. Mingguan: harapan rendah |
| R15 | Gabungan | pelengkap yang lolos | TRIO + pelengkap, risiko rata, `trio.mesin_akhir()` |

Boleh mengganti urutan atau menambah keluarga bila ada alasan ekonomi tertulis di pra-daftar.

Catatan data (25 Des): AUDJPY HistData 2012 hanya berisi 7-22 Okt; WTIUSD jarang sejak Des 2023; indeks & WTI mulai Nov 2010, XAG Mei 2009. Sebelum menulis pra-daftar, cek juga `riset/push_2026_12_22/PRADAFTAR*.md` (banyak ide indeks & arus dana sudah diuji di sana). Persiapan data ±22 menit.

## Status
| Kode | Sesi | Hasil |
|---|---|---|
| R10 | 24 Des 13:23 | GAGAL di PILIH: 12 varian, terbaik A10/5 Sharpe +0,40 (syarat 0,70). Kurs dan yield bergerak di hari yang sama; sisanya habis. UJI tersegel |
| R11 | 24 Des 13:23 | GAGAL gerbang jumlah: "ikut reaksi 24 jam" Sharpe +1,00, PF 2,04, 9/11 tahun, tetapi 14,5 keputusan/tahun (syarat 15). UJI tersegel |
| R11B | 24 Des 19:23 | GAGAL gerbang 1: BoC+RBA+SNB sendiri Sharpe −0,11, PF 0,91, 4/10 tahun (99 keputusan). "Ikut reaksi" DITUTUP. RBNZ tidak dipakai (jadwal resmi tidak bisa dibaca). UJI tersegel |
| R12 | 24 Des 19:23 | GAGAL di PILIH: 12 varian, terbaik B H2 Sharpe +0,20. Melawan posisi ekstrem rugi di 8 dari 8 varian; arah tidak boleh dibalik. UJI tersegel |
| R13 | 25 Des 13:23 | GAGAL di PILIH: 12 varian, terbaik perak -> AUD/NZD W120 Sharpe +0,03. Indeks -> JPY/AUD −0,11..−0,61; minyak -> CAD −0,70..−1,59. FX yang belum menyusul tidak menyusul. UJI tersegel |
| R14 | 25 Des 13:23 | GAGAL di PILIH: 12 varian, semua minus. Candle pembuka −0,09, balik gap −0,46..−0,98, selisih USTEC-US500 −1,64..−4,61. UJI tersegel |
| R16 | 25 Des 19:23 | GAGAL di PILIH: 12 varian, terbaik B 24 jam (jual USD sesudah lelang) Sharpe +0,36, PF 1,13, 8/11 tahun; tetangga lain minus. UJI tersegel |
| R17 | 25 Des 19:23 | GAGAL di PILIH: data fix lengkap 2006-2016, 8 varian, terbaik kejutan 5 hari Sharpe +0,06; kejutan hari ini −0,32..−0,80. UJI tersegel |
| R18 | 26 Des 13:23 | GAGAL gerbang Sharpe: 12 varian, terbaik A H2 (ikut arus keluar 4 minggu, tahan 2 minggu) Sharpe +0,60 (syarat 0,70), PF 1,32, 8/11 tahun; empat varian A rata +0,52..+0,60. Hasil PILIH paling merata sejauh ini, tetap gagal. UJI tersegel |
| R19 | 26 Des 13:23 | GAGAL di PILIH (data efektif 2008-2016): 8 varian, semua minus −0,40..−1,35. Sisa gerak tanpa sebab umum berlanjut, tidak menutup. Arah tidak dibalik di data ini. UJI tersegel |
| R20 | 26 Des 19:23 | GAGAL: varian utama Sharpe −0,62, PF 0,87, 4/11 tahun; ketiga tetangga juga minus. "Ikut sisa" DITUTUP, juga untuk AUDNZD/AUDCAD. UJI tersegel |
| R21 | 26 Des 19:23 | GAGAL di PILIH: 8 varian, terbaik A ambang 0,5 Sharpe +0,41, PF 1,13, 6/11 tahun. Arah sesuai makalah tetapi terlalu lemah. UJI tersegel |
| R22 | 27 Des 13:23 | LOLOS PILIH, GAGAL UJI (pembukaan #1). Koreksi: F024 ternyata SUDAH diuji 22 Des (K5, gagal), jadi R22 = pemeriksaan K6 (ikut negara yang sahamnya unggul) di 2006-2010 & pasangan baru. PILIH A 12 bln Sharpe +0,93, PF 1,21, 10/11 tahun; UJI +0,28, PF 1,06, 7/10 tahun (syarat 0,50 dan 1,10). Efek menyusut. Varian B/C tidak boleh dibuka |
| R24 | 27 Des 13:23 | GAGAL di PILIH: 6 varian, semua minus −0,27..−3,14; sebelum biaya pun ±0. UJI tersegel |
| R25 | 27 Des 19:23 | GAGAL di PILIH: 9 varian, terbaik "komoditas dunia 26 minggu" -> AUD/NZD/CAD lawan JPY/EUR/CHF Sharpe +0,42, PF 1,12, 9/11 tahun; varian utama 13 minggu +0,01. Komoditas dan kurs bergerak di minggu yang sama, sisanya habis (mirip R10). UJI tersegel |
| R26 | 27 Des 19:23 | GAGAL di PILIH: 9 varian (10 thn − 3 bln, data OECD bulanan karena yield harian AUD/NZD tidak ada), semua minus −0,10..−0,85. UJI tersegel |
| R29 | 28 Des (chat project) | GAGAL di PILIH: 4 varian, utama Sharpe −0,07, PF 0,99, 4/11 tahun; tahan 24 jam −0,41. Delapan sinyal makro digabung tetap tidak menutup biaya. UJI tersegel |
| R30 | 28 Des 13:23 | GAGAL di PILIH: 12 varian, semua minus −0,19..−0,80 (utama −0,80); sebelum biaya ±0. Arah kuotasi tick tidak menuntun harga, diikuti maupun dibalik. UJI tersegel |
| R31 | 28 Des 13:23 | GAGAL di PILIH: 12 varian, semua minus −0,13..−1,55 (utama −1,40, 0/11 tahun). Reaksi rilis data AS tidak berlanjut. UJI tersegel |
| R32 | 28 Des 19:23 | GAGAL di PILIH: 12 varian, semua minus −0,12..−1,15 (utama −0,55, 4/11 tahun). Volume rendah -> pembalikan esok hari ±0 sebelum biaya; volume tinggi -> gerak justru berlanjut, arah tidak dibalik (lihat R35). UJI tersegel |
| R33 | 28 Des 19:23 | GAGAL di PILIH: 8 varian, terbaik +0,12, utama −0,13. Hanya ±33 tanggal/tahun, jadi gerbang jumlah pun tidak mungkin lolos (kurang hitung saat merancang). UJI tersegel |
| R35 | 29 Des 13:23 | GAGAL di PILIH: aturan terkunci Sharpe +0,09, PF 1,03; bagian yang tidak menumpang mayor −0,13. Pembanding volume RENDAH malah berlanjut lebih kuat (+0,31), jadi volume bukan penyebabnya. "Volume CME" DITUTUP di kedua arah. UJI tersegel |
| R34 | 29 Des 13:23 | DATA TIDAK CUKUP: tanggal rilis 2006-2016 tidak bisa dibaca di ONS, StatCan (baru sejak 2012), ABS. Tidak ada angka yang dihitung |
| R37 | 29 Des 13:23 | GAGAL di PILIH: 12 varian, semua minus −0,35..−1,32 (utama GPR −0,81, 3/10 tahun); sebelum biaya paling besar +0,005R. Berita koran sudah basi keesokan harinya. UJI tersegel |
| R38 | 29 Des 19:23 | GAGAL di PILIH (2009-2016): 8 varian, utama Sharpe −0,20, terbaik "ritel melawan gerak 10% -> ikut gerak" +0,36, PF 1,10, 6/8 tahun, tetangganya rugi. Sesudah jual paksa harga tidak kembali. UJI tersegel |
| R28 | 29 Des 19:23 | GAGAL di PILIH: 8 varian, utama Sharpe +0,01, lainnya +0,01..−0,49. Premi varians tidak menuntun trade harian. UJI tersegel |
| R40 | 30 Des 13:23 | TIDAK LAYAK, tidak dijalankan: pembelian rutin Fed di masa UJI hanya ada ±5 tahun (2019-2022, 2026), jadi syarat 7 dari 10 tahun mustahil. Hanya jumlah hari yang dihitung |
| R42 | 30 Des 13:23 | GAGAL di PILIH (2009-2016): 8 varian, terbaik sekaligus utama Sharpe +0,18, PF 1,06, 5/8 tahun; lainnya +0,04..−0,61. Kelangkaan dolar bergerak bersama kurs, tidak mendahului. UJI tersegel |
| R41 | 30 Des 13:23 | GAGAL di PILIH (2007-2016): 8 varian, utama −0,38, terbaik VVIX 5 hari -> JPY +0,27, PF 1,10, 6/10 tahun, tetangganya rugi. UJI tersegel |
| R36 | 30 Des 19:23 | GAGAL di PILIH: 8 varian, utama Sharpe −0,09, PF 0,99, 5/11 tahun; terbaik "open interest 52 minggu, tahan seminggu" +0,24, PF 1,08, 7/11 tahun, tetangganya minus. Arah sesuai dugaan (+0,011R per hari) tetapi lebih kecil dari biaya 0,014R. UJI tersegel |
| R27 | 30 Des 19:23 | GAGAL di PILIH: 8 varian, semua minus −0,06..−1,44 (utama −1,16, 2/11 tahun); sebelum biaya ±0. UJI tersegel |
| R44 | 31 Des 13:23 | GAGAL di PILIH: berkas BOJ 2006-2016 terbaca lengkap (45-121 hari pembelian/tahun), 4 varian, semua minus −0,39..−1,41 (utama −0,39, 4/11 tahun); sebelum biaya pun minus dan tidak lebih baik daripada hari tanpa pembelian. UJI tersegel |
| R45 | 31 Des 13:23 | GAGAL di PILIH (2008-2016): 8 varian, utama Sharpe −0,23, PF 0,96, 4/9 tahun; terbaik "manajer aset melawan dana spekulatif, 13 minggu, menginap" +0,48, PF 1,19, 7/9 tahun, tetangganya rugi. Varian harian +0,005..+0,010R lawan biaya 0,013R. UJI tersegel |
| R46 | 31 Des 19:23 | GAGAL di PILIH (2011-2016): 6 varian, utama (sesudah laporan API) Sharpe +0,11, PF 1,04, 2/6 tahun; lainnya −0,03..−0,67. Arah benar (+0,036R sebelum biaya, hari biasa +0,004R) tetapi biaya 0,029R. UJI tersegel |
| R47 | 31 Des 19:23 | GAGAL di PILIH: 8 varian, semua minus −0,38..−1,05 (utama −0,38, 4/11 tahun); sebelum biaya ±0. UJI tersegel |
| R48 | 3 Jan 03:18 | GAGAL di PILIH: 8 varian; utama H B US Sharpe +0,36, PF 1,11, 6/11 tahun; sebelum biaya +0,04R, biaya 0,017R. UJI tersegel |
| Penutup | 31 Des 19:23 | **BELUM KETEMU**, lihat bagian Penutup. Sisa antrean: R48 (berikutnya), R49, R50, R23; R39 & R43 tidak bisa dipasang karena datanya berhenti |

## Sesudah 31 Desember (pemilik, 28 Des 2026: cari terus sampai ketemu yang paling bagus)
1. Pencarian tidak punya batas tanggal. Sejak 1 Januari dikerjakan sesi Riset Bot FX (Rab & Min dini hari), satu keluarga per sesi. Sesi tambahan harian menunggu izin pemilik.
2. **Bisa dipasang**: mesin harus masuk dan keluar di hari yang sama, tutup paling lambat 23:00 WIB (aturan pemilik). Mesin yang menginap boleh dicatat, tetapi bukan KETEMU tanpa izin pemilik.
3. **Standar 2027**: selain T1-T8, mesin dinilai juga terhadap PF ≥ 1,5, win rate ≥ 45%, pertumbuhan ≥ 11% per tahun. KETEMU = T1-T8 lolos; standar 2027 dilaporkan apa adanya.
4. **Makin banyak dicoba, makin ketat**: sesudah pembukaan UJI ke-6, syarat Sharpe UJI naik dari 0,5 menjadi 0,7, dan ke-12 menjadi 0,9. Paling banyak 2 pembukaan per bulan. Data sejak 14 Nov 2026 hanya untuk uji maju.
5. Utamakan sumber data yang belum pernah dipakai. Keluarga makro mingguan (R23, R27, R28) prioritas rendah sejak R29 gagal.
6. Ide habis = tulis 3 ide baru beserta alasan ekonominya, jangan mengulang yang gagal dengan nama lain.
7. Aturan 31 Maret untuk bot live tetap: belum lolos -> bot live berhenti. Pencarian mesin tidak ikut berhenti.

## Penutup 31 Desember 2026: BELUM KETEMU
Tidak ada mesin, sendiri maupun sebagai pelengkap TRIO, yang lolos T1-T8 pada 2015-2026.

**Yang diuji.** 42 keluarga: R1-R9 (24 Des pagi) dan 33 keluarga R10-R47 (24-31 Des). R34 (data tidak cukup) dan R40 (tidak layak) tidak dijalankan.
- Lolos PILIH lalu dibuka di UJI: 2 (R8 mesin belajar +1,01; R22 ikut saham unggul +0,93). R9 (R8 + data makro, +0,93) tidak dibuka karena tidak menambah apa pun pada R8. R8 dan R22 gagal di UJI (−0,40 dan +0,28).
- Paling dekat di antara yang gagal di PILIH: R11 reaksi bank sentral +1,00 (hanya 14,5 kejadian per tahun; gagal diulang di bank lain, R11B), R18 arus modal Jepang +0,60, R45 manajer aset +0,48 (menginap), R25 komoditas +0,42, R21 pendanaan dolar +0,41, R10 yield 2 tahun +0,40.
- Pembukaan UJI: **1 dari 6** dalam agenda ini (R22), ditambah R8 sebelum agenda. Susunan TRIO + pelengkap: **0 dari 2**, karena tidak pernah ada pelengkap yang sah.
- Pola yang berulang: sebelum biaya hasilnya umumnya sekitar nol, atau arahnya benar tetapi untungnya (±0,01-0,04R per trade) tidak lebih besar daripada biaya (±0,01-0,06R). Dugaan sebabnya: data umum sudah masuk harga sebelum kita bisa masuk.

**Mesin terbaik: TRIO + monitor** (0,75% per trade; dihitung ulang 31 Des dengan `trio.py nilai`, 2015 - Nov 2026)
| Target | Syarat | Biaya normal | Stres (+0,05R per trade) |
|---|---|---|---|
| T1 tahun minus | 0 | GAGAL: 2023 −12,5% | GAGAL: 2019, 2021, 2023, 2025 |
| T2 adaptif | walk-forward + monitor | SEBAGIAN: monitor ada; aturan tetap, belum ada walk-forward khusus TRIO | – |
| T3 PF | > 1,1 | lolos 1,31 | GAGAL 1,09 |
| T4 win rate | >= 40% | lolos 57% | lolos 53% |
| T5 pertumbuhan | >= 10%/tahun | lolos +11,1% | GAGAL +3,4% |
| T6 drawdown | <= 20% | lolos 16,9% | GAGAL 26,2% |
| T7 rugi beruntun | <= 10 | GAGAL 11 | GAGAL 11 |
| T8 frekuensi + susulan | >= 3/minggu | lolos 4,3/minggu, ada susulan | lolos |

Standar 2027: win rate 57% dan pertumbuhan 11,1% terpenuhi, PF 1,31 belum (syarat 1,5).

**Uji maju Kuartal 1 2027**: hanya TRIO, sudah berjalan di bayangan sejak 24 Des (per data 30 Des: 1 trade tutup, −0,13%; belum bisa dinilai). Syarat terkunci di PRADAFTAR.md: >= 30 trade dan >= 8 minggu, total > 0, PF > 1,1, DD <= 10%, rugi beruntun <= 10, lebih baik daripada bot FX live. Lulus uji maju **tidak** menghapus gagal T1: 2023 tetap minus di sejarah.

**Usulan Januari**
1. R48 lebih dulu (harian, bisa tutup 23:00 WIB, sumber data baru), lalu R49, R50, R23. Satu keluarga per sesi Riset Bot FX.
2. Catat biaya nyata TRIO per trade di bayangan (spread dan selip saat masuk dan keluar). TRIO rapuh terhadap biaya, jadi ini menentukan nasibnya lebih daripada ide baru. Ini pengukuran, bukan melonggarkan uji stres.
3. Mesin baru harus lolos paling lambat 27 Januari supaya 8 minggu uji maju selesai sebelum 31 Maret. Lewat dari itu pencarian tetap jalan, tetapi tidak menolong keputusan 31 Maret.
4. Syarat tidak dilonggarkan: setelah 42 keluarga, peluang lolos karena kebetulan makin besar. Aturan 31 Maret tetap: belum lolos -> bot FX live berhenti dan modal pindah ke bot yang lolos.
