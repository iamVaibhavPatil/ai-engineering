# AI Engineering

**Open `index.html` to read the course.** Double-click it after downloading the repository, or run `open index.html` on macOS. The file works offline. No server, account, model or GPU is required.

On GitHub, start with [Define a useful AI task](chapters/01.md) and follow the readings below. In the HTML reader, just keep scrolling. Expand **Contents** to jump ahead. Each part ends with an optional outline of its full scope, including topics still in development.

## Reading order

**I. Foundations of AI engineering**

- [Define a useful AI task](chapters/01.md)

**II. Understanding language model inference**

- [What happens during inference](chapters/02.md)

**III. Running and accessing models**

- [Run open weights on a Mac](chapters/03.md)
- [Call local and hosted APIs](chapters/04.md)

**IV. Prompting, context and application state**

- [Control context and output](chapters/05.md)
- [Sessions, memory and databases](chapters/06.md)

**V. Embeddings, retrieval and research**

- [Retrieval, embeddings and research](chapters/07.md)

**VI. Tools, protocols and agent architectures**

- [Tool calls and MCP](chapters/08.md)
- [Build an agent loop](chapters/09.md)

**VII. Advanced and specialized agents**

- [Triggers, workflows and multiple agents](chapters/10.md)
- [Inside a coding assistant](chapters/11.md)
- [Build a five-agent software factory](chapters/11b.md)

**VIII. Data, evaluation and optimization**

- [Data, evaluation and safety](chapters/12.md)

**IX. Production infrastructure, reliability and safety**

- [Routing and production inference](chapters/13.md)

**X. Complete systems and architecture case studies**

- [A complete investigation](chapters/14.md)

**Appendix**

- [Optional labs and review](chapters/15.md)

## Learn by doing

First trace a customer complaint back to the records that can resolve it. Then follow the same discipline in the software factory. A specification agent defines success, a coder proposes a change, a reviewer inspects it, QA tests it and an acceptance agent checks the original request end to end. Read the worked traces before trying the examples.

Run these from the repository root with Python 3.10+ or Node.js 20+ as appropriate. They use fictional data and no network.

```sh
python3 labs/investigation.py
python3 labs/factory.py
python3 labs/memory.py
node labs/investigate.mjs
node labs/retry.mjs
```

The first script compares two answers to the same ticket. The factory uses scripted roles so you can reproduce a rejected patch and a successful revision. The remaining examples demonstrate scoped memory, a bounded tool loop and retry behavior.

For optional local model experiments, follow [Run open weights on a Mac](chapters/03.md) and the [lab appendix](chapters/15.md). Model downloads need internet access and enough memory. Hosted calls are optional and may cost money.

## How the book is built

This independent textbook draws on [Stanford CS329Z](https://cs329z.stanford.edu/). It covers inference and engineering with existing weights. Assessments are optional.

Edit the Markdown in `chapters/`. [CURRICULUM.md](CURRICULUM.md) supplies the part order, reading links and topic outlines. Add an available reading to its part's introductory paragraph. Keep examples in `labs/` and SVG diagrams in `figures/`. The templates are `templates/reader.in` and `guide.md.in`.

```sh
python3 build.py
python3 check.py
```

The builder generates this README and a single standalone `index.html`. The checker rebuilds both, validates navigation and diagrams, and runs the offline examples. It needs both Python and Node.js.
