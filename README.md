# Cofounder

Cofounder is a project harness that turns your AI coding agent into a technical cofounder:
one that remembers what you're building, has opinions about how to build it, and guides you
the way a real technical cofounder would.

It holds everything a project needs to survive being built one session at a time. A
briefing the agent reads before it touches anything. A permanent record of what you
decided and why, so nobody reopens it in six weeks. The rules for how it builds, when it
argues with you, and what it will never do without telling you first.

Copy it into your project, say "let's get started," and the agent interviews you and fills
the whole thing in.

Works with **Claude Code** and **OpenAI Codex** out of the box, and with any agent that
reads `AGENTS.md` (Gemini CLI, Cursor, Copilot and others).

---

## Why "Cofounder"

Have you ever thought you needed a technical cofounder before you could build anything?

They're the hardest hire in software. Rare, expensive, they want equity, and even when you
find one, the two of you working well together is luck. Most builders never get that
person.

Your agent could do that job. Out of the box it doesn't. It builds what you ask, agrees
with almost everything you say, and shows up every morning knowing nothing about what
you're building.

Cofounder changes how it thinks, not just what it knows. It sizes a request before it
starts. It builds for the stage you're actually at instead of the one you're imagining.
And it holds onto the point of the whole thing while it works.

That last one is the part people underestimate. An agent doesn't go off the rails because
it's careless. It goes off because each next step looked reasonable on its own, and so did
the one after that, and six reasonable steps later it's building something you never asked
for. It has nothing to check itself against.

Cofounder is what it checks against. What you're building and why, what you already
decided, what's deliberately out of scope, all written down and read before it starts. So
drift gets caught while it's still one step off, not six.

A cofounder tells you you're heading the wrong way. An agent that only wants to be helpful
gets you there faster.

---

---

## Who this is for

The product person. The business person. The person who knows an industry inside out and
can see the thing that ought to exist in it.

You don't have to be technical to start building something with an AI agent. You don't
have to be an engineer.

What you need is to know your product, or your idea, or your industry. The agent is going
to bring you real decisions: what this is for, who it's for, what's in and what's out, and
what the smallest version is that proves it. That's the cofounder's half of the deal.
Your half is to decide.

If you're a strong engineer, you'll probably build your own version of this, and you'd be
right to. I built this one for everyone else.

---

---

## What the tools already do, and what they still don't

Coding agents changed a lot in 2026, and a starter kit that ignores that looks old fast.
So it's worth being precise about what Cofounder is for now.

**What Claude Code and Codex now handle on their own:** reading a project instruction file
at the start of every session, loading reusable procedures ("skills") only when they're
needed, running scripts at fixed moments ("hooks"), planning before building, reviewing a
diff, giving each parallel agent its own working copy, and remembering some things about
you between sessions.

Cofounder leans on all of that instead of rebuilding it. Earlier versions shipped their
own slash commands, a Git guard script and a long set of procedure files that every
session had to read. Those are gone. The procedures are now skills that cost nothing until
they're used, and the guard is replaced by the tools' own worktrees.

**What they still don't do:**

- **Their memory is private.** Claude's auto memory and Codex's memories live on one
  machine, inside one tool. Switch tools, switch laptops or bring in a second agent and
  it's gone. Cofounder keeps the record in the repo, where every agent and every person
  can read it.
- **They don't know your product.** An instruction file is empty until someone writes it.
  Cofounder's kickoff interviews you and writes it for you.
- **They aren't opinionated about building for a non-technical founder.** Out of the box
  an agent builds what you ask. It doesn't size the request, push back on scope, build for
  your stage, or keep a record of why you chose what you chose.

That last part is the bigger half of Cofounder, and no tool update replaces it.

---

## How it works

