"""Five scripted roles, one trusted toy file, independent processes for QA and acceptance.

This is a disposable filesystem fixture, not a security sandbox. Never pass
model-generated or third-party code to this runner.
"""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from difflib import unified_diff

BASE = """def key(order, attempt):
    return (order["purchase"], attempt)
"""

GATEWAY = """
ledger = {}
def pay(order, lose_first):
    for attempt in (1, 2):
        receipt = ledger.setdefault(key(order, attempt), len(ledger)+1)
        if lose_first and attempt == 1:
            continue  # reply lost after insert
        return receipt

first = {"customer":"A", "purchase":"p1"}
second = {"customer":"A", "purchase":"p2"}
"""

TESTS = {
    "retry": """
receipt = pay(first, True)
if receipt != 1 or len(ledger) != 1:
    raise AssertionError("C1: retry created another receipt")
""",
    "journey": """
one = pay(first, False)
retry = pay(first, False)
two = pay(second, False)
if one != retry or two == one or len(ledger) != 2:
    raise AssertionError("C2: distinct orders must survive a retry")
""",
}

# Closed set of trusted patches. No user or model input.
CANDIDATES = ('return order["customer"]', 'return order["purchase"]')


def digest(source):
    return sha256(source.encode()).hexdigest()


def propose(path, expected, revision):
    before = path.read_text()
    if digest(before) != expected:
        raise ValueError("stale base")
    after = BASE.splitlines()[0]+"\n    "+CANDIDATES[revision-1]+"\n"
    path.write_text(after)
    return "".join(unified_diff(before.splitlines(True), after.splitlines(True),
                                "a/checkout.py", "b/checkout.py"))


def check(source, test):
    # Reconstruct a clean checkout from the exact reviewed snapshot.
    with TemporaryDirectory() as root:
        Path(root, "checkout.py").write_text(source)
        # -I excludes the working directory from implicit import resolution.
        script = 'import runpy\nkey = runpy.run_path("checkout.py")["key"]\n'
        result = subprocess.run([sys.executable, "-I", "-c", script+GATEWAY+TESTS[test]],
                                cwd=root, capture_output=True, text=True, timeout=5)
    if result.returncode and "AssertionError: C" not in result.stderr:
        raise RuntimeError(result.stderr)
    return digest(source), result.stderr.splitlines()[-1] if result.returncode else "pass"


def approved(current, verdicts):
    return all(verdicts.get(stage) == (digest(current),"pass")
               for stage in ("review","retry","journey"))


def run():
    with TemporaryDirectory() as root:
        path = Path(root,"checkout.py")
        path.write_text(BASE)
        assert "C1" in check(BASE,"retry")[1]
        expected = digest(BASE)
        for revision in (1,2):
            diff = propose(path,expected,revision)
            print(diff)
            snapshot = path.read_text()
            expected = digest(snapshot)
            stable = "attempt" not in snapshot.split("return ")[1]
            verdicts = {"review":(expected,"pass" if stable else "revise")}
            for test in ("retry","journey"):
                verdicts[test] = check(snapshot,test)
                print(revision,test,verdicts[test][1])
            if approved(path.read_text(),verdicts):
                assert not approved(snapshot+"# changed\n",verdicts)
                print("Ready for human review",expected[:12])
                return revision
    return None


if __name__ == "__main__":
    final_revision = run()
    assert final_revision == 2
