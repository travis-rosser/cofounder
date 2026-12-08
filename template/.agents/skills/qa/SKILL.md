---
name: qa
description: Try to break a feature before users do. Use before calling any Feature done, and always before shipping anything that touches money, login or user data. Not needed for a Tweak.
---

# QA

Check, on the running app:
- Every state in the spec, including the failure states. Each one reachable and sensible.
- Bad input, empty input and very long input.
- Double-submit, back button, and refresh in the middle of a flow.
- Phone width and a slow connection.
- What else this change touched. Run every test that exists.

Rules:
- Use test data and sandbox services. Delete only the fixtures you created. Never delete
  real user data as cleanup, and never send test messages to real people.
- During a build, fix in-scope defects and rerun the affected checks without asking.
  Escalate anything that changes product scope or needs new authorization.
- During a standalone review, report findings without editing.

Sort what you find by stage: what blocks the current stage, what can wait, and what
happens if it's ignored.