There are three layers, ordered by how often the agent reads them. The one it reads every
session is the shortest on purpose.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ffffff','primaryTextColor':'#18181b','primaryBorderColor':'#3f3f46','secondaryColor':'#fafafa','tertiaryColor':'#ffffff','lineColor':'#52525b','textColor':'#18181b','clusterBkg':'#f4f4f5','clusterBorder':'#a1a1aa','edgeLabelBackground':'#ffffff','nodeBorder':'#3f3f46'},'flowchart':{'padding':14,'nodeSpacing':20,'rankSpacing':26,'diagramPadding':16,'useMaxWidth':true}}}%%
flowchart TB
    subgraph T0["EVERY SESSION · loaded automatically"]
        AG["<b>AGENTS.md</b> · under 200 lines<br/><i>Who decides what, where we are, how we work</i>"]
        RES["<b>RESUME.md</b> · via a start-up hook<br/><i>Where the last session stopped</i>"]
    end
    subgraph T1["ON DEMAND · skills, loaded only when the task needs them"]
        SK["<b>kickoff · brainstorm · build · review</b><br/><b>design · qa · launch · parallel</b>"]
    end
    subgraph T2["REFERENCE · read when relevant"]
        SPEC["<b>SPEC.md</b> + <b>specs/</b> · <i>what it does</i>"]
        DEC["<b>DECISIONS.md</b> · <i>why, append-only</i>"]
        INFRA["<b>INFRA.md</b> · <i>what breaks without what</i>"]
        BACK["<b>BACKLOG.md</b> · <i>what was put off</i>"]
    end
    T0 ~~~ T1 ~~~ T2

    classDef box fill:#ffffff,stroke:#52525b,color:#18181b,stroke-width:1px
    class AG,RES,SK,SPEC,DEC,INFRA,BACK box
    style T0 fill:#f4f4f5,stroke:#a1a1aa,color:#18181b
    style T1 fill:#f4f4f5,stroke:#a1a1aa,color:#18181b
    style T2 fill:#f4f4f5,stroke:#a1a1aa,color:#18181b
