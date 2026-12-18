# PRA-REGISTRASI — FX push 18 Des 2026, putaran 4 (ditulis 09:09 UTC, SEBELUM run; SETELAH melihat putaran 1-3 → kontaminasi tingkat-2)

Dasar: P3 (LINTAS + buang SUS bila rng5 > kuantil IS qR dipilih WF + KUNCI AKTIF), direproduksi dari `push_2026_12_18_p2_filter.py R5`.

Masalah: monitor edge (T2) di LINTAS dipasang pada anggota ansambel SEBELUM lapisan rng5 + kunci aktif, sehingga monitor tidak melihat
aliran trade yang benar-benar ditradingkan. 2019 (+0,1%) & stres 2019/2023 minus = periode pair/modul tertentu tanpa edge.

ATURAN TETAP (satu, tanpa grid, tanpa pilihan IS): **monitor edge pair+modul di ALIRAN AKHIR P3** = `inti.monitor_pf(hari=365,
ambang=1,0, w_turun=0,5, min_n=10, kunci=pair+strat)` diterapkan pada SEMUA trade (N3/B3/SUS) setelah rng5 + kunci aktif. Risiko trade
×0,5 bila PF trade pair+modul yang sudah tutup dalam 365 hari terakhir < 1 (≥ 10 trade). Tidak membuang trade → T8 tidak turun.
Parameter = definisi T2 di MILESTONE (PF 12 bln < 1 → risiko turun) + min_n 10 seperti mode `modul` K1 (tidak dipilih dari data).
Per jendela: diterapkan ke aliran penuh pilihan jendela (riwayat IS ikut sebagai riwayat monitor), lalu diiris tahun uji.

Ukuran: WF normal & stres (−0,05R/trade, TIDAK diskalakan dengan bobot → konservatif), runtun, T8, P_rasio (signifikansi.banding)
2019+/2023+ vs juara dasar & vs P3. Gerbang sama persis (T1-T9; T9 = P 2019+ & 2023+ ≥ 0,90 dan %/thn ≥ 0,7× data penuh; T2 = T9 ∧ T1
∧ monitor). Satu kali uji; dilaporkan apa adanya. RAPOR diperbarui hanya bila lolos lebih banyak dari P3 tanpa ✅→❌.
Hipotesis gagal bila: T9 tetap < 0,90, atau T1/T7/T5 jatuh. Lolos pun = kandidat bayangan (pasca-proses H1, belum M5/mesin).
