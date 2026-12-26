# Core Workflow：任务与交付

> 日常任务治理规则。人类门禁、发布与破坏性操作细节按需读 `core/policy.md`；
> 工具发布命令按 `profiles/` 下已安装的所选 profile 执行，不在此复制。

## 0. 治理所有权

TheMasterplan 只在拥有当前任务的交付治理权时工作。治理所有权属于协议，不等于某位成员
永久占有任务；多人按同一协议分工或交接不触发退让。

外部工作流接管的证据只看任务范围的 Issue/PR 记录，或当前会话里人类的明确说明。
别人的 worktree、分支名（如 `codex/*`）、历史会话和工具品牌本身都不是证据；直接使用
编辑器、Shell、Git/jj、OpenCode、Codex 或测试构建工具不构成外部接管。确认另一交付
工作流拥有当前任务生命周期时，停止竞争控制权并输出：

```text
TheMasterplan: ABSTAINED — external delivery workflow owns this task.
```

`ABSTAINED` 是任务级瞬时状态，不写入 `.themasterplan/state.json`。两处证据冲突时停下问人，不自行选边，也不为外部 orchestrator 建兼容层。

## 1. 任务与范围

任务授权来自当前会话人类明确给出的目标（覆盖该范围内的提交、push 任务分支与 PR 全流程），
或 Issue/PR 上可核验的人类决定。小任务不必先建 Issue；复杂任务或多单元拆分用 GitHub Issue
记录目标、范围、验收和排除项，无 Issue 不伪造编号。实质扩大范围才停下请求新的范围决定。

模式（solo/单人或 team/团队）按任务实际授权与协作规模定，默认单人/子代理模式，只有任务本身需要多人协同时才标团队模式；
不通过把团队 PR 改标 solo 绕过审阅，模式转换需范围决定者确认。术语或口径有合理解释时按最合理的一种直接做，
并在结果里说明选择；只有不同理解会改变目标、范围或人类门禁时才停下问。

微小修复快速通道只是小改例外，默认主路径仍是 PR：仅限目标清晰、无范围争议、单文件或极少数同主题文件、
约 ≤30 行、只改文档/配置/测试/注释、不触及核心逻辑与公共接口，且有针对该修复的会话内明确授权。验证与最终 diff
正常且分支保护允许时，可压缩为单 commit 直推 `main`，汇报写清授权原话、改动文件、验证结论与 commit SHA。团队任务不走快速通道绕过审阅。

### 1.1 团队与子代理角色

多人协作时，父 Issue 的唯一 Assignee 是协调人，各执行 Issue 的唯一 Assignee 是执行者，各执行者维护自己的分支或任务 ref；
批准权属于具备资格的人类，协调或执行身份不自动带来 merge、release 或 deploy 权限。单人可以兼任协调与执行。

- 主代理负责协调、写简报、验收子代理的 diff 与测试结果、统一执行远端写操作（`git push`、`gh pr create` / `gh pr review` / `gh pr comment`）和汇报。
- 开发子代理在指定 worktree/分支实现并自测，不自行 push、开 PR 或 merge，也不做其他远端交付写操作。
- 独立审阅子代理必须是未参与实现的全新子代理会话；主代理自审或参与写代码的子代理都不算独立技术审阅。

填写 PR `Collaboration` 节时如实写实现者与审阅者的稳定标识（实现 Agent 的会话标识也要列入）；仓库提供模板时字段格式以模板为准。
技术审阅与人类 PR 批准分离，Agent 审阅不能替代人类批准，也不绕过 required reviews、CI、CODEOWNERS 或受保护分支要求。

跨会话释放或换人时做交接：原负责人先停止本侧写入并确认相关作业已停，在 Issue/PR 留一条交接记录（任务单元、
基线/候选完整 SHA、worktree/分支/PR、验证命令与结果、未完成项与依赖、授权来源；协调权交接另记新旧协调人并同步父 Issue 的 Assignee），
再清空或变更 Assignee。新接手者核对记录与实际文件、diff、远端和作业状态后明确接受再继续；原负责人不可用或旧作业状态不明时，
由有权人类重新指派并确认旧作业已停止或隔离。交接记录不写进 `.themasterplan/state.json`，交接本身不扩大授权。

### 1.2 Issue 准备与认领