```

Three things make that hold up over months:

- **Everything the agent reads costs attention.** Whatever loads at the start of a session
  competes with the actual work. So one short file describes the present, procedures load
  only when they're needed, and anything that only ever grows, like decisions, gets an
  index instead of being read front to back.
- **Stale text is worse than no text.** You'd read an old note and think "that's probably
  not true anymore." The agent won't. It'll build it. So every file says what it's in
  charge of, and the agent checks current facts against the actual code before relying
  on them.
- **Decisions have to defend themselves.** If you don't write down why you chose
  something, a future session will helpfully undo it. And the part that does the real work
  isn't the decision, it's the list of what you rejected and why.

### The bigger half

The memory is the smaller half. The bigger half is how the agent *acts*, and it's written
in plain English at the top of `AGENTS.md`.

You're the product owner: you decide what gets built and whether it's any good. The agent
decides whether the build is correct, and runs the work. It makes the technical calls
instead of asking you about plumbing. It explains in consequences, not technologies. It
says what it thinks once and then builds. It sizes every request before starting. It
builds for the stage you're at, not the one you're dreaming about. It never touches money,
login, or user data without telling you. It runs the checks, keeps the docs honest, and
handles Git so you never have to.

And it doesn't get to just say it's done. A hook runs the project's checks when the agent
tries to finish, and sends it back if they fail. Every piece of work ends with a short
receipt: what changed, what was actually checked, and what is still simulated.

Day to day, it comes out like this. You sit down, say what you're thinking, and start
riffing with something that already knows the project. Nothing gets re-explained. It's
keeping track of the decisions, the roadmap, the structure, the lessons you learned the
hard way. All the things a normal human would keep track of.

---

## Why it's a folder of files and not an app

Three reasons.

**It travels between agents.** The instructions are plain Markdown in the open
`AGENTS.md` format, and the procedures follow the open Agent Skills format, so Claude
Code, Codex and others read the same files. Start a feature in Claude, finish it in Codex,
and nothing is lost.

**You can read it.** Open `AGENTS.md` and you'll see, in plain English, how your
cofounder thinks. No generator, nothing hidden. If you want to know why it just pushed back
on you, the reason is in a file you can open.

**You can change it.** Disagree with a rule? Edit the line. The whole idea is that you're
the authority and the files are input. Software that tells you how your cofounder should
behave would have that backwards.

---

## If someone technical asks what this is

There isn't a settled name for this category yet, which is why we started calling it a
**project harness**. An eval harness wraps a model. A wiring harness wraps a machine. A
project harness wraps a project. It's the layer between your agent and the thing you're
building.

Underneath, it's four things that already exist, combined:

| What it does | What it's called | Where it came from |
|---|---|---|
| Docs live in the project, saved alongside the code | **docs-as-code** | The Write the Docs community |
| One record per decision, never edited, only added to | **ADR** (Architecture Decision Record) | Michael Nygard, 2011 |
| A folder you copy to start a project | **repo template**, **scaffold** | GitHub template repos, `cookiecutter` |
| Deciding what an agent reads before it acts | **context engineering** | Newer, 2024 or so |
| Procedures an agent loads only when needed | **Agent Skills** | Open standard, read by Claude Code and Codex |

So if you need the one-liner: Cofounder is a project harness: docs-as-code and decision
records, arranged as context engineering for a coding agent.

---

---

## Design choices, for anyone reviewing the repo

Each of these was a deliberate call. The short reason is here so nobody has to guess.

| Choice | Why |
|---|---|
| `AGENTS.md` is the one source, and `CLAUDE.md` is just `@AGENTS.md` | Codex and most tools read `AGENTS.md` directly. Claude Code reads `CLAUDE.md`, and only falls back to `AGENTS.md` when there is no `CLAUDE.md`. One import keeps a single copy of every rule. |
| `AGENTS.md` stays under 200 lines (a test enforces it) | Both tools load it in full every session, so every line costs attention. Anthropic's guidance for Claude Code is to keep it under 200 lines. |
| Procedures are skills in `.agents/skills/`, linked from `.claude/skills/` | Codex reads `.agents/skills/`; Claude Code reads `.claude/skills/`. Linking the folders means one copy of each skill, loaded only when its description matches the task. |
| No custom slash commands | Claude Code folded custom commands into skills, and Codex never had them. Every skill can still be called by name. |
| The Git guard hook was removed | Both tools now create isolated worktrees for parallel agents themselves. The guard blocked only some edits, needed Python, and was easy to bypass. Clear rules in the `parallel` skill do the job better. |
| Two small shell hooks, shared by both tools | A start-up hook puts the resume note in front of the agent; a stop hook runs `scripts/check` and won't let a failing check pass silently. Plain `sh`, no dependencies, and tested. |
| No architecture doc | Claude Code's current guidance is not to describe code or folder layout the agent can read for itself; a description goes stale and then misleads. Decisions keep the *why*; the code is the *what*. |
| Docs are fewer and each has one job | `UPDATES.md`, `HELP-ARTICLES.md`, plans and session logs were merged into the backlog, specs and Git history. Fewer files, nothing lost. |

---

## How an idea moves through it

The whole point is that a thought you had in a chat doesn't die in the chat. Here's the
path it takes.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ffffff','primaryTextColor':'#18181b','primaryBorderColor':'#3f3f46','secondaryColor':'#fafafa','tertiaryColor':'#ffffff','lineColor':'#52525b','textColor':'#18181b','clusterBkg':'#f4f4f5','clusterBorder':'#a1a1aa','edgeLabelBackground':'#ffffff','nodeBorder':'#3f3f46'},'flowchart':{'padding':18,'nodeSpacing':40,'rankSpacing':50,'diagramPadding':20,'curve':'basis','useMaxWidth':true}}}%%
flowchart TB
    IDEA(["A thought<br/>in conversation"])

    IDEA -->|"tweak"| BUILD["Build it"]
    IDEA -->|"later"| BACK["BACKLOG.md"]
    IDEA -->|"feature"| SPECS["docs/specs/<br/>dated spec"]
    IDEA -->|"direction"| BRAIN["brainstorm skill"]

    BRAIN --> ADR1["DECISIONS.md"]
    BRAIN --> SPECS
    BACK -->|"scheduled"| SPECS
    SPECS --> BUILD

    BUILD --> CHECK["scripts/check<br/><i>the stop hook runs it</i>"]
    CHECK --> SPEC["SPEC.md<br/><i>behavior accepted</i>"]
    CHECK --> ADR["DECISIONS.md<br/><i>if load-bearing</i>"]
    CHECK --> INFRA["INFRA.md<br/><i>if config changed</i>"]

    SPEC --> SNAP["AGENTS.md<br/><i>snapshot refreshed</i>"]
    ADR --> SNAP

    classDef box fill:#ffffff,stroke:#52525b,color:#18181b,stroke-width:1px
    class IDEA,BUILD,BACK,SPECS,BRAIN,ADR1,CHECK,SPEC,ADR,INFRA,SNAP box
```

