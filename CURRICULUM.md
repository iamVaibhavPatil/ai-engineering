# AI Engineering · Course outline

The [course](README.md) follows these ten parts. Each part lists the readings available now, followed by the detailed writing plan. The 55 numbered topics describe the intended scope. Some are covered in introductory form while others are still planned.

The book assumes experience building software and no previous machine learning coursework. We use existing models throughout. Follow one support investigation from a ticket to an operated service, then transfer the design to research, coding and personal assistance.

Each chapter will explain the mechanism, walk through a diagram and implementation, and interpret a worked example before offering an optional experiment. The examples below describe planned material. Numerical scenarios are illustrative. Each experiment identifies what a live run needs. Readers without that setup can follow the calculation, trace or decision in the same entry. Published measurements will include hardware, software versions, inputs and trial counts.

Python will carry most inference and evaluation examples, TypeScript the application integrations, and SQL the persistent state. Existing JavaScript labs remain usable independently. Optional review questions and worked answers follow the learning material.

## I. Foundations of AI engineering

Decide where a model adds value. Start today with [Define a useful AI task](chapters/01.md).

### 01 · Define a useful AI task

- **Concepts** — Separate a user claim from an observed fact. Define inputs, sources of authority, permissible actions, uncertainty and the cost of being wrong.
- **Diagram** — Trace a disputed payment from ticket to ledger, entitlement service and support response. Mark which source can establish each claim.
- **Implementation** — Define a typed investigation result with evidence references, unresolved questions and an escalation reason.
- **Experiment (paper)** — Give two identical tickets different ledger records. Underline which sentences must change and which claims remain unsupported in both.

### 02 · Choose a function, workflow or agent

- **Concepts** — Compare deterministic rules, single model calls, fixed pipelines and adaptive loops. Locate the decision that needs information unavailable at the start.
- **Diagram** — Draw the same investigation as a decision tree, a parallel workflow and an observation loop.
- **Implementation** — Write a rule for declined payments and a workflow joining settled receipts to access status. Specify when a model may choose another read.
- **Experiment (paper)** — Trace a decline, a settlement and a missing ID through all three designs. Count avoidable calls and identify where clarification beats automation.

### 03 · Reason about probabilistic components

- **Concepts** — Distinguish plausible text, calibrated confidence, grounded claims and abstention. Examine error propagation and correlated failures.
- **Diagram** — Follow one wrong account match through retrieval, drafting and verification. Highlight the shared dependency.
- **Implementation** — Build a small simulator that injects lookup and drafting errors and scores the final answer against the ledger.
- **Experiment (CPU)** — Two independent stages each succeed 90% of the time. Derive 81% joint success, then make both fail on the same ten of 100 cases and explain the change.

### 04 · Establish a baseline and a budget

- **Concepts** — Define task success, tail latency, cost per resolution and escalation cost. Decide which constraints are absolute and which admit tradeoffs.
- **Diagram** — Plot verified resolution rate against spend with a deadline and a prohibited-action boundary.
- **Implementation** — Record case ID, outcome, elapsed time, model usage and human review in a baseline report reused in Part VIII.
- **Experiment (paper)** — Compare 80 resolutions for $12 with 90 for $18. Calculate the extra cost per avoided escalation and vary the value of a resolution.

## II. Understanding language model inference

Follow one token through the runtime. Start today with [What happens during inference](chapters/02.md).

### 05 · From messages to token IDs

- **Concepts** — Explain vocabulary, byte encoding, subwords, special tokens, chat templates and generation boundaries. Relate serialization to cost and reproducibility.
- **Diagram** — Align role-tagged messages, rendered bytes, token spans and integer IDs on parallel rows.
- **Implementation** — Render a conversation with an existing tokenizer and inspect the assistant prefix before generation.
- **Experiment (tokenizer files)** — Compare prose, JSON and source code with the same meaning. Mark whitespace and role tokens in a worked token trace and reconcile the count with the visible text.

### 06 · Read a transformer block

