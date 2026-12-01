#!/usr/bin/env bash
# Bangun web proyek ke folder _site (dipakai Cloudflare Pages: build command "bash web/build.sh", output "_site").
# Halaman riset = dashboard riset yang sudah ada (docs/index.html) + bilah navigasi ke web proyek.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site && mkdir -p _site
cp web/*.html web/*.css web/*.js _site/
[ -f web/_headers ] && cp web/_headers _site/
# Panel riset = dashboard riset (docs/index.html) tanpa kepala & tombol tema, ditanam di riset.html (iframe).
python3 - <<'PY'
s = open("docs/index.html", encoding="utf-8").read()
css = ("<style>.kepala h1,.kepala .tema{display:none!important}.kepala{margin-bottom:8px!important}"
       ".hal{padding:0 0 24px!important;max-width:none!important}html,body{background:transparent!important}</style>")
s = s.replace("</head>", css + "</head>", 1)
open("_site/riset-panel.html", "w", encoding="utf-8").write(s)
PY
echo "Web dibangun: $(ls _site | tr '\n' ' ')"
