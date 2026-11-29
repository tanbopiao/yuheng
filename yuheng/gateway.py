"""记忆网关：所有写入的唯一入口。

读写分离是信任的起点：
  任何人都可以读；
  但要写，必须过网关 —— 先过治理围栏裁决，再落真值账本与审计链。
  绕过网关的写入路径根本不存在。
"""

from __future__ import annotations

from pathlib import Path

from .audit import AuditChain, ACTION_ESCALATE, ACTION_OVERRIDE, ACTION_WRITE
from .fence import ALLOW, DENY, ESCALATE, GovernanceFence
from .ledger import INFERENCE, FACT, PLAN, TruthLedger

WRITE_ACTIONS = {
    FACT: "memory.write.fact",
    PLAN: "memory.write.plan",
    INFERENCE: "memory.write.inference",
}


class MemoryGateway:
    def __init__(self, ledger: TruthLedger, fence: GovernanceFence,
                 audit: AuditChain, operator: str = "agent"):
        self.ledger = ledger
        self.fence = fence
        self.audit = audit
        self.operator = operator

    def write(self, kind: str, payload: dict, topic: str = "general") -> dict:
        """唯一写入路径：裁决 → 落账 → 审计。三步原子完成。"""
        action = f"memory.write.{topic}"
        verdict = self.fence.check(action)

        if verdict["verdict"] == DENY:
            row = self.audit.record(ACTION_OVERRIDE, {
                "topic": topic, "kind": kind, "result": "DENIED",
                "reason": verdict["reason"], "operator": self.operator,
            })
            return {"ok": False, "verdict": "DENIED", "audit_seq": row["seq"]}

        if verdict["verdict"] == ESCALATE:
            row = self.audit.record(ACTION_ESCALATE, {
                "topic": topic, "kind": kind, "result": "ESCALATED",
                "reason": verdict["reason"], "operator": self.operator,
            })
            return {"ok": False, "verdict": "ESCALATED", "audit_seq": row["seq"]}

        entry = self.ledger.append(kind, {"topic": topic, **payload})
        self.audit.record(ACTION_WRITE, {
            "topic": topic, "kind": kind,
            "ledger_seq": entry["seq"], "operator": self.operator,
        })
        return {"ok": True, "verdict": "ALLOWED", "ledger_seq": entry["seq"]}

    def write_many(self, items: list[dict]) -> list[dict]:
        """批量写：逐条过同一网关，任一条被拦不影响其他。返回逐条回执。"""
        return [self.write(it["kind"], it.get("payload", {}), it.get("topic", "general")) for it in items]

    # ---------- 读：不设门禁 ----------
    def read_facts(self) -> list[dict]:
        return self.ledger.facts()

    def read_plans(self) -> list[dict]:
        return [r for r in self.ledger.entries if r["kind"] == PLAN]

    def read_inferences(self) -> list[dict]:
        return [r for r in self.ledger.entries if r["kind"] == INFERENCE]

    def read_all(self) -> tuple[dict, ...]:
        return self.ledger.entries

    def health(self) -> dict:
        return {
            "ledger": self.ledger.verify(),
            "audit": self.audit.verify(),
        }
