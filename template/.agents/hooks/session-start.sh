#!/bin/sh
# Cofounder SessionStart hook (Claude Code and Codex).
# Prints the resume note and current Git state so every session starts from where the
# last one stopped. Both tools add this output to the agent's context. Never fails.
root=$(git rev-parse --show-toplevel 2>/dev/null) || root=$(pwd)
cd "$root" 2>/dev/null || exit 0

if grep -q 'cofounder:uninitialized' AGENTS.md 2>/dev/null; then
  echo "Cofounder: this project has not been set up yet. Run the kickoff skill (.agents/skills/kickoff/SKILL.md) before anything else."
fi

if [ -f docs/RESUME.md ]; then
  echo "Cofounder resume note (docs/RESUME.md). It is a handoff, not proof; check it against the files:"
  echo
  head -n 60 docs/RESUME.md
fi

if git rev-parse --git-dir >/dev/null 2>&1; then
  echo
  echo "Git branch: $(git branch --show-current 2>/dev/null || echo detached)"
  changes=$(git status --porcelain 2>/dev/null | head -n 20)
  if [ -n "$changes" ]; then
    echo "Uncommitted changes (may belong to another agent; don't discard them):"
    echo "$changes"
  else
    echo "Working tree clean."
  fi
fi
exit 0
