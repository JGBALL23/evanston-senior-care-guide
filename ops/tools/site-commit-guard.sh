#!/usr/bin/env bash
# site-commit-guard.sh <clone>  (ESCG worker, 22 Dec 2026)
# Run in a clone of main or drafts before `git add -A`. Exits 1 when:
#   - check-citations.sh is still running (it writes a temporary .ilga-bundle.pem
#     into the clone and deletes it at the end; a commit made while it runs carries
#     that file: found 22 Dec 2026 on claude/accuracy-20261222, commit 5565066), or
#   - the work tree holds a changed or new path outside the files a guide change,
#     a build or a test pin may touch.
set -u
dir="${1:-.}"
cd "$dir" || exit 2
bad=0
if pgrep -f "check-citations.sh" >/dev/null 2>&1; then
  echo "GUARD: check-citations.sh is still running; wait for it before committing"; bad=1
fi
while IFS= read -r line; do
  path="${line:3}"
  case "$path" in
    build-guides.py|diagrams.py|sitemap.xml|DEMAND.md|check-guides.js|test.js|_dist/*|research/*) ;;
    *) echo "GUARD: unexpected path in the work tree: $line"; bad=1 ;;
  esac
done < <(git status --porcelain)
[ "$bad" -eq 0 ] && echo "GUARD: ok"
exit "$bad"