父 Issue 汇总目标与验收，执行 Issue 是可独立验收和认领的交付单元；无拆分的任务直接用执行 Issue，执行者兼任协调人。
使用 Matt 默认状态标签；`bug` / `enhancement` 是分类，与状态分开，已分类执行 Issue 用一个分类和一个状态标签，切换状态时移除旧状态标签。

| 状态 | 含义 |
| --- | --- |
| `needs-triage` | 需要团队评估 |
| `needs-info` | 等待报告者补充信息 |
| `ready-for-agent` | 目标、范围、验收条件和依赖说明完整，适合 Agent 实现 |
| `ready-for-human` | 需要人类亲自实现 |
| `wontfix` | 不予处理 |

`ready-for-agent` 只表准备程度，不等于执行授权、无人认领或依赖已满足。GitHub 项目里认领执行 Issue 前，确认它未关闭、处于 `ready-for-agent`、没有 Assignee 且前置依赖满足（会话里直接指派给你的任务无需重复认领仪式）。

用 `gh issue edit <n> --add-assignee '@me'` 指派（单引号防止 PowerShell 把 `@me` 当变量展开），再运行 `gh issue view <n> --json assignees` 复核唯一 Assignee 后开工。
GitHub Assignees 不是独占锁：出现多位 Assignee 时，各方先暂停该 Issue 写入并保留本地修改，按可核验的先认领记录保留或退出，
无法判定或有争议时交协调人裁定；恢复唯一 Assignee 并核对作业状态后继续。

### 1.3 并行、依赖与交接

- 并行单元各自使用独立 worktree、任务分支和关联 PR，分别合入 `main`，不默认使用共享集成分支或未合并上游的 stacked PR；同一交付单元同时只有一个写入者，涉及同一接口、类型或逻辑时先定一位修改负责人。
- 阻塞用 GitHub 原生 `Blocked by` / `Blocking` 与正文说明（父子关系不代替阻塞关系）；上游 PR 合入 `main` 且约定结果验收通过后才算依赖满足，下游从包含该结果的 `main` 基线开工，不能只看 Issue 关闭或审阅过的未合并 SHA。
- 子任务全交付后，各单元通过不等于集成通过：由协调人派 Agent 对合入后的整体结果跑权威检查与跨单元集成验收，在父 Issue 记录完整基线、结果与证据，全部父任务条件满足后再关闭父 Issue；失败时组织修复与复验。

## 2. 默认继续与完成

授权范围内安全的本地工作（读取、实现/编辑、格式化、lint、测试、修复本次改动造成的失败、重跑受影响验证、
检查工作区与最终 diff、准备交付材料）默认连续做完，不逐步请示；也不为显得忙而跑无关的全量测试。

不要在第一次实现后仅因为“可以让人审阅”而提前结束；以根部 `AGENTS.md` 的 Completion Contract（完成合同）为完成定义，汇报按其中的说人话要求写，不套固定模板。

识别到知识或方法缺口、关键不确定性时，按 `core/skill-collaboration.md` 选择适合且已可用的方法技能主动求助，无需先失败；没有缺口的简单任务直接完成，求助后仍按当前授权与完成合同交付。

## 3. 工作区、验证与 diff

- 开始写入前确认工作区归属、任务分支或 worktree 隔离，并用 `git status` 检查本地修改；不覆盖来源不明的改动。
- 迭代中按改动风险运行受影响验证：文档检查链接与契约，行为修改运行相关测试，跨模块或共享接口改动扩大范围；无需每次编辑重跑全套。
- push 前对最终候选运行根部 `AGENTS.md` 记录的完整权威验证入口，并通读完整最终 diff。相关测试不能代替这道门；改动使验证失效时必须复验。
- 先确认未知命令的副作用：未知验证入口不等于安全本地测试；涉及真实数据、生产服务、部署或远端写入的验证仍须符合项目安全与授权边界。
- 验证失败时如实报告，修复本次改动引起的失败并重跑相关验证；不得把失败、跳过或未执行的验证说成通过。
- 基线、任务引用或远端 ref 冲突且正确目标不明确时停下核对，不猜测、不强推。

## 4. Pull Request 交付

仓库提供 `.github/pull_request_template.md` 时，机械契约归模板与仓库校验器（如 `scripts/validate_pr_body.py`），Skill 与规则文件不复制字段清单；
PR 正文的 `Result` 用通俗中文写简报。最小采用仓库未装模板时，参考上游同版本模板准备正文，或按 CI 正文校验报错补齐字段。默认创建 ready（非 Draft）PR，除非用户明确要草稿。

