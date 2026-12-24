#!/usr/bin/env bash
# Read Illinois statutes and Administrative Code from a worker session in one call, with full TLS validation.
# Why (lab lens operations, 24 Dec 2026): a session spent six calls rediscovering what
# ops/research/ilga-reading-route-2026-12-01.md already says (WebFetch 403, curl exit 60 without the Sectigo
# intermediate, www.ilga.gov "Access Denied" to automated clients). Only ftp.ilga.gov is read, plain curl agent,
# never -k. The bundle is written OUTSIDE any clone (a stray .pem reached PR 462 on 22 Dec).
# Usage:
#   bash ops/tools/ilga.sh url  https://ftp.ilga.gov/ILCS/...html        # text of one file
#   bash ops/tools/ilga.sh ilcs 210 9 90                                  # 210 ILCS 9/90 (Sec. 90 of Act 9, Ch. 210)
#   bash ops/tools/ilga.sh part 077 295 'guarant|responsible party'      # every section of 77 Ill. Adm. Code 295 whose text matches
#   bash ops/tools/ilga.sh part 077 295                                   # list the section files of the Part
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
B="${TMPDIR:-/tmp}/ilga-bundle.pem"
[ -s "$B" ] || cat /root/.ccr/ca-bundle.crt "$HERE/certs/sectigo-public-server-authentication-ca-ov-r40.pem" > "$B"
get() { curl -sS -L --max-time 30 --cacert "$B" "$1"; }
txt() { sed 's/<[^>]*>//g;s/&nbsp;/ /g;s/&amp;/\&/g' | tr -s ' \t\r\n' ' '; echo; }
case "${1:-}" in
  url)  get "$2" | txt ;;
  ilcs) ch=$(printf '%04d' "$2"); act=$(printf '%04d' "$3")
        get "https://ftp.ilga.gov/ILCS/Ch%20${ch}/Act%20${act}/${ch}${act}0K${4}.html" | txt ;;
  part) t=$(printf '%03d' "$((10#$2))"); p=$(printf '%05d' "$((10#$3))")
        files=$(get "https://ftp.ilga.gov/JCAR/AdminCode/${t}/" | grep -oE "${t}${p}[0-9A-Z]+R\.html" | sort -u)
        if [ -z "${4:-}" ]; then echo "$files"; exit 0; fi
        for f in $files; do s=$(get "https://ftp.ilga.gov/JCAR/AdminCode/${t}/$f" | txt | tr -cd '\11\12\15\40-\176')
          if echo "$s" | grep -qiE "$4"; then echo "== $f"; echo "$s" | grep -oiE ".{0,240}($4).{0,240}" | head -3; fi; done ;;
  *) sed -n '2,13p' "$0"; exit 2 ;;
esac
