import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from yuheng.core import govern, SEVEN


def test_all_seven_aligned():
    r = govern({k: "ok" for k in SEVEN})
    assert r["in_order"] and len(r["aligned"]) == 7


def test_drift_enters_loop():
    r = govern({k: "ok" for k in SEVEN}, {"memory": "synced"})
    assert not r["in_order"]
    assert r["deviations"][0]["issue"] == "drift"
