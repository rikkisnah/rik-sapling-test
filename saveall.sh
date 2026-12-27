#!/usr/bin/env bash
# saveall - Save and sync this Sapling repo (called by workspace save-all).
# Sapling equivalent of: git add -A && git commit && git pull --rebase && git push
set -euo pipefail

cd "$(dirname "$0")"

echo "Saving all changes (Sapling)..."
if [ -n "$(sl status)" ]; then
  sl addremove
  sl commit -m "Session update: $(date '+%Y-%m-%d %H:%M') from $(hostname)"
else
  echo "No local changes in rik-sapling-test"
fi

# Pull new public commits and restack any draft commits on top of main,
# then land the stack on GitHub main (pushed drafts become public).
sl pull --rebase
sl push --to main

echo "✓ rik-sapling-test saved and synced"
