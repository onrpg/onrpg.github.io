#!/usr/bin/env bash
# ranking.sh FILE: the ranking of the game server (GAME_SERVER, GAME_CERTIFICATE). When it does not answer, or answers something else, the one the page has now.
set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
page="${PAGE:-https://onrpg.github.io}"
printf '%s\n' "${GAME_CERTIFICATE:-}" >"$tmp/crt"
port="${GAME_SERVER##*:}"
if curl -sf -m 15 --retry 2 --max-filesize 200000 --cacert "$tmp/crt" --connect-to "mmorpg:$port:$GAME_SERVER" "https://mmorpg:$port/v1/ranking" 2>/dev/null | python3 "$here/ranking.py" >"$tmp/new"; then
  mv "$tmp/new" "$1"; echo "a new ranking"
elif curl -sf -m 15 --max-filesize 200000 "$page/ranking.json" | python3 "$here/ranking.py" >"$tmp/old"; then
  mv "$tmp/old" "$1"; echo "::warning::the game server gave no ranking: the last one stays"
else
  echo "::warning::no ranking at all"
fi
