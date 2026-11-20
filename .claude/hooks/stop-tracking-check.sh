#!/usr/bin/env bash
# Stop hook: if code changed but nothing under tracking/ changed, block the stop once and ask
# Claude to update tracking. Respects stop_hook_active to avoid loops.
# Opt out for a session with: HURUF_SKIP_TRACKING_CHECK=1 claude
set -u
INPUT="$(cat)"
[ "${HURUF_SKIP_TRACKING_CHECK:-0}" = "1" ] && exit 0
printf '%s' "$INPUT" | grep -Eq '"stop_hook_active"[[:space:]]*:[[:space:]]*true' && exit 0

ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
cd "$ROOT" 2>/dev/null || exit 0
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || exit 0

CHANGED=$(git status --porcelain 2>/dev/null | awk '{print $NF}')
[ -z "$CHANGED" ] && exit 0

CODE=$(printf '%s\n' "$CHANGED" | grep -Ev '^(tracking|docs|planning)/' | grep -Ev '^(data)/' | head -n 1)
TRACK=$(printf '%s\n' "$CHANGED" | grep -E '^tracking/' | head -n 1)

if [ -n "$CODE" ] && [ -z "$TRACK" ]; then
  cat >&2 <<'MSG'
Tracking check: code changed but tracking/ was not updated.
Before stopping, do ONE of these:
  a) Task finished  -> tick the task in planning/sprints/sprint-NN.md with evidence,
                       update tracking/PROGRESS.md and tracking/CHANGELOG.md (Unreleased).
  b) Task unfinished -> write the current state + next step in tracking/HANDOFF.md.
If you are only answering a question mid-task, a one-line HANDOFF note is enough.
MSG
  exit 2
fi
exit 0
