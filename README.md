# Trading Bot

Empat bot sinyal (XAU, FX major, crypto swing, crypto intraday) beserta riset, pengawasan, dan pelaporannya. Semua berjalan sendiri di
GitHub Actions. Bot **hanya mengirim sinyal ke Telegram dan situs**; tidak ada yang membuka posisi di akun mana pun.

## Bagan organisasi: 22 agen aktif

| No | Agen | Tugas | Jadwal (WIB) | Berkas |
|---|---|---|---|---|
| | **Tim sinyal** | | | |
| 1 | Bot XAU | sinyal emas 07:00, pantau posisi, tutup 23:00 | tiap 2 jam, Sen–Jum | `gold_bot.py` · `gold.yml` |
| 2 | Bot FX | rekap, terisi, TP/SL, tutup 23:00 | tiap jam, Sen–Jum | `fx_bot.py` · `fx.yml` |
| 3 | Pemantau FX | kirim order FX hanya saat harga sudah dekat | tiap 15 menit, Sel–Jum 07–21 | `fx_pantau.py` · `fx-pantau.yml` |
| 4 | Bot Crypto Swing | sinyal 4 jam-an, pantau posisi, perintah Telegram | tiap 2 jam | `signal_bot.py` · `signal.yml` |
| 5 | Bot Crypto Intraday | sinyal 15 menit, pantau posisi | tiap 15 menit | `intraday_bot.py` · `intraday.yml` |
| 6 | Perintah Telegram | proses perintah segera (manual) | saat diminta | `commands.py` · `commands.yml` |
| | **Tim riset** | | | |
| 7 | Rutinitas harian | unduh data, uji live = mesin riset, penyebab SL, uji bayangan | 23:40 | `riset/harian.py` · `riset-harian.yml` |
| 8 | Saringan massal | menguji ratusan varian ide, mengukur kualitas model (`riset/kualitas_model.py`) | 01:20 dan 12:20 | `riset/massal/` · `saringan-malam.yml` |
| 9 | Peneliti AI | s.d. 31 Des 2026: Duet 4x sehari. Mulai 1 Jan 2027: satu sesi per bot, 2x seminggu | XAU Sen & Kam 02:18 · Swing Sel & Jum 02:59 · FX Rab & Min 03:17 · Intraday Rab & Sab 04:37 | tugas terjadwal Claude; target dari `riset/rencana.py` |
| 10 | Kurir laporan riset | kirim ringkasan ke pemilik, salin hasil ke main | tiap ada laporan | `kirim-laporan-riset.yml` |
| 11 | Direktur | menilai perlu tidaknya biaya riset tambahan | Jumat 13:43 | tugas terjadwal Claude |
| | **Tim audit dan pengawasan** | | | |
| 12 | Pengawas harian | data bolong, kinerja, bot berhenti, mesin menganggur | setelah agen 7 | `riset/pengawas.py` |
| 13 | Auditor kelayakan otomasi | 11 butir per bot: layak otomatis atau belum | setelah agen 12 | `riset/auditor/auditor.py` (bahan: `riset/kelayakan.py`) |
| 14 | Penjadwal dan penjaga | menyalakan agen malam dan dashboard tepat waktu, menyalakan ulang bot yang gagal atau kena batas waktu | tiap 15 menit | `alat/penjadwal.py` |
| 15 | Pemeriksa kode | menguji tiap perubahan kode di kedua repo | tiap ada perubahan | `tes/` · `periksa.yml` |
| | **Tim laporan** | | | |
| 16 | Dashboard | data halaman Riset dan Ruang Owner | tiap 30 menit | `riset/dashboard/bangun.py` · `dashboard.yml` |
| 17 | Laporan bulanan | uji ulang dan patokan kesehatan | tanggal 1, 08:00 | `laporan-bulanan.yml` |
| | **Tim saham** (halaman Saham di situs) | | | |
| 21 | Harga saham | harga penutupan sekitar 1.500 saham dan indeks | 16:45 dan 05:30, hari bursa | `saham/harga.py` · `saham.yml` |
| 22 | Laporan saham | cek laporan keuangan dan dividen baru | Minggu 09:00 | `saham/laporan.py` · `saham-laporan.yml` |
| | **Tim jurnal** (repo `journal-trading` dan Supabase) | | | |
| 18 | Jurnal MT5 | menyalin trade Exness ke jurnal | tiap 15 menit | `sync-agent/` · `sync.yml` |
| 19 | Jurnal Binance | menyalin trade Binance Futures ke jurnal | tiap 15 menit | fungsi `binance-sync` |
| 20 | Pembersih sinyal | merapikan sinyal lama di situs | 03:17 | pg_cron `bot-signals-cleanup` |

Rencana 2027 (tahun, semester, kuartal, bulan): `riset/rencana_2027.json`, terbaca di `riset/MILESTONE_2027.md` dan tab Rencana Ruang Owner.
Jadwal sesi per bot berhenti sendiri 30 Nov 2027; jadwal Desember diputuskan di evaluasi November.

