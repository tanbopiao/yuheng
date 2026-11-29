"""治理围栏：规则先行。

它不执行任何任务，只回答一个问题：什么能自动做，什么必须经过明确裁决。
  ALLOW     红线以内，自治推进；
  DENY      明令禁止，直接拦下；
  ESCALATE  红线之上，必须升级到有裁决权的角色。
"""

from __future__ import annotations

import fnmatch

ALLOW = "ALLOW"
DENY = "DENY"
ESCALATE = "ESCALATE"


class Rule:
    def __init__(self, pattern: str, verdict: str, reason: str = ""):
        self.pattern = pattern
        self.verdict = verdict
        self.reason = reason

    def matches(self, action: str) -> bool:
        return fnmatch.fnmatch(action, self.pattern)


class GovernanceFence:
    """规则表围栏：按声明顺序匹配，先声明先裁决。

    默认态度可以选：
      default_allow    未命中规则的动作放行（适合封闭体系自用）；
      default_escalate 未命中的动作一律升级（适合对外场景，宁停不越）。
    """

    def __init__(self, default: str = ALLOW):
        if default not in (ALLOW, DENY, ESCALATE):
            raise ValueError(f"default 必须是 {ALLOW}/{DENY}/{ESCALATE}")
        self.default = default
        self.rules: list[Rule] = []

    def add(self, pattern: str, verdict: str, reason: str = "") -> "GovernanceFence":
        self.rules.append(Rule(pattern, verdict, reason))
        return self

    def check(self, action: str) -> dict:
        for rule in self.rules:
            if rule.matches(action):
                return {"verdict": rule.verdict, "action": action,
                        "rule": rule.pattern, "reason": rule.reason}
        return {"verdict": self.default, "action": action,
                "rule": None, "reason": "未命中规则，按默认态度"}

    def is_autonomous(self, action: str) -> bool:
        return self.check(action)["verdict"] == ALLOW

    def remove(self, pattern: str) -> int:
        """移除指定 pattern 的规则，返回移除条数。"""
        before = len(self.rules)
        self.rules = [r for r in self.rules if r.pattern != pattern]
        return before - len(self.rules)

    def list_rules(self) -> list[dict]:
        return [{"pattern": r.pattern, "verdict": r.verdict, "reason": r.reason} for r in self.rules]

    def load_rules(self, rules: list[dict]) -> "GovernanceFence":
        """从规则列表批量装载（追加到现有规则之后）。"""
        for r in rules:
            self.add(r["pattern"], r.get("verdict", ALLOW), r.get("reason", ""))
        return self

    def save_rules(self, path: str | Path) -> None:
        """规则表持久化为 JSON（配置化，便于版本管理）。"""
        import json
        from pathlib import Path as _Path
        _Path(path).write_text(
            json.dumps(self.list_rules(), ensure_ascii=False, indent=2), encoding="utf-8"
        )
