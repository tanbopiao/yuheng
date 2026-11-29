"""玉衡核心算子：治理闭环。铭文：玉衡齐政，七政有常。"""
from __future__ import annotations
from typing import Any, Dict, List

SEVEN = ["identity", "discipline", "state", "memory", "writeback", "audit", "evolution"]


def govern(affairs: Dict[str, Any], expect: Dict[str, Any] | None = None) -> Dict[str, Any]:
    """七政齐校：逐项比对现状与期望，偏差入闭环待办。"""
    expect = expect or {}
    aligned, deviations = [], []
    for name in SEVEN:
        if name not in affairs:
            deviations.append({"affair": name, "issue": "absent"}); continue
        if name in expect and affairs[name] != expect[name]:
            deviations.append({"affair": name, "issue": "drift",
                               "have": affairs[name], "want": expect[name]})
        else:
            aligned.append(name)
    return {"aligned": aligned, "deviations": deviations, "in_order": not deviations}

DISPATCH = {"govern": govern}
TOOLS_META = {"govern": {"desc": "玉衡齐政（七政校准）", "schema": {"type": "object", "properties": {"affairs": {"type": "object"}, "expect": {"type": "object"}}, "required": ["affairs"]}}}
