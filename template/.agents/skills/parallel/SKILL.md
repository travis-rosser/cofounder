---
name: parallel
description: Rules for more than one agent writing to the same project at once, such as two Claude Code sessions, or Claude Code and Codex side by side. Use before starting a second writer, or when you find another agent's changes in progress.
---

# Parallel work

One agent working alone stays in the main folder. These rules apply only when two or
more agents write at the same time. An unfamiliar branch or a dirty folder does not by
itself prove another agent is active; ask the founder if it matters.

- **Each writer gets its own worktree.** Use your tool's built-in isolation where it has
  one: `claude --worktree <name>` in Claude Code, a Worktree thread in the Codex app, or
  `/worktree` in the Codex CLI. Otherwise run
  `git worktree add .worktrees/<task> -b <task>`; `.worktrees/` is ignored.
- **Separate resources.** Give each writer its own dev server port and its own test
  database or sandbox data, so they don't trample each other.
- **Leave a handoff note** at `docs/handoffs/<task>.md`: the goal, the branch, what is
  done, what was checked, and anything the integrator must know.
- **One integrator merges, one branch at a time.** Merge, run `scripts/check` and look at
  the combined result before the next merge. Resolve conflicts on purpose; never by
  taking one side wholesale.
- **Clean up in order:** remove the worktree (`git worktree remove`) before deleting its
  branch, then delete the handoff note once its contents are in the real records.

Private agent memory doesn't travel between tools. Anything the next writer needs goes
in the repo: the handoff note, `docs/RESUME.md`, or the spec.