The one rule under all of this: **the docs change in the same commit as the behavior.**
Not after. A doc you'll update later is a doc you'll never update.

---

## Intent and reality

Two files will disagree. Cofounder separates what you want from what currently works.

**Intent:** your latest explicit direction comes first, followed by accepted specs and
non-superseded decisions. Drafts and old research do not silently become requirements.
If accepted specs disagree, the agent reconciles the disputed behavior before building.

**Reality:** the agent reads the code, runs checks, and looks at the running app. The
infrastructure doc summarizes what it found; no document can prove a feature works just
by saying it does.

If the spec says billing works but the implementation is incomplete, the agent reports
both facts. A bug does not become a requirement, and a plan does not become a shipped
feature. Your decision resolves the intended behavior, and the docs change with it.

---

---

## The files, one at a time

### `AGENTS.md`: the briefing and the working agreement

**Root of the repo. Loaded at the start of every session.**

The one file that answers "where are we right now" and "how do we work" in a single read.
Keep it short. Letting it grow is the number one way this whole thing falls apart, and it
grows on its own if you let it.

What's in it:

- **Who decides what.** You own the product; the agent owns the build. Be blunt here.
- **Confirmed project preferences.** How this founder wants this project built. The
  defaults (MVP first, labelled dummy data, short explanations) are suggestions you
  confirm or change at kickoff.
- **Current snapshot.** Dated, with the project's **stage**. What's built, what stack,
  what's running, what you're deliberately not doing.
- **How we work.** Build for the stage, buy don't build, size every request, four habits
  on every change, and intent versus reality.
- **Done means checked,** with the receipt every piece of work ends on.
- **Procedures and records.** One table of skills, one table of files.
- **House rules and commands.** The few conventions that actually get broken, and how
  to run and check the project.

What's *not* in it: history, changelogs, reasoning, or a description of the code. If you
catch yourself explaining *why* in this file, that's a decision record. Move it.

`CLAUDE.md` and `GEMINI.md` contain one line, `@AGENTS.md`, so Claude Code and Gemini CLI
load the same file.

### `.agents/skills/`: procedures, loaded when needed

Eight short skills. Each has a description that tells the agent when to use it, so it
loads on its own when the task matches. You can also just ask ("let's brainstorm this") or
call it by name.

| Skill | What it does |
|---|---|
| `kickoff` | Sets up a new project, or adopts Cofounder into an existing one without overwriting anything |
| `brainstorm` | Thinks through an idea or a change of direction, recommends one shape, writes the spec |
| `build` | Takes a feature from spec to checked result, with the docs updated in the same commit |
| `review` | Reports what's fragile, over-built or missing. Changes nothing |
| `design` | Shared UI parts from the first screen, every state designed, checked at phone size |
| `qa` | Tries to break a feature before users do |
| `launch` | The checklist for going live: domain, secrets, errors, backups, rollback |
| `parallel` | Rules for two or more agents writing at once: worktrees, handoffs, one integrator |

### `.agents/hooks/`: two small scripts

- **`session-start.sh`** prints the resume note and the Git state when a session starts,
  so the agent begins from where the last one stopped. On a fresh copy it points the agent
  at kickoff.
- **`stop-check.sh`** runs the project's `scripts/check` when the agent tries to finish.
  If the check fails, the agent is sent back to fix it or report exactly what fails. It
  skips the run when nothing changed since the last pass, and does nothing until the
  project has a `scripts/check`.