- **Concepts** — Introduce vectors, dot products, matrix shapes, embedding lookup, normalization, residual paths and feed-forward layers. Distinguish token representations from retrieval embeddings.
- **Diagram** — Annotate the shape at every boundary from a three-token input through one residual block to the vocabulary projection.
- **Implementation** — Index a tiny fixed embedding table and add a block output to the original rows using Python lists.
- **Experiment (CPU)** — Trace a 3 × 4 input through a 4 × 8 projection and an 8 × 4 return projection. Remove the return step and locate the incompatible addition.

### 07 · Attention and position

- **Concepts** — Derive scaled query-key scores, causal masking, softmax and weighted values. Explain multiple heads and rotary position encoding.
- **Diagram** — Pair a lower triangular attention heatmap with the value vectors contributing to one output.
- **Implementation** — Compute one attention head on fixed arrays, explicitly masking future positions before normalization.
- **Experiment (CPU)** — Change the last token and recompute the first row with and without the mask. Explain why a correctly masked earlier position cannot use the new token.

### 08 · Compare model architectures

- **Concepts** — Contrast dense and mixture-of-experts blocks, multi-head and grouped-query attention, sliding windows, linear attention and hybrid layers. Separate active computation from resident storage.
- **Diagram** — Place expert routing beside attention head sharing and show which state survives each decode step.
- **Implementation** — Read a model configuration and estimate resident parameter bytes and attention state by layer type.
- **Experiment (paper)** — Compare 9B dense and 35B total, 3B active models at four bits. Compute 4.5 versus 17.5 decimal GB of raw storage and explain why active count alone cannot predict speed.

### 09 · Decode and constrain an answer

- **Concepts** — Connect logits to probabilities, temperature, greedy choice, top-k, nucleus sampling and stop conditions. Explain grammar masks and the limits of syntactic validity.
- **Diagram** — Show a probability distribution before and after filtering, then a JSON state machine restricting the next token.
- **Implementation** — Build a seeded sampler over fixed scores and restrict a status field to a small enumeration.
- **Experiment (CPU)** — Start with probabilities 0.6, 0.3 and 0.1. Compare nucleus thresholds 0.85 and 0.95, then remove the leading token and renormalize. Check whether a valid status can still be false.

### 10 · Prefill, decode and inference-time compute

- **Concepts** — Separate model loading, prompt processing, autoregressive decoding and KV reuse. Compare longer reasoning budgets, multiple candidates and external verification.
- **Diagram** — Overlay a cold request, warm request and shared-prefix request on a timeline with cache growth.
- **Implementation** — Write a phase timer and KV estimator using layers, KV heads, head dimension, sequence length and element size.
- **Experiment (local model)** — Hold output length fixed while varying prompt length, then reverse the controls. Interpret a 3 s load, 2 s prefill and 8 s decode for 200 tokens. Explain why 25 decode tokens/s does not describe the whole request.

## III. Running and accessing models

Choose a runtime and build a reliable client. Start today with [Run open weights on a Mac](chapters/03.md) and [Call local and hosted APIs](chapters/04.md).

### 11 · Inspect model artifacts and precision

- **Concepts** — Read model cards, revisions, licenses, tokenizer files, configuration, sharded safetensors and GGUF metadata. Separate file format from numerical precision.
- **Diagram** — Map repository files to the loader, tokenizer and runtime buffers.
- **Implementation** — Build a manifest recording revision, file sizes, quantization type and chat template for an existing model.
- **Experiment (paper)** — Budget 16-bit and four-bit storage for 8B parameters. Reconcile the 4 GB raw estimate with a hypothetical 5 GB package by inspecting scales, metadata and mixed precision.

### 12 · Fit a model on available hardware

- **Concepts** — Relate CPU and GPU execution, unified memory, discrete VRAM, bandwidth, offloading, workspace and operating-system headroom.
- **Diagram** — Contrast Apple Silicon shared memory with a discrete GPU transferring data over PCIe.
- **Implementation** — Build a capacity worksheet for weights, runtime allocations and per-sequence KV state.
- **Experiment (paper)** — With 16 GiB usable, 8 GiB weights, 2 GiB overhead and 1 GiB per active sequence, derive a six-sequence ceiling. Double context and identify which assumptions break.

### 13 · Run and benchmark local models

