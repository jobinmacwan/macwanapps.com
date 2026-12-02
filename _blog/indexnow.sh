#!/usr/bin/env bash
# Send the URLs for the given changed files to IndexNow (Bing, Yandex, Seznam,
# Naver...). Usage: KEY=... HOST=macwanapps.com bash _blog/indexnow.sh file1 file2 ...
# Google doesn't use IndexNow; it reads sitemap.xml (listed in robots.txt).
set -euo pipefail
: "${KEY:?set KEY}" "${HOST:?set HOST}"
urls=$(printf '%s\n' "$@" | grep -E '\.html$|^llms\.txt$|^sitemap\.xml$' | grep -v '^_' | grep -v '^404\.html$' \
  | grep -v '^sitemap\.xml$' | sed -E 's#(^|/)index\.html$#\1#' | sed -E "s#^#https://$HOST/#" | sort -u || true)
if [ -z "$urls" ]; then echo "No page URLs to send."; exit 0; fi
echo "$urls"
json=$(printf '%s\n' $urls | python3 -c 'import json, os, sys
urls = [l.strip() for l in sys.stdin if l.strip()][:10000]
print(json.dumps({"host": os.environ["HOST"], "key": os.environ["KEY"],
                  "keyLocation": "https://%s/%s.txt" % (os.environ["HOST"], os.environ["KEY"]),
                  "urlList": urls}))')
code=$(curl -s -o /tmp/indexnow-resp -w '%{http_code}' -X POST https://api.indexnow.org/indexnow \
  -H 'Content-Type: application/json; charset=utf-8' -d "$json")
echo "IndexNow answered HTTP $code"; cat /tmp/indexnow-resp 2>/dev/null || true
case "$code" in 200|202) ;; *) exit 1;; esac
