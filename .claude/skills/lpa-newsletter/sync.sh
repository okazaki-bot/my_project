#!/bin/bash
# 正本（このフォルダ）を ~/.claude/skills/lpa-newsletter に反映する
set -e
SRC="$(cd "$(dirname "$0")" && pwd)/"
DST="$HOME/.claude/skills/lpa-newsletter/"
mkdir -p "$DST"
rsync -a --delete --exclude '.DS_Store' "$SRC" "$DST"
diff -rq --exclude .DS_Store "$SRC" "$DST" && echo "同期OK: $DST"