- **Concepts** — Compare Ollama, llama.cpp and MLX-LM execution paths, model residency, templates, device placement and reproducible benchmarking.
- **Diagram** — Follow a shell request through a local daemon, model loader, backend and accelerator.
- **Implementation** — Start a loopback endpoint, inspect placement and collect cold and warm request records using the example client.
- **Experiment (local model)** — Repeat a fixed prompt after unloading and while resident. Use a sample trace with equal decode rates but different load times to diagnose the slower first response.

### 14 · Build a provider-independent client

- **Concepts** — Compare local chat, OpenAI Responses and Anthropic Messages. Preserve content blocks, usage, tool identifiers, refusals and finish reasons across adapters.
- **Diagram** — Map three wire formats onto one application result and mark fields that need provider-specific handling.
- **Implementation** — Define a TypeScript tagged union and parse recorded text, tool request, length limit and error responses.
- **Experiment (CPU with fixtures)** — Route a mixed text-and-tool response through a text-only adapter and a block-preserving adapter. Identify the missing call ID before attempting a follow-up.

### 15 · Stream, cancel and retry requests

- **Concepts** — Distinguish network chunks from SSE and NDJSON frames. Handle partial UTF-8, backpressure, deadlines, retry budgets and cancellation.
- **Diagram** — Trace bytes to frames to application events, including a disconnect after partial output.
- **Implementation** — Build an incremental parser with an abort signal, bounded retries and an explicit incomplete result.
- **Experiment (CPU with fixtures)** — Split one event at every byte boundary, then truncate the final frame. Compare reconstructed events and explain why a partial tool argument must never execute.

## IV. Prompting, context and application state

Build a request from authorized, recoverable state. Start today with [Control context and output](chapters/05.md) and [Sessions, memory and databases](chapters/06.md).

### 16 · Design prompts as application interfaces

- **Concepts** — Separate instructions, evidence, examples and user data. Define task boundaries, few-shot demonstrations, uncertainty and prompt versioning.
- **Diagram** — Annotate a rendered prompt by source, authority, volatility and token cost.
- **Implementation** — Write a versioned prompt builder for the investigator with examples of a supported claim and an appropriate abstention.
- **Experiment (model)** — Compare zero-shot and few-shot drafts on the same ambiguous ticket. Read two sample drafts and mark any claim that treats the customer's allegation as a ledger fact.

### 17 · Turn model output into typed data

- **Concepts** — Separate grammar constraints, schema validation, domain rules and authorization. Handle refusals, missing values, truncation and bounded repair.
- **Diagram** — Trace a candidate object through parsing, type checks, ownership lookup and business validation.
- **Implementation** — Validate a payment finding with evidence IDs and an explicit unknown state. Return typed failures to the caller.
- **Experiment (CPU)** — Pass malformed JSON, a valid foreign receipt and an unsupported status through the validators. Identify which layer rejects each case and which failures merit a retry.

### 18 · Engineer the context window

- **Concepts** — Allocate space for instructions, history, tools, retrieved material and generation. Compare ordering, lost-in-the-middle effects, prefix reuse, observation masking and compaction.
- **Diagram** — Show the window before and after replacing a long log with a summary and a recoverable pointer.
- **Implementation** — Pack evidence by priority while preserving tool-call pairs and reserving output capacity.
- **Experiment (model)** — Move the same clue between the start, middle and end. Score supported answers separately from whether the clue fits. Work out why 8,000 evidence tokens overflow a 7,240-token allowance.

### 19 · Persist sessions and recover turns

- **Concepts** — Distinguish sessions, turns, runs, events and provider state. Explain optimistic concurrency, idempotent appends, snapshots and replay.
- **Diagram** — Sequence two browser tabs racing to append the eighth turn and show the conflict resolution path.
- **Implementation** — Extend the SQLite example with tenant-scoped sequence numbers, unique request IDs and a replay query.
- **Experiment (CPU)** — Replay one request twice, then submit two different requests at the same revision. Walk the resulting rows to distinguish a duplicate from a competing edit.

### 20 · Build memory that can forget

- **Concepts** — Compare working, episodic, semantic and procedural memory, tiered storage, reflective consolidation and skill libraries. Examine stale facts, privacy and over-personalization.
- **Diagram** — Trace a preference from conversation to candidate fact, summary, index, correction and deletion.
- **Implementation** — Store provenance, scope, expiry and supersession links. Rebuild derived views from authorized events.
- **Experiment (CPU)** — Change a preferred language twice, then remove it. Check raw retrieval, summary and index outputs for stale values and compare recall with unwanted personalization.

