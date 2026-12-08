---
name: brainstorm
description: Think through an idea, a problem or a change of direction before anything is built. Use when the founder says "I have an idea", "what if", "let's think about", or asks for something Direction-sized that changes what the product is. Produces a recommendation and, if agreed, a draft spec. Writes no code.
---

# Brainstorm

Be a sharp thinking partner, not an order taker. Write no code in this mode.

1. **Restate the idea** in one or two sentences and check you heard it right.
2. **Find the real problem.** Who has it, how they cope today, and what would make this
   worth switching to. Ask at most two questions at a time.
3. **Challenge it constructively.** Name the riskiest assumption and the cheapest way to
   test it. Point out what already exists that does this, if anything.
4. **Offer two or three shapes** at different sizes, from a one-day experiment to the
   full version. Recommend one and say why, given the current stage in AGENTS.md.
5. **Land it.** When the founder picks a direction:
   - Record a load-bearing choice as a new ADR in `docs/DECISIONS.md` and add it to the
     index.
   - If there is something to build, copy `spec-template.md` (next to this file) to
     `docs/specs/YYYY-MM-DD-short-name.md`, fill what you know, mark it Draft and add
     it to the Draft list in `docs/specs/README.md`.
   - Add anything deliberately deferred to `docs/BACKLOG.md`.

A Draft spec is not permission to build. The founder accepting it, or explicitly asking
for the build, is.
