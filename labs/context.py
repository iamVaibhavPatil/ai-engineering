"""Replay complete turns and compact a closed prefix using an extractive stub."""
import json
from dataclasses import dataclass

POLICY = "Report only observed facts. Cite record IDs. No account writes."
TOOLS = [{"type":"function", "name":"payment", "description":"Read a scoped receipt",
          "parameters":{"type":"object","properties":{"id":{"type":"string"}},
                        "required":["id"],"additionalProperties":False},"strict":True}]


def user(text):
    return {"role":"user", "content":text}


def assistant(text):
    return {"role":"assistant", "content":text}


def request(items):
    return {"instructions":POLICY, "tools":TOOLS, "input":items}


def size(value):
    # Synthetic wire bytes. Replace with the endpoint's input token counter.
    return len(json.dumps(value, ensure_ascii=False).encode())


@dataclass(frozen=True)
class ClosedTurn:
    seq: int
    items: list
    facts: tuple[str, ...]


def pack(history, live, cap):
    # Only accept fully closed history. The entire open tool exchange is pinned.
    for cut in range(len(history)+1):
        prefix = history[:cut]
        summary = []
        if prefix:
            facts = list(dict.fromkeys(f for turn in prefix for f in turn.facts))
            summary = [user(json.dumps({"through":prefix[-1].seq, "facts":facts}))]
        tail = [item for turn in history[cut:] for item in turn.items]
        body = request(summary + tail + live)
        if size(body) <= cap:
            return cut, body
    raise ValueError("pinned state exceeds capacity")


if __name__ == "__main__":
    question = user("Was p17 paid?")
    proposal = {"type":"function_call", "name":"payment", "call_id":"k7",
                "arguments":json.dumps({"id":"p17"})}
    observation = {"type":"function_call_output", "call_id":"k7",
                   "output":json.dumps({"receipt":"p17","status":"settled"})}
    answer = assistant("p17 settled.")
    history = [ClosedTurn(1,[question,proposal,observation,answer],("p17 settled @ ledger v4",))]
    followup = [user("Did that restore access?")]
    for items in ([question], [question,proposal,observation], history[0].items + followup):
        print(json.dumps(request(items), indent=2))
    full = request(history[0].items + followup)
    assert pack(history, followup, size(full)) == (0, full)
    cut, compact = pack(history, followup, size(full)-1)
    assert cut == 1 and compact["input"][-1] == followup[0]
    print("Bytes before and after:", size(full), size(compact))
    print(compact)
    open_call = [user("Refresh"), proposal, observation]
    assert pack(history, open_call, 10000)[1]["input"][-3:] == open_call
    try:
        pack(history, open_call, 1)
    except ValueError:
        pass
    else:
        raise AssertionError("oversize combination accepted")