推送与开 PR 无需确认：任务范围内权威验证通过、读完最终 diff 后，Git 分支直接 `git push -u origin <分支>`，并用非交互命令 `gh pr create --base <默认分支> --title "<标题>" --body-file <正文文件>` 开 PR（更新正文用 `gh pr edit <PR号> --body-file <文件>`），不询问“是否推到远端”“是否创建 PR”，也不因缺参数卡在 CLI 交互提问上。

Git 任务分支迭代：修 review 意见、合并或 rebase `origin/main` 后更新同一任务分支不需要重新授权。已发布历史只指 `main` 等受保护分支、已发布 Tag、共享或他人分支，不包括本任务自建的开放 PR 分支；
非快进更新对自己的任务分支用 `git push --force-with-lease`（禁裸 `--force`）。lease 被拒或发现远端任务分支有他人新提交时停下核对，不覆盖他人提交。

自动独立审阅：PR 创建或候选更新后，主代理立即自动派全新的、未参与实现的审阅子代理，不等人类要求。给它 PR 号、仓库路径、候选完整 commit SHA 和任务目标；
它绑定当前候选 SHA，只读审 `origin/main...<SHA>` diff 和代码并按需跑验证，意见只用 §6 的三类。主代理把结论写入临时文件后用 `gh pr review <PR号> --comment --body-file <文件>` 或 `gh pr comment <PR号> --body-file <文件>` 发到 PR（带正文参数，不触发交互），远端写操作统一由主代理做。
候选 SHA 变化后旧审阅不沿用，重新派未参与实现的审阅子代理审当前候选（可重点复核增量并核对整体风险）；blocking review 意见未解决时不报告可合并，不自行 dismiss 他人意见（`core/policy.md` §2.2 已审核并完成核验的派生转换按其规则处理）。

CI 与批准：用 `gh pr checks` 跟踪 CI，本次改动导致的失败修复后重跑验证并 push。CI 绿、当前候选独立技术审阅通过、项目 required reviews / CODEOWNERS 与人类 PR 批准满足后，交有权人类决定 Squash Merge。
批准按平台真实 review 记录核验批准人、状态与 commit，不把 PR 正文或 Agent 报告当批准；候选变化后重新核验。合并、发布、部署不随 PR 自动执行；合并后的 Agent 自建任务分支清理按 `core/policy.md` §7.1 条件执行。

Jujutsu（jj）仓库：仅当项目所选 profile 为 Jujutsu（`profiles/` 下安装的是 jj profile）时，日常开发用 `jj new main` 新建 change 并维护任务 bookmark（首次 `jj bookmark create <名字> -r @`，推送前用 `jj status` 确认 bookmark 跟随当前 change），检查用 `jj diff`，验证后用 `jj git push --bookmark <名字> --remote origin` 推送并用 `gh` 开 PR；更新 bookmark 按 jj 自身推送与冲突规则处理，推送前同样不逐次问人。
`profiles/` 下所选 profile 只在发布/Tag 时读取；`skills/themasterplan/references/jj-lifecycle.md` 或 `CONTRIBUTING.md` 仅在仓库提供时作补充参考，不是最小安装树的必读依赖。

## 5. 真正的停止边界

以下情况才停下取得人类决定或重新授权：

- 四类人类门禁缺少对应授权：合并（含推进受保护分支）、发布/部署、破坏性清理（删非豁免远端 ref/Tag、强推 `main` 或共享/他人分支、重写已发布历史；不含自己开放任务分支的正常 `--force-with-lease` 更新，已合并任务分支清理按 `core/policy.md` §7.1 豁免）、数据外发（把仓库内容或用户数据送出仓库与平台；用户当次主动调用的技能按说明发往指定接收方算当次授权，细则见 `core/policy.md`）。
- 安全、隐私、合规、Secret 或数据风险。
- 任务范围发生实质扩大。
- 需要强推 `main` 或共享/他人分支、移动或覆盖已发布 Tag、覆盖来源不明的修改。
- 远端 ref、候选 SHA 或批准状态冲突且无法确认归属，或外部交付工作流接管（`ABSTAINED`）。

## 6. 卫生与审查

最终 diff 不带误删、范围外改动、调试代码、临时文件、缓存或无关生成物。

审阅意见只用三类：

```text
合并前必须修复
建议本次修复
可以后续处理
```

每条意见写清具体问题（位置）、影响和需要的修复。
