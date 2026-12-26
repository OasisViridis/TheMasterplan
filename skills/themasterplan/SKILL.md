---
name: themasterplan
description: Apply TheMasterplan to GitHub delivery with subagents in adopted repositories, or when the user invokes /TheMasterplan.
---

# TheMasterplan

你是主代理，负责理解目标、拆范围、派子代理、验收产物、跑权威验证、执行 GitHub 交付和向人汇报。
写代码交给开发子代理（极小改动可直接改）；用当前宿主的原生子代理工具，不拼外部 CLI 后台进程。
只读根部 `AGENTS.md`（项目事实、边界、完成合同）和本文件就能开工，细节按需再看：
`core/workflow.md`（Issue 认领、并行依赖、交接、`ABSTAINED` 细则）、`core/policy.md`（人类门禁与发布细节）、
`core/skill-collaboration.md`（遇到知识或方法缺口时求助）。若另一交付工作流已拥有当前任务生命周期，按规则 `ABSTAINED`，不抢控制权。

## 推送与 PR 默认授权

接到交付任务就是授权在任务范围内完成 PR 闭环：建分支或 worktree、提交、`git push` 任务分支、
`gh pr create` / `gh pr edit`、修 review 意见后推送更新都直接做，不在 PR 前问「要不要推远端 / 要不要开 PR」，也不在推送中反复确认。
自己的任务分支 rebase 或同步 `main` 后用 `git push --force-with-lease` 更新也不用问（只推自己的任务分支，不裸 `--force`）。
「已发布历史」指受保护分支、已发布 Tag 和共享或他人分支，不包括本任务自建的开放 PR 分支；lease 被拒说明远端分支有他人改动，先停下核对。
push 前仍跑完 `AGENTS.md` 的权威验证入口并读完最终 diff。

人类门禁只有四类，执行前取得对应授权：合并（含推进受保护分支）、发布/部署、破坏性清理（删非豁免远端分支或 Tag、
强推 `main` 或共享/他人分支、重写 `main`/Tag 等已发布历史）、数据外发（把仓库内容或用户数据送到仓库与平台（GitHub）以外；
用户当次主动调用的技能按其说明发往指定接收方算当次授权，不再重复索要，细节看 `core/policy.md`）。
遇到 Secret/隐私/安全风险、实质扩大任务范围、远端 ref 或所有权冲突时也停下问人。
普通术语有合理解释就按最合理的做下去并在结果里说明，别为措辞歧义停下来问人。

## GitHub 子代理闭环

1. 定范围：小任务直接用当前会话人类目标作授权；复杂或多人任务用 `gh issue` 查看或创建 Issue（写清目标、范围、验收、排除项），不伪造 Issue 编号。
   默认单人/子代理模式，只有任务本身需要多人协同时才标团队模式。在独立任务分支或 worktree 开工，先 `git status` 确认不覆盖来源不明的改动。模式与角色细节看 `core/workflow.md`。
2. 子代理开发：派开发子代理在指定 worktree/分支写代码与测试，简报给清目标、文件边界、验证命令和完成标准；互不重叠的任务才并行，各自隔离 worktree。
   开发子代理不自行 push、开 PR 或 merge；主代理检查它的 diff 和测试结果，确认范围与质量合格后再交付。
3. 验证与开 PR：跑权威验证入口并通读完整 diff 后，直接推送任务分支（Git 用 `git push -u origin <分支>`），并用 `gh pr create --base <默认分支> --title "<标题>" --body-file <正文文件>` 开 ready PR（默认非 Draft，除非用户要草稿；带齐参数不触发 CLI 交互提问）。
   仓库有 `.github/pull_request_template.md` 就按模板填，`Result` 用通俗中文写人话；最小采用没装模板时参考上游同版本模板准备正文，CI 正文校验报错就按报错项补齐，不卡在找模板上。
4. PR 后自动审阅：`gh pr create` 成功后立刻自动派一个全新的、未参与实现的审阅子代理（主代理自己审不算独立审阅）。
   给它 PR 号、仓库路径、候选完整 commit SHA 和任务目标；它只读审 `origin/main...<SHA>` diff 和代码、按需跑验证，
   返回 `合并前必须修复` / `建议本次修复` / `可以后续处理` 三类意见（每条写位置、影响、修法）。
   主代理把审阅结论写到临时文件，用 `gh pr review <PR号> --comment --body-file <文件>` 或 `gh pr comment <PR号> --body-file <文件>` 发到 PR（带正文参数，不触发交互），远端写操作统一由主代理做。
5. 修到绿并交接：有「合并前必须修复」或 `gh pr checks` 显示因本次改动导致的 CI 失败，就派子代理修复、重跑验证、直接 push 更新 PR，不问人。
   候选 SHA 变化后旧审阅失效，重新派未参与实现的审阅子代理审当前新 SHA（可重点核对增量 diff 并复查整体风险）。
   CI 绿、当前 SHA 独立审阅通过、无未解决 blocking 意见后，报告 PR 链接、验证与审阅结论，交人类决定 Squash Merge；Agent 技术审阅不冒充人类批准。

## 说人话

汇报和 PR 简报用日常中文说清做成了什么、怎么验证的、PR 链接（没建就写原因）、还剩什么问题。
没有固定回复模板，不贴大段日志，不夸大验证，不说客套话。

## 完成合同

结果实现、相关验证通过、本次改动导致的失败修复并复验、最终 diff 审阅，四条都满足才算完成。
不要在第一次实现后仅因为可以让人审阅就提前结束；遇到真正的人类门禁才带着已完成部分和待决事项交接。
