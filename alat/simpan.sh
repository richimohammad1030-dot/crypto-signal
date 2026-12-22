#!/usr/bin/env bash
# Simpan berkas hasil bot ke main, tahan bentrok. Dipakai SEMUA workflow (23 Des 2026) menggantikan salinan "git pull --rebase; git push"
# di tiap workflow. Sebab dibuat: 21 & 22 Des run XAU 23:07 WIB gagal menyimpan state (rebase bentrok) sehingga catatan sinyal hilang.
# Aturan: berkas yang disimpan milik workflow pemanggil, jadi bila bentrok versi RUN INI yang dipakai; berkas lain ikut versi main.
# Pakai: bash alat/simpan.sh "pesan commit" berkas_atau_folder [...]
set -uo pipefail
PESAN="$1"; shift
CAB="${SIMPAN_CABANG:-main}"
git config user.name "signal-bot"
git config user.email "signal-bot@users.noreply.github.com"
for p in "$@"; do
  if [ -e "$p" ] || [ -n "$(git ls-files -- "$p" | head -1)" ]; then git add -A -- "$p"; fi
done
if git diff --cached --quiet; then echo "simpan: tidak ada perubahan"; exit 0; fi
TMP=$(mktemp -d)
git diff --cached --name-only --diff-filter=d -z | while IFS= read -r -d '' f; do mkdir -p "$TMP/$(dirname "$f")"; cp -p "$f" "$TMP/$f"; done
git diff --cached --name-only --diff-filter=D -z > "$TMP.hapus"
git commit -q -m "$PESAN"
for i in 1 2 3 4 5 6 7 8; do
  if git fetch -q origin "$CAB"; then
    if ! git rebase -q --autostash "origin/$CAB" >/dev/null 2>&1; then
      git rebase --abort >/dev/null 2>&1 || true
      echo "simpan: bentrok, versi run ini dipasang di atas $CAB terbaru"
      git reset -q --hard "origin/$CAB"
      cp -a "$TMP/." .
      (cd "$TMP" && find . -type f -print0) | xargs -0 -r git add --
      while IFS= read -r -d '' f; do git rm -q --ignore-unmatch -- "$f"; done < "$TMP.hapus"
      git diff --cached --quiet && { echo "simpan: sudah sama dengan $CAB"; exit 0; }
      git commit -q -m "$PESAN"
    fi
    if git push -q origin "HEAD:$CAB"; then echo "simpan: tersimpan (percobaan $i)"; exit 0; fi
  fi
  sleep $((RANDOM % 6 + 2 * i))
done
echo "::error::simpan: gagal menyimpan setelah 8 percobaan"; exit 1