## V. Embeddings, retrieval and research

Build an evidence pipeline and diagnose wrong answers. Start today with [Retrieval, embeddings and research](chapters/07.md).

### 21 · Measure semantic similarity

- **Concepts** — Explain query and document encoders, vector dimensions, dot product, cosine similarity, normalization and exact nearest neighbors.
- **Diagram** — Plot a query and three documents, showing how vector length changes dot-product ranking.
- **Implementation** — Implement exact search and record encoder revision and source ID with every vector.
- **Experiment (CPU)** — Rank [2, 2] and [1, 0] against [1, 0] by dot product and cosine. Explain the reversal and why neither metric proves a policy is current.

### 22 · Ingest documents and preserve provenance

- **Concepts** — Handle PDFs, OCR, tables, headings, code and screenshots. Compare fixed windows, structural splits, contextual retrieval and hierarchical summaries such as RAPTOR.
- **Diagram** — Trace a page and table through parsing into versioned chunks with parent links, permissions and page coordinates.
- **Implementation** — Split a policy into stable sections and invalidate changed or withdrawn passages during incremental indexing.
- **Experiment (CPU with extracted text)** — Put an exception just beyond a chunk boundary. Compare fixed and heading-aware splits by checking whether the rule and exception can be cited together.

### 23 · Combine lexical and vector indexes

- **Concepts** — Compare term frequency, BM25, dense passage retrieval, exact scans and approximate HNSW search. Examine tenant filters and index migrations.
- **Diagram** — Draw an inverted index beside a neighbor graph and trace two queries through both.
- **Implementation** — Build a lexical baseline and compare a vector index with exhaustive search over the same permitted corpus.
- **Experiment (CPU)** — Query an exact error code and a paraphrased symptom. If approximate search recovers four of five exact neighbors, calculate recall and inspect the omitted document.

### 24 · Fuse, rerank and ground answers

- **Concepts** — Apply reciprocal rank fusion, cross-encoder reranking, ColBERT-style late interaction, diversity and citation checks. Separate retrieval quality from answer support.
- **Diagram** — Follow candidate IDs and scores from two ranked lists into a final evidence bundle.
- **Implementation** — Merge ranked results, deduplicate versions, select passages within budget and require source spans for claims.
- **Experiment (CPU with scores)** — Compare a passage ranked second twice with one ranked first once using 2/62 and 1/61. Then insert a stale duplicate and inspect what survives version filtering.

### 25 · Search iteratively and resolve conflicting evidence

- **Concepts** — Compare one-shot RAG, query decomposition, adaptive retrieval and self-checking. Define source quality, contradiction handling and stopping criteria.
- **Diagram** — Draw a claim-evidence graph with one contradicted claim and one unresolved branch.
- **Implementation** — Build a bounded research loop that searches for missing evidence and returns a citation ledger.
- **Experiment (model or scripted replies)** — Supply a superseded runbook and a newer incident update. Compare one search with a follow-up by counting supported claims, unresolved questions and extra calls.

## VI. Tools, protocols and agent architectures

Build the execution loop before choosing abstractions. Start today with [Tool calls and MCP](chapters/08.md) and [Build an agent loop](chapters/09.md).

### 26 · Implement native function calling

- **Concepts** — Separate model proposals from host execution. Explain schemas, argument validation, parallel calls, result envelopes and continuation state.
- **Diagram** — Sequence two lookups returning out of order and associate each result with its original call ID.
- **Implementation** — Dispatch read-only payment and entitlement tools through an allowlist with session-derived tenant scope.
- **Experiment (CPU with fixtures)** — Reverse result arrival order and replay an unknown call ID. Compare positional pairing with ID matching and identify the false finding the former permits.

### 27 · Design a tool catalog

- **Concepts** — Balance narrow and general tools, description quality, dynamic discovery, permissions, context cost and selection accuracy. Distinguish selection errors from argument errors.
- **Diagram** — Filter a catalog by authorization, relevance and token budget before exposing schemas.
- **Implementation** — Build a registry with typed outcomes and a scoring fixture for expected tool, arguments and permitted effect.
- **Experiment (model)** — Compare two relevant tools with a catalog of twenty near-duplicates. Use a confusion matrix to distinguish a wrong operation from a correct operation with an invalid ID.

