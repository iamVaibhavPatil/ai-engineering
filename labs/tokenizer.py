"""Byte-level BPE over a fixed vocabulary. No downloads."""
import re
import sys

ranks = {bytes([i]): i for i in range(256)}
for i, pair in enumerate((b'pa', b'pay', b' pay', b' pa', b' pai', b' paid'), 256):
    ranks[pair] = i
by_id = {i: b for b, i in ranks.items()}


def encode(text, verbose=False):
    ids = []
    for piece in re.findall(r" ?[A-Za-z]+| ?[0-9]+|.", text, re.S):
        parts = [bytes([x]) for x in piece.encode("utf-8")]
        if verbose:
            print(repr(piece), parts)
        while len(parts) > 1:
            options = [(ranks[a+b], j) for j, (a, b) in
                       enumerate(zip(parts, parts[1:])) if a+b in ranks]
            if not options:
                break
            rank, j = min(options)
            parts[j:j+2] = [parts[j] + parts[j+1]]
            if verbose:
                print("  ", rank, parts)
        ids.extend(ranks[p] for p in parts)
    return ids


def decode(ids):
    return b''.join(by_id[i] for i in ids).decode("utf-8")


if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "I pay. I paid."
    tokens = encode(text, True)
    print(tokens)
    assert decode(tokens) == text
    assert encode("I pay. I paid.") == [73, 258, 46, 32, 73, 261, 46]
    for s in ("café", "cafe\u0301", "中文\n", "", "🐍", " pay  pay"):
        assert decode(encode(s)) == s
