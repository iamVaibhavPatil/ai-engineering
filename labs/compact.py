"""Compare manual compaction policies against a corrected, versioned session."""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Event:
    seq: int
    kind: str
    value: str


events = (
    Event(1,"goal","Resolve access without changing billing"),
    Event(2,"purchase","p17"),
    Event(3,"observation","p17 settled"),
    Event(4,"purchase","p71"),  # user corrects which purchase they meant
    Event(5,"observation","p71 settled"),
    Event(6,"proposed","refresh p71"),
    Event(7,"log","heartbeat " * 500),
    Event(8,"question","Has access been refreshed?"),
)


def snapshot(prefix):
    if [e.seq for e in prefix] != list(range(1,len(prefix)+1)):
        raise ValueError("missing event")
    current = {}
    effects = []
    for event in prefix:
        if event.kind in ("goal","purchase"):
            current[event.kind] = (event.seq, event.value)
        elif event.kind == "committed":
            effects.append((event.seq,event.value))
    purchase = current["purchase"][1]
    matches = [(e.seq,e.value) for e in prefix if e.kind == "observation"
               and e.value.split()[0] == purchase]
    return {**current, "observations":matches, "committed":effects, "through":len(prefix)}


def publish(prefix, latest, proposed):
    if latest[:len(prefix)] != prefix:
        raise ValueError("source prefix changed")
    actual = snapshot(prefix)
    for k in actual:
        if proposed.get(k) != actual[k]:
            raise ValueError("unsupported field: "+k)
    # Only emit independently validated fields. Preserve newer events.
    return actual, latest[len(prefix):]


if __name__ == "__main__":
    prefix = events[:7]
    good = snapshot(prefix)
    record, tail = publish(prefix, events, good)
    print(record,tail)
    assert record["purchase"] == (4,"p71") and record["committed"] == []
    assert record["observations"] == [(5,"p71 settled")] and tail == events[7:]
    edited = (*events[:4],replace(events[4],value="p71 pending"),*events[5:])
    for latest, bad in [(events,{**good,"purchase":(2,"p17")}),
                        (events,{**good,"committed":[(6,"refresh p71")]}),
                        (edited,good)]:
        try:
            publish(prefix, latest, bad)
        except ValueError as exc:
            print("Rejected:",exc)
        else:
            raise AssertionError("accepted stale summary")
