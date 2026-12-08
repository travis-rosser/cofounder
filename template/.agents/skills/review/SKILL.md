---
name: review
description: Report where the project stands without changing anything. Use when the founder asks "where are we", "what's fragile", "audit this", "is this ready", or wants a second opinion on the code. Read-only.
---

# Review

Change nothing. Read the code, run the checks that are safe to run, and compare what
the docs say with what the app actually does.

Report, in this order:
1. **Blocking this stage:** what would stop the current stage in AGENTS.md from working.
2. **Fragile:** what is likely to break, and what would break with it.
3. **Over-built:** machinery the current stage doesn't need yet.
4. **Missing:** what the stage needs that isn't there (checks, error visibility, backups).
5. **Docs vs reality:** every place a spec, ADR or snapshot disagrees with the code.

End with an ordered list of recommendations, each with its size (Tweak, Feature or
Direction). Estimate time only if asked.

For a line-by-line review of a diff or pull request, your tool's built-in review command
(`/review` in Claude Code and Codex) is a good companion; this skill is the product-level
view.