Claude Code wires them up in `.claude/settings.json`, Codex in `.codex/hooks.json`. Codex
asks you to approve project hooks once; kickoff tells you how.

### `docs/RESUME.md`: where to pick up

A short, mutable checkpoint: accepted scope, branch or worktree, last verified commit,
what is complete, what remains, actual check results, blockers, and the next action.
Updated at meaningful checkpoints and before pausing, and checked against the real files
on return.

It's useful even when you stay with the same agent. It's also the handoff when you switch
tools. Parallel tasks each get their own note in `docs/handoffs/` so they don't all
rewrite the same checkpoint.

### `docs/SPEC.md` and `docs/specs/`: what it does

`SPEC.md` is the source of truth for accepted intent: what someone can do, and what
happens when they do it. Not how it's built. As features pile up it turns into an index,
and the detail lives in `docs/specs/`, one dated file per feature.

A feature spec has the problem and desired outcome, scope, flow, every state including the
failure states, data changes, open questions, and acceptance criteria you can actually
check. It's marked `Draft` until you accept it. Writing a draft doesn't authorize a build;
you asking for the build does.

### `docs/DECISIONS.md`: why

The most valuable file, and the one everybody skips. Every real decision gets a numbered
record:

```markdown
## ADR-007: Short imperative title

**Date:** YYYY-MM-DD
**Status:** Accepted | Proposed | Superseded by ADR-NNN

### Context
What was true that forced a choice.

### Decision
What we chose. Present tense, unambiguous.

### Alternatives rejected
What else was on the table and why it lost. This is the part that stops
the same debate happening again in four months.

### Consequences
What we now accept, including the bad parts.
```

**You only add to this file.** To change a decision, write a new record that supersedes the
old one and mark the old one superseded. You never edit history.

Which means it only grows, so it opens with an index: number, title, status. That's what
keeps it usable at forty decisions. You read the index, see which are still live, and open
the one record you need instead of the whole file. Superseding is three edits: the new
record, a mark on the old one, and both index rows.

### `docs/INFRA.md`: what breaks without what

Every setting, environment variable, secret name, outside service, domain, and scheduled
job. Plus **what breaks if it goes missing.** That last column is the whole point.

Write it for the version of you at 11pm, when something's down and you can't remember what
`CONNECTION_KEY_SECRET` does or where it lives.

Never put secret *values* here. Just the name, where it's set, what uses it, and what
happens when it's gone. This is also where the operational gotchas live: "this needs a
server restart," "this port collides with that other project."

### `docs/BACKLOG.md`: decided later

Work you've deliberately put off, sorted by horizon: Now, Next, Later, Parked. It exists so
that a real decision to wait doesn't look identical to forgetting. Two more sections catch
what usually evaporates: **Small fixes** you noticed while building, and **Users will ask**,
the questions a real user will have, which become your help articles later.

### `docs/DESIGN.md`: the shared parts

Created with the first real screen. The shared buttons, fields and cards, where they live,
and the short lists of text sizes, spacing and colours, so the next session reuses them
instead of rebuilding them slightly differently.

---

## The rules

1. **Separate snapshot, progress, and history.** `AGENTS.md` describes the project now;
   the resume note tracks unfinished work; Git and decision records hold the history.
2. **Decisions only get added to.** Supersede, never rewrite.
3. **Docs change in the same commit as behavior.**
4. **Don't duplicate.** Link to the one place a fact lives. Duplicated facts drift apart,
   and then the agent picks the wrong one.
5. **Verify current facts.** A dated header helps locate stale information; checking
   the actual system establishes whether it is still true.
6. **Load procedures on demand.** If it's only needed for one kind of work, it's a skill,
   not a line in `AGENTS.md`.
7. **You are the authority.** Documents inform. They don't overrule.
8. **Write for the reader who wasn't there.** No "as discussed." No pointing at a
   conversation. No "it" without saying what "it" is.

---

## When it goes wrong

