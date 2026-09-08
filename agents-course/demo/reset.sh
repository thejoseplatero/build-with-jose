#!/usr/bin/env bash
# Reset the triage demo so the build happens live in front of the room.
# Works with or without Claude Code. In the app you can also type /reset-demo.
set -euo pipefail
cd "$(dirname "$0")"

if [ -d .claude/agents ]; then
  rm -rf .claude/agents
  echo "Removed .claude/agents. The specialists are gone."
else
  echo "No .claude/agents found. Already clean."
fi

missing=0
for f in returns-agent retention-agent information-agent; do
  [ -f "backup-agents/$f.md" ] || { echo "MISSING backup-agents/$f.md"; missing=1; }
done
[ "$missing" -eq 0 ] && echo "Safety net intact: 3 files in backup-agents/."

echo
echo "Demo ready. Open the Claude Code app on this folder and build live."
echo "If a live build stalls: cp backup-agents/*.md .claude/agents/"
