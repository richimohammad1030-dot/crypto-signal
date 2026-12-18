# PRA-REGISTRASI — FX push 18 Des 2026, putaran 3 (ditulis 08:45 UTC, SETELAH melihat hasil putaran 2 → kontaminasi tingkat-2)

Alasan: di putaran 2 aturan BIAYA (A1) merusak uji (2025 minus, T8 < 3; ambang sp dari IS terlalu ketat untuk biaya era 2023+),
sedangkan peta tetangga RNG5-saja tampak baik. Putaran 3 menguji RNG5 SAJA sebagai satu aturan, dipilih WF dari IS.
Karena ide ini lahir dari melihat data uji, hasil lolos pun HANYA kandidat bayangan (perlu M5 + mesin + uji maju 6 minggu).

- Aturan: lewati SUS bila rng5 > kuantil qR dari SUS IS jendela; qR ∈ {tidak, 0,90, 0,85, 0,80}. N3/B3 tidak disentuh.
- Lalu KUNCI AKTIF dengan parameter putaran 1 per jendela (tetap). Pilihan per jendela = `W.skor` di IS (stres, mgg ≥ 3).
- Gerbang sama persis (T1-T9 WF normal; stres dilaporkan; T9 P_rasio 2019+ & 2023+ ≥ 0,90). Tidak ada run lain di putaran 3.
- RAPOR hanya diperbarui bila target lolos lebih banyak dari (b) di WF normal tanpa ✅→❌.