| What you'll notice | What actually happened | Fix |
|---|---|---|
| `AGENTS.md` keeps growing | History or procedures leaked into the snapshot | Move reasoning to a decision record and procedures to a skill. The template's test fails at 200 lines. |
| The agent reads forty decisions to check one | `DECISIONS.md` has no index | Add the index table. Read it first, open one record. |
| The agent enforces a rule you never agreed to | A passing observation turned into a law | Only confirmed preferences go in `AGENTS.md`. Documents are input. |
| You're having the same debate twice | The decision was never recorded, or recorded without what you rejected | Write the record, including what lost. |
| A deliberate choice gets "fixed" | No decision record, or one without consequences | Decision records with a Consequences section. |
| The agent says "done" and it isn't | Nothing checked the work | Add a `scripts/check`; the stop hook will run it every time. |
| A skill never gets used | Its description doesn't match how you ask | Reword the description in the words you'd actually use. |
| Codex ignores the hooks | Project hooks need your approval once | Type `/hooks` in Codex and approve them. |

---

## Get started

```
your-project/
├── AGENTS.md                ← the briefing and working agreement
├── CLAUDE.md, GEMINI.md     ← one line each: @AGENTS.md
├── README.md                ← for humans showing up cold
├── .gitignore
├── .agents/
│   ├── skills/              ← kickoff, brainstorm, build, review, design, qa, launch, parallel
│   └── hooks/               ← session-start.sh, stop-check.sh
├── .claude/
│   ├── settings.json        ← turns the hooks on in Claude Code
│   └── skills/              ← links to .agents/skills
├── .codex/
│   └── hooks.json           ← turns the hooks on in Codex
└── docs/
    ├── RESUME.md            ← where to pick up unfinished work
    ├── SPEC.md
    ├── specs/               ← one dated spec per feature, and an index
    ├── DECISIONS.md
    ├── INFRA.md
    └── BACKLOG.md
```

You don't fill any of this in by hand. Don't even open the files. Make a new folder, open
Claude Code or Codex in it, and say one sentence.

If the folder is empty:

> Get the Cofounder template from github.com/travis-rosser/cofounder, copy it in here,
> and let's get started.

If you already dropped the template in:

> Let's get started.

That's the whole onboarding. The agent sees the unfilled briefing, knows it's the first
session, and runs the kickoff skill. It asks you a few questions at a time, fills in the
briefing, and reads the whole thing back to you in plain English so you can tell it what's
wrong.

The first session leaves a shared briefing, confirmed preferences, and a next step.
Your agent can then say, "We can test this with less. Here is how. Your call."

Then go bring your idea to life.

Do this on day one if you can. You can add it to a project that's already running and it
will clean things up, but the context that's already lost is lost. Nobody remembers why
that decision got made in week three, and the agent certainly doesn't.

For an existing project, say:

> Adopt Cofounder in this project. Preserve my existing files and settings, merge the
> useful instructions, and confirm this project's working preferences.

**If you're an agent reading this:** follow `template/.agents/skills/kickoff/SKILL.md`.
Copy the contents of `template/` into the project root, including hidden files and the
links in `.claude/skills/`. For an existing project, merge deliberately; never overwrite
current docs or settings with template stubs.

---

## Making it yours

Not every project needs all of it.

- **Small or short-lived:** keep `AGENTS.md`, the resume note and the decision record.
  Leave the other docs as stubs until needed.
- **No infrastructure:** keep `INFRA.md` and say so. "No infrastructure, on purpose" is a
  useful thing for an agent to read.
- **Solo and moving fast:** stay in one folder; write a feature spec only when it helps.
- **Several agents at once:** the `parallel` skill covers worktrees, handoff notes, and
  one integrator.
- **Your own skills:** add a folder to `.agents/skills/` (and a matching link in
  `.claude/skills/`). Skills from other places, like Anthropic's `frontend-design`, work
  alongside these.

What you should never drop: **`AGENTS.md`**, the **decision record**, the **resume note**,
and the **intent-versus-reality distinction**.

It all comes down to one thing: you're giving your agent what a cofounder actually brings.
A memory, a structure to keep it in, and opinions about how to build.

