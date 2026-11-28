#!/bin/sh
# Writes the state snapshots the tests run on. Usage: sh prepare.sh REPO_DIR [DEST]
# REPO_DIR is a clone of the repository with the branch ops/operator-state fetched
# (git fetch origin ops/operator-state). DEST defaults to /tmp/escg-v48.
set -e
REPO="$1"; T="${2:-${ESCG_T:-/tmp/escg-v48}}"
snap() {
  mkdir -p "$T/$2/ops"
  for f in esc-tour-loop.json cloud.json loopctl.py; do git -C "$REPO" show "$1:ops/$f" > "$T/$2/ops/$f"; done
}
snap 72659f65c21c9c44a81a1222f5142d7dfead4ec5 before        # 28 Nov 2026 08:39:37Z, session cse_014eaiSatXS1q27vkUDbsXyD still open
snap ba961bf4009614a79425f489fa0b96dde4e3ca65 after         # 28 Nov 2026 08:40:02Z, the same session closed (12-hour rest recorded)
snap 7c7a8ef31f4a65a5ecdaadbee6fbd890a9263fb9 src/7c7a8ef   # earlier states for the gates that must not change
snap e54ef92b7dc6e0585b5c4b7b68bf9a29f1d882dc src/e54ef92
snap c3ba2046236c673b1ef9f09703ec3f68b2738f2d src/c3ba2046
snap e176804620187d485a81aefce616f1442f6f5bd5 head          # helper v4.8.1 as deployed 28 Nov 2026 18:55Z
cp "$(dirname "$0")/close_args.json" "$T/close_args.json"
echo "snapshots in $T"
