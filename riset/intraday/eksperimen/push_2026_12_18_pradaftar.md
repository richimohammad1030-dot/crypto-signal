# Pra-daftar push 18 Des 2026 · syarat auditor SZ1.5 (AUDIT_2026-12-04_intraday_SZ15.md §Syarat 1-3)

Ditulis 18 Des 2026 ±08:20 UTC, SEBELUM data PIT diunduh ulang dan sebelum replay apa pun di sesi ini.
CATATAN JUJUR: agen ini dilarang git commit → urutan pra-daftar → hasil TIDAK bisa dibuktikan lewat git (sama dengan kelemahan §1 audit).
Hasil skrip ini karena itu = INFORMATIF untuk syarat 1 (dataran); syarat 2-3 (DD MTM, stres sebanding cr) tidak memilih parameter
apa pun sehingga tidak bergantung pada urutan.

Skrip: `eksperimen/push_2026_12_18_sz.py` (turunan `capex_2026-12-04b.py`, generator/portfolio/revenge identik; MED dibekukan 0,0204 bila
median 2020-21 data baru berbeda ≤ 0,0005, selain itu dilaporkan keduanya dan dipakai 0,0204 = konstanta live usulan).

Varian (tidak ada yang lain): off (versi milestone = juara v3 + I-51), SZ1.25, SZ1.5, SZ1.75, SZ2.0 (q × MED, ukuran 0,5×).

Model stres (semua dilaporkan, tidak dipilih):
- S1 proporsional: R − 0,03 × w (pra-daftar 4 Des)
- S2 datar: R − 0,03 (penuh walau 0,5×)
- S3 sebanding cr (saran auditor §4): R − 0,03 × (cr / MED) × w

DD mark-to-market (syarat 2): batas ATAS konservatif dari amplop event (t_fill, t_exit): posisi terbuka dinilai −w×(1+cr) (SL + biaya)
di sisi bawah dan +w×TP (A 2R, B 0,667R, revenge 1R) di sisi atas; DD_MTM ≤ max_t [puncak amplop atas s.d. t − amplop bawah di t].
Berlaku karena close 15m di luar SL/TP = posisi sudah keluar (sim intrabar). Celah harga > SL hanya tertangkap di R tutup.

Kriteria (dikunci):
- K-DD: versi yang diusulkan lolos T6 bila batas atas DD_MTM (R, @1% ≈ %) ≤ 20 di S1 DAN S3.
- K-stres: 0 tahun minus 2020-26 di S1, S2, S3.
- K-dataran: SZ1.5 dianggap dataran bila SZ1.25 DAN SZ1.75 keduanya lolos K-stres (S1) dan T1-T8 nominal. Bila salah satu gagal → bukan dataran, SZ1.5 tetap "bersyarat".
- Tidak ada penyetelan q setelah hasil. WF tidak diulang (grid q sudah terkontaminasi 2022-26, audit §7).
