# Changes

## 2026-12-08: Built on what Claude Code and Codex now do natively

- **One instruction file, under 200 lines.** `COFOUNDER.md` is folded into `AGENTS.md`.
  `CLAUDE.md` and `GEMINI.md` now import only `AGENTS.md`, so Claude Code loads about 160
  lines instead of 276, and Codex reads the whole working agreement instead of a pointer
  to it. A test keeps it under 200 lines.
- **Procedures are skills.** Kickoff, brainstorm, build, review, design, QA, launch and
  parallel work now live in `.agents/skills/` in the open Agent Skills format. Codex reads
  them there and Claude Code through links in `.claude/skills/`. They load only when a
  task needs them, so they cost nothing the rest of the time.
- **Custom slash commands removed.** Claude Code folded commands into skills, and Codex
  never had them. Every skill can still be called by name.
- **Hooks that help instead of guard.** A start-up hook shows the resume note and Git
  state at the beginning of every session. A stop hook runs `scripts/check` when the agent
  tries to finish and sends it back if the check fails. Both are plain `sh`, shared by
  Claude Code and Codex, and need no Python.
- **Git guard removed.** Both tools now give parallel agents their own worktrees. The
  guard covered only some edits and needed Python; the `parallel` skill states the rules
  plainly instead.
- **Fewer docs, each with one job.** `ARCHITECTURE.md` is gone (agents read the code
  itself). `UPDATES.md` and `HELP-ARTICLES.md` became the Small fixes and Users will ask
  sections of `BACKLOG.md`. Plans and session logs are covered by specs and Git history.
  The spec template moved into the brainstorm skill. Design-system notes go in
  `docs/DESIGN.md`, created with the first screen.
- **Personal agent settings stay local.** `.claude/settings.local.json` and
  `CLAUDE.local.md` are ignored.
- **Tests cover the new pieces.** The hooks are tested in real Git repositories, and the
  template's structure (line limit, skill format, links, hook config) is checked on every
  push.

## 2026-09-23: Simpler daily work, clearer continuity

- **Support one agent or several.** One agent can work in one folder. Concurrent writers
  get separate working copies, task notes, and one integration owner.
- **Keep preferences with the project.** Every agent can read the same confirmed working
  preferences. Personal defaults are optional; projects can differ.
- **Start small.** MVPs and clearly identified dummy data are useful defaults. Build the
  machinery when the current problem needs it, not for hypothetical scale.
- **Respect product experience.** Non-technical does not mean inexperienced. Record the
  founder's background and tailor the collaboration accordingly.
- **Push back constructively.** Suggest a smaller experiment, explain the tradeoff once,
  and honor the founder's decision unless new evidence changes the situation.
- **Leave a place to resume.** A short checkpoint captures unfinished work, checks, and
  the next action for the same agent returning later or a different agent taking over.
- **Separate plans from working software.** Specs describe intent; inspection and actual
  checks establish what works. Report disagreements clearly.
- **Make completion checkable.** Report what changed, what was checked, simulations,
  limitations, and any next action. Fix ordinary in-scope defects during a build.
- **Shorten daily instructions.** Detailed kickoff, Git, design, QA, and launch procedures
  load when needed instead of all being mandatory startup reading.
- **Adopt safely into existing projects.** Preserve current docs and settings, merge
  instructions deliberately, and avoid duplicate imports or hooks on repeat adoption.
- **Choose services for the project.** Consider budget, existing accounts, current
  requirements, and switching cost. Offer remote backup early.
- **Correct and test the Git guard.** Allow solo feature branches, make parallel mode
  explicit, handle nested new paths and JSON correctly, and remove worktrees before
  deleting their branches. Document the guard's limited coverage and Python 3 dependency.
- **Test agent behavior separately.** Add repeatable scenarios for Claude Code and Codex;
  automated guard checks are not evidence that live agents passed those scenarios.
