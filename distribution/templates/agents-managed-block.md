<!-- THEMASTERPLAN:BEGIN MANAGED -->
# TheMasterplan

This block is the project Context Router. Load guidance only when the task needs it.

- routine GitHub delivery, subagent implementation and review, issue claim/handoff, external ownership: `core/workflow.md`
- knowledge or method gaps: `core/skill-collaboration.md`
- authorization / merge / release / destructive remote action / human gates: `core/policy.md`
- VCS release/tag: use the selected installed profile under `profiles/`
  (the adopted project contains only its selected profile)
- adoption/update maintenance: use the installed `.themasterplan/bin/themasterplan.py`
  commands; consult upstream adoption/update docs only for that maintenance task

Do not preload the whole rule stack.

Task scope pre-authorizes branch and commit creation, pushing task branches, and opening or
updating PRs with `gh`: never ask before pushing or opening a PR. Updating your own open task
branch with `git push --force-with-lease` after review fixes or syncing `main` is normal PR
iteration. Published history covers only the default branch, tags, and shared or other people's
branches; open task branches are not published history. Never force-push protected or shared
branches or move tags. The main agent executes all remote write operations.

Delegate implementation to subagents when the harness provides them. Immediately after opening
a PR, spawn a fresh review subagent that did not implement the change, bind review to the
candidate SHA, post findings to the PR, and fix must-fix items and CI failures without asking.
New commits require fresh review of the new candidate.

Safe local reading, editing and validation continue without per-step approval;
unknown checks require side-effect inspection, not an assumption of safety.

Human gates are merge, release, destructive cleanup, and sending repo or
user data outside the repository and platform. A skill or command the person
actively ran for that call counts as authorization for the destination its
documentation names: send the requested content, do not ask again and
do not redact it to avoid the gate. A mere mention of the command is not
authorization, and neither is a call the agent starts on its own; content scope
follows that call, and recipient checks, credentials and safety limits follow
`core/policy.md` §1 and §1.2.

## Completion Contract

Within the authorized scope, continue until the requested result exists, relevant
validation passes, failures caused by the change are fixed and revalidated, and
the final diff is reviewed. All four conditions are required. At a genuine human
decision boundary, report unfinished work and the needed decision, not completion.

Use plain Chinese or English for replies: what changed and works now, validation result,
PR link or why none, and remaining gaps, with no fixed reply template and no pasted logs.
Follow the most reasonable reading of ordinary terms and state the choice in the reply;
ask only when interpretations diverge on scope or touch a human gate.
<!-- THEMASTERPLAN:END MANAGED -->

## 项目事实

<!-- 在此维护项目名、目标、默认分支、验证入口、受保护分支和项目特定约束。
     TheMasterplan apply/update 只管理上方区块。 -->
