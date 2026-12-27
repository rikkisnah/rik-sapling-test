#!/usr/bin/env bash
# getall - Pull latest updates for this Sapling repo (called by workspace get-all).
# Sapling equivalent of: git pull --rebase
set -euo pipefail

cd "$(dirname "$0")"

echo "Pulling latest updates (Sapling)..."
# Fetches new public commits and rebases the local draft stack onto main.
sl pull --rebase

echo "✓ rik-sapling-test updated"
