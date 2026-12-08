---
name: build
description: Build a Feature-sized change from scope to verified result. Use when the founder asks for a new thing a user can do, or anything touching money, login or user data. Writes a short spec if there isn't an accepted one, builds, checks, updates docs and finishes with a receipt.
---

# Build

1. **Orient.** Read `docs/RESUME.md`, check Git status, and look at the code you are
   about to change. If another agent is writing to this project at the same time, follow
   the `parallel` skill first.
2. **Scope.** Find the accepted spec in `docs/specs/`. If there isn't one, write a short
   one from `.agents/skills/brainstorm/spec-template.md`. A clear request from the
   founder accepts it; ask only about product decisions that are genuinely open.
3. **Plan briefly.** For anything over an hour of work, use your tool's plan mode or
   list the steps in a sentence each, so the founder can redirect early.
4. **Build in small steps.** Commit at each working checkpoint with a plain message.
   Update `docs/RESUME.md` at meaningful checkpoints so an interrupted session can be
   picked up by any agent.
5. **Check it.**
   - Run `scripts/check` (or the commands in AGENTS.md). Add or update tests for the
     behaviour you changed when the project has tests.
   - Screens: follow the `design` skill and look at the result at desktop and phone size.
   - Money, login or user data: run the `qa` skill.
   - Fix in-scope failures and rerun. Don't ask the founder to approve routine repairs.
6. **Update the records** in the same commit: `docs/SPEC.md` for accepted behaviour,
   `docs/INFRA.md` for services and secrets, an ADR for costly-to-reverse choices, and
   `docs/BACKLOG.md` for anything deferred. Mark the spec Shipped.
7. **Finish with the receipt** from AGENTS.md: what changed and where to see it, what
   was checked and the result, what is simulated or unverified, and any next action.
