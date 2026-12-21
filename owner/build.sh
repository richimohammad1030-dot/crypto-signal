#!/usr/bin/env bash
# Ruang Owner (Netlify, base directory "owner"): salin gaya MyTradePro + dashboard riset internal ke dist/.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf dist && mkdir -p dist
cp index.html dist/ && cp ../web/style.css dist/style.css
python3 - <<'PY'
s = open("../docs/index.html", encoding="utf-8").read()
css = ("<meta name=\"robots\" content=\"noindex,nofollow\"><style>.kepala h1,.kepala .tema{display:none!important}.kepala{margin-bottom:8px!important}"
       ".hal{padding:0 0 24px!important;max-width:none!important}html,body{background:transparent!important}</style>")
# Rapikan (khusus salinan owner): sembunyikan "Butuh keputusan" ganda, lipat bagian panjang per bot.
css += ("<style>section.blok:has(#keputusan){display:none!important}.susun:has(#keputusan){grid-template-columns:minmax(0,1fr)!important}"
        "details.lipat{border-top:1px solid var(--garis);padding:4px 0}details.lipat>summary{font:600 15px/1.3 var(--f-tampil);color:var(--tinta);padding:10px 0;list-style:none}"
        "details.lipat>summary::-webkit-details-marker{display:none}details.lipat>summary::after{content:' +';color:var(--redup)}details.lipat[open]>summary::after{content:' \\2212'}"
        "details.lipat>summary h3{display:inline;margin:0;font:inherit}</style>")
js = """<script>(function(){var LIPAT=/^(Kurikulum skill|Saringan massal|Penyebab SL|Rutinitas harian|Sesi riset terakhir|Rapor per sesi|Hasil per tahun)/;
function lipat(){var w=document.getElementById('isiBot');if(!w)return;w.querySelectorAll('h3').forEach(function(h){if(h.closest('details.lipat')||!LIPAT.test(h.textContent))return;
var d=document.createElement('details');d.className='lipat';var sm=document.createElement('summary');h.parentNode.insertBefore(d,h);sm.appendChild(h);d.appendChild(sm);
var n=d.nextSibling;while(n&&!(n.tagName==='H3')){var x=n.nextSibling;d.appendChild(n);n=x}})}
new MutationObserver(function(){lipat()}).observe(document.documentElement,{childList:true,subtree:true});})()</script>"""
open("dist/dashboard.html", "w", encoding="utf-8").write(s.replace("</head>", css + "</head>", 1).replace("</body>", js + "</body>", 1))
PY
printf '/*\n  X-Robots-Tag: noindex, nofollow\n  Cache-Control: no-cache\n' > dist/_headers
echo "Ruang Owner dibangun: $(ls dist | tr '\n' ' ')"