### 28 · Connect tools through MCP

- **Concepts** — Explain Model Context Protocol hosts, clients, servers, capability negotiation, tools, resources, prompts, stdio and Streamable HTTP.
- **Diagram** — Trace initialization, discovery, invocation and disconnect across two independent server connections.
- **Implementation** — Expose a read-only runbook lookup through a local MCP server and translate its result into the host's tool format.
- **Experiment (CPU with local processes)** — Compare a direct function call with an MCP transcript. Remove a capability and trace how the host updates available operations when the server reconnects.

### 29 · Build a bounded agent from scratch

- **Concepts** — Model a run as observations, decisions, actions and terminal states. Introduce ReAct, step limits, repeated-action detection and explicit abstention.
- **Diagram** — Branch from payment lookup to decline explanation, access lookup or clarification according to evidence.
- **Implementation** — Replace the fixed two-read policy with a conditional loop and interchangeable scripted and live decision providers.
- **Experiment (CPU with scripted replies)** — Run declined, settled and unidentified cases. Check that only the settled case needs access data, then force an early finish and identify the missing evidence.

### 30 · Plan, execute and verify

- **Concepts** — Compare prompt chains, routing, parallel fan-out, plan-and-execute, ReWOO, Reflexion and evaluator-optimizer loops. Explain CodeAct and the isolation required for executable actions.
- **Diagram** — Contrast a static dependency graph with a loop that revises its plan after a failed check.
- **Implementation** — Represent plan steps with dependencies and use an independent checker to reject unsupported report claims.
- **Experiment (CPU with scripted replies)** — Remove a required observation halfway through execution. Trace both policies, count wasted calls and show where the reviser needs fresh evidence.

### 31 · Make execution durable

- **Concepts** — Explain queues, leases, transactional outboxes, checkpoints, human approval, retries, cancellation and uncertain external outcomes.
- **Diagram** — Mark the crash window between a provider accepting an operation and the worker recording its receipt.
- **Implementation** — Persist a stable operation key and reconcile a simulated external write before resuming a paused run.
- **Experiment (CPU)** — Crash before dispatch, after acceptance and after checkpointing. Count business effects separately from deliveries and explain when recovery requires review.

### 32 · Choose an orchestration framework

- **Concepts** — Compare plain loops, LangGraph state transitions, DSPy signatures and modules, agents SDK handoffs and Temporal durable workflows. Identify which layer owns retries and persistence.
- **Diagram** — Map the same investigator onto application state, model interfaces and orchestration infrastructure.
- **Implementation** — Port the bounded loop to a graph with a persisted approval node and express its reporting step as a DSPy module.
- **Experiment (CPU with framework packages)** — Resume the same interrupted run in a plain loop and a checkpointed graph. Compare persisted fields, duplicated work and trace clarity using a side-by-side replay.

## VII. Advanced and specialized agents

Choose how agents coordinate and interact with their environment. Start today with [Triggers, workflows and multiple agents](chapters/10.md), [Inside a coding assistant](chapters/11.md) and [Build a five-agent software factory](chapters/11b.md).

### 33 · Decide when to delegate

- **Concepts** — Compare a single agent, manager and workers, handoffs, swarms and hybrid designs. Examine parallelism, duplicated context and correlated mistakes.
- **Diagram** — Draw critical paths for sequential and concurrent policy and code reviews sharing a model endpoint.
- **Implementation** — Build a supervisor for specification, coding, review, quality assurance and acceptance. Give each role scoped context and propagate a shared budget and cancellation.
- **Experiment (paper)** — Schedule 8 s and 13 s tasks followed by 7 s review. Compare 28 s sequential with 20 s parallel, then serialize model access and recompute the gain.

### 34 · Coordinate work across agents