## Alur kerja harian

```
cron-job.org ──> 4 bot sinyal + jurnal MT5
                   │ tiap 15 menit bot intraday selesai
                   └─> Penjadwal & penjaga ──> 23:40 Rutinitas harian ─> Pengawas ─> Auditor ─> pesan pribadi pemilik
                                           ├─> 01:20 dan 12:20 Saringan massal ─> daftar penantang
                                           ├─> tanggal 1 Laporan bulanan
                                           └─> bot yang gagal atau berhenti dinyalakan ulang (maks 2x per 3 jam)
Peneliti AI ─> branch claude/riset-* ─> Kurir laporan ─> main ─> Dashboard ─> situs dan Ruang Owner
Perubahan ke bot live ─> hanya setelah pemilik setuju ─> uji kesetaraan ─> pasang ─> Changelog
```

## Susunan folder

| Tempat | Isi |
|---|---|
| akar | kode bot live dan catatan jalannya (`*_state.json`, `*_cache.json`, `gold_jam.json`); jangan diubah tangan |
| `alat/` | `simpan.sh` (simpan catatan tahan bentrok, dipakai semua agen) dan `penjadwal.py` |
| `tes/` | uji otomatis: `python -m unittest discover -s tes` |
| `forex_major/` | mesin FX (dipakai live dan riset) dan data H1/M5 |
| `riset/` | riset per bot; mulai dari `riset/README.md` |
| `riset/harian/` | hasil rutinitas terbaru; arsip 14 hari |
| `riset/laporan/` | laporan per bot, direktur, auditor, dan audit tahunan |
| `jurnal/` | hasil sinyal bot per bulan |
| `saham/`, `web/data/` | pengambil data halaman Saham dan hasilnya; daftar saham Indonesia di `saham/daftar.json` (disusun `saham/pilih.py`) dan Amerika di `saham/daftar_as.json` (disusun `saham/pilih_as.py`), ditinjau tiap tiga bulan, lalu kodenya ditambahkan ke Google Sheets Harga Pasar MyTradePro |
| `alat/bangun_web.js` | dijalankan saat situs dibangun: menyusun data ringkas untuk beranda, pencarian, dan aplikasi HP, lalu memberi nama versi pada berkas supaya bisa disimpan lama oleh peramban |
| `functions/api/tanya.js`, `web/asisten.js`, `wrangler.toml` | asisten AI di halaman Saham: tombol di pojok, server Cloudflare Workers AI (tanpa kunci, jatah gratis harian), 20 pertanyaan per pengunjung per hari |
| `web/saham-inti.js`, `web/saham.js` | hitungan dua puluh model (dipakai situs dan saat membangun data), dan tampilan halaman Saham |
| `alat/bahan_model.js` | meringkas bahan model dari berkas rincian menjadi `data/saham-model.js` saat situs dibangun |
| `alat/uji_model.js` | uji delapan model terhadap harga saham Indonesia 3 dan 5 tahun lalu |
| `saham/kalender.json` | jadwal tetap 2027 untuk saham, forex, dan kripto (bank sentral, badan statistik, BEI, NYSE, Ethereum), ditulis tangan. Perlu diisi ulang tiap Desember; Jepang dan Australia dilengkapi tiap tiga bulan, dan diubah bila sumbernya mengubah jadwal |
| `alat/kalender_ekonomi.py` | dampak, perkiraan, hasil, dan arah rilis ekonomi untuk Kalender (`kalender.yml`, empat kali sehari) ke `web/data/hp-ekonomi.json`; hasil yang baru keluar lewat `functions/api/rilis.js`; tampilannya `web/app/ekonomi.js`; uji arahnya di `riset/kalender_arah` |
| `web/app/` | aplikasi HP: sinyal, saham pantauan, kinerja. Datanya versi ringan; analisis lengkap dibuka di situs |
| `web/`, `owner/`, `docs/` | situs MyTradePro, Ruang Owner, data dashboard |

## Aturan yang tidak boleh dilanggar

1. Target dan gerbang T1–T9 hanya boleh diubah pemilik (`riset/MILESTONE_2026.md`, `riset/ATURAN_BERSAMA.md`).
2. Bot live hanya berubah dengan persetujuan pemilik, dan setiap perubahan dicatat di Changelog (`riset/changelog.py`).
3. Situs dan channel publik tidak memuat nama strategi, indikator, atau isi riset.
4. Rahasia (token Telegram, kunci situs) hanya di GitHub Secrets.

## Memulihkan berkas lama

Berkas yang dibersihkan pada audit akhir tahun 2026 masih ada di riwayat: `git checkout ccb60e5b -- <berkas>`.
Panduan pemakaian Telegram: `PANDUAN.md`. Laporan audit: `riset/laporan/audit-tahunan/2026.md`.
