"""KALENDER EKONOMI (1 Jan 2027): jadwal rilis dengan dampak, angka sebelumnya, perkiraan, dan hasil untuk kalender forex dan kripto.

Sumber: biquote.io/api/calendar (gratis, tanpa kunci; ketentuannya per 30 Sep 2026 mengizinkan data ditampilkan dan disimpan untuk produk sendiri,
melarang menjual ulang data mentahnya). Yang disimpan di sini sudah disaring, diterjemahkan, dan diberi aturan arah.
Hasil: web/data/hp-ekonomi.json {dibuat, j: {kode: [judul, kelompok, arah, penjelasan, satuan, desimal]}, k: [penjelasan],
  a: [[detik UTC, kode, mata uang, dampak 0-3, hasil, perkiraan, sebelumnya, bulan data, jam pasti 1/0]], h: {kode: [[detik, hasil, perkiraan]]}}
Arah: 1 = angka lebih tinggi dari perkiraan cenderung menguatkan mata uangnya, -1 = melemahkan, 0 = tidak jelas.
Gagal mengambil = berkas lama dibiarkan. Pakai: python alat/kalender_ekonomi.py [--uji berkas.json]"""
import datetime as dt, json, os, re, sys, time, urllib.request
AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KE = os.path.join(AKAR, "web/data/hp-ekonomi.json")
NEG = "US,EU,DE,GB,JP,AU,CA,NZ,CH"; MUNDUR, MAJU, RIWAYAT = 35, 85, 13
NAMA = dict(US="Amerika Serikat", EU="zona euro", DE="Jerman", GB="Inggris", JP="Jepang", AU="Australia", CA="Kanada", NZ="Selandia Baru", CH="Swiss")