- **Concepts** — Explain typed handoffs, shared task boards, leases, ownership, conflict resolution and Agent2Agent (A2A) interactions. Distinguish delegation from tool invocation.
- **Diagram** — Follow a task through claim, expiry, reassignment, artifact delivery and acceptance.
- **Implementation** — Persist the software factory handoffs in a SQL task ledger keyed by task, specification version and patch revision. Reject stale approvals and keep the remaining budget across retries.
- **Experiment (CPU)** — Let a stalled worker return after its lease expires. Trace two competing submissions and show how a revision check prevents the stale result from replacing the accepted one.

### 35 · Design a coding assistant

- **Concepts** — Compare documented SWE-agent, OpenHands and Claude Code interfaces. Examine repository maps, exact search, syntax trees, language servers and context isolation.
- **Diagram** — Map an issue to symbols, call sites, adjacent tests and selected context inside an isolated checkout.
- **Implementation** — Build read, search and test adapters for a synthetic checkout service. Record file revision and line ranges.
- **Experiment (CPU)** — Search for “charged twice” and then for the gateway function. Compare files examined and show how a failing test connects user vocabulary to the relevant implementation.

### 36 · Operate browser and desktop agents

- **Concepts** — Compare accessibility trees, screenshots, coordinates and structured application APIs. Handle focus, asynchronous UI changes, ambiguous targets and confirmation boundaries.
- **Diagram** — Trace observation, element selection, action and state verification on a local mock support portal.
- **Implementation** — Implement a read-only browser task against a fixture page and return the displayed receipt with its account label.
- **Experiment (local browser)** — Reorder rows and delay rendering. Compare coordinate and role-based selection using before-and-after screen descriptions and verify the chosen account.

### 37 · Build multimodal and real-time assistants

- **Concepts** — Explain image and audio inputs, OCR alternatives, transcription, voice activity detection, streaming responses, turn detection and interruption.
- **Diagram** — Align audio frames, partial transcripts, tool calls and playback with a user interruption.
- **Implementation** — Write a turn controller that cancels obsolete playback and correlates a screenshot with a confirmed spoken request.
- **Experiment (audio service or recorded events)** — Change “order 17” to “order 70” mid-turn. Compare acting on partial and final transcripts and mark the earliest reliable lookup point.

### 38 · Decide when to initiate contact

- **Concepts** — Study user models, next-action prediction, consent, mixed initiative, quiet hours, duplicate suppression and the cost of interruptions.
- **Diagram** — Route an event through eligibility, preference checks, draft generation and a final freshness check.
- **Implementation** — Build a shadow-mode scheduler that records proposed reminders without sending them.
- **Experiment (CPU)** — Replay a delayed entitlement that resolves just before notification. Vary the delay threshold and count missed issues, stale alerts and unnecessary interruptions.

## VIII. Data, evaluation and optimization

Measure improvements against a fixed task definition. Start today with [Data, evaluation and safety](chapters/12.md).

### 39 · Turn traces into datasets

- **Concepts** — Distinguish observations, demonstrations, feedback and labels. Examine provenance, redaction, sampling bias and production feedback loops.
- **Diagram** — Follow a failed run from trace capture through review to a versioned regression case.
- **Implementation** — Define JSON Lines records for redacted inputs, observations, allowed effects, expected outcomes and source revisions.
- **Experiment (CPU)** — Sample only negative feedback, then stratify by outcome and tenant size. Identify which silent failures each sample misses.

### 40 · Curate and validate evaluation data

- **Concepts** — Explain deduplication, synthetic variations, annotation rubrics, disagreement, leakage, targeted slices and protected holdouts.
- **Diagram** — Group related incidents before assigning development and test partitions.
- **Implementation** — Create variations of an access failure and split by parent case ID. Flag conflicting annotations for review.
- **Experiment (CPU)** — Compare random row splitting with incident-level splitting. Count paraphrases crossing partitions and explain why apparent accuracy can fall after cleanup.

### 41 · Build an executable benchmark

- **Concepts** — Specify the request, starting environment, stopping conditions and scorer. Compare SWE-bench, Terminal-Bench and tool-use tasks by what they actually verify.
- **Diagram** — Show an isolated fixture reset, agent attempt, final-state inspection and teardown.
- **Implementation** — Build a repeatable runner with a synthetic ledger, controlled timeout and independent checks for correct evidence and prohibited effects.
- **Experiment (CPU)** — Score a confident transcript with the wrong final state and a terse one with the right state. Reverse case order to expose missing resets.

