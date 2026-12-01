#!/bin/sh
# check-citations.sh — resolves every citation in the five guides against
# the live internet. check-guides.js verifies a citation's SHAPE; only the
# network verifies that it is not dead.
#
# Written 2026-10-18 after one citation was found pointing at
# www.carescout.com, which returns 404. The PDF lives on
# assets.carescout.com. A dead citation is worse than no citation: it reads
# as verified.
#
# Usage:  sh check-citations.sh        (exit 0 = every citation resolves)
#
# KNOWN LIMITATION (recorded 2026-11-04): ilga.gov sends its server
# certificate without the intermediate certificate. Browsers fetch the
# missing intermediate themselves, so the pages open normally, but curl
# cannot complete the chain and this script reports every ilga.gov URL as
# FAIL 000 ("unable to get local issuer certificate"). Checked with
# `openssl s_client` for ilga.gov, www.ilga.gov, lrb.ilga.gov and
# witnessslips.ilga.gov; beta.ilga.gov verifies.
#
# Do NOT work around this by turning certificate validation off (-k,
# --insecure, or an empty CA bundle): a citation this script cannot verify
# must stay a failure.
#
# U11, 1 Dec 2026: the script now supplies the missing intermediate the
# way a browser does. certs/sectigo-public-server-authentication-ca-ov-r40.pem
# is the certificate named in the "CA Issuers" field of ilga.gov's own
# certificate (http://crt.sectigo.com/SectigoPublicServerAuthenticationCAOVR40.crt,
# subject "Sectigo Public Server Authentication CA OV R40", issued by
# "Sectigo Public Server Authentication Root R46", valid to 13 May 2040,
# SHA-256 8E:B2:F1:7D:66:89:41:C3:9A:7F:CA:0C:EE:12:7A:E0:EB:AF:44:46:10:63:1C:CA:3C:D1:9E:AB:46:C5:82:4A).
# Before every run the script proves with `openssl verify` that this
# intermediate chains to a root already in the system trust store, and
# only then adds it to that store's roots for ilga.gov addresses. The root
# still has to come from the system store and the server certificate is
# still fully validated; nothing is trusted that a browser would not trust.
# If openssl or a system CA file is missing, or the proof fails, ilga.gov
# addresses fail as before. When the intermediate expires or ilga.gov
# changes certificate authority, replace the file from the new
# certificate's "CA Issuers" address.

set -u
cd "$(dirname "$0")" || exit 1

# Git Bash on Windows aliases `curl` to Invoke-WebRequest in some shells,
# so this project has always called curl.exe explicitly. That name does
# not exist on Linux, where the cloud routine runs. Pick whichever is
# actually present instead of hardcoding either.
if command -v curl.exe >/dev/null 2>&1; then
  CURL() { curl.exe "$@"; }
elif command -v curl >/dev/null 2>&1; then
  CURL() { curl "$@"; }
else
  echo "  no curl available - cannot resolve citations"
  exit 1
fi

# ilga.gov's missing intermediate (U11; see the header). Only with a plain
# curl that reads a CA file: curl.exe on Windows uses the Windows store,
# which fetches the intermediate itself.
ILGA_BUNDLE=""
ILGA_INTER=certs/sectigo-public-server-authentication-ca-ov-r40.pem
if ! command -v curl.exe >/dev/null 2>&1 && command -v openssl >/dev/null 2>&1 && [ -f "$ILGA_INTER" ]; then
  SYS_CA=""
  for f in "${CURL_CA_BUNDLE:-}" "${SSL_CERT_FILE:-}" /etc/ssl/certs/ca-certificates.crt /etc/pki/tls/certs/ca-bundle.crt /etc/ssl/cert.pem; do
    if [ -n "$f" ] && [ -f "$f" ]; then SYS_CA=$f; break; fi
  done
  if [ -n "$SYS_CA" ] && openssl verify -CAfile "$SYS_CA" "$ILGA_INTER" >/dev/null 2>&1; then
    ILGA_BUNDLE=.ilga-bundle.pem
    cat "$SYS_CA" "$ILGA_INTER" > "$ILGA_BUNDLE"
    echo "  ilga.gov intermediate verified against $SYS_CA"
  else
    echo "  ilga.gov intermediate NOT verified - ilga.gov citations will fail"
  fi
fi

# The slug list is DERIVED from build-guides.py. It used to be five names
# typed in here, which meant a sixth guide's citations were silently never
# resolved - the suite printed 'all 10 citations resolve' while two new
# government URLs went unchecked. A gate that does not grow with the
# library is a gate that stops being a gate.
python -c "
import io, re, os
GEN = io.open('build-guides.py', encoding='utf-8').read()
S = re.findall(r'^\s+\"slug\": \"([a-z0-9-]+)\"', GEN, re.M)
if len(S) < 5:
    raise SystemExit('could not read the slug list out of build-guides.py')
print('SLUGS %d' % len(S), file=__import__('sys').stderr)
seen = []
for s in S:
    t = io.open(os.path.join('_dist', 'guides', s, 'index.html'), encoding='utf-8').read()
    m = re.search(r'(?is)<h2 class=\"res__h\">Sources</h2>(.*?)</ul>', t)
    if not m:
        raise SystemExit('no sources block in ' + s)
    for h in re.findall(r'href=\"(https?://[^\"]+)\"', m.group(1)):
        if h not in seen:
            seen.append(h)
io.open('.cites.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(seen) + '\n')
print(len(seen))
" > .cite-count || exit 1

total=$(cat .cite-count)
fail=0
echo "  resolving $total unique citations"

while IFS= read -r u; do
  [ -z "$u" ] && continue
  case "$u" in
    https://ilga.gov/*|https://*.ilga.gov/*)
      if [ -n "$ILGA_BUNDLE" ]; then
        code=$(CURL -s -o /dev/null -L --max-time 35 -A "Mozilla/5.0" --cacert "$ILGA_BUNDLE" -w '%{http_code}' "$u")
      else
        code=$(CURL -s -o /dev/null -L --max-time 35 -A "Mozilla/5.0" -w '%{http_code}' "$u")
      fi ;;
    *) code=$(CURL -s -o /dev/null -L --max-time 35 -A "Mozilla/5.0" -w '%{http_code}' "$u") ;;
  esac
  case "$code" in
    200|301|302) printf "  %-4s %s\n" "$code" "$u" ;;
    *) printf "  FAIL %-4s %s\n" "$code" "$u"; fail=$((fail + 1)) ;;
  esac
done < .cites.txt

rm -f .cite-count .ilga-bundle.pem
if [ "$fail" -eq 0 ]; then
  echo ""
  echo "  all $total citations resolve"
  exit 0
fi
echo ""
echo "  $fail dead citation(s)"
exit 1