# penjelasan singkat untuk pembaca awam
K = dict(
    bunga="Bunga acuan yang ditetapkan bank sentral. Bunga yang lebih tinggi biasanya menarik dana masuk ke mata uang itu.",
    pers="Penjelasan langsung dari pimpinan bank sentral. Nada bicaranya tentang bunga berikutnya sering lebih menggerakkan pasar daripada keputusannya.",
    notulen="Catatan pembicaraan rapat bank sentral. Dipakai pasar untuk menebak langkah bunga berikutnya.",
    pidato="Pidato pejabat bank sentral. Dampaknya bergantung pada petunjuk tentang arah bunga; sering kali tidak ada yang baru.",
    cpi="Kenaikan harga barang dan jasa yang dibayar konsumen. Inflasi yang tinggi membuat bank sentral cenderung menaikkan atau menahan bunga.",
    inti="Inflasi tanpa makanan dan energi, yang harganya mudah naik turun. Bank sentral memakainya untuk melihat arah harga yang sebenarnya.",
    pce="Ukuran inflasi yang dipakai The Fed sebagai sasaran 2%.",
    ppi="Perubahan harga di tingkat produsen. Sering menjadi petunjuk awal inflasi konsumen.",
    harap="Inflasi yang diperkirakan warga atau pelaku usaha. Bila naik, tekanan untuk menaikkan bunga ikut naik.",
    nfp="Jumlah pekerjaan baru di luar pertanian. Ini salah satu data yang paling menggerakkan dolar, emas, dan kripto.",
    kerja="Perubahan jumlah orang yang bekerja. Lapangan kerja yang tumbuh menandakan ekonomi kuat.",
    nganggur="Bagian angkatan kerja yang belum mendapat pekerjaan. Angka yang lebih tinggi berarti ekonomi melemah, jadi arahnya terbalik.",
    klaim="Jumlah orang yang mengajukan tunjangan pengangguran. Angka yang lebih tinggi berarti pasar kerja melemah, jadi arahnya terbalik.",
    lowongan="Jumlah lowongan kerja yang belum terisi. Lowongan yang banyak menandakan perusahaan masih mencari pekerja.",
    upah="Kenaikan upah. Upah yang naik cepat bisa mendorong inflasi.",
    pdb="Pertumbuhan seluruh kegiatan ekonomi, ukuran paling luas untuk kesehatan ekonomi sebuah negara.",
    pmi="Survei manajer pembelian. Di atas 50 berarti kegiatan usaha bertambah, di bawah 50 berarti berkurang.",
    survei="Survei keadaan usaha. Angka yang naik berarti pelaku usaha melihat keadaan membaik.",
    industri="Perubahan hasil produksi pabrik, tambang, dan listrik.",
    pesanan="Pesanan barang ke pabrik, petunjuk produksi beberapa bulan ke depan.",
    ritel="Perubahan nilai penjualan toko. Belanja konsumen adalah penggerak terbesar ekonomi.",
    belanja="Perubahan pengeluaran rumah tangga.",
    yakin="Survei keyakinan konsumen. Konsumen yang yakin cenderung lebih banyak berbelanja.",
    dagang="Selisih ekspor dan impor. Surplus yang membesar berarti permintaan terhadap mata uangnya bertambah.",
    berjalan="Selisih perdagangan, jasa, dan pendapatan dengan negara lain.",
    rumah="Keadaan pasar perumahan, yang peka terhadap perubahan bunga.",
    harga_rumah="Perubahan harga rumah.",
    minyak="Perubahan persediaan minyak mentah Amerika Serikat. Persediaan yang naik menekan harga minyak, dan ikut memengaruhi dolar Kanada.",
    gas="Perubahan persediaan gas alam Amerika Serikat.",
    proyeksi="Perkiraan pejabat The Fed tentang bunga, inflasi, dan pertumbuhan beberapa tahun ke depan.",
    laporan="Laporan bank sentral tentang keadaan ekonomi dan arah kebijakannya.",
    temu="Pertemuan pejabat. Waktu dan isinya bisa berubah.",
    modal="Belanja perusahaan untuk mesin, gedung, dan peralatan.",
    susu="Harga rata-rata lelang susu dunia. Susu adalah ekspor terbesar Selandia Baru.",
    libur="Bank tutup, sehingga perdagangan mata uangnya biasanya lebih sepi.",
)
# (pola nama, judul, kelompok, arah, penjelasan); yang pertama cocok dipakai. Nama yang tidak cocok: tinggi dan sedang tetap tampil apa adanya, rendah dibuang.
BUANG = r"Auction|Tender|Net Positions|n\.s\.a|Statement|Marginal Lending|ECB Interest Rate Decision|Vote |L Money|Chart Pack|Bulletin|Capex$|WASDE|TIC |Supervisory|Bbk Monthly|Loan Officer|Corporate Profits|GDP Sales|CPI excl\. (Energy|Tobacco)|4-Week|DMP|Contribution|Cushing|Distillate|Heating|Refinery|Crude Oil Imports|Gasoline Production|Total Rig|12-Months|^(Core )?CPI( s\.a\.)?$|Business Conditions$|Fed (Capex|Prices|New)|Adjusted|^Jobseekers|Real PCE|Cost of|Hearings|Gfk|Foreign Sec"
T = [
    (r"Fed Interest Rate Decision", "Keputusan suku bunga The Fed", "bunga", 1, "bunga"), (r"ECB Deposit", "Keputusan suku bunga ECB", "bunga", 1, "bunga"),
    (r"(BoE|BoJ|BoC|RBA|RBNZ|SNB) Interest Rate", r"Keputusan suku bunga \1", "bunga", 1, "bunga"),
    (r"FOMC Press", "Konferensi pers The Fed", "bunga", 1, "pers"), (r"(ECB|BoJ|BoC|RBA|RBNZ|SNB|BoE).*(Press|News) Conference", r"Konferensi pers \1", "bunga", 1, "pers"),
    (r"FOMC Economic Proj", "Proyeksi ekonomi The Fed", "bunga", 1, "proyeksi"), (r"FOMC Minutes", "Notulen rapat The Fed", "bunga", 1, "notulen"),
    (r"BoE FPC", "Notulen stabilitas keuangan BoE", "bunga", 0, "notulen"), (r"MPC Meeting Minutes", "Notulen rapat BoE", "bunga", 1, "notulen"), (r"ECB Monetary Policy Meeting Accounts", "Notulen rapat ECB", "bunga", 1, "notulen"), (r"BoJ Monetary Policy Meeting Minutes", "Notulen rapat BoJ", "bunga", 1, "notulen"), (r"BoJ Summary of Opinions", "Ringkasan pendapat rapat BoJ", "bunga", 1, "notulen"),
    (r"(BoE|BoC) Monetary Policy Report", r"Laporan kebijakan moneter \1", "bunga", 1, "laporan"), (r"BoJ Outlook", "Laporan prospek ekonomi BoJ", "bunga", 1, "laporan"), (r"SNB Monetary Policy Assessment", "Penilaian kebijakan moneter SNB", "bunga", 1, "laporan"), (r"Beige Book", "Laporan keadaan ekonomi daerah The Fed (Beige Book)", "bunga", 0, "laporan"), (r"Financial Stability", "Laporan stabilitas keuangan", "bunga", 0, "laporan"), (r"Non-monetary Policy Meeting", "Rapat ECB tanpa keputusan bunga", "bunga", 0, "temu"),
    (r"Speech", None, "pidato", 1, "pidato"), (r"Eurogroup", "Pertemuan menteri keuangan zona euro", "pidato", 0, "temu"), (r"EU Leaders", "Pertemuan pemimpin Uni Eropa", "pidato", 0, "temu"), (r"Budget$|Autumn Forecast", "Pernyataan anggaran pemerintah Inggris", "pidato", 0, "temu"),
    # inflasi
    (r"^Core PCE", "Inflasi PCE inti", "inflasi", 1, "pce"), (r"^PCE", "Inflasi PCE", "inflasi", 1, "pce"), (r"Dallas Fed Trimmed", "Inflasi PCE rata-rata terpangkas", "inflasi", 1, "pce"), (r"Cleveland Fed", "Inflasi median", "inflasi", 1, "inti"),
    (r"2-Year Inflation Expectations", "Perkiraan inflasi dua tahun", "inflasi", 1, "harap"), (r"Michigan 5-Year", "Perkiraan inflasi lima tahun (Michigan)", "inflasi", 1, "harap"), (r"Michigan Inflation", "Perkiraan inflasi setahun (Michigan)", "inflasi", 1, "harap"), (r"Inflation Expectations", "Perkiraan inflasi konsumen", "inflasi", 1, "harap"), (r"Consumer Price Expectations", "Perkiraan harga menurut konsumen", "inflasi", 1, "harap"), (r"Selling Price Expectations", "Perkiraan harga jual industri", "inflasi", 1, "harap"),
    (r"Tokyo CPI excl", "Inflasi Tokyo tanpa makanan segar dan energi", "inflasi", 1, "inti"), (r"Tokyo Core", "Inflasi inti Tokyo", "inflasi", 1, "inti"), (r"Tokyo CPI", "Inflasi Tokyo", "inflasi", 1, "cpi"), (r"CPI excl", "Inflasi tanpa makanan segar dan energi", "inflasi", 1, "inti"),
    (r"(Trimmed|Trimmed Mean) (Core )?CPI|Trimmed CPI", "Inflasi rata-rata terpangkas", "inflasi", 1, "inti"), (r"Median", "Inflasi median", "inflasi", 1, "inti"), (r"Common CPI", "Inflasi komponen umum", "inflasi", 1, "inti"), (r"Services Inflation", "Inflasi jasa", "inflasi", 1, "inti"),
    (r"^Core (CPI|Inflation)", "Inflasi inti (CPI)", "inflasi", 1, "inti"), (r"^(CPI|Inflation Rate)", "Inflasi (CPI)", "inflasi", 1, "cpi"), (r"^HICP", "Inflasi versi Uni Eropa (HICP)", "inflasi", 1, "cpi"), (r"Retail Price Index|Shop Price", "Harga eceran", "inflasi", 1, "cpi"), (r"Food Price", "Harga pangan", "inflasi", 1, "cpi"),
    (r"^Core PPI|PPI Core", "Harga produsen inti (PPI)", "inflasi", 1, "ppi"), (r"PPI Input", "Harga bahan baku produsen", "inflasi", 1, "ppi"), (r"PPI|Corporate Goods Price|Wholesale Price", "Harga produsen (PPI)", "inflasi", 1, "ppi"), (r"Corporate Services Price", "Harga jasa perusahaan", "inflasi", 1, "ppi"), (r"RMPI", "Harga bahan mentah", "inflasi", 1, "ppi"), (r"Import Price Index excl", "Harga impor tanpa minyak", "inflasi", 1, "ppi"), (r"Import Price", "Harga impor", "inflasi", 1, "ppi"), (r"Export Price", "Harga ekspor", "inflasi", 1, "ppi"), (r"GDP.*Price", "Inflasi dalam PDB", "inflasi", 1, "cpi"), (r"Commodity Price", "Harga komoditas ekspor", "inflasi", 1, "ppi"),
    # tenaga kerja
    (r"ADP", "Pekerjaan baru swasta (ADP)", "kerja", 1, "kerja"), (r"^Nonfarm Payrolls", "Pekerjaan baru di luar pertanian (NFP)", "kerja", 1, "nfp"), (r"Private Nonfarm", "Pekerjaan baru swasta", "kerja", 1, "nfp"), (r"Government Payrolls", "Pekerjaan baru pemerintah", "kerja", 1, "kerja"), (r"Manufacturing Payrolls", "Pekerjaan baru pabrik", "kerja", 1, "kerja"), (r"HMRC", "Perubahan jumlah karyawan", "kerja", 1, "kerja"),
    (r"Full-Time", "Perubahan pekerja penuh waktu", "kerja", 1, "kerja"), (r"Part-Time", "Perubahan pekerja paruh waktu", "kerja", 1, "kerja"), (r"ISM.*Employment", None, "kerja", 1, "pmi"), (r"Philadelphia Fed Employment", "Tenaga kerja pabrik Philadelphia", "kerja", 1, "survei"), (r"Employment Trends", "Indeks tren tenaga kerja", "kerja", 1, "kerja"), (r"Employment (Cost|Wages|Benefits)|Labou?r Cost|Wage Costs|Unit Labor", "Biaya tenaga kerja", "kerja", 1, "upah"),
    (r"^Employment (Change|Level)", "Perubahan jumlah pekerja", "kerja", 1, "kerja"), (r"Initial Jobless", "Klaim pengangguran baru", "kerja", -1, "klaim"), (r"Continuing Jobless", "Klaim pengangguran lanjutan", "kerja", -1, "klaim"), (r"Claimant", "Perubahan penerima tunjangan pengangguran", "kerja", -1, "klaim"), (r"U6", "Pengangguran dalam arti luas (U6)", "kerja", -1, "nganggur"), (r"^Unemployment Rate", "Tingkat pengangguran", "kerja", -1, "nganggur"), (r"^Unemployment Change", "Perubahan jumlah penganggur", "kerja", -1, "nganggur"), (r"^Unemployment$", "Jumlah penganggur", "kerja", -1, "nganggur"),
    (r"JOLTS", "Lowongan kerja (JOLTS)", "kerja", 1, "lowongan"), (r"Job Adv", "Iklan lowongan kerja", "kerja", 1, "lowongan"), (r"Jobs to Applicants", "Rasio lowongan dan pelamar", "kerja", 1, "lowongan"), (r"Participation", "Partisipasi angkatan kerja", "kerja", 1, "kerja"), (r"Average Hourly Earnings", "Upah rata-rata per jam", "kerja", 1, "upah"), (r"Earnings incl", "Upah termasuk bonus", "kerja", 1, "upah"), (r"Earnings excl", "Upah tanpa bonus", "kerja", 1, "upah"), (r"Real (Wage|Earnings)", "Upah setelah inflasi", "kerja", 1, "upah"), (r"Labor Cash|Wage Price", "Upah pekerja", "kerja", 1, "upah"), (r"Overtime", "Upah lembur", "kerja", 1, "upah"), (r"Weekly Hours", "Jam kerja per minggu", "kerja", 1, "kerja"),
    # pertumbuhan dan bisnis
    (r"GDP 3-Month", "Pertumbuhan ekonomi tiga bulan", "tumbuh", 1, "pdb"), (r"NIESR", "Perkiraan pertumbuhan ekonomi NIESR", "tumbuh", 1, "pdb"), (r"GDP Annual Change", "Pertumbuhan ekonomi setahun penuh", "tumbuh", 1, "pdb"), (r"GDP Exp", "Pertumbuhan ekonomi menurut pengeluaran", "tumbuh", 1, "pdb"), (r"GDP", "Pertumbuhan ekonomi (PDB)", "tumbuh", 1, "pdb"),
    (r"ISM Manufacturing PMI", "PMI manufaktur ISM", "tumbuh", 1, "pmi"), (r"ISM Non-Manufacturing PMI", "PMI jasa ISM", "tumbuh", 1, "pmi"), (r"ISM Manufacturing Prices", "Harga bahan baku pabrik (ISM)", "inflasi", 1, "pmi"), (r"ISM Non-Manufacturing Prices", "Harga di sektor jasa (ISM)", "inflasi", 1, "pmi"), (r"ISM Manufacturing New", "Pesanan baru pabrik (ISM)", "tumbuh", 1, "pmi"), (r"ISM Non-Manufacturing (New|Bus)", "Kegiatan sektor jasa (ISM)", "tumbuh", 1, "pmi"),
    (r"Empire State", "Survei pabrik New York", "tumbuh", 1, "survei"), (r"Philadelphia Fed Man", "Survei pabrik Philadelphia", "tumbuh", 1, "survei"), (r"Dallas Fed Man", "Survei pabrik Dallas", "tumbuh", 1, "survei"), (r"Richmond Fed Manufacturing Index", "Survei pabrik Richmond", "tumbuh", 1, "survei"),
    (r"Manufacturing PMI|Manufacturing Index$|BusinessNZ Manufacturing", "PMI manufaktur", "tumbuh", 1, "pmi"), (r"Services PMI|Services Index", "PMI jasa", "tumbuh", 1, "pmi"), (r"Composite PMI", "PMI gabungan", "tumbuh", 1, "pmi"), (r"Construction PMI|Construction Index", "PMI konstruksi", "tumbuh", 1, "pmi"), (r"Ivey PMI", "PMI Ivey", "tumbuh", 1, "pmi"), (r"MNI Chicago", "PMI Chicago", "tumbuh", 1, "pmi"),
    (r"Tankan Large Manufacturing Index", "Survei Tankan, pabrik besar", "tumbuh", 1, "survei"), (r"Tankan Large Manufacturing Outlook", "Survei Tankan, prospek pabrik besar", "tumbuh", 1, "survei"), (r"Tankan Large Non-Manufacturing Index", "Survei Tankan, usaha jasa besar", "tumbuh", 1, "survei"), (r"Tankan Large Non-Manufacturing Outlook", "Survei Tankan, prospek usaha jasa besar", "tumbuh", 1, "survei"),
    (r"Ifo Business Climate", "Iklim usaha Ifo", "tumbuh", 1, "survei"), (r"Ifo Business Exp", "Harapan usaha Ifo", "tumbuh", 1, "survei"), (r"Ifo Current", "Keadaan usaha saat ini Ifo", "tumbuh", 1, "survei"), (r"ZEW Economic Sent", "Sentimen ekonomi ZEW", "tumbuh", 1, "survei"), (r"ZEW Economic Sit", "Keadaan ekonomi saat ini ZEW", "tumbuh", 1, "survei"), (r"KOF", "Barometer ekonomi KOF", "tumbuh", 1, "survei"), (r"Economic Sentiment", "Sentimen ekonomi", "tumbuh", 1, "survei"), (r"Sentix", "Keyakinan investor Sentix", "tumbuh", 1, "survei"),
    (r"Chicago Fed Nat", "Indeks kegiatan ekonomi nasional", "tumbuh", 1, "survei"), (r"NFIB", "Keyakinan usaha kecil (NFIB)", "tumbuh", 1, "survei"), (r"NAB Quarterly", "Keyakinan usaha triwulanan (NAB)", "tumbuh", 1, "survei"), (r"NAB Business Confidence", "Keyakinan usaha (NAB)", "tumbuh", 1, "survei"), (r"ANZ Business|CBI Business|Business Climate|Industrial Confidence|Services Sentiment|BSI Large|Industry Index", "Keyakinan usaha", "tumbuh", 1, "survei"), (r"ANZ Activity", "Prospek kegiatan usaha ANZ", "tumbuh", 1, "survei"), (r"CBI Industrial", "Pesanan industri (CBI)", "tumbuh", 1, "survei"), (r"Business Outlook Survey", "Survei prospek usaha BoC", "tumbuh", 1, "survei"), (r"Economy Watchers.*Current", "Survei pengamat ekonomi", "tumbuh", 1, "survei"), (r"Leading (Economic )?Index", "Indeks ekonomi pendahulu", "tumbuh", 1, "survei"), (r"Tertiary", "Kegiatan sektor jasa", "tumbuh", 1, "industri"),
    (r"Industrial Production Forecast", None, "tumbuh", 1, "industri"), (r"Industrial Production", "Produksi industri", "tumbuh", 1, "industri"), (r"Manufacturing Production", "Produksi pabrik", "tumbuh", 1, "industri"), (r"Capacity Util", "Pemakaian kapasitas pabrik", "tumbuh", 1, "industri"), (r"Construction (Output|Work)", "Kegiatan konstruksi", "tumbuh", 1, "industri"), (r"Construction Spending", "Belanja konstruksi", "tumbuh", 1, "rumah"), (r"Services Output", "Produksi jasa", "tumbuh", 1, "industri"),
    (r"Core Durable", "Pesanan barang tahan lama tanpa transportasi", "tumbuh", 1, "pesanan"), (r"Durable Goods Orders m/m", "Pesanan barang tahan lama", "tumbuh", 1, "pesanan"), (r"Nondefense Capital Goods Orders", "Pesanan barang modal inti", "tumbuh", 1, "pesanan"), (r"Factory Orders m/m|Factory Orders y/y", "Pesanan pabrik", "tumbuh", 1, "pesanan"), (r"Core Machinery", "Pesanan mesin inti", "tumbuh", 1, "pesanan"), (r"Machine Tool", "Pesanan perkakas mesin", "tumbuh", 1, "pesanan"), (r"Manufacturing Sales|Wholesale (Trade|Sales)", "Penjualan pabrik dan grosir", "tumbuh", 1, "pesanan"),
    (r"Inventories", "Persediaan barang usaha", "tumbuh", 0, "pesanan"), (r"Business Investment|Capital Exp|Capital Spending|Fixed Capital", "Belanja modal perusahaan", "tumbuh", 1, "modal"), (r"Operating Profits|Company Profits", "Laba perusahaan", "tumbuh", 1, "modal"), (r"Productivity", "Produktivitas tenaga kerja", "tumbuh", 1, "pdb"), (r"Federal Budget|Net Borrowing", "Saldo anggaran pemerintah", "tumbuh", 0, "pdb"),
    # konsumen
    (r"Core Retail|Retail Sales ex Fuel", "Penjualan ritel inti", "belanja", 1, "ritel"), (r"Retail Control", "Penjualan ritel kelompok kontrol", "belanja", 1, "ritel"), (r"Electronic Card", "Belanja dengan kartu", "belanja", 1, "ritel"), (r"BRC Retail|Distributive|Large Retailer", "Penjualan toko besar", "belanja", 1, "ritel"), (r"^Retail Sales (m/m|y/y|q/q|MoM|YoY)", "Penjualan ritel", "belanja", 1, "ritel"),
    (r"Personal Spending|Household Spending|Consumer Spending", "Belanja rumah tangga", "belanja", 1, "belanja"), (r"Personal Income", "Pendapatan pribadi", "belanja", 1, "belanja"), (r"Michigan Consumer Sent", "Keyakinan konsumen (Michigan)", "belanja", 1, "yakin"), (r"Michigan Consumer Exp", "Harapan konsumen (Michigan)", "belanja", 1, "yakin"), (r"CB Consumer", "Keyakinan konsumen (Conference Board)", "belanja", 1, "yakin"), (r"GfK|Consumer Confidence|Consumer Climate|Consumer Sentiment", "Keyakinan konsumen", "belanja", 1, "yakin"), (r"Consumer Credit|Households Loans|Credit Conditions", "Kredit konsumen", "belanja", 0, "belanja"), (r"Car (Sales|Reg|Prod)", "Penjualan mobil baru", "belanja", 1, "ritel"),
    # perdagangan
    (r"Goods Trade Balance Non-EU", "Neraca perdagangan barang di luar Uni Eropa", "dagang", 1, "dagang"), (r"Goods Trade", "Neraca perdagangan barang", "dagang", 1, "dagang"), (r"Trade Balance|Balance of Trade", "Neraca perdagangan", "dagang", 1, "dagang"), (r"^Current Account$", "Neraca transaksi berjalan", "dagang", 1, "berjalan"), (r"^Exports", "Ekspor", "dagang", 1, "dagang"), (r"^Imports", "Impor", "dagang", 0, "dagang"), (r"GDT", "Harga lelang susu dunia (GDT)", "dagang", 1, "susu"),
    # perumahan
    (r"Building (Permits|Approvals|Consents)", "Izin bangunan", "rumah", 1, "rumah"), (r"Housing Starts", "Pembangunan rumah baru", "rumah", 1, "rumah"), (r"New Home Sales", "Penjualan rumah baru", "rumah", 1, "rumah"), (r"Existing Home", "Penjualan rumah bekas", "rumah", 1, "rumah"), (r"Pending Home", "Penjualan rumah tertunda", "rumah", 1, "rumah"), (r"NAHB", "Keyakinan pengembang rumah (NAHB)", "rumah", 1, "rumah"), (r"Mortgage (App|Lend)", "Kredit rumah baru", "rumah", 1, "rumah"), (r"Home Loans", "Kredit rumah", "rumah", 1, "rumah"), (r"Nationwide", "Harga rumah (Nationwide)", "rumah", 1, "harga_rumah"), (r"Lloyds", "Harga rumah (Lloyds)", "rumah", 1, "harga_rumah"), (r"RICS", "Selisih penilaian harga rumah (RICS)", "rumah", 1, "harga_rumah"), (r"S&P/CS HPI Composite-20 y/y|^HPI|Housing Price", "Harga rumah", "rumah", 1, "harga_rumah"),
    # energi
    (r"EIA Crude Oil Stocks", "Persediaan minyak mentah AS", "energi", 0, "minyak"), (r"EIA Gasoline Stocks", "Persediaan bensin AS", "energi", 0, "minyak"), (r"EIA Natural Gas", "Persediaan gas alam AS", "energi", 0, "gas"), (r"Short-Term Energy", "Laporan prospek energi AS", "energi", 0, "minyak"), (r"Oil Rig", "Jumlah alat bor minyak AS", "energi", 0, "minyak"),
]
T = [(re.compile(a), *b) for a, *b in T]; BUANG = re.compile(BUANG)
# tingkat dampak: penilaian sumber, kecuali yang di bawah ini (negara, pola, tingkat)
DAMPAK = [(a, re.compile(b), c) for a, b, c in [
    ("AU NZ CH", r"^CPI (m/m|q/q)|^CPI y/y$", 3), ("CA", r"^CPI (m/m|y/y)", 3), ("JP", r"^Core CPI y/y", 3), ("GB", r"^Core Inflation Rate YoY", 3), ("US", r"^Core CPI y/y|FOMC (Minutes|Economic)", 3), ("AU", r"RBA Trimmed Mean CPI q/q", 3),
    ("AU CA NZ", r"^(Employment Change|Unemployment Rate)", 3), ("AU NZ CA", r"^GDP (q/q|Annualized q/q)", 3), ("EU", r"CPI excl|Consumer Price Expectations|Selling Price", 1), ("US", r"EIA Crude|ISM.*Prices|MNI|S&P Global|(Existing|New) Home Sales$|Philadelphia", 2), ("US", r"(Existing|New) Home Sales m/m|Rig Count|Short-Term Energy|Export Price|Imports|Exports|Factory|Federal Budget|Construction Sp|S&P/CS|Inventories|Retail Control", 1),
    ("JP", r"^CPI y/y|Tokyo|Retail Sales|GDP Price|CPI excl", 2), ("DE", r"^GDP", 2), ("EU", r"Leaders|Eurogroup|Trade Balance|Employment Level|Loans|Construction|Financial Stab|Non-monetary", 1), ("GB", r"GDP 3-Month|Goods Trade|Mortgage Lend|Consumer Credit|Credit Cond|CBI", 1), ("DE", r"Factory Orders y/y|CPI y/y|Unemployment$", 1), ("GB", r"Autumn|Budget", 2), ("NZ", r"Unemployment", 3)]]


