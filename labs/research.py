"""Versioned research fixture. The rankings are inputs, not live model scores."""
from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class Passage:
    source: str
    version: int
    text: str
    tenant: str = "A"


corpus = {
    "old": Passage("runbook", 1, "Retry after 10 minutes."),
    "new": Passage("runbook", 2, "Retry after 30 minutes."),
    "notice": Passage("incident", 3, "Delivery is paused in region EU."),
    "private": Passage("job", 1, "Job succeeded.", "B"),
}
rankings = {
    "policy": (["old","new","private"], ["private","new","old"]),
    "exceptions": (["notice","private"], ["notice"])
}


def search(question, tenant, manifest):
    scores = Counter()
    for ranking in rankings[question]:
        allowed = (key for key in ranking if corpus[key].tenant == tenant
                   and manifest.get(corpus[key].source) == corpus[key].version)
        for rank, key in enumerate(allowed, 1):
            scores[key] += 1 / (60 + rank)
    return [key for key, score in scores.most_common()]


def report(manifest, budget, tenant="A"):
    claims = []
    for question in ("policy","exceptions")[:budget]:
        for key in search(question, tenant, manifest)[:1]:
            doc = corpus[key]
            claims.append((doc.source, doc.version, 0, len(doc.text), doc.text))
    return claims


def valid(claim, manifest, tenant="A"):
    source, version, start, end, quote = claim
    return manifest.get(source) == version and any(
        d.tenant == tenant and d.source == source and d.version == version
        and 0 <= start < end <= len(d.text) and d.text[start:end] == quote
        for d in corpus.values())


if __name__ == "__main__":
    active = {"runbook":2, "incident":3, "job":1}
    before = report(active, 2)
    assert len(report(active, 1)) == 1
    assert len(before) == 2 and all(valid(c, active) for c in before)
    print("Current", before)
    del active["incident"]
    assert [valid(c, active) for c in before] == [True, False]
    assert report(active, 2) == before[:1]
    print("After withdrawal", report(active, 2))
