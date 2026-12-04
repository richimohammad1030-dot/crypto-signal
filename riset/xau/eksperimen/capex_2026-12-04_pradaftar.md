# PRA-DAFTAR CAPEX 4 Des 2026 (sore) · XAU · "Tangga risiko YTD"
Ditulis 08:47 UTC SEBELUM dijalankan, sesudah melihat hasil FX (tangga gagal di FX). Skrip `tangga_ytd_xau_2026-12-04.py`.
Mesin dasar tetap = #112 final: LIVE v2 + revenge + modul ID w1 (posisi kedua) + rezim K6=0 + kunci #109b (4, 0,75, 0,2) @ risiko 0,65%
(`edge_baru_wf_2026-12-03d.gabung`). Catatan: #112 sendiri dipilih di jendela ≤2023 → mesin dasar sudah memakai info sampai 2023.
Tangga identik dengan FX (`riset/fx/eksperimen/tangga_ytd_fx_2026-12-04.tangga`): R YTD dalam R live (r trade × bobot);
grid mulai {0,4 0,6} × b {2 4}R × f {3 5}R × ukur {bayangan, nyata} = 16 + dasar.
WF anchored jendela #112: ≤2017→2018-19, ≤2019→2020-21, ≤2021→2022-23, ≤2023→2024-26; skor (−minus 2015+, target lolos, −runtun, rasio)
pada stres 0,03R × pengali tangga, data 2005..akhir jendela, T8 ≥ 3/mg. T1 dihitung 2015-2026 (keputusan pemilik 3 Des).
Kriteria T1-T9 nominal & stres −0,03R sama dengan MILESTONE; P_rasio vs juara v2+revenge @0,5 sejak 2018 (≥ 0,90).
