# Buku keuangan token riset (OPEX & CAPEX) — dibuat 3 Des 2026 atas permintaan pemilik

Tujuan: setiap pemakaian token Claude milik pemilik TERCATAT dan DIKETAHUI pemilik. Yang tidak memakai token Claude
(GitHub Actions: saringan malam, rutinitas harian, dashboard, bot sinyal) = Rp0 token, tidak dicatat di sini.

## Aturan (wajib untuk semua sesi Claude)
1. **OPEX** = biaya rutin terjadwal: scheduled task riset (XAU, crypto swing, intraday, FX). Tiap sesi menambah 1 baris di
   `riset/<bot>/status.json` → `biaya` (tanggal, durasi menit, perkiraan token bila tersedia, target yang naik/turun) — folder
   bot sendiri, karena sesi terjadwal hanya boleh menulis di folder botnya. `riset/keuangan.json` = rekap CAPEX + jadwal.
2. **CAPEX** = biaya sekali (sesi dorong bersama pemilik, agen/karyawan tambahan). WAJIB:
   - agen/karyawan baru HANYA dibuat di dalam sesi yang dibuka pemilik (tidak pernah dari scheduled task);
   - sebelum membuat agen, sebutkan di chat: jumlah agen, tugas, perkiraan token; setelah selesai catat token aktualnya;
   - tidak ada agen yang berjalan setelah sesi berakhir (semua agen sekali jalan, tidak berulang).
3. **Audit** (gratis, tanpa token): tiap sesi rutin membaca ringkasan `keuangan.json` dan menulis di laporannya
   "Biaya bulan ini: X sesi OPEX, Y CAPEX, target naik Z" — rasio hasil per biaya. Bila 4 sesi berturut-turut tanpa target
   naik untuk satu bot → sesi bot itu wajib mengusulkan ganti arah (bukan mengulang cara yang sama).
4. Membuat scheduled task baru, agen berulang, atau menambah frekuensi = keputusan pemilik.

## Ringkas biaya (diperbarui tiap sesi)
| Pos | Rincian | Token |
|---|---|---|
| OPEX/minggu | 7 sesi terjadwal: XAU 2×, crypto 2×, intraday 2×, FX 1× (durasi terakhir 10-40 menit/sesi) | belum terukur per sesi (mulai dicatat) |
| CAPEX 3 Des 2026 | sesi dorong milestone (pemilik) + 5 agen riset sekali jalan (XAU ×2, FX ×2, SNR ×1) — semua SUDAH selesai | agen: 877.110; sesi utama: tidak terukur langsung |
| CAPEX 4 Des 2026 | Jumat sore (pemilik), 3 agen sekali jalan: crypto K4, intraday margin stres, FX/XAU tangga risiko YTD — semua selesai sebelum 16:40 WIB | agen: 413.052 |
| CAPEX 4 Des 2026 (putaran 2) | 4 agen: intraday SZ1.5, bedah crypto T9, auditor K4, bank ide FX/XAU | agen: 429.824 |
| Gratis | GitHub Actions (saringan malam ±600-900 varian/malam, rutinitas harian, dashboard, 4 bot sinyal) | 0 |
