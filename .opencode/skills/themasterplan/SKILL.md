---
name: themasterplan
description: Apply TheMasterplan to GitHub delivery work in an adopted repository.
---

# TheMasterplan for OpenCode

Read the repository root `AGENTS.md` and `core/workflow.md`; load other guidance only when the task needs it.
OpenCode is only an execution harness and does not itself trigger `ABSTAINED`; if another delivery workflow
owns the task lifecycle, follow the abstention rule in `core/workflow.md` and report `ABSTAINED`.

Task scope pre-authorizes pushing task branches, opening and updating PRs with `gh`, and
`git push --force-with-lease` on your own open task branch; never ask before pushing or opening a PR.
Run the repository validation entry and read the full diff before pushing.

Delegate implementation to subagents. Immediately after opening the PR, spawn a fresh review subagent
that did not implement the change, post its findings, and fix must-fix items and CI failures without asking.
Merge, release, destructive cleanup, and data egress still need human approval (`core/policy.md`).

Continue safe local work without per-step approval; inspect unknown checks for side effects.
Reply in plain human language with no fixed template.
