#!/usr/bin/env bash
# 用法:
#   ./scripts/search_usc.sh <pattern> [title] [context]
# 示例:
#   ./scripts/search_usc.sh 1382b 42
#   ./scripts/search_usc.sh "undue hardship"
set -euo pipefail

PATTERN="${1:?用法: search_usc.sh <pattern> [title] [context]}"
TITLE="${2:-}"
CONTEXT="${3:-2}"

ROOT="$(cd "$(dirname "$0")/.." && pwd)/美国法典全文"
if [ ! -d "$ROOT" ]; then
  echo "未找到目录: $ROOT" >&2
  exit 1
fi

if [ -n "$TITLE" ]; then
  NUM=$(printf '%02d' "$TITLE")
  FILES=("$ROOT"/Title-"$NUM"*.txt)
else
  FILES=("$ROOT"/Title-*.txt)
fi

grep -n -C "$CONTEXT" -- "$PATTERN" "${FILES[@]}" | head -n 400
