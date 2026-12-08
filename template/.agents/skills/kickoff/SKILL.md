---
name: kickoff
description: Set up a new Cofounder project or adopt Cofounder into an existing one. Use in the first session (when AGENTS.md still starts with the cofounder:uninitialized line) or when the founder says "let's get started" or "adopt Cofounder here".
---

# Kickoff

The founder should never have to edit placeholders or operate Git. You do the setup and
ask only what you cannot find out.

## 1. Preserve what already exists

Look at the root, README, any agent instruction files, Git status and existing docs
before writing anything.

- **New project:** the template contents (including hidden files) belong in the project
  root, not nested inside a `template/` folder.
- **Existing project:** add missing files and merge on purpose. Never replace an existing
  README, AGENTS.md, CLAUDE.md, GEMINI.md, docs or settings with template stubs. Combine
  missing `.gitignore` lines. If CLAUDE.md exists, add `@AGENTS.md` to it once instead
  of overwriting it. Merge hook entries into existing `.claude/settings.json` and
  `.codex/hooks.json` without removing anything already there.
- **Repeat adoption or upgrade:** keep completed docs and preferences. Review the diff,
  check every JSON file parses, and avoid duplicate imports or hooks.

Explain real conflicts. Ask only when the answer cannot be inferred safely.

## 2. Check the tool can see everything

- Claude Code reads `CLAUDE.md` (which imports `AGENTS.md`) and finds skills in
  `.claude/skills/`. Those entries are links to `.agents/skills/`. If a link shows up as
  a small text file instead of a folder (common on Windows without developer mode),
  replace it with a copy of the matching `.agents/skills/` folder.
- Codex reads `AGENTS.md` and `.agents/skills/` directly. Its project hooks in
  `.codex/hooks.json` run only after the founder trusts them: tell them once to type
  `/hooks` in Codex and approve the two Cofounder hooks.
- Other tools: if they don't read AGENTS.md automatically, say so and point them at it.

## 3. Get Git in place

Initialize Git if there is none. Keep any existing work and branches. Commit the
template as the first checkpoint.

## 4. Learn the project

Use what already exists first. Then ask a few plain questions, one or two at a time:
- What is it, and who is it for?
- What exists today, if anything?
- What is the smallest result that would be useful?
- What is your background, and how do you like to work? (Non-technical is not
  inexperienced: a product veteran needs a different collaborator than a first-timer.)

## 5. Confirm preferences and stage

Offer the defaults in AGENTS.md (MVP first, labelled dummy data, short explanations) as
suggestions to adapt, not rules. Record only what the founder confirms for this project.

Set the stage from evidence. Default to Idea only when nothing says otherwise.

## 6. Fill in the records honestly

- Replace every placeholder in AGENTS.md. Unknowns are written as unknown; commands with
  no code yet say "not configured yet".
- Fill `docs/SPEC.md` scope if it is clear. Leave other docs as marked stubs until needed.
- Write an ADR only for a real decision with known reasoning. Installing Cofounder is
  not a decision about the product.
- Set `docs/RESUME.md` to the next concrete action.

## 7. Read it back, then finish

Read the short snapshot back to the founder and invite corrections. If a correction is
needed before you can continue, wait for it.

Then remove the `cofounder:uninitialized` line from the top of AGENTS.md, commit only
the intended changes, and give one clear next step. For an existing project, say what
was added and what was preserved.

Finally, offer once to back the project up to a private GitHub repository, and explain
in one sentence why (a lost laptop shouldn't lose the project). Creating an account or
repository is the founder's yes to give.
