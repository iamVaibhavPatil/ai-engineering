"""Finite scripted policies. Only the host sees hidden records."""
from dataclasses import dataclass
from typing import NamedTuple


@dataclass(frozen=True)
class Case:
    order: str | None
    tenant: str
    status: str
    access: str | None
    expected: str


cases = [
    Case(None, "A", "settled", "active", "clarify"),
    Case("p1", "A", "declined", "inactive", "declined"),
    Case("p2", "A", "settled", "inactive", "inspect_delivery"),
    Case("p3", "A", "settled", None, "unverified"),
    Case("p4", "B", "settled", "active", "denied"),
    Case("p5", "A", "settled", "active", "active"),
]


class Result(NamedTuple):
    outcome: str
    trace: tuple[str, ...]


def decide(order, seen):
    if not order:
        return "clarify"
    if "payment" not in seen:
        return "payment"
    if seen["payment"] == "settled" and "access" not in seen:
        return "access"
    return "finish"


def run(case, policy=decide, budget=4):
    seen, trace = {}, []
    for step in range(budget):
        action = policy(case.order, seen.copy())
        trace.append(action)
        if not case.order:
            outcome = "clarify" if action == "clarify" else "invalid"
        elif action in seen:
            outcome = "repeat"
        elif action in ("payment", "access"):
            if case.tenant != "A":  # authenticated fixture tenant
                outcome = "denied"
            elif action == "access" and seen.get("payment") != "settled":
                outcome = "invalid"
            else:
                seen[action] = case.status if action == "payment" else case.access
                continue
        elif action == "finish" and seen.get("payment") == "declined":
            outcome = "declined"
        elif action == "finish" and "access" in seen:
            outcome = {"inactive":"inspect_delivery", "active":"active"}.get(
                seen["access"], "unverified")
        else:
            outcome = "invalid"
        return Result(outcome, tuple(trace))
    return Result("budget", tuple(trace))


if __name__ == "__main__":
    for case in cases:
        result = run(case)
        print(case.order, result)
        assert result.outcome == case.expected
    assert run(cases[2], lambda *_: "finish").outcome == "invalid"
    assert run(cases[2], lambda *_: "payment").outcome == "repeat"
    assert run(cases[2], budget=1).outcome == "budget"
