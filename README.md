# AI Engineering

**Open `index.html` to read the course.** Double-click it after downloading the repository, or run `open index.html` on macOS. The file works offline. No server, account, model or GPU is required.

On GitHub, start with [Define a useful AI task](chapters/01.md) and follow the readings below. In the HTML reader, just keep scrolling. Expand **Contents** to jump ahead. The ten parts contain 55 chapters. Start with a task contract, follow a request into the inference engine, then build and evaluate systems that use the result. The course assumes familiarity with APIs, databases and software testing. No training or weight creation is involved.

## Three ways to work through the book

- **Read in order** for the full sequence. Diagrams, numerical examples and expected traces are in the text. Click a lab command in the reader to inspect its source. You can skip every executable lab without losing the argument.
- **Debug a model integration** by tracing [tokenization](chapters/05.md), [stream framing](chapters/15.md), [message history](chapters/16.md), [compaction](chapters/18.md) and [tool calls](chapters/26.md).
- **Build a software factory** by following [agent decisions](chapters/29.md), [coordination](chapters/34.md), [benchmark design](chapters/41.md), [permissions](chapters/50.md) and the [five-role implementation](chapters/54.md).

## Reading order

**I. Foundations of AI engineering**

- [01 · Define a useful AI task](chapters/01.md)
- [02 · Choose a function, workflow or agent](chapters/02.md)
- [03 · Reason about probabilistic components](chapters/03.md)
- [04 · Establish a baseline and a budget](chapters/04.md)

**II. Understanding language model inference**

- [05 · From messages to token IDs](chapters/05.md)
- [06 · Read a transformer block](chapters/06.md)
- [07 · Attention and position](chapters/07.md)
- [08 · Compare model architectures](chapters/08.md)
- [09 · Decode and constrain an answer](chapters/09.md)
- [10 · Prefill, decode and inference-time compute](chapters/10.md)

**III. Running and accessing models**

- [11 · Inspect model artifacts and precision](chapters/11.md)
- [12 · Fit a model on available hardware](chapters/12.md)
- [13 · Run and benchmark local models](chapters/13.md)
- [14 · Build a provider-independent client](chapters/14.md)
- [15 · Stream, cancel and retry requests](chapters/15.md)

**IV. Prompting, context and application state**

- [16 · Design prompts as application interfaces](chapters/16.md)
- [17 · Turn model output into typed data](chapters/17.md)
- [18 · Engineer the context window](chapters/18.md)
- [19 · Persist sessions and recover turns](chapters/19.md)
- [20 · Build memory that can forget](chapters/20.md)

**V. Embeddings, retrieval and research**

- [21 · Measure semantic similarity](chapters/21.md)
- [22 · Ingest documents and preserve provenance](chapters/22.md)
- [23 · Combine lexical and vector indexes](chapters/23.md)
- [24 · Fuse, rerank and ground answers](chapters/24.md)
- [25 · Search iteratively and resolve conflicting evidence](chapters/25.md)

**VI. Tools, protocols and agent architectures**

- [26 · Implement native function calling](chapters/26.md)
- [27 · Design a tool catalog](chapters/27.md)
- [28 · Connect tools through MCP](chapters/28.md)
- [29 · Build a bounded agent from scratch](chapters/29.md)
- [30 · Plan, execute and verify](chapters/30.md)
- [31 · Make execution durable](chapters/31.md)
- [32 · Choose an orchestration framework](chapters/32.md)

**VII. Advanced and specialized agents**

- [33 · Decide when to delegate](chapters/33.md)
- [34 · Coordinate work across agents](chapters/34.md)
- [35 · Design a coding assistant](chapters/35.md)
- [36 · Operate browser and desktop agents](chapters/36.md)
- [37 · Build multimodal and real-time assistants](chapters/37.md)
- [38 · Decide when to initiate contact](chapters/38.md)

**VIII. Data, evaluation and optimization**

- [39 · Turn traces into datasets](chapters/39.md)
- [40 · Curate and validate evaluation data](chapters/40.md)
- [41 · Build an executable benchmark](chapters/41.md)
- [42 · Calibrate human and model judges](chapters/42.md)
- [43 · Measure stochastic reliability](chapters/43.md)
- [44 · Optimize prompts and inference budgets](chapters/44.md)

**IX. Production infrastructure, reliability and safety**

- [45 · Deploy an inference service](chapters/45.md)
- [46 · Schedule requests and manage KV memory](chapters/46.md)
- [47 · Accelerate inference and plan capacity](chapters/47.md)
- [48 · Route traffic and control cost](chapters/48.md)
- [49 · Trace and debug distributed runs](chapters/49.md)
- [50 · Enforce permissions and isolate actions](chapters/50.md)
- [51 · Release, monitor and recover](chapters/51.md)

**X. Complete systems and architecture case studies**

- [52 · Operate a support investigator](chapters/52.md)
- [53 · Publish an evidence-backed research report](chapters/53.md)
- [54 · Repair a software defect with a coding agent](chapters/54.md)
- [55 · Design a proactive personal assistant](chapters/55.md)

**Appendix**

- [Optional labs and review](chapters/appendix.md)

## Learn by doing

Use Python 3.10+ and Node.js 20+ from the repository root. No package installation is needed for the offline labs. These commands exercise the core mechanisms.

```sh
python3 labs/tokenizer.py "I pay. I paid."
python3 labs/attention.py
node labs/stream.mjs
python3 labs/context.py
python3 labs/compact.py
python3 labs/hybrid.py
python3 labs/mcp_fixture.py
python3 labs/evaluate.py
```

The four case studies use synthetic data. The default scripts make no model calls, send no messages and deploy nothing.

```sh
python3 labs/service.py
python3 labs/research.py
python3 labs/factory.py
python3 labs/checkout.py
python3 labs/reviewer.py
python3 labs/reminders.py
```

In the factory, a specification defines success, a coder proposes a change, a reviewer inspects it, QA tests it and acceptance checks the complete user journey. The scripted first patch passes QA and fails acceptance. Revision two repairs it. Run `python3 labs/coordination.py` to see why late approvals must be rejected.

For optional model experiments follow [Chapter 13](chapters/13.md) to install Ollama and obtain the model. With the server running and the default model installed, try `python3 labs/reviewer.py --local`. See the [lab appendix](chapters/appendix.md) for hosted comparisons and local retrieval. Downloads require a network connection and enough storage and memory. Hosted requests can incur charges. Framework snippets and deployments have separate dependencies explained alongside them.

## How the book is built

This independent textbook draws on [Stanford CS329Z](https://cs329z.stanford.edu/). It covers inference and engineering with existing weights. Assessments are optional.

Edit the Markdown in `chapters/`. [CURRICULUM.md](CURRICULUM.md) supplies the part order, reading links and topic outlines. Keep the numbered links and chapter headings in sync. Keep examples in `labs/` and SVG diagrams in `figures/`. The templates are `templates/reader.in` and `guide.md.in`.

```sh
python3 build.py
python3 check.py
```

The builder generates this README and a single standalone `index.html`. The checker rebuilds both, validates navigation and diagrams, and runs the offline examples. It needs both Python and Node.js.
