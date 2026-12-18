# PRA-REGISTRASI — FX push 18 Des 2026, putaran 2 (ditulis 08:47 UTC, SEBELUM run apa pun di putaran 2)

Dasar: versi terbaik putaran 1 = LINTAS F012 0,5 + F026 0,5 + (b) KUNCI AKTIF saat runtun (pilihan WF per jendela tetap seperti
putaran 1: kr2 b0,3 k0,15 bersih / L0 / kr2 b0,3 k0,15 bersih / kr3 b0,3 k0,15 bersih). Cache `/tmp/fxpush/lintas.pkl`.

## Hipotesis
H1: SUSULAN (SUS) berbiaya tinggi (biaya/R = `sp` besar) dan/atau dibuka saat rentang 5 hari besar (`rng5` dalam ATR harian) punya
WR lebih rendah. Membuang SUS di ekor atas fitur itu menaikkan WR entry, mengurangi rugi kecil oleh biaya, memperpendek runtun
(T7) dan memperbaiki 2019/2023 di stres, dengan memakai cadangan T8 (3,40 → tetap ≥ 3,0).

## Aturan (hanya dua, keduanya hanya untuk strat SUS; N3 & B3 tidak disentuh)
- A1 BIAYA: lewati SUS bila `sp` (biaya spread/R) > kuantil qB dari `sp` SUS di IS jendela (t0 tahun 2015..a1).
- A2 RNG5: lewati SUS bila `rng5` hari sebelumnya (fitur `keluarga_usulan._fitur`) > kuantil qR dari SUS di IS jendela.
- Grid: qB ∈ {tidak, 0,90, 0,80} × qR ∈ {tidak, 0,90, 0,80} = 9 kombinasi (termasuk "tanpa filter" = versi putaran 1).
- Urutan: filter entry dulu → lalu KUNCI AKTIF (parameter per jendela tetap dari putaran 1, tidak disetel ulang) di atas sisa trade.
- Pilihan per jendela WF: `W.skor` di IS (2015..a1, sudah stres −0,05R dan mensyaratkan mgg ≥ 3,0), sama seperti putaran 1.
  Ambang kuantil dihitung hanya dari IS jendela itu (tidak melihat data uji).

## Ukuran & gerbang (tidak dilonggarkan)
WF 4 jendela (uji 2019-20/21-22/23-24/25-26), normal & stres −0,05R. T1 0 tahun minus; T3 PF > 1,1; T4 WR ≥ 40%; T5 ≥ 10%/thn;
T6 DD ≤ 20%; T7 runtun ≤ 10; T8 ≥ 3,0/mgg; T9 P_rasio (`signifikansi.banding` vs juara dasar `t7_keluar_fx.mentah`) 2019+ DAN
2023+ ≥ 0,90 dan %/thn WF ≥ 0,7 × versi data penuh; T2 = T9 & T1 (monitor edge belum dinilai).
Tambahan dilaporkan: P_rasio vs versi putaran 1 (b) (sinyal bahwa filter benar-benar menambah), WR SUS yang dibuang vs disimpan.

## Keputusan yang ditetapkan di muka
- LOLOS hanya bila pilihan WF memenuhi T1-T9 sekaligus. Bila tidak: laporkan jujur; "info tetap" (9 kombinasi tetap di seluruh uji)
  hanya peta tetangga (kontaminasi), BUKAN dasar memilih versi.
- Versi baru menggantikan (b) di RAPOR hanya bila target lolos lebih banyak di WF (normal) tanpa ada target yang turun dari ✅ ke ❌.
- Tidak ada run tambahan dengan aturan/grid lain di putaran ini selain satu varian cadangan yang ditetapkan sekarang:
  C1 = sama tetapi filter diterapkan juga pada N3 (bila grid utama tak lolos), dilaporkan terpisah sebagai eksploratif.
- Kontaminasi: data uji 2019-2026 sudah dilihat di putaran 1 (diagnosis SUS 2023) → lolos pun hanya kandidat bayangan, perlu M5 + mesin + uji maju.
