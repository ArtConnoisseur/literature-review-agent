# Literature Review Agent

This is a repository of instructions for a systematic literature review process using Coding AI Agent Harnesses to sift through 1000s of papers and find the most relevant ones for you to review. The agent has various python tools to download and interact with papers to make it token efficient. Also, to be token efficient, the agent works in three stages while doing the review. It's meant to work in whatever agentic harness you use, like [Claude Code](https://claude.com/product/claude-code), [Codex](https://openai.com/codex/) and [Pi.dev](https://pi.dev/) for example. This file explains the details of how I set up this agent, how I use it and what its deliverables are. Please let me know if you have any feedback or find ways to improve the agent!

> **Tl;dr.** Complete setup described in [Getting Started](#getting-started). You put the instructions of what you want to review and what you expect from the agent in `INSTRUCTIONS.md`. The file contains a template breaking up the research into three distinct stages. You should make a `PROJECT.md` with specifications of what the project is actually trying to do for context. Then tell your agent to read the files and go for it. For more details on how this works, read ahead. Your harness should enable subagents.

## Getting started 

### Setup

Install [`uv`](https://docs.astral.sh/uv/getting-started/installation/), then run
this command from the repository root in any terminal:

```sh
uv run --no-project setup.py
```

`uv` provides the python environment to run the tools to interact with papers from the internet. The setup script syncs the project environment, removes `.gitkeep` placeholders, and deletes itself after successful setup. If setup fails, the script remains available to retry. One of these tools, `tools/openreview_downloader`, needs to authenticate your OpenReview account. To set that up next, run:

```sh
uv run ordl auth
```

To check or remove saved credentials, use:

```sh
uv run ordl auth status #check
uv run ordl auth logout #remove
```

Install the [Typst CLI](https://github.com/typst/typst#installation) for your operating system. This is used to typeset PDF outputs from the agent in place of LaTeX because it's a more token-efficient language (and the compiler is infinitely easier to install and maintain).

### How to use 

After completing the setup above:

1. Open the [`INSTRUCTIONS.md`](INSTRUCTIONS.md) template and fill in your review requirements and details. Parts that you need to fill in are surrounded by `[[...]]`. It's a good idea to enable regex search in your editor and use `\[\[.*?\]\]` to find them. You should also have a look at this file for the deliverables, see if you want to adjust anything or add to the list. These are summarised in this file [here](#delv).
2. Describe your project, its goals, and the context for the review in [`PROJECT.md`](PROJECT.md).
3. Work with your agent and decide what venues you want to consider. This is where you should start laying out the `venues.md` deliverable. 
4. Start your coding agent **with subagents enabled**, and ask it to read [`INSTRUCTIONS.md`](/INSTRUCTIONS.md) and [`PROJECT.md`](/PROJECT.md) before beginning the review. You need subagents available because some papers may contain text that activates the agent’s safety features, which could interrupt your agent and waste time, so the agent is instructed to use subagents to read papers. If a subagent is interrupted, the paper is flagged for human review and the agent moves on.
5. Check your deliverables and iterate. It's a good idea to do an adversarial check.


### Repository structure

```text
.
├── papers/                    # Downloaded papers
├── tools/                     # Discovery and retrieval utilities
│   ├── OpenPapers/             # Conference paper discovery
│   ├── paperCrawler/           # Venue-specific paper crawlers
│   └── openreview_downloader/  # OpenReview CLI: uv run ordl
├── tracker/                   # Screening queues and decision logs
├── notes/                     # Per-paper thoughts (created during review)
└── research-out/              # Reports, bibliography, and compiled PDFs
```

**Start here:** [`INSTRUCTIONS.md`](INSTRUCTIONS.md) defines the review;
[`PROJECT.md`](PROJECT.md) provides your research context.

<details>
<summary>Supporting files</summary>

| File | Purpose |
| --- | --- |
| `AGENTS.md` / `CLAUDE.md` | Point to instructions here if using a harness that looks for this file. |
| [`WRITING.md`](WRITING.md) | Writing standards for the reports. |
| [`deslop_scan.py`](deslop_scan.py) | Checks writing against the guidelines. |
| [`pyproject.toml`](pyproject.toml) / [`uv.lock`](uv.lock) | Project configuration and locked dependencies. |
| `setup.py` | One-time setup; deletes itself after success. |

</details>

## The Review System 

The agent needs to strike a balance between actually reading papers to contextualise the research and being judicious in its token usage. To that end, this agent splits the paper review into three logical stages: 

1. Stage 1: The agent should pull all the titles of all papers from a given venue. It should then sequentially decide which papers might be relevant or might not be relevant. Papers deemed relevant are said to pass stage 1. 

2. Stage 2: For the papers that passed stage 1, the agent should then review the abstracts of each paper. Papers should be thoroughly examined for relevance before passing this stage. This is where you want to be specific about what passes and what doesn't pass. 

3. Stage 3: The agent reviews all the papers from all the venues that have passed stage 2. It downloads the papers, reads them, and writes a literature-overview that gives you a direction for what papers to prioritise and read yourself and what papers you can ignore/partially read. 

You can flexibly decide how to adjust these by changing how you phrase `INSTRUCTIONS.md`. It might be a good idea to include a `CLAUDE.md` or an `AGENTS.md` pointing the agents to the instruction file for harnesses that specifically look for those files. This project has been tested with [Claude Code](https://claude.com/product/claude-code), [Codex](https://openai.com/codex/) and with [Pi.dev](https://pi.dev/). The harnesses were running on Fedora Linux, interacting with a `bash` terminal.

The repo itself is a `uv` Python environment. It contains various tools to help the agent execute code to interact with the papers. The agent is able to author its own tools to work on this project too. This should considerably reduce the number of tokens needed as bulk tasks can be carried out via code wherever possible. The authored code doesn't necessarily have to be explainable, just superficially verifiable for when you come across an unexpected result or error in the literature review and need to investigate the source. `INSTRUCTIONS.md` lays this out too.

## Tracking progress

The tracker is the human-visible persistent record for the review progress. It lets the agent resume across sessions, avoids reviewing the same paper twice, and **lets you audit its decisions**. Work proceeds **one stage at a time across all venues**, rather than completing all three stages for one venue before starting the next.

Each venue has a directory under `tracker/` (optionally split by proceedings year):

| File | Purpose |
| --- | --- |
| `initial-paper-list.md` | All paper titles, with checkboxes recording title-screening progress. |
| `stage-one-list.md` | Papers that passed title screening, queued for abstract review. |
| `stage-two-list.md` | Papers that passed abstract review, queued for full-text review, with DOI links or canonical publication URLs. |
| `stage-two-rejected.md` | Abstract-stage rejections, with a 100–150-word explanation per paper. |

Full-text review notes go in `notes/[venue-name]/thoughts.md`, which you should audit when you want to understand why an agent made a particular decision. New papers could be considered for review through citations. These are checked against existing records before being added to the appropriate venue queue or `tracker/misc/misc-papers-stage-two-list.md`. Papers that subagents cannot review are flagged under `tracker/misc/[venue]/papers-needing-human-review.md` for you to read. For arXiv, `tracker/arxiv/queries.md` also records searches, dates, sources, result counts, and when and why a search theme was closed. Peer-reviewed versions take precedence over duplicate preprints.

**`research-out/venues.md` is probably the most important tracker file**, but because of its importance I made it part of the required deliverables. You should use this file to track high-level progress across various venues.

## Deliverables <a id="delv"/>

The main outputs are found in `research-out/`. This table describes what the files are for, but they've been defined comprehensively in the instruction file if you want to go through them.

| Output | What you get |
| --- | --- |
| `venues.md` | A table of venues covered, progress, and notable issues across sessions. |
| `venue-reviews/[venue-name]-review.typ` | A short synthesis per venue, combining years; maximum 4 pages each. |
| `literature-review.bib` | An annotated bibliography with a DOI for each entry, or a URL when no DOI exists. |
| `literature-overview.typ` | The main thematic synthesis, addressing your review aims and connecting findings; maximum 10 pages, excluding references. |
| `papers-worth-reading-and-why.typ` | Around 25–30 priority papers, with 100–300 words explaining each recommendation, plus up to 40 optional further reads. |
| `gap-map.typ` | A table of reported method coverage and gaps; the current template focuses on verified attack vectors and defences. |
| `papers-needing-human-review.typ` | Papers the agent could not review, grouped by venue with citations. |
| `extras/*.typ` | Optional supporting reports: up to 6 files, maximum 3 pages each, excluding references. |
| `experiments/experiment.typ` | Only if small experiments are run: a report linking to the supporting files, maximum 2 pages excluding references. |
 
The `tracker/` and `notes/` directories are also part of the handover, so you can verify the screening decisions and supporting reasoning. Typst reports are compiled to PDFs under `research-out/outputs/`, mirroring their source paths, and recompiled after edits. The instructions set the formatting and writing standards; page limits are ceilings, not targets.

## Instructions and Project Specs

`INSTRUCTIONS.md` is where you specify what the agent should actually do. This will be the de facto file that defines how this agent works, and it's *how you should drive the agent.* This repository includes a template for you to edit for your own personal use. The file talks about: 

1. General agent expectations and the working standard. 
2. Tools provided to the agent to interact with papers. Also, guidance on what tools it can author itself and how to keep the tools verifiable.
3. General aims of the research, what questions you're broadly looking to answer. A good aim could be to find future directions. 
4. Specific deliverables. As of now, the agent writes results to [`typst`](https://typst.app/) files because they compile more cleanly and quickly, and require significantly fewer tokens than LaTeX.

`PROJECT.md` is where you talk about what your technical project or research is about, and why you're researching what you're researching.

## Tools

The [`tools`](tools) directory contains Python projects for finding, downloading, and interacting with papers published at AI/ML conferences and journals. `tools/paperCrawler` and `tools/OpenPapers` together cover a wide range of venues; see their respective READMEs for the full lists. The local `tools/openreview_downloader` package is installed automatically during setup and provides the `uv run ordl` command. `WRITING.md` and `deslop_scan.py` are provided for the AI to check that its writing is not very hard to read. Some OpenReview venues require authentication; use `uv run ordl auth` to save your OpenReview credentials for `tools/openreview_downloader`, as described in Setup above.


## Subagents 

The harness should enable subagents. This is because some papers may contain harmful content as examples of what not to do, which could trigger safety protocols from LLM providers, stopping your response. If this happens in subagents, your overall research thread doesn't get broken and these papers are flagged for normal human review. 