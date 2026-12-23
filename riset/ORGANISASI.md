# Struktur organisasi riset bot (ditetapkan 3 Des 2026)

> Daftar lengkap 20 agen, jadwal, dan alur kerja yang berlaku sejak audit 23 Des 2026 ada di `README.md` akar repo. Empat manajer AI dijeda
> 15-31 Des 2026 (digantikan Duet) dan aktif lagi 2x seminggu per bot mulai 1 Jan 2027. Berkas ini memuat peran, wewenang, dan aturan biaya.

| Peran | Siapa | Tugas | Biaya |
|---|---|---|---|
| **Komisaris / pemilik** | Richi | menetapkan target & keputusan, mengevaluasi, menyetujui CAPEX (Jumat sore) | – |
| **Direktur** | Claude, sesi Jumat sore (tugas terjadwal "Pengajuan CAPEX Direktur") + sesi yang dibuka pemilik | menyusun laporan mingguan & PENGAJUAN CAPEX, mengatur prioritas dan prompt 4 manajer, mengeksekusi CAPEX yang disetujui (agen) | OPEX kecil (1 sesi/minggu) + CAPEX bila disetujui |
| **Manajer bot** | 4 tugas terjadwal: XAU (Sen & Kam), crypto (Sel & Jum), FX (Rab & Min), intraday (Rab & Sab) | riset harian per bot sesuai prioritas direktur | OPEX |
| **Karyawan malam** | GitHub Actions: saringan malam, rutinitas harian, dashboard | menguji ratusan varian per malam | Rp0 |
| **Auditor independen** | agen terpisah (CAPEX) | WAJIB memeriksa setiap klaim "lolos T1-T9" sebelum dihitung milestone: kode, look-ahead, konsistensi dengan bot live, stres −0,03R | CAPEX |
| **Auditor Kelayakan Automation** | KODE `riset/auditor/auditor.py` di workflow Rutinitas Harian, tiap malam (direkrut pemilik 4 Des 2026) | menilai independen KAPAN tiap bot layak automation trading (11 butir: edge teraudit, uji maju vs ekspektasi, replay, data, operasi, infrastruktur eksekusi, ukuran minimum broker, pengaman); LAYAK → kabar 🚀; BELUM → titik lemah/celah + tindakan + perkiraan tanggal ke Telegram pemilik (Kamis & saat berubah) | Rp0 |
| **Keuangan** | `riset/KEUANGAN.md`, `keuangan.json`, tab Biaya | mencatat OPEX/CAPEX, biaya vs hasil | Rp0 |

## Aturan kerja
1. **Pengajuan CAPEX hanya Jumat sore** (pemilik 3 Des 2026). Tugas terjadwal "Pengajuan CAPEX Direktur" jalan Jumat 13:43 WIB.
   CAPEX OPSIONAL (tergantung sisa token mingguan pemilik). Reset mingguan pemilik = **Jumat 17:00 WIB**: pengajuan masuk sebelum itu dan
   semua pekerjaan CAPEX harus selesai sebelum 17:00 (estimasi durasi wajib ada). Ditolak = tidak mengajukan lagi hari itu.
   Bila CAPEX tidak perlu: tidak ada pesan ke pemilik (hanya catatan di riset/laporan/direktur/); pemilik bertanya sendiri soal progres. Pengajuan berisi: progres jujur per bot, celah, rencana agen (tugas, jumlah, perkiraan token & rupiah), hasil yang diharapkan, dan risiko. Tanpa persetujuan pemilik di chat = tidak ada CAPEX.
2. **Klaim "lolos" harus teraudit**: `versi_milestone` di status.json baru dihitung bila ada field `audit` berisi vonis LOLOS / LOLOS-DENGAN-CATATAN dari auditor independen (pelajaran 3 Des: 2 bug ditemukan auditor).
3. Semua uji milestone wajib **live-konsisten** (dijalankan seperti bot live, bukan pasca-proses) dan selalu melaporkan **stres −0,03R**.
4. Target & gerbang tidak dilonggarkan oleh direktur/manajer; hanya pemilik yang boleh mengubah target.
