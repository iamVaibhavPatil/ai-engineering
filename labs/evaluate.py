"""Paired evaluation of two policies with a deliberately narrow baseline."""
from math import comb
from random import Random
from statistics import mean
from agent import cases, decide, run


def fixed(order, seen):
    if not order:
        return "clarify"
    for field in ("payment","access"):
        if field not in seen:
            return field
    return "finish"


def score(case, policy):
    result = run(case, policy)
    reads = sum(x in ("payment", "access") for x in result.trace)
    return int(result.outcome == case.expected), reads


def reliability(n, c, k):
    if not 0 <= c <= n or not 1 <= k <= n:
        raise ValueError("check trial counts")
    return 1-comb(n-c,k)/comb(n,k), comb(c,k)/comb(n,k)


def interval(deltas, repeats=2000):
    rng = Random(42)
    samples = sorted(mean(rng.choices(deltas,k=len(deltas))) for _ in range(repeats))
    return samples[int(.025*repeats)], samples[int(.975*repeats)]


if __name__ == "__main__":
    rows = [[score(case, p) for case in cases] for p in (fixed,decide)]
    for row in rows:
        print(row, "correct", sum(x for x,_ in row), "read proposals", sum(y for _,y in row))
    deltas = [b[0]-a[0] for a,b in zip(*rows, strict=True)]
    print("paired difference", mean(deltas), "illustrative interval", interval(deltas))
    print("k=3 with 4/5 successes", reliability(5,4,3))
    assert deltas == [0,1,0,0,0,0]
    assert reliability(5,4,3) == (1,0.4)