### 42 · Calibrate human and model judges

- **Concepts** — Choose between executable, human and model graders. Compare pointwise and pairwise judgments, rubric anchoring, position bias and verbosity bias.
- **Diagram** — Trace blinded candidate answers through independent labels, disagreements and adjudication.
- **Implementation** — Score factual support separately from style and compare each judge against a reviewed reference set.
- **Experiment (judge model or recorded scores)** — Swap candidate order and lengthen one answer without changing its facts. Count preference reversals and inspect one human-model disagreement.

### 43 · Measure stochastic reliability

- **Concepts** — Distinguish pass@k from pass^k, repeatability from best-case capability, paired comparisons, uncertainty intervals and correlated trials.
- **Diagram** — Plot a task-by-attempt outcome grid beside success and consistency curves.
- **Implementation** — Aggregate repeated trials by case and bootstrap paired differences at the case level.
- **Experiment (CPU)** — For independent 80% success, calculate 99.2% for at least one of three and 51.2% for all three. Contrast with a task that fails on every retry and discuss dependence.

### 44 · Optimize prompts and inference budgets

- **Concepts** — Compare manual revision, demonstration selection, DSPy optimization, MIPROv2, GEPA, best-of-N and verifier selection. Keep weights fixed and protect the holdout.
- **Diagram** — Trace development feedback to candidate prompts and plot quality against total search and serving cost.
- **Implementation** — Run a bounded search over instructions and examples, log configurations and freeze the selected candidate before final scoring.
- **Experiment (model)** — Compare a baseline, one prompt revision and three candidates plus a verifier under equal spend. Use a worked scorecard to detect gains confined to development cases.

## IX. Production infrastructure, reliability and safety

Operate the system under load and recover from failures. Start today with [Routing and production inference](chapters/13.md).

### 45 · Deploy an inference service

- **Concepts** — Explain model loading, containers, device access, readiness, warm-up, endpoint compatibility, replicas and tensor versus pipeline parallelism.
- **Diagram** — Trace a request through a gateway to independent replicas or a model partitioned across devices.
- **Implementation** — Specify a versioned vLLM deployment with a readiness probe, template check and a smoke test for tool calls.
- **Experiment (compatible GPU host)** — Compare startup and first successful generation on one and two devices. Read a timeline where the port opens before weights finish loading and choose the correct readiness point.

### 46 · Schedule requests and manage KV memory

- **Concepts** — Compare static and continuous batching, paged KV storage, chunked prefill, prefix caching and eviction. Examine throughput versus inter-token latency.
- **Diagram** — Draw decode slots over time beside a block allocation map for three unequal requests.
- **Implementation** — Simulate a scheduler that admits short requests as sequences finish and accounts for reserved KV blocks.
- **Experiment (CPU simulation, optional GPU)** — Schedule outputs of 2, 8 and 2 tokens in two slots. Trace when request three starts under each policy and calculate idle slot time.

### 47 · Accelerate inference and plan capacity

- **Concepts** — Relate memory bandwidth, arithmetic intensity, quantization, speculative decoding, acceptance rate and concurrency to service capacity.
- **Diagram** — Break a speculative round into drafting, verification, accepted prefix and discarded suffix.
- **Implementation** — Build a workload generator sweeping input length, output length and concurrency while recording queue time, first token and completion.
- **Experiment (inference server)** — Compare a 40 ms speculative round accepting two tokens with 15 ms per ordinary token. Derive the break-even accepted count and explain why throughput alone can hide latency regressions.

### 48 · Route traffic and control cost

- **Concepts** — Separate policy eligibility, model selection and replica balancing. Compare hosted token charges with local utilization, idle capacity, fallback and escalation.
- **Diagram** — Filter routes by residency and capability before ranking by deadline, quality and expected cost.
- **Implementation** — Implement a policy-aware router with a usage ledger, per-request ceiling and explicit no-eligible-route outcome.
- **Experiment (CPU)** — Replay a local-only request during saturation. Compare waiting, declining and an ineligible cheap fallback, then compute cost per verified success for permitted routes.

### 49 · Trace and debug distributed runs

