#!/usr/bin/env bash
# Netlify ignore: exit 0 = lewati build, exit 1 = build.
# Bila cache Netlify hilang, CACHED_COMMIT_REF = COMMIT_REF -> bandingkan dengan commit sebelumnya.
cd "$(dirname "$0")"
BASE="${CACHED_COMMIT_REF:-}"
if [ -z "$BASE" ] || [ "$BASE" = "${COMMIT_REF:-HEAD}" ]; then BASE="HEAD^"; fi
git diff --quiet "$BASE" "${COMMIT_REF:-HEAD}" -- . ../docs/index.html && exit 0
exit 1
