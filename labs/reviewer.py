"""Optional local model review. No execution of model-generated programs."""
import json
import os
import sys
from urllib.request import Request, urlopen
from factory import code, specify, qa, accept

schema = {
    "type": "object", "additionalProperties": False,
    "required": ["revision", "verdict", "reason"],
    "properties": {"revision": {"type":"integer"},
                   "verdict":{"type":"string","enum":["pass","revise"]},
                   "reason":{"type":"string"}}
}


def parse(raw, revision):
    obj = json.loads(raw)
    if type(obj) is not dict or set(obj) != set(schema["required"]):
        raise ValueError("invalid review fields")
    if type(obj["revision"]) is not int or obj["revision"] != revision:
        raise ValueError("stale revision")
    if obj["verdict"] not in ("pass","revise") or not isinstance(obj["reason"], str):
        raise ValueError("invalid verdict")
    return obj


def local(patch):
    task = {"criteria":specify(), "revision":patch.revision,
            "key_expression":"order." + patch.field,
            "domain":"One customer may place many globally unique purchases."}
    payload = {"model":os.getenv("MODEL","qwen3.5:9b"),"stream":False,"think":False,
               "format":schema, "options":{"temperature":0,"num_predict":256},
               "messages":[{"role":"system","content":
                            "Review the deduplication key against both criteria. Give a counterexample if incorrect."},
                           {"role":"user","content":json.dumps(task)}]}
    req = Request("http://127.0.0.1:11434/api/chat", data=json.dumps(payload).encode(),
                  headers={"Content-Type":"application/json"})
    with urlopen(req, timeout=90) as resp:
        body = json.load(resp)
    if not body.get("done") or body.get("done_reason") == "length":
        raise ValueError("incomplete review")
    return parse(body["message"]["content"],patch.revision)


if __name__ == "__main__":
    for rev in (1, 2):
        patch = code(rev, [] if rev == 1 else ["C2"])
        expected = "pass" if qa(patch) and not accept(patch,specify()) else "revise"
        if "--local" in sys.argv:
            result = local(patch)
        else:
            result = parse(json.dumps({"revision":rev,"verdict":"pass",
                                       "reason":"Stable across retries"}), rev)
        print(rev, result, "matches independent checks:", result["verdict"] == expected)
    try:
        parse('{"revision":1,"verdict":"pass","reason":"old"}', 2)
    except ValueError as exc:
        assert str(exc) == "stale revision"
    else:
        raise AssertionError("stale approval accepted")