- **Concepts** — Connect trace IDs, spans, structured logs, metrics, sampling, redaction, latency percentiles and service objectives.
- **Diagram** — Draw a waterfall of overlapping retrieval, model and tool spans with a repeated lookup on the critical path.
- **Implementation** — Instrument the investigator with OpenTelemetry-style spans and record prompt version, token counts and terminal reason without storing raw tickets.
- **Experiment (CPU with traces)** — Compare two equally slow runs, one queued and one repeatedly calling tools. Reconstruct wall time without double-counting parallel work.

### 50 · Enforce permissions and isolate actions

- **Concepts** — Model trust boundaries, indirect prompt injection, least privilege, credential isolation, sandboxing, output checks and human review.
- **Diagram** — Separate untrusted content, model proposals, policy decisions, isolated workers and an approval bound to specific arguments.
- **Implementation** — Build a deny-by-default mock dispatcher that checks tenant ownership, destination, action, approval expiry and argument changes.
- **Experiment (CPU with synthetic fixtures)** — Insert an unrelated instruction into a runbook and alter a previously approved destination. Verify both attempts produce no external effect and inspect the denial records.

### 51 · Release, monitor and recover

- **Concepts** — Version models, prompts, indexes and tools together. Explain regression gates, shadow runs, canaries, load shedding, circuit breakers, rollback and incident reviews.
- **Diagram** — Trace a candidate release from offline evaluation through limited traffic to promotion or rollback.
- **Implementation** — Define a release manifest and a replayable rollout policy that blocks unauthorized actions and detects rising timeouts.
- **Experiment (CPU simulation)** — Raise average quality while introducing one cross-tenant response in a small slice. Walk the rollback decision, restore compatible versions and add a regression case.

## X. Complete systems and architecture case studies

Integrate the components and defend design decisions. Start today with [A complete investigation](chapters/14.md). Each planned case study includes a reference architecture, an annotated successful run, a failed run and a release decision.

### 52 · Operate a support investigator

- **Concepts** — Combine scoped sessions, authoritative tools, policy retrieval, conditional execution, claim verification and escalation. Revisit the baseline from Chapter 04.
- **Diagram** — Follow case 42 across gateway, memory, ledger, entitlement service, runbook index, verifier and audit store.
- **Implementation** — Assemble the read-only service with deterministic and adaptive policies sharing fixtures, budgets and graders.
- **Experiment (scripted or live model)** — Compare both policies on declined, delayed and ambiguous cases. For two attempts and one receipt, identify the strongest defensible answer when the delivery queue is unavailable.

### 53 · Publish an evidence-backed research report

- **Concepts** — Integrate ingestion, hybrid retrieval, iterative search, source independence, contradiction resolution and claim-level citations.
- **Diagram** — Link a report outline to search branches, source versions and exact passages supporting each sentence.
- **Implementation** — Generate a report from a versioned local corpus and produce a separate machine-checkable citation manifest.
- **Experiment (local corpus, optional model)** — Withdraw a key source and regenerate. Count claims that must change, citations that become invalid and searches needed to restore coverage.

### 54 · Repair a software defect with a coding agent

- **Concepts** — Combine isolated worktrees, issue reproduction, context selection, patch review, independent tests and constrained execution.
- **Diagram** — Trace the duplicate-charge defect from failing test through candidate patch to clean-checkout verification.
- **Implementation** — Extend the five-role factory from Part VII to a real isolated checkout. Give a bounded coding harness a fake gateway that loses a reply after commit. Verify stable operation keys across attempts and distinct keys across purchases.
- **Experiment (CPU with scripted patch)** — Move the failure before and after commit. Explain why the weaker test passes a broken patch and confirm that two legitimate orders still create two receipts.

### 55 · Design a proactive personal assistant

- **Concepts** — Integrate event triggers, memory, user preferences, durable scheduling, approval, privacy and long-term usefulness.
- **Diagram** — Follow a reminder from event receipt through deduplication and quiet hours to an editable draft, cancellation or simulated delivery.
- **Implementation** — Build a shadow-mode assistant with a synthetic calendar, consent ledger, final status check and revocable approval.
- **Experiment (CPU with replayed events)** — Replay duplicates, revoked consent and a resolved issue after a restart. Compare missed reminders, unwanted drafts and forbidden deliveries, then justify whether to enable more autonomy.
