#!/usr/bin/env bash
# PostToolUse hook (Edit|Write): formats the edited file with the project's formatter, if that
# formatter is installed. Silent and non-blocking: it never fails the turn.
set -u
INPUT="$(cat)"
FILE=$(printf '%s' "$INPUT" | sed -n 's/.*"file_path"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -n 1)
[ -z "$FILE" ] || [ ! -f "$FILE" ] && exit 0
ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
REL="${FILE#"$ROOT"/}"

# Note: in `case` patterns `*` also matches "/", so apps/api/*.php covers nested files.
case "$REL" in
  apps/api/*.php)
    if [ -x "$ROOT/apps/api/vendor/bin/pint" ]; then
      (cd "$ROOT/apps/api" && ./vendor/bin/pint --quiet "${FILE}") >/dev/null 2>&1
    fi ;;
  apps/web/*)
    case "$FILE" in
      *.ts|*.tsx|*.js|*.jsx|*.mjs|*.cjs|*.css|*.json|*.md|*.mdx)
        if [ -x "$ROOT/apps/web/node_modules/.bin/prettier" ]; then
          (cd "$ROOT/apps/web" && ./node_modules/.bin/prettier --write --log-level warn "${FILE}") >/dev/null 2>&1
        fi ;;
    esac ;;
  tools/*.py|scripts/*.py)
    if command -v ruff >/dev/null 2>&1; then ruff format --quiet "${FILE}" >/dev/null 2>&1; fi ;;
esac
exit 0
