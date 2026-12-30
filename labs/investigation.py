"""A scoped snapshot for one purchase. None means the lookup was unavailable."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Finding:
    claims: tuple[str, ...]
    evidence: tuple[str, ...]
    next_step: str


def investigate(receipt: str | None, active: bool | None) -> Finding:
    claims, evidence = [], []
    if receipt is not None:
        claims.append("One settlement is visible")
        evidence.append(receipt)
    if active is not None:
        claims.append("Access active" if active else "Access inactive")
        evidence.append("access:42")
    if receipt is None:
        step = "Verify payment with billing"
    elif active is None:
        step = "Retry access lookup"
    elif active:
        step = "Confirm which account the customer used"
    else:
        step = "Inspect delivery events"
    return Finding(tuple(claims), tuple(evidence), step)


if __name__ == "__main__":
    for receipt in ("p17", None):
        print(investigate(receipt, False))
    assert investigate(None, False).claims == ("Access inactive",)
    assert investigate("p17", None).evidence == ("p17",)
    assert investigate(None, None).claims == ()
    assert investigate("p17", True).claims[-1] == "Access active"
