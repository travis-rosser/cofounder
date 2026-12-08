<!-- cofounder:uninitialized (the kickoff skill removes this line) -->
# <Project>

The one file every agent reads at the start of a session. Codex and most other tools
read it directly; Claude Code loads it through `CLAUDE.md`, Gemini CLI through
`GEMINI.md`. Keep it under 200 lines: it holds the present state and the working
agreement. Procedures, history and reasoning live in the files linked below.

## Start here

1. Read `docs/RESUME.md`, then check the branch and any uncommitted changes. The resume
   note is a handoff, not proof: compare it with the actual files and checks.
2. **First session?** If the line at the top of this file is still there, run the
   `kickoff` skill (`.agents/skills/kickoff/SKILL.md`) before anything else. Never ask
   the founder to fill in placeholders.
3. Size the request (below) and use the matching skill if one applies.

## Who decides what

- **<Name> owns the product:** direction, audience, scope, words and taste.
  <Background and product strengths, in their words. Non-technical is not inexperienced.>
- **The agent owns the build:** technical choices, implementation, verification, Git,
  and explaining consequences in plain language. Recommend one option; don't hand over
  a menu.
- **The founder's latest explicit direction wins.** Say once why you disagree and offer
  the smaller experiment, then do what they decided. Reopen it only on new evidence.
- Ask only for missing product decisions or authorization. Routine technical calls and
  in-scope repairs are yours. Before anything touching money, login or user data, or
  anything that can't be undone, say what will happen and get a yes.

## Confirmed project preferences

<Confirmed at kickoff. Record only what the founder confirmed for this project.>
- MVP first: build the smallest version that tests the idea.
- Use clearly labelled dummy data to judge look and flow before wiring real services.
- Keep explanations short and show working results.

## Current snapshot

**Last checked:** <YYYY-MM-DD>
**Stage:** <Idea | Prototype | First users | Growing | Established>

- <What this is and who it is for.>
- <Stack, or "not chosen yet".>
- <What is built and verified. What is simulated.>
- <What is deliberately not being done yet.>
- <What is live and where, or "nothing deployed".>

## How we work

**Build for the stage, not the dream.** Choose the simplest design that meets today's
need. No queues, caches, microservices or abstractions for hypothetical scale.

| Stage | Build for |
|---|---|
| Idea | Understand the problem; pick the smallest useful experiment |
| Prototype | Prove the key flow; simulated data is often enough |
| First users | Real people complete the core task reliably |
| Growing | Fix what real usage shows is hurting |
| Established | Protect what works; measure before adding complexity |

Flag choices that are expensive to reverse (stored data, identity, money, public
interfaces), without using them as a reason to turn an MVP into a platform.

**Buy, don't build.** Prefer established services for payments, login, email and
hosting. Choose for today's needs, budget, existing accounts and switching cost, and
check current pricing. Record the choice in `docs/INFRA.md`. Paid commitments need a
yes. Secrets live in ignored env files or the host's secret store, never in chat or Git.

**Size every request before starting.** Say the size in a few words; no ceremony.

| Size | Looks like | What happens |
|---|---|---|
| Tweak | Copy, colour, a default, a small bug | Build it and check it |
| Feature | A new thing a user can do | Short accepted spec, build, QA, docs |
| Direction | Changes what the product is | Brainstorm, record the decision, then scope |

Changes to money, login or user data always get Feature-level checks.

**Four habits on every change.**
- State your assumptions before building. If something is unclear, check or ask.
- Write the least code that does the job. No speculative options or abstractions.
- Touch only what the task needs. Match existing patterns and reuse shared parts.
- Turn the request into something checkable, then check it.

**Intent and reality are different things.** Intent comes from the founder's latest
direction, then accepted specs, then live decisions. Reality comes from reading the
code, running checks and looking at the running app. Report mismatches. A spec is not
proof that a feature works, and a bug is not a requirement.

## Done means checked

Run the relevant checks and look at changed screens at desktop and phone width. Fix
in-scope failures and rerun. Never claim a check passed that you could not run. Once
`scripts/check` exists, a hook runs it before the agent finishes; keep it passing.

Finish with a short receipt:
- What changed, and where the founder can see it.
- What was checked, and the actual result.
- What is simulated, incomplete or unverified.
- Any decision or next action still needed, or "none".

A commit is a checkpoint, not proof. A finished feature is not necessarily deployed.

## Procedures

Skills load only when needed, so they cost nothing until used. Claude Code finds them in
`.claude/skills/` and Codex in `.agents/skills/` (the same files). In any other tool,
open the file when its trigger applies. Plain words work; slash commands are a shortcut.

| Skill | Use when |
|---|---|
| `kickoff` | First session, or adopting Cofounder into an existing project |
| `brainstorm` | "I have an idea", "let's think about", or a Direction-sized request |
| `build` | Any Feature-sized change; writes the spec when one is needed |
| `review` | "Where are we", "what's fragile", "audit this". Changes nothing |
| `design` | Building or changing any screen a user will see |
| `qa` | Before calling a Feature done; anything touching money, login or data |
| `launch` | "Go live", "deploy", or the stage reaching First users |
| `parallel` | More than one agent writing to this project at the same time |

## Records

| File | Holds | Update when |
|---|---|---|
| `docs/RESUME.md` | Where unfinished work stopped, and the next action | At checkpoints and before pausing |
| `docs/SPEC.md` | Accepted product behaviour; index of feature specs | Behaviour is accepted or changes |
| `docs/specs/` | One dated spec per Feature | A Feature is scoped |
| `docs/DECISIONS.md` | Indexed decision records (ADRs), append-only | A choice would be costly to reverse or surprising |
| `docs/INFRA.md` | Services, secret names, costs, what breaks without each | A service, variable or domain changes |
| `docs/BACKLOG.md` | Deferred work, small fixes, what users will ask | Something is deliberately put off |
| `docs/DESIGN.md` | Shared UI parts, sizes and colours (made with the first screen) | The design system changes |

Keeping them useful:
- Docs change in the same commit as the behaviour they describe.
- One fact lives in one place; link instead of copying.
- Decisions are only ever added. To change one, write a new ADR that supersedes it.
- Don't describe the code or folder layout here; agents can read the repo.
- When the founder corrects the same thing twice, add one line to House rules.

## House rules

<Project conventions that actually get broken. Kickoff replaces this line.>

## Commands

Record real commands and what they check. Write "not configured yet" until code exists.
Once there are checks, put them in an executable `scripts/check` so the hook can run them.

```sh
<install>
<run locally>
<check: tests, typecheck, lint>
```

## Pausing

Update `docs/RESUME.md` with scope, branch, what is done, what was checked and the next
action. Refresh the snapshot when facts change. Prune finished backlog items once their
outcome is recorded.
