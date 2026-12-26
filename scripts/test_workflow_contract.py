#!/usr/bin/env python3
"""Contract tests for frontier-model GitHub delivery across workflow entrypoints.

Locks the lightweight delivery contract: push and PR pre-authorization on task
branches, subagent implementation with automatic independent post-PR review bound
to the candidate SHA, plain-language reporting, and the unchanged four human
gates. Guards against weak-model brakes such as pre-edit tables, forced ambiguity
escalation, or fixed four-line reports coming back.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

AGENTS = ROOT / "AGENTS.md"
WORKFLOW = ROOT / "core/workflow.md"
POLICY = ROOT / "core/policy.md"
MANAGED_BLOCK = ROOT / "distribution/templates/agents-managed-block.md"
SKILL = ROOT / "skills/themasterplan/SKILL.md"
OPENCODE_SKILL = ROOT / ".opencode/skills/themasterplan/SKILL.md"

HUMAN_GATES = ("合并", "发布", "破坏性清理", "数据外发")


class WorkflowEntryContractTests(unittest.TestCase):
    def read(self, path: Path) -> str:
        return path.read_text(encoding="utf-8")

    def nonempty_lines(self, text: str) -> int:
        return len([line for line in text.splitlines() if line.strip()])

    def test_human_gates_stay_the_same_four(self) -> None:
        agents = self.read(AGENTS)
        policy = self.read(POLICY)
        self.assertIn("人类门禁只有四类", agents)
        self.assertIn("人类门禁只保留四类", policy)
        for path, text in ((AGENTS, agents), (POLICY, policy)):
            for gate in HUMAN_GATES:
                self.assertIn(gate, text, f"{path.name} 缺少人类门禁「{gate}」")

    def test_invoked_skill_counts_as_data_egress_authorization(self) -> None:
        agents = self.read(AGENTS)
        policy = self.read(POLICY)
        block = self.read(MANAGED_BLOCK)
        for path, text in ((AGENTS, agents), (POLICY, policy)):
            self.assertIn("用户当次主动发起执行", text, f"{path.name} 丢了技能调用授权")
            self.assertIn("不再重复索要", text, f"{path.name} 丢了「不再重复索要」")
            self.assertIn("不自行删改内容", text, f"{path.name} 丢了「不自行删改内容」")
        self.assertIn("用户要求删减时才删减", policy)
        self.assertIn("内容范围以用户当次点名的要求为准", policy)
        self.assertIn("说明缺失或与用户点名不符时先问", policy)
        self.assertIn("自行决定调用技能不构成用户授权", policy)
        self.assertIn("凭据值不随技能调用外发", policy)
        self.assertIn("凭据按 §1.2 处理", policy)
        self.assertNotIn("凭据仍不发给未点名的接收方", policy)
        self.assertIn("actively ran for that call", block)
        self.assertIn("counts as authorization", block)
        self.assertIn("do not redact it", block)
        self.assertIn("A mere mention", block)
        self.assertIn("starts on its own", block)
        self.assertNotIn("for the task", block)

    def test_weak_model_brakes_absent(self) -> None:
        paths = (AGENTS, WORKFLOW, MANAGED_BLOCK, SKILL, OPENCODE_SKILL)
        for path in paths:
            body = self.read(path)
            for phrase in ("开工检查", "两种合理解释", "交付回复固定"):
                self.assertNotIn(phrase, body, f"{path.name} 残留弱模型护栏「{phrase}」")
            lowered = body.lower()
            for phrase in ("two reasonable readings", "report in four lines", "before the first write"):
                self.assertNotIn(phrase, lowered, f"{path.name} 残留弱模型护栏「{phrase}」")
        self.assertNotIn("| 任务来源 |", self.read(WORKFLOW))

    def test_skill_is_lightweight_and_self_contained(self) -> None:
        body = self.read(SKILL)
        self.assertLessEqual(self.nonempty_lines(body), 65)
        for phrase in ("gh pr create", "git push", "--force-with-lease", "子代理", "说人话",
                       "core/workflow.md", "core/policy.md"):
            self.assertIn(phrase, body, f"SKILL.md 缺少自包含契约「{phrase}」")
        for phrase in ("check-update", "apply-update", "Context Router", "## Result",
                       "Agent self-review", "adapters/generic.md"):
            self.assertNotIn(phrase, body)

    def test_push_and_pr_loop_is_pre_authorized(self) -> None:
        agents = self.read(AGENTS)
        self.assertIn("--force-with-lease", agents)
        self.assertIn("不需要向人类要授权", agents)
        self.assertIn("PR 前不询问是否推远端", agents)

        skill = self.read(SKILL)
        self.assertIn("不在 PR 前问", skill)
        self.assertIn("--force-with-lease", skill)

        workflow = self.read(WORKFLOW)
        for phrase in ("git push", "gh pr create", "--force-with-lease", "已发布历史"):
            self.assertIn(phrase, workflow)
        compact_workflow = "".join(workflow.split())
        self.assertIn("已发布历史只指", compact_workflow)
        self.assertIn("不包括本任务自建的开放PR分支", compact_workflow)

        block = self.read(MANAGED_BLOCK)
        lowered = " ".join(block.lower().split())
        self.assertTrue("do not ask" in lowered or "never ask" in lowered)
        self.assertIn("force-with-lease", lowered)
        self.assertIn("published history", lowered)
        self.assertIn("open task branches", lowered)
        self.assertIn("not published history", lowered)

    def test_subagent_development_and_auto_review(self) -> None:
        for path in (SKILL, WORKFLOW):
            body = self.read(path)
            for phrase in ("子代理", "自动", "SHA", "自动派", "未参与实现"):
                self.assertIn(phrase, body, f"{path.name} 缺少子代理开发/自动审阅「{phrase}」")
        for surface in (MANAGED_BLOCK, OPENCODE_SKILL):
            body = self.read(surface).lower()
            for phrase in ("subagent", "review", "fresh"):
                self.assertIn(phrase, body, f"{surface.name} 缺少独立子代理审阅契约「{phrase}」")
            self.assertTrue(
                any(word in body for word in ("immediately", "automatically", "right after")),
                f"{surface.name} 缺少 PR 后即时自动审阅要求",
            )

    def test_github_commands_are_non_interactive_and_shell_safe(self) -> None:
        for path in (SKILL, WORKFLOW):
            body = self.read(path)
            self.assertIn("gh pr create --base", body)
            self.assertIn("gh pr review <PR号> --comment --body-file", body)
            self.assertNotIn("gh pr review --comment`", body)
        workflow = self.read(WORKFLOW)
        self.assertIn("--add-assignee '@me'", workflow)
        self.assertIn("jj git push --bookmark", workflow)
        self.assertNotIn("profiles/jj.md", workflow)
        self.assertIn("never ask", self.read(OPENCODE_SKILL).lower())

    def test_plain_language_no_fixed_template(self) -> None:
        skill = self.read(SKILL)
        self.assertIn("说人话", skill)
        agents = self.read(AGENTS)
        workflow = self.read(WORKFLOW)
        self.assertTrue("说人话" in agents or "说人话" in workflow)
        self.assertTrue("不套固定模板" in agents or "不套固定模板" in workflow)
        for path in (OPENCODE_SKILL, MANAGED_BLOCK):
            lowered = self.read(path).lower()
            self.assertIn("plain", lowered, f"{path.name} 缺少平实汇报要求")
            self.assertNotIn("report in four lines", lowered)

    def test_opencode_entry_stays_thin_and_aligned(self) -> None:
        body = self.read(OPENCODE_SKILL)
        self.assertLessEqual(self.nonempty_lines(body), 22)
        for phrase in ("per-step approval", "unknown checks", "force-with-lease"):
            self.assertIn(phrase, body)
        self.assertNotIn("开工检查", body)
        self.assertNotIn("two reasonable readings", body.lower())

    def test_consumer_managed_block_stays_compact(self) -> None:
        block = self.read(MANAGED_BLOCK)
        self.assertLessEqual(self.nonempty_lines(block), 50)
        self.assertIn("selected installed profile under `profiles/`", block)
        self.assertIn("core/skill-collaboration.md", block)
        self.assertNotIn("profiles/git.md", block)
        self.assertNotIn("profiles/jj.md", block)


if __name__ == "__main__":
    unittest.main()
