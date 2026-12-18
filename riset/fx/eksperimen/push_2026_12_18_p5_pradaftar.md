# PRA-REGISTRASI — FX push 18 Des 2026, putaran 5 (ditulis 09:22 UTC, SEBELUM run; setelah melihat P1-P4 → kontaminasi tingkat-2)

Dasar = P3 persis (rng5 SUS q .80/.80/.85/.85 per jendela + KUNCI AKTIF putaran 1). SATU uji, tanpa tweak lanjutan.

1. **Cadangan T8 dari pair tambahan** (EURJPY, GBPJPY, EURGBP, AUDJPY, EURCHF; spread konservatif 3 Des d: 2,0/3,2/1,6/2,0/2,2 pip).
   Trade cross = mesin yang sama (`pair_tambah_fx_2026-12-03d.mesin`, UTAMA+SUSULAN+LANJUT, tanpa lapisan), dijalankan per cross.
   Per jendela WF: cross dimasukkan HANYA bila PF bersih (R setelah spread, tanpa stres) trade cross itu di IS 2015..a1 > 1,10
   (minimal 30 trade). Bila tidak ada → tidak ditambah. Bobot 1,0, tanpa kunci aktif (lapisan P3 hanya untuk 7 major).
2. **Buang SUSULAN berbiaya/R tinggi di kondisi tipe-2019** (7 major, setelah filter rng5 P3, sebelum kunci aktif).
   Kondisi tipe-2019 (ex-ante) = rezim volatilitas rendah: rng5 pair-hari < median rng5 SUS IS jendela.
   Di kondisi itu SUS dilewati bila biaya/R (`sp`) > kuantil qB dari `sp` SUS-volatilitas-rendah IS; qB ∈ {tidak, 0,90, 0,80, 0,70},
   dipilih per jendela dengan `W.skor` (stres, mgg ≥ 3) di IS pada aliran akhir (P3 + cross terpilih + buang).
3. Gerbang sama persis (T1-T9 WF normal; stres dilaporkan; T9 P_rasio 2019+ & 2023+ ≥ 0,90 vs juara dasar; %/thn WF ≥ 0,7× data penuh).
   P_rasio vs P3 dilaporkan. RAPOR "18 Des (push)" hanya diubah bila lolos lebih banyak dari P3 (7/9) tanpa ✅→❌.

Batasan diketahui sebelum run: trade cross di luar batas portofolio harian (maks 2 UTAMA/hari) 7 major — pasca-proses, optimis;
cross tanpa M5; catatan 3 Des d: cross tanpa edge di mesin lama (PF data penuh 0,54-1,06) → harapan awal: sedikit/tidak ada cross terpilih.
