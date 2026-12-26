# 版本通道

本源码目标为 **v5.1.6**；发布状态以 [GitHub Releases](https://github.com/OasisViridis/TheMasterplan/releases) 与对应不可变 Tag 为准。以下 v5.1.6 调用须在 Tag 发布并验证后使用；发布前只固定经审核的完整 SHA，不假定版本已发布。

TheMasterplan 中央 Actions 接口使用以下版本通道：

```text
main        TheMasterplan 开发与自测
v1          兼容线（已冻结，指向承载 v2.0.0 内容的提交，不再推进；工作流路径 aw-check.yml）
v5.1.6      本源码目标不可变 Release tag（使用前核验发布状态）
v5.1.5      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v5.1.4      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v5.1.3      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v5.1.2      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v5.1.1      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v5.1.0      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v5.0.0      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v4.1.0      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v4.0.0      历史不可变 Release tag（工作流路径 themasterplan-check.yml）
v1.1.0      历史不可变 Release tag（工作流路径 aw-check.yml）
完整 SHA    最高可复现性和紧急固定
```

## 默认调用

v1 兼容线（`policy-ref` 默认 `v1`）：

```yaml
uses: OasisViridis/TheMasterplan/.github/workflows/aw-check.yml@v1
```

GitHub Actions 不为已改名仓库的 `uses:`（action / reusable workflow）提供重定向：
旧 owner `OasisSaber` 的 `uses:` 会以 repository not found 失败，必须改用当前 owner
`OasisViridis`。`v1` 是冻结分支（`refs/heads/v1`），不是 Tag。v1 兼容线内部仍以
`repository: OasisSaber/AgenticWonderwall` 检出策略脚本（历史 owner 名；`OasisSaber`
当前已不是有效账号），该 checkout 目前仍可经旧名访问（GitHub 内部重定向/解析）；
旧 owner 被他人注册时既可能断流，也可能改变实际检出内容。需要不依赖旧名的消费者
应固定到内部引用已改为 `OasisViridis` 的版本（当前 `main`，或 `v5.1.6` 及以后的
Tag）；已发布 v5.1.0–v5.1.3 Tag 的工作流内部仍写旧 owner，固定这些 Tag 仍依赖
重定向；自行镜像 v1 时必须同步修正内部的 `repository:` 与自身识别条件。

本源码目标版（Tag 发布后新采用，tag-only 精确固定）：

```yaml
uses: OasisViridis/TheMasterplan/.github/workflows/themasterplan-check.yml@v5.1.6
with:
  policy-ref: v5.1.6
```

## 严格固定

本源码目标版：

```yaml
uses: OasisViridis/TheMasterplan/.github/workflows/themasterplan-check.yml@v5.1.6
with:
  policy-ref: v5.1.6
  project-check-path: scripts/check.sh
```

v1 兼容线：

```yaml
uses: OasisViridis/TheMasterplan/.github/workflows/aw-check.yml@v1.1.0
with:
  policy-ref: v1.1.0
  project-check-path: scripts/check.sh
```

## 版本一致性

固定版本调用时，`uses` 引用版本必须等于 `policy-ref`：

```text
uses 引用版本 == policy-ref
```

不得出现 `uses: @v1.1.0` 与 `policy-ref: v1` 的组合。

## 发布流程（tag-only）

发布采用单一最终授权门（聚合授权语义见 [core/policy.md](../core/policy.md)，执行方式见 [profiles/git.md](../profiles/git.md) 与 [profiles/jj.md](../profiles/jj.md)）。`v1` 兼容线已冻结（2026-08-02，指向承载 v2.0.0 内容的提交），发布为 tag-only：不推进 v1、不执行 @v1 smoke、不要求 v1 与候选对齐。未来是否建立新版本通道作为独立发布任务处理：

```text
main 完成实现与验证
        ↓
独立消费者 smoke 测试
        ↓
最终发布审核（版本号、候选 = 最新 origin/main 或 Core §2.2 核验后的合并结果 SHA、
tag、Release Notes、全部写操作与顺序）
        ↓
人类一次批准完整发布事务（一次聚合授权，不重复询问）
        ↓
Agent 连续执行：创建并 push annotated tag → 固定 tag 消费者 smoke test → 创建 GitHub Release（--verify-tag）
        ↓
最终远端验证（Release tagName/非 Draft、tag 的 peeled commit SHA）
        ↓
最终汇报
```

固定 tag 消费者 smoke test 通过前不得创建 Release。所有 tag 创建与 Release 发布必须经人类批准；批准后由 Agent 在已列明范围内连续执行，不要求用户逐步确认，也不转交用户手工执行。

## v1 更新规则

`v1` 兼容线已冻结，仅允许：

- 保持当前指向（承载 v2.0.0 内容的提交），不再推进、不再创建新 v1.x tag；
- 禁止 force push；
- 禁止删除或移动；
- 禁止 Agent 凭据更新；
- 禁止直接在 `v1` 开发。

`policy-ref` 默认值保持 `v1`：`@v1` 解析到冻结分支上的 `aw-check.yml`；改名后
`uses:` 必须使用当前 owner `OasisViridis`，仍复制旧 owner `uses:` 的消费者需按本页
示例前向修复（GitHub Actions 不重定向已改名仓库的 `uses:`）。

## 回退流程

```text
消费者临时固定上一正常版本
        ↓
main 创建前向修复
        ↓
发布新的补丁版本
        ↓
新通道发布（v1 冻结期间不推进 v1）
```

不得通过强推 `v1` 回写历史。
