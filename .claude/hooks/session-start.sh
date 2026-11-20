#!/usr/bin/env bash
# SessionStart hook: prints the project's live state so every session (startup, resume, clear,
# compact) begins from the same facts. Stdout is added to Claude's context. Must never fail.
set -u
ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
cd "$ROOT" 2>/dev/null || exit 0

echo "=== HURUF SESSION CONTEXT (from .claude/hooks/session-start.sh) ==="

if [ -f tracking/HANDOFF.md ]; then
  echo "--- tracking/HANDOFF.md ---"
  head -n 70 tracking/HANDOFF.md
fi

if [ -f tracking/PROGRESS.md ]; then
  echo "--- tracking/PROGRESS.md (status block) ---"
  sed -n '/<!-- status:start -->/,/<!-- status:end -->/p' tracking/PROGRESS.md | grep -v '<!--'
fi

# Current sprint is declared in PROGRESS.md as: "Current sprint: S00"
SPRINT=$(grep -m1 -oE 'Current sprint: S[0-9]{2}' tracking/PROGRESS.md 2>/dev/null | grep -oE '[0-9]{2}')
if [ -n "${SPRINT:-}" ] && [ -f "planning/sprints/sprint-${SPRINT}.md" ]; then
  echo "--- Open tasks in planning/sprints/sprint-${SPRINT}.md ---"
  grep -nE '^\s*- \[( |~|!)\] ' "planning/sprints/sprint-${SPRINT}.md" | head -n 40
fi

if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "--- git ---"
  echo "branch: $(git branch --show-current 2>/dev/null)"
  git log --oneline -n 5 2>/dev/null
  CHANGES=$(git status --porcelain 2>/dev/null | head -n 20)
  if [ -n "$CHANGES" ]; then echo "uncommitted:"; echo "$CHANGES"; fi
fi

if [ ! -f tracking/ONBOARDING-REPORT.md ]; then
  echo ">>> No tracking/ONBOARDING-REPORT.md yet: run /onboard before implementing anything."
fi
echo ">>> Protocol: one task at a time -> /implement-task <TASK-ID>; finish with /end-session."
exit 0
