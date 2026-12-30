"""Unit-time decode ticks with no prefill, transfer, or queueing overhead."""
from collections import deque


def schedule(lengths, slots, continuous):
    assert slots > 0 and all(n > 0 for n in lengths)
    pending = deque(enumerate(lengths))
    active = [None] * slots
    ticks = []
    while pending or any(active):
        if continuous or not any(active):
            for i, job in enumerate(active):
                if job is None and pending:
                    active[i] = pending.popleft()
        ticks.append("".join(chr(65+j[0]) if j else "-" for j in active))
        for i, job in enumerate(active):
            if job:
                name, length = job
                active[i] = (name,length-1) if length > 1 else None
    return ticks


if __name__ == "__main__":
    for mode in (False,True):
        ticks = schedule([2,8,2], 2, mode)
        idle = sum(row.count("-") for row in ticks)
        print(mode, ticks, "idle", idle)
        assert idle == (4 if mode else 8)
