# PRA-DAFTAR push 18 Des 2026 · risiko K4 EX-ANTE untuk T6 mark-to-market

Ditulis SEBELUM skrip `push_2026_12_18_risiko_wf.py` dijalankan dan sebelum data 18 Des diunduh selesai. Tidak diubah setelah melihat hasil.

## Latar
#117 (15 Des): K4 @0,85% PIT stres DD MTM 23,2% > 20% → T6 ❌ bila MTM. Usulan ±0,73% disetel dari data yang sama (in-sample).
Tugas: aturan risiko yang ditentukan HANYA dari data sebelum periode uji, lalu T1-T9 dinilai pada risiko itu. Target/gerbang tidak berubah.

## Aturan risiko (R-WF17)
Versi tetap K4 (b0.15_k0.1_f0.25_cek_none + revenge K2), mesin `m117_mesin_2026-12-15.py`, kurva MTM per jam sama dengan `m117_mtm.py`
(stres −0,03R saat tutup), mulai 2020-01-01.
- DD_latih(Y) = DD MTM stres dalam satuan R (puncak→lembah, TANPA majemuk = lebih konservatif dari inti.nilai) pada semua data
  2020-01-01 s.d. 31 Des (Y−1), diambil **maksimum dari daftar bot dan PIT** (keduanya tersedia ex-ante).
- risiko(Y) = min(0,85%, 17% / DD_latih(Y)). Target 17% = penyangga 3 poin di bawah T6 20% (untuk DD baru di luar latih).
- Risiko live yang DIUSULKAN untuk 2027 dan sisa Des 2026 = aturan yang sama dengan latih = semua data s.d. 17 Des 2026.

## Penilaian
1. WF (jahit OOS 2022-2026, risiko per tahun dari aturan): DD MTM stres % (majemuk, seperti m117) dan tanpa majemuk; %/thn stres.
   Vonis T6-WF: LOLOS bila DD MTM stres ≤ 20% di PIT DAN daftar bot.
2. Risiko usulan tetap (2022-26): T1, T3-T7 nominal+stres (m116_nilai pada risiko itu), T9 (aturan 4 Des, tidak tergantung risiko), T8,
   DD MTM nominal+stres; T5 harus ≥ 10%/thn (stres juga dilaporkan). Catatan: DD 2022-26 pada risiko usulan TIDAK independen dari
   latih (latih memuat 2022-26) → angka (2) = konfirmasi, bukti ex-ante = (1).
3. Bila T6-WF GAGAL: dilaporkan apa adanya, tidak ada penyetelan ulang (target 17%, batas 0,85% tidak diubah hari ini).
