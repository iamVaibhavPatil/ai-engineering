# AI Engineering
A reading-first field guide for software developers. Open [index.html](index.html) locally in a browser, or read the Markdown chapters below directly on GitHub. No build, login, placement test or network access is needed to read. External references and model downloads require a connection. All accounts and records are fictional.

- [01 · From a model to an application](chapters/01.md)
- [02 · What happens during inference](chapters/02.md)
- [03 · Run open weights on a Mac](chapters/03.md)
- [04 · Call local and hosted APIs](chapters/04.md)
- [05 · Control context and output](chapters/05.md)
- [06 · Sessions, memory and databases](chapters/06.md)
- [07 · Retrieval, embeddings and research](chapters/07.md)
- [08 · Tool calls and MCP](chapters/08.md)
- [09 · Build an agent loop](chapters/09.md)
- [10 · Triggers, workflows and multiple agents](chapters/10.md)
- [11 · Inside a coding assistant](chapters/11.md)
- [12 · Data, evaluation and safety](chapters/12.md)
- [13 · Routing and production inference](chapters/13.md)
- [14 · A complete investigation](chapters/14.md)
- [15 · Optional labs and review](chapters/15.md)

## Reading plan

- First session, chapters 1–5. Understand a request and its costs. Run a model if desired.
- Second session, chapters 6–10. Follow the application state and tool calls.
- Third session, chapters 11–14. Trace coding, evaluation and deployment decisions.
- Optional appendix. Run examples from the repository root. The entire workshop is designed for roughly five to six hours including hands-on work, excluding installation delays.

## Relationship to Stanford

This independent book uses the [CS329Z Fall 2026 schedule](https://cs329z.stanford.edu/) as a topic checklist for the [playlist supplied by the reader](https://youtube.com/playlist?list=PLPRcF5HR02_U). It is not a transcript, an official Stanford publication or a lecture-by-lecture reconstruction.

| Syllabus theme | Reading |
|---|---|
| Agent foundations and models | 1–2 |
| Retrieval and tool calling | 7–8 |
| Frameworks, scaffolds and agent memory | 6, 9 |
| Multi-agent systems, optimization | 5, 10, 13 |
| Data, evaluation, safety and benchmark design | 11–12 |
| Software and proactive agents | 10–11 |
| Additional local and hosted engineering | 3–5, 13–14 |

## Maintenance

Edit chapters/*.md and figures/*.svg, then run **python3 build.py**. The dependency-free builder recreates index.html and README.md. Edit guide.md.in for this introduction, reader.html.in for layout. Use two-digit filenames in reading order. The renderer supports the subset used here: one title, paragraphs separated by blank lines, level-two headings, fenced code, inline code, blockquotes, links and standalone SVG images. Add source links and a runnable example when behavior changes. Run **python3 check.py**. Review the generated diff and commit sources and output together. Keep credentials, customer data and model weights out of Git.

## Edition

2026-12-30 · First reading edition. Recheck linked documentation before upgrading runtimes or using hosted services. Local examples use Node 20+ and Python 3.10+. Hosted calls require separate provider credentials and can incur charges.