def dampak(cc, n, asal):
    for a, p, d in DAMPAK:
        if cc in a.split() and p.search(n): return d
    return dict(high=3, medium=2).get(asal, 1)


def kode(cc, n):
    """Kode jadwal dari negara dan nama asli (FNV-1a 32 bit, basis 16). Harus sama dengan kode() di functions/api/rilis.js.
    eventId sumber tidak dipakai: untuk Inggris satu eventId dipakai bersama oleh keputusan bunga, pidato, dan laporan."""
    h = 2166136261
    for b in (cc + n).encode(): h = (h ^ b) * 16777619 & 0xFFFFFFFF
    return format(h, "x")


WAKTU = [(r" (m/m|MoM)\b", "bulanan"), (r" (y/y|YoY)\b", "tahunan"), (r" (q/q|QoQ)\b", "triwulanan")]


def arti(cc, n):
    """Nama asli -> (judul, kelompok, arah, kunci penjelasan) atau None bila dibuang; "asli" bila belum ada terjemahannya."""
    if BUANG.search(n): return None
    for p, jd, kel, arah, kt in T:
        m = p.search(n)
        if not m: continue
        if jd is None:
            if kel == "pidato":
                b = {"Fed": "The Fed", "ECB": "ECB", "BoE": "BoE", "BoJ": "BoJ", "BoC": "BoC", "RBNZ": "RBNZ", "SNB": "SNB", "RBA": "RBA", "Bbk": "Bundesbank", "FOMC": "The Fed"}.get(n.split()[0])
                if not b: return None
                o = n.replace(" Speech", "").split()[-1]; jd = f"Pidato pejabat {b}" + ("" if o in ("Orr", "Governor", "President", "Chair") else f", {o}")
            elif kt == "pmi": jd = "Tenaga kerja sektor jasa (ISM)" if "Non-" in n else "Tenaga kerja pabrik (ISM)"
            else: jd = f"Perkiraan produksi industri {'dua' if '2-month' in n else 'satu'} bulan ke depan"; n = ""
        else: jd = m.expand(jd)
        for q, k in WAKTU:
            if re.search(q, n) and not re.search("Keputusan|setahun penuh|PDB\\) setahun", jd): jd += " " + k; break
        if re.search("Annualized|Growth Rate Annual", n) or (cc == "US" and re.search("^GDP q/q", n)): jd = jd.replace("triwulanan", "triwulanan, disetahunkan")
        if re.search(r"\bFlash\b|\bPrel\b", n): jd += ", angka awal"
        elif re.search(r"\bFinal\b", n): jd += ", angka akhir"
        return jd + (", Jerman" if cc == "DE" and "Bundesbank" not in jd else ""), kel, arah, kt
    return "asli"


