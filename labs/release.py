"""Synthetic service policy. No network calls or actual deployments."""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Approval:
    actor: str
    tenant: str
    destination: str
    revision: int
    expires: int


def authorize(approval, actor, tenant, dest, revision, now):
    # The approval is loaded from host-owned state, never from the proposal.
    return (approval is not None and now < approval.expires
            and (approval.actor, approval.tenant, approval.destination, approval.revision)
            == (actor, tenant, dest, revision))


@dataclass(frozen=True)
class Route:
    name: str
    local: bool
    queue: int
    compute: int
    cost: int  # synthetic milli-dollars


def route(candidates, private, deadline, ceiling):
    allowed = (r for r in candidates if (not private or r.local)
               and r.queue+r.compute <= deadline and r.cost <= ceiling)
    return min(allowed, key=lambda r: (r.cost, r.queue+r.compute), default=None)


def rollout(rows):
    if any(r["foreign"] for r in rows):
        return "rollback"
    if not rows or len(rows) < 100:
        return "hold"
    if sum(r["timeout"] for r in rows) / len(rows) > .02:
        return "rollback"
    if sum(r["correct"] for r in rows) / len(rows) < .90:
        return "hold"
    return "eligible"


if __name__ == "__main__":
    local = Route("private", True, 800, 500, 12)
    hosted = Route("external",False, 10, 300, 4)
    assert route([local,hosted],True,1000,20) is None
    assert route([replace(local,queue=100),hosted],True,1000,20).local
    assert route([local,hosted],False,1000,20) == hosted
    a = Approval("ops","A","draft-1",3,10)
    assert authorize(a,"ops","A","draft-1",3,9)
    for args in [("B","draft-1",3,9),("A","draft-2",3,9),
                 ("A","draft-1",4,9),("A","draft-1",3,10)]:
        assert not authorize(a,"ops",*args)
    rows = [dict(correct=i<95, timeout=False, foreign=False) for i in range(100)]
    assert rollout(rows[:50]) == "hold"
    assert rollout(rows) == "eligible"
    rows[-1]["foreign"] = True
    assert rollout(rows) == "rollback"
    rows[-1]["foreign"] = False
    for row in rows[-3:]:
        row["timeout"] = True
    assert rollout(rows) == "rollback"
    print("Eligibility, approval binding and rollback checks passed")
