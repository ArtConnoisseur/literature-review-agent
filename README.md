# Literature Review Agent

This is a repository of instructions for a systematic literature review process using Coding AI Agent Harnesses to sift through 1000s of papers and find the most relevant ones for you to review. **This is only meant to speed-up literature reviews, not supplant the actual literature review phase.**

> **Tl;dr.** You put the instructions of what you want to review and what you expect from the agent in `INSTRUCTIONS.md`. The file contains a template breaking up the research into three distinct stages. You should make a `PROJECT.md` with specifications of what the project is actually trying to do for context. Then tell your agent to read the files and go for it. For more details on how this works, read ahead. Your harness should enable subagents.

## The Review System 

The agent needs to strike a balance between actually reading papers to contextualise the research, but also be judicious in it's token usage. To that end, this agent splits the paper review into three logical stages: 

1. Stage 1: The agent should pull all the titles of all papers from a given venue. It should then sequentially decide which papers might be relevant or might not be relevant. Papers deemed relevant are said to pass stage 1. 

2. Stage 2: For the papers that passed stage 1, the agent should then review the abstracts of each paper. Papers should be thoroughly examined for relevance before passing this stage. This is where you want to be specific about what passes and what doesn't pass. 

3. Stage 3: The agent reviews all the papers from all the venues, that have passed stage 2. It downloads the papers, reads them, and writes a literature-overview that gives you a direction for what papers to prioritise and read yourself and what papers you can ignore/partially read. 

You can flexibly decide how to adjust these by changing how you phrase `INSTRUCTIONS.md`. It might be a good idea to include a `CLAUDE.md` or an `AGENTS.md` pointing the agents to the instruction file for harnesses that specifically look for those files. This project has been tested with [Claude Code](https://claude.com/product/claude-code), [Codex](https://openai.com/codex/) and with [Pi.dev](https://pi.dev/).

The repo itself is a `uv` python environment, it contains various tools to help the agent execute code to interact with the papers. The agent is able to author its own tools to work on this project too. This should considerably reduce the amount of tokens needed as bulk tasks can be carried out via code wherever possible. The authored code doesn't necessarily have to be explainable, just superficially verifiable for when you come across and unexpected result or error in the literature review and need to investigate the source. `INSTRUCTIONS.md` lays this out too.

## Instructions and Project Specs

`INSTRUCTIONS.md` is where you specify what the agent should actually do. This will be the de-facto file that defines how this agent works, and it's *how you should drive the agent.* This repository includes a template for you to edit for your own personal use. The file talks about: 

1. General agent expectations and the working standard. 
2. Tools provided to the agent to interact with papers. Also guidance on what tools it can author itself and how to keep the tools verifiable.
3. General aims of the research, what questions you're broadly looking to answer. A good aim could be to find future directions. 
4. Specific deliverables. As of now, the agent writes results to [`typst`](https://typst.app/) files because they compile cleaner, faster, and require significantly less tokens than LaTeX.

`PROJECT.md` is where you talk about what your technical project or research is about, and why you're researching what you're researching.

## Additional Files

`WRITING.md` and `deslop_scan.py` are provided for the AI to check that it's writing is not very hard to read. The tools used may need authentication. Specifically `/tools/openreview-downloader` needs you to authenticate with your open review account. 

```sh
ordl auth
```

Execute that command and follow the instructions there. 

## Subagents 

The harness should enable subagents. This is because some papers may contain harmful content as examples of what not to do, which could trigger safety protocols from LLM providers, stopping your response. If this happens in subagents, your overall research thread doesn't get broken and these papers are flagged for normal human review. 