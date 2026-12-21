#!/usr/bin/env bash
# Ruang Owner (Netlify, base directory "owner"): halaman owner + dashboard riset internal ke dist/.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf dist && mkdir -p dist
cp index.html dist/
python3 - <<'PY'
s = open("../docs/index.html", encoding="utf-8").read()
css = ("<meta name=\"robots\" content=\"noindex,nofollow\"><style>.kepala h1,.kepala .tema{display:none!important}.kepala{margin-bottom:8px!important}"
       ".hal{padding:0 0 24px!important;max-width:none!important}html,body{background:transparent!important}</style>")
open("dist/dashboard.html", "w", encoding="utf-8").write(s.replace("</head>", css + "</head>", 1))
PY
printf '/*\n  X-Robots-Tag: noindex, nofollow\n  Cache-Control: no-cache\n' > dist/_headers
echo "Ruang Owner dibangun: $(ls dist | tr '\n' ' ')"