SATUAN = {"percent": "%", "job": "", "people": "", "barrel": " barel", "currency": "$", "usd": "$", "cubicfeet": " kaki kubik"}
PERSEN = re.compile(r"MoM|YoY|QoQ|[mqy]/[mqy]|Rate|Earnings (in|ex)cl|GDP (3-Month|MoM)")
KALI = {"thousands": "r", "millions": "j", "billions": "m", "trillions": "t"}


def ambil(a, b):
    for i in range(4):
        try:
            u = f"https://biquote.io/api/calendar?from={a}&to={b}&countries={NEG}&limit=500"
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "MyTradePro-kalender/1.0"}), timeout=40) as r: return json.loads(r.read())
        except Exception as e:
            if i == 3: raise
            print("ulang", a, e); time.sleep(4 * (i + 1))


def semua(kini):
    o, a, z = {}, (kini - dt.timedelta(MUNDUR)).date(), (kini + dt.timedelta(MAJU)).date()
    while a < z:
        b = a + dt.timedelta(5); r = ambil(a, b)
        if len(r) >= 500: raise SystemExit(f"jendela {a} penuh, perkecil")
        o.update((x["id"], x) for x in r); a = b
    return list(o.values())


def susun(R, lama=None):
    J, k, A, H, asing = {}, [], {}, {c: {h[0]: h for h in v} for c, v in (lama or {}).get("h", {}).items()}, set(); akhir = {}
    for x in R:
        cc, n, t = x["countryCode"], x["name"], int(dt.datetime.fromisoformat(x["time"].replace("Z", "+00:00")).timestamp())
        if x["type"] == "holiday": a = (f"Libur di {NAMA[cc]}", "libur", 0, "libur"); d = 0
        else:
            a = arti(cc, n); d = dampak(cc, n, x["importance"])
            if a is None or (a == "asli" and d < 2): continue
            if a == "asli": asing.add((cc, n, x["importance"])); a = (n, "lain", 0, "")
        if a[1] in ("pidato", "energi") and d > 2: d = 2
        c = kode(cc, n); kt = K.get(a[3], "")
        if kt not in k: k.append(kt)
        J[c] = [a[0], a[1], a[2], k.index(kt), (SATUAN.get(x["unit"], ""), KALI.get(x["multiplier"], "")), x["digits"] or 0]
        if not J[c][4][0] and not J[c][4][1] and PERSEN.search(n): J[c][4] = ("%", "")          # data Inggris datang tanpa satuan
        J[c][4] = "|".join(J[c][4]); seb = x["revisedPrevious"] if x["revisedPrevious"] is not None else x["previous"]
        A[(t, a[0], x["currency"])] = [t, c, x["currency"], d, x["actual"], x["forecast"], seb, (x["period"] or "")[:7], int(x["timeMode"] == "exact" and x["type"] != "holiday")]
        if x["actual"] is not None: akhir.setdefault(c, {})[t] = x["actual"]
        if d >= 2 and x["actual"] is not None: H.setdefault(c, {})[t] = [t, x["actual"], x["forecast"]]
    for x in A.values():                                                                    # angka sebelumnya yang kosong diisi hasil terakhir yang diketahui
        dulu = [t for t in akhir.get(x[1], {}) if t < x[0]]
        if x[6] is None and dulu and x[0] - max(dulu) < 120 * 86400 and not [1 for y in A.values() if y[1] == x[1] and max(dulu) < y[0] < x[0]]: x[6] = akhir[x[1]][max(dulu)]
    satu = {}                                                                                # jadwal sama pada hari yang sama (kecuali pidato): simpan yang paling awal
    for k0, x in sorted(A.items()):
        if J[x[1]][1] != "pidato" and satu.setdefault((x[0] // 86400, x[1]), k0) != k0: del A[k0]
    a = sorted(A.values(), key=lambda x: (x[0], -x[3], J[x[1]][0]))
    return dict(dibuat=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), j={c: J[c] for c in sorted({x[1] for x in a})}, k=k, a=a, h={c: [v[t] for t in sorted(v)][-RIWAYAT:] for c, v in sorted(H.items()) if c in J}), asing


def main():
    lama = json.load(open(KE, encoding="utf8")) if os.path.exists(KE) else None
    R = json.load(open(sys.argv[2])) if "--uji" in sys.argv else semua(dt.datetime.now(dt.timezone.utc)); o, asing = susun(R, lama)
    if asing: print("belum diterjemahkan:", sorted(asing))
    if lama and len(o["a"]) < 0.6 * len(lama["a"]): raise SystemExit(f"hasil {len(o['a'])} jauh lebih sedikit daripada {len(lama['a'])}, berkas lama dibiarkan")
    if lama and {**o, "dibuat": ""} == {**lama, "dibuat": ""}: return print("tidak ada perubahan")
    s = json.dumps(o, ensure_ascii=False, separators=(",", ":")); open(KE, "w", encoding="utf8").write(s + "\n")
    print(len(o["a"]), "jadwal,", len(o["j"]), "jenis,", len(s) // 1024, "KB")


if __name__ == "__main__": main()
