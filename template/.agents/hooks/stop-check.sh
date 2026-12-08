#!/bin/sh
# Cofounder Stop hook (Claude Code and Codex).
# When the agent tries to finish, run scripts/check if the project has one. If it fails,
# send the agent back to fix it (exit 2, reason on stderr). Skips when nothing changed
# since the last passing run, when the agent is already continuing because of this hook,
# or when the project has no scripts/check yet. Prints {} on success, which both tools
# accept as "no decision".
input=$(cat)

root=$(git rev-parse --show-toplevel 2>/dev/null) || { echo '{}'; exit 0; }
check="$root/scripts/check"
[ -x "$check" ] || { echo '{}'; exit 0; }

case "$input" in
  *'"stop_hook_active":true'*|*'"stop_hook_active": true'*) echo '{}'; exit 0 ;;
esac

git_dir=$(git -C "$root" rev-parse --absolute-git-dir 2>/dev/null) || { echo '{}'; exit 0; }
stamp="$git_dir/cofounder-last-pass"
state=$( { git -C "$root" rev-parse HEAD 2>/dev/null; git -C "$root" status --porcelain 2>/dev/null; git -C "$root" diff HEAD 2>/dev/null; } | cksum)

if [ -f "$stamp" ] && [ "$(cat "$stamp")" = "$state" ]; then
  echo '{}'; exit 0
fi

if out=$(cd "$root" && "$check" 2>&1); then
  printf '%s\n' "$state" > "$stamp"
  echo '{}'; exit 0
fi

{
  echo "scripts/check failed. Fix it if it is in scope for this task, then run it again."
  echo "If you cannot fix it, say exactly what fails in your completion receipt."
  echo
  printf '%s\n' "$out" | tail -n 40
} >&2
exit 2
