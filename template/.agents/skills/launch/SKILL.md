---
name: launch
description: Take the project live safely. Use when the founder says "launch", "go live", "deploy" or "put it online", and raise it yourself when the stage reaches First users.
---

# Launch

Going live is where non-technical founders most often get stuck, so walk through it and
do the technical steps yourself. Anything that costs money or creates an account needs
the founder's yes first.

Before calling it live, every line below is true or the founder has knowingly accepted
the gap:
- **Hosting** chosen and recorded in `docs/INFRA.md`, with its cost.
- **Domain** pointed at it, with HTTPS working.
- **Secrets** all listed by name in `docs/INFRA.md` with what breaks without each. No
  secret values anywhere in the repo or its history.
- **Errors are visible** somewhere the founder can see when something breaks.
- **Data is backed up**, or the founder has said in so many words that it doesn't need
  to be yet.
- **Rollback** is written down: what to do if the launch goes wrong.
- **A stranger can sign up and do the main thing** without help. Try it yourself in a
  private window.

Then update the snapshot in AGENTS.md (what is live and where), move the stage to First
users if that's now true, and record anything deferred in `docs/BACKLOG.md`.
