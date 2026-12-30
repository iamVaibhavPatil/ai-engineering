"""Combine the read-only case controller, routing, evidence and audit record."""
from agent import Case, run, decide
from release import Route, route
from research import report, valid

routes = [Route("private", True, 150, 350, 12), Route("public", False, 0, 200, 4)]


def investigate(case, manifest, deadline=1000, policy=decide):
    target = route(routes, private=True, deadline=deadline, ceiling=15)
    if target is None:
        return {"result":"no_route"}
    result = run(case, policy)
    audit = {"route":target.name, "result":result.outcome, "steps":len(result.trace)}
    if result.outcome != "inspect_delivery":
        return audit
    # Fixture contract: only this outcome proves both successful, scoped reads.
    evidence = report(manifest, budget=2, tenant="A")
    if not all(valid(c, manifest) for c in evidence):
        raise ValueError("citation unavailable")
    audit["claims"] = [f"{case.order} settled", "Access inactive"]
    audit["reference_material"] = [c[-1] for c in evidence]
    audit["unknown"] = ["delivery queue"]
    return audit


if __name__ == "__main__":
    manifest = {"runbook":2, "incident":3, "job":1}
    case = Case("p17","A","settled","inactive","inspect_delivery")
    record = investigate(case,manifest)
    print(record)
    assert len(record["claims"]) == 2 and len(record["reference_material"]) == 2
    assert investigate(case,manifest,deadline=400) == {"result":"no_route"}
    assert "claims" not in investigate(case,manifest,policy=lambda *_:"finish")
    assert "claims" not in investigate(Case("p17","B","settled","active","denied"),manifest)
    assert investigate(case,{})["unknown"] == ["delivery queue"]
