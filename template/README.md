# <Project>

<One paragraph: what this is and who it is for. Written for a person arriving cold.>

## Status

<Prototype | In development | Live at <url>>. The current snapshot is in `AGENTS.md`.

## Run it

```sh
<install command>
<dev command>
```

## How this project is organised

This project uses [Cofounder](https://cofounder.md), a starter kit that lets a
non-technical founder build with Claude Code, Codex or another coding agent.

| Path | Holds |
|---|---|
| `AGENTS.md` | Current snapshot and working agreement. `CLAUDE.md` and `GEMINI.md` point to it |
| `.agents/skills/` | Procedures agents load when needed: kickoff, build, design, QA, launch and more |
| `.agents/hooks/` | Load the resume note at session start; run `scripts/check` before finishing |
| `docs/RESUME.md` | Where to pick up unfinished work |
| `docs/SPEC.md` and `docs/specs/` | What the product does, and one spec per feature |
| `docs/DECISIONS.md` | Why: append-only decision records |
| `docs/INFRA.md` | Services, secret names, costs, and what breaks without each |
| `docs/BACKLOG.md` | What was deliberately put off |
