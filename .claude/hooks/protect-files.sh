#!/usr/bin/env bash
# PreToolUse hook (Edit|Write): deterministic guard-rails that CLAUDE.md can only ask for.
# Exit 2 blocks the tool call and shows stderr to Claude.
set -u
INPUT="$(cat)"
FILE=$(printf '%s' "$INPUT" | sed -n 's/.*"file_path"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -n 1)
[ -z "$FILE" ] && exit 0
ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
REL="${FILE#"$ROOT"/}"
BASE="$(basename "$FILE")"

block() { echo "BLOCKED by .claude/hooks/protect-files.sh: $1" >&2; exit 2; }

# 1. Secrets: .env files (except .env.example) and key material.
case "$BASE" in
  .env.example|.env.*.example) ;;
  .env|.env.*) block "editing $REL is not allowed. Document variables in .env.example instead." ;;
  *.pem|*.key|id_rsa*|*.p12|*.keystore) block "key material must never be created or edited by Claude ($REL)." ;;
esac

# 2. Client originals are read-only.
case "$REL" in
  data/raw/*) block "data/raw/ holds client originals and is read-only. Write outputs to data/hbif/ or data/reports/." ;;
esac

# 3. Migrations that already exist on main are immutable.
case "$REL" in
  apps/api/database/migrations/*.php)
    if git -C "$ROOT" cat-file -e "main:$REL" 2>/dev/null; then
      block "$REL is already on main. Create a new migration instead of editing it."
    fi ;;
esac
exit 0