---

## Checking the harness

The hooks and the template's structure have automated tests, run on every push. From this
repository's root:

```sh
python3 -m unittest discover -s tests -v
```

They check that both hooks behave correctly in a real Git repository, that `AGENTS.md`
stays under 200 lines, that every skill is valid and listed, and that every file the docs
point to exists. [VALIDATION.md](VALIDATION.md) defines realistic scenarios for fresh
Claude Code and Codex sessions; automated tests don't prove agent behavior, so live
results are recorded separately. [CHANGELOG.md](CHANGELOG.md) lists meaningful changes in
plain language.

## What's next

The same files could also ship as a plugin, installed with one command in Claude Code
(`/plugin install`) or Codex (`codex plugin marketplace add`), so improvements reach
existing projects without copying anything. The template comes first because it keeps
every rule visible and editable inside your own project.

---

## Why I made this

Every new project starts the same way. An empty folder.

You open your agent in it and there's nothing there. No plan. No idea what you're
building, who it's for, or what you already know about it. You start from zero and so does
it, and the first hour goes into explaining a thing that only exists in your head.

Then, once you're moving, it forgets. One session it knows exactly what we're building and
why. Close the window, open a new one, and it doesn't remember why we rejected the obvious
approach, what broke last time, or which decisions I'd rather die than reopen. So it
"fixes" things that weren't broken and re-argues things we settled weeks ago.

Worse than forgetting, it fills the gap. It'll confidently describe a decision we never
made, or a reason I never gave, and build on top of it.

And even when it remembers, it builds the wrong thing. Not broken. Wrong. It doesn't ask
what this is for, or who it's for, or whether the feature I just asked for is worth
building at all. It builds for a million users when I have four. It hands me a technical
decision I'm not equipped to make, I pick one, and a couple of weeks later I find out what
that pick cost. A very capable, very agreeable agent will help you drive straight off a
cliff.

A cofounder doesn't do that. A cofounder says "I think this is a mistake."

None of that cost me much money. It cost me time and sanity. Weeks of building the wrong
thing well, and the frustration of finding out late.

So I started telling it to keep track. Write this down. Remember that we decided this.
And slowly, without either of us planning it, it built its own little system. Four months
into one project I looked up and realized the structure was actually good, and that the
project was still sharp, months in, while my others had gone foggy.

Then I started something new, and hit the empty folder again. So I asked it: how did you
do this on the other one? And it drew me the diagram. Here are the files. Here's what each
one holds. Here's what I read before I touch anything.

So I said: package that up.

That's this template.

I made it for myself first, so I'd never cold-start again. Then I kept sharpening it,
because remembering wasn't enough. I wanted it opinionated. Ask the right questions before
building. Push back when I'm wrong. Make the technical calls so I don't have to. Don't
build for scale I haven't earned yet. I might still be proving the thing is worth
building at all.

So that all I have to do is focus on the product. What I'm building, and who it's for.

There's nothing about me or my projects in it. Copy it, fill it in, and it's yours.

---

## About the creator

I'm not an engineer. I've spent twenty-five years in software as a designer, a UX person, a
product lead, and a founder. The guy who can see the whole thing in his head and can't
build a line of it.

I co-founded Kajabi. It started as three of us with an idea and some mockups, no investors
and no Silicon Valley money. It became a $2 billion company, and the creators on it have earned
over $10 billion selling what they know.

I didn't write any of that code.

That's the thing about being the product person. You need a technical partner,
and they're rare, they're expensive, they want equity, and even when you find one, the two
of you working well together is luck. I've spent my whole career dependent on that search.

Then agents got good enough that I could build things myself, for about a week, until the
agent forgot everything, agreed with everything I said, and started asking me to make the
technical decisions I'd spent a career not having to make.

Cofounder is how I closed that gap. It's the partner I always wished for: knows the
project, has opinions, tells me when I'm wrong, and never needs the story re-explained.

Twenty-five years of needing someone else to build it. Now I just describe what I want and
watch it get made. I've stopped pretending that isn't a little bit magic.
