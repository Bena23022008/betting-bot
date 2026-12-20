#!/usr/bin/env bash
# Uloží soubory do větve "data" do složky data/<den>/ (předávání mezi kroky 1 → 2 → 3).
# Použití: scripts/save_data.sh <den YYYY-MM-DD> <soubor> [další soubory…]
set -euo pipefail
day="$1"; shift
git config user.name "betting-bot"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
rm -rf /tmp/datawt
if git fetch --depth 1 origin data 2>/dev/null; then
  git worktree add -B data /tmp/datawt FETCH_HEAD
else
  git worktree add --orphan -b data /tmp/datawt
fi
mkdir -p "/tmp/datawt/data/$day"
for f in "$@"; do [ -e "$f" ] && cp "$f" "/tmp/datawt/data/$day/" || echo "chybí $f"; done
cd /tmp/datawt
git add -A
git commit -q -m "data $day: $(cd "/tmp/datawt/data/$day" && ls | tr '\n' ' ')" || { echo "nic nového"; exit 0; }
for i in 1 2 3 4; do git push -q origin data && exit 0; sleep $((i * 3)); git pull -q --rebase origin data || true; done
exit 1
