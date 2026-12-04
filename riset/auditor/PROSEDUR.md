# AUDITOR KELAYAKAN AUTOMATION TRADING (karyawan berbentuk KODE, direkrut pemilik 4 Des 2026)

Bukan sesi Claude & bukan tugas terjadwal: logika `riset/auditor/auditor.py` yang dijalankan workflow **Rutinitas Harian**
(GitHub Actions) tiap malam setelah harian.py, kelayakan.py dan pengawas.py. Biaya token Rp0.

## Tugas
Menilai tiap bot (XAU, FX major, crypto swing, crypto intraday) apakah LAYAK dijalankan sebagai automation trading
(MT5 EA Exness untuk XAU & FX; eksekutor Binance untuk crypto).
- **LAYAK** (11 butir lolos) → kabar 🚀 ke Telegram pemilik (sekali, saat pertama kali layak). Keputusan memasang tetap di pemilik.
- **LAYAK-SETELAH-INFRASTRUKTUR** → edge, uji maju & data sudah siap; tinggal eksekutor/VPS/ukuran minimum.
- **BELUM** → daftar TITIK LEMAH / CELAH per bot + tindakan penambalnya + perkiraan tanggal.
Ringkasan "🧾 AUDIT KELAYAKAN AUTOMATION" dikirim tiap **Kamis** dan setiap kali vonis atau daftar celah berubah.

## 11 butir (kriteria hanya boleh diubah pemilik)
| Kode | Butir | Sumber |
|---|---|---|
| A1 | Milestone T1-T9 versi LIVE lolos | docs/data.json `lolos_juara` (saringan malam) |
| A2 | Revenge/susulan aktif di live (ATURAN_BERSAMA J) | infrastruktur.json `revenge_susulan_live` |
| A3 | Stres −0,03R/trade tetap PF ≥ 1, teraudit | status.json `versi_milestone` + field `audit` |
| B4 | Uji maju ≥ 6 minggu & ≥ 30 trade sejak versi live | state bot + kelayakan.MULAI_VERSI |
| B5 | Hasil live dalam ekspektasi backtest (z ≥ −2) | state bot vs massal/ringkas.json juara |
| B6 | Live = replay (IDENTIK) | riset/harian/<bot>.md |
| C7 | Data bersih (tanpa alarm DATA yang belum tertangani) | riset/<bot>/alarm.json (pengawas) |
| C8 | Bot jalan normal (tanpa alarm state macet) | riset/<bot>/alarm.json |
| C9 | Tanpa blocker "menunggu" | riset/<bot>/status.json |
| D10 | Kode eksekusi ada & teruji + tempat jalan (VPS) siap | infrastruktur.json + file di repo |
| D11 | Ukuran minimum broker vs saldo/risiko & pengaman (batas rugi, STOP) terverifikasi | infrastruktur.json |

## Keluaran
`riset/auditor/vonis.json` (dibaca Direktur, manajer & dashboard) · `riset/laporan/auditor/audit-terbaru.md` (tabel lengkap) ·
`riset/harian/AUDITOR.txt` (pesan Telegram).

## Tugas manusia/sesi terkait
- Pemilik / sesi yang membuka VPS, menguji EA/eksekutor, atau menetapkan saldo → perbarui `riset/auditor/infrastruktur.json`.
- Manajer bot membaca `vonis.json` dan menambal celah A-C bot-nya; versi yang lolos tetap wajib audit independen (ORGANISASI aturan 2).
- Ubah `MULAI_VERSI` di riset/kelayakan.py setiap versi live berubah (uji maju mulai ulang).
