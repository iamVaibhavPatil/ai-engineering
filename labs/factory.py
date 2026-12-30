"""Scripted roles, in-memory gateway, no generated code execution."""
from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Order:
    customer: str
    purchase: str


@dataclass(frozen=True)
class Patch:
    revision: int
    field: str
    key: Callable[[Order], str]


def specify():
    return ("Retry returns the original receipt", "Separate purchases remain distinct")


def code(revision, feedback):
    if not feedback:
        return Patch(revision, "customer", lambda order: order.customer)
    return Patch(revision, "purchase", lambda order: order.purchase)


def review(patch):
    # A deliberately narrow review of whether the key survives a retry.
    return patch.field in {"customer", "purchase"}


def checkout(ledger, patch, order, lose_reply=False):
    key = patch.key(order)
    receipt = ledger.setdefault(key, len(ledger) + 1)
    if lose_reply:
        raise TimeoutError("Reply lost after commit")
    return receipt


def qa(patch):
    ledger = {}
    order = Order("A", "p1")
    try:
        checkout(ledger, patch, order, lose_reply=True)
    except TimeoutError:
        return checkout(ledger, patch, order) == 1 and len(ledger) == 1
    return False


def accept(patch, criteria):
    # Reset the environment and replay the whole customer journey.
    ledger = {}
    first, second = Order("A", "p1"), Order("A", "p2")
    original = checkout(ledger, patch, first)
    retry = checkout(ledger, patch, first)
    other = checkout(ledger, patch, second)
    checks = (retry == original, other != original and len(ledger) == 2)
    return [rule for rule, passed in zip(criteria, checks, strict=True) if not passed]


def run(limit=2):
    criteria = specify()
    print("Spec:", *criteria, sep="\n  ")
    feedback = []
    for revision in range(1, limit + 1):
        patch = code(revision, feedback)
        print(f"r{revision} key={patch.field}")
        if not review(patch):
            feedback = ["Review rejected the key"]
        elif not qa(patch):
            feedback = ["QA found a duplicate after a timeout"]
        else:
            print("  Review and QA passed")
            feedback = accept(patch, criteria)
        if not feedback:
            print("  Accepted for human review")
            return patch
        print("  Return to coder:", *feedback)
    print("Escalate: revision budget exhausted")
    return None


if __name__ == "__main__":
    run()
