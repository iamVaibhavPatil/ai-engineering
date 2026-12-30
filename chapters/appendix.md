# Optional labs and review

These six optional sessions complement the shorter experiments in the chapters. Allow three to four hours for the six experiments below, plus downloads and debugging time. Run the commands from the repository root with Node 20+ and Python 3.10+. In the HTML reader, click a lab command to see its source, then use the browser Back command to return. Run scripts from the repository so imported modules are present.

## 1 · Measure a local model · 35 minutes

Follow Chapter 13. Record the runtime version, model ID and context. Stop the loaded model, then run `node labs/request.mjs` three times. Compare load_duration, prompt_eval_duration, eval_duration and total_duration in nanoseconds. For a response with 120 tokens and 6 billion nanoseconds of decode, expect 20 tokens/s. Explain the difference from wall time using the other fields. A connection refusal usually means the local server is absent. A 404 can mean the tag is missing.

## 2 · Control the answer · 30 minutes

Edit a copy of request.mjs. Change num_predict from 512 to 32, then 256. Keep the input fixed and compare done_reason and completeness. Next request a five-section report with a named source for each fact. Compare the effect of changing the cap versus changing the instruction. For an optional billable comparison, set PROVIDER to openai or claude, set MODEL to an accessible model and set OPENAI_API_KEY or ANTHROPIC_API_KEY in the process environment. Use synthetic input and inspect the raw blocks. Remove those variables afterward.

## 3 · Rebuild memory and search · 40 minutes

Run `python3 labs/memory.py`. It creates a temporary in-memory SQLite database, rejects a duplicate and performs scoped retrieval. Add an event for a different account using the same session name. Confirm the original tenant cannot retrieve it. Change the search word from access to entitlement. A literal match can miss a synonym. Run `node labs/retrieve.mjs` after pulling the embedding model in Chapter 21. Compare the semantic ranking with the keyword result. Record the top source and its exact wording. Similarity can change by version.

## 4 · Compare a workflow and an agent · 35 minutes

Run `node labs/investigate.mjs`. Expect payment, access and finish. Read the host checks. Run `node labs/investigate.mjs --local` with Ollama available. The model proposes a JSON action. The host owns the tools and renders the verified facts. A repeated read or an early finish should fail explicitly. In a scratch copy, force the scripted policy to finish immediately and verify that the host refuses to report success. This is a useful negative test.

## 5 · Reproduce a coding failure · 30 minutes

Run `node labs/retry.mjs`. Two orders should create four records with unstable keys and two with stable keys. Move the simulated failure to before the ledger insert. Both strategies can now appear correct. Restore the failure after commit. Describe why this test is stronger. Extend it with a third order and verify that distinct purchases remain distinct. The map models provider deduplication only within one process.

## 6 · Evaluate a change · 45 minutes

Start with `python3 labs/evaluate.py` to see the paired runner from Chapter 41. Create ten synthetic cases covering missing receipts, delayed access, wrong tenant, repeated calls and untrusted instructions. For each specify required observations and forbidden actions. Compare the scripted and local policies with identical fixtures. Run each case three times and record first-attempt success, eventual success, latency and tool calls. Inspect one failure by reading its trace. Change one thing, then repeat on fresh cases. If no local model is available, test two scripted policies and label the results as simulations.

## Optional review with worked answers

Why might an answer still end early after increasing context? Context bounds the available space. A separate output cap, a stop token, a timeout or a naturally short answer can end generation. Inspect the completion reason and actual counts before changing settings.

Why can a second chat forget an order despite a warm model? Warm weights and computation caches concern execution. The new request still needs authorized conversation state or a lookup reference.

When does adding another agent increase latency? Shared accelerators can serialize model calls. Workers can also duplicate context or wait on an upstream dependency. Compare critical path and queue times before splitting the work.

What is the strongest evidence of a fixed retry bug? The same after-commit failure creates duplicates on the old implementation and one effect per intended operation on the new one, while distinct purchases still work.

## Further reading

[Stanford CS329Z](https://cs329z.stanford.edu/)
