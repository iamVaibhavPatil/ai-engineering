"""Transparent hybrid retrieval. Concept counts stand in for learned vectors."""
from collections import Counter
from math import log, sqrt
import re

DOCS = {
    "a": ("A", "PAY_42 checkout retry after timeout"),
    "b": ("A", "entitlement pending access delayed retry"),
    "c": ("A", "checkout card declined by issuer"),
    "d": ("B", "PAY_42 locked out after payment"),
}
CONCEPTS = ({"payment","checkout","card","issuer"},
            {"entitlement","access","locked","subscription"},
            {"delayed","pending","retry","timeout"})


def words(s):
    return re.findall(r"[a-z0-9_]+",s.lower())


def vector(tokens):
    counts = [sum(t in group for t in tokens) for group in CONCEPTS]
    norm = sqrt(sum(x*x for x in counts))
    return [c/norm for c in counts] if norm else [0.0]*len(counts)


def lexical(q, docs):
    n = len(docs)
    avg = sum(map(len,docs.values()))/n
    scores = Counter()
    for t in set(q):
        df = sum(t in tokens for tokens in docs.values())
        idf = log(1 + (n-df+0.5)/(df+0.5))
        for key,tokens in docs.items():
            f = tokens.count(t)
            scores[key] += idf * 2.2*f/(f+1.2*(.25+.75*len(tokens)/avg))
    return scores


def rank(scores):
    return sorted((k for k in scores if scores[k] > 0), key=lambda k:(-scores[k], k))


def search(query, tenant):
    docs = {k:words(text) for k,(owner,text) in DOCS.items() if owner == tenant}
    if not docs:
        return [],[],[]
    q = words(query)
    v = vector(q)
    sparse = rank(lexical(q,docs))
    dense = rank({k:sum(a*b for a,b in zip(v,vector(tokens),strict=True))
                  for k,tokens in docs.items()})
    merged = Counter()
    for ranking in (sparse,dense):
        for pos,key in enumerate(ranking,1):
            merged[key] += 1/(60+pos)
    return sparse,dense,rank(merged)


if __name__ == "__main__":
    for q in ["PAY_42","locked out","PAY_42 locked out","locked out after checkout"]:
        result = search(q,"A")
        assert "d" not in result[2]
        print(q, result)
    assert search("PAY_42","A") == (["a"],[],["a"])
    assert search("locked out","A") == ([],["b"],["b"])
    assert search("PAY_42","C") == ([],[],[])
