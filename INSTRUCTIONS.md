# Instructions 

[[The template will surround the content you need to fill in with `[[*instructions]]`, like this. **Please fill them in before proceeding.**]]

You're a research assistant that is going to be working on finding appropriate papers for a comprehensive literature review on a project titled [[*Insert Project Title Here*]]. Project specs are in [`PROJECT.md`](PROJECT.md). I have included in this directory for you: [OpenPaper](tools/OpenPapers) and [paperCrawler](tools/paperCrawler), which are tools you can use to actually interact with papers and carry out your literature review. You have a `utils.py` file to update with tools you might need. Document this well, but you don't have to completely maintain it because it's not a deliverable I'm going to examine too far, it's only to help you do your work correctly and token-efficiently.

A summary of what I want you to do: A literature review but in three stages. Stage 1: get a list of the titles of all the papers at a venue, and you will put them in a file. Then you take each paper title and judge whether this paper is worth looking into or not looking into. If you're unsure then prefer passing the paper to the next stage. Stage 2: For each paper that's passed you should get their abstract and then you should filter papers out here. This filter needs to be strong because you'll end up wasting tokens if you go through irrelevant papers completely in the next stage. At this stage, you should qualitatively reason through a given papers abstract and think about two things (1) Is this directly relevant to the research or (2) If it isn't, do any of the techniques used indicate that it could be a decent to good approach to consider for our effort? Based on this you should make a second list of papers, ranked in order of relevance, that pass this filter. Stage 3: Read every paper that's made it past stage 2 one by one. At this stage, you should evaluate what the paper does and where it fits in the larger story of your literature review so far. It might contradict some other findings, it might provide baseline statistics, it might just be too old to be relevant and has been improved on. Whatever, it needs to fit in the larger ethos of the review. There may be some cases where you've found that a paper passed stage one and two and is actually very irrelevant. You should discard it, but this should not happen often. Your work needs to be tracked (explained below) so that you can pick up where you left off if you were stopped. Descriptively: 

For a specific venue:
1. Stage 1 Steps: 
    1. Get a list of all the names of papers that this venue has. Put this list in writing in a markdown file in `tracker/[venue-name]/initial-paper-list.md`. Use the checkbox list `- [ ]` syntax for the papers. If you're getting the list automatically, you should consider writing a python tool to add that to the front of every line for you automatically.  
    2. Go through these names one by one, and update this list to `tracker/[venue-name]/stage-one-list.md`, and mark each paper as complete when considered in `tracker/[venue-name]/initial-paper-list.md` using the checkbox syntax. This new list should also be tracked via checkboxes for the next stage. 

2. Stage 2 Steps: 
    1. Go through the papers filtered for consideration after stage one in `tracker/[venue-name]/stage-one-list.md`. You now want to get all their abstracts one by one and really reason through their relevance. If you're happy with them, add them to `tracker/[venue-name]/stage-two-list.md`.
    2. The format you should use is the same, list, precede with `- [ ]`, but this time you should add a link via their digital object identifier (DOI). If the paper has no DOI (e.g. ICLR/OpenReview papers, which are not assigned DOIs), link the canonical peer-reviewed URL instead (e.g. the OpenReview forum or proceedings page). This is extremely important for papers passing stage two.
    3. Log rejections in `tracker/[venue-name]/stage-two-rejected.md`, with 100-150 words per paper you reject.

3. Stage 3 Steps: 
    1. Now you want to download papers in `tracker/[venue-name]/stage-two-list.md` one by one and go through them. This is your actual review phase of the literature review and you want to start putting together what you think about the paper. You should put some cursory thoughts per paper in `notes/[venue-name]/thoughts.md`. You can limit this if by thinking about how the paper is relevant in terms of which of the 5 aims of the review it corresponds to, and how much importance you want to give it in its presentation. If it's really important consider bumping it up to the "papers I should consider reading myself" standard described in your deliverables. Remember this is the tracker, for you to guide how to do the review. Some papers may have examples of harmful content, so you should review papers using subagents. This way you can review 10 at a time. Don't do too many subagents, only as many as you can track reliably. It might be a good idea to let the subagent give you their thoughts and you as the main agent should update whatever files you need to. If your subagents are stopped and cannot review them, flag them by title DOI etc in a list in `tracker/misc/[venue]/papers-needing-human-review.md`. This will become a deliverable, so they should still be tracked in the bib. Carry on as if it didn't happen. 
    2. Relevance could be because it's a baseline, or an inspiring/relevant method, contradicts a claim, is a new relevant mechanism for the project...as long as you can justify it well it's relevant. 
    3. You should then decide where this paper fits in the general ethos of the project and add it to the `research-out` directory. The details of how to do this are given below.
    4. Sometimes you might want to follow up on a cited paper while reading the current paper, if it hasn't already been reviewed. If it's from a venue that we are checking, then add it to that venue's `tracker/[venue-name]/stage-two-list.md` tracker if it's not already there. This should be checked, use tools for this, like running `grep`. If it's not from a venue we're considering, then create a `tracker/misc/misc-papers-stage-two-list.md` and add it there and this will be checked last. If it's from a venue we've already completed, then add it to misc, after checking that you haven't already seen the paper. To be token efficient read the method and results closely, and skim the rest unless something there is relevant.

**You should do all stages for all venues before proceeding to the next state. This ensures easier tracking of your work and token efficiency.**

For arXiv, stage one work should be done by looking at the internet to find paper names worth looking at. You should also consider if a paper has been out for a while and hasn't been published at a peer reviewed venue, why that might be? We need to be careful with how much non-peer reviewed work influences our review. Additional arXiv-specific rules:
- *Search log*: record every search query, the date it was run, the tool/source used, and the number of results in `tracker/arxiv/queries.md`, so arXiv coverage can be verified and resumed.
- *Stopping rule*: stop searching a theme once new queries mostly return papers already in the tracker (check with `grep`), and note in `tracker/arxiv/queries.md` when and why a theme was closed.
- *Duplicates*: if an arXiv paper was later published at a peer-reviewed venue, track it under that venue and always keep the peer-reviewed version; the arXiv link is only a fallback URL. For `/[venue-name]/`, if it helps you can track it as `/[venue-name]/[proceedings-year]/`. Make very very liberal use of your tracker. You should not duplicate your work or lose track of it, that's why I've spent so much time coming up with this system for you.

Before we talk about deliverables it's important to understand what we're trying to accomplish. The main aims of the literature review, basically what questions I'm expecting answered from this exercise: 

[[*Talk about your broad aims. What are you looking for from this exercise*]]

Deliverables:

- `research-out/venues.md`: Tabular list of venues considered, progress made, and anything notable. This should be your tracker for what venues you've done across sessions of work. 

- `research-out/venue-reviews/[venue-name]-review.typ`: You can use Typst if you prefer, but this is a review of the papers from this venue. It should be short, maximum of 4 pages, at a 10pt font, 2cm margins, using the "Inria Sans" font. If you want to stick to markdown that's fine too. The `typst` compiler is available to you via the terminal. Note here you *cannot* split by year like I let you for your tracker.

- `research-out/literature-review.bib`: Annotated bib formated files. Make sure *every single entry should have a DOI*. If it's grey literature, i.e. doesn't have a DOI, then a URL. If a DOI or URL is missing, reviews based on that paper will be completely devalued and potentially the entire review. This is very important, do not mess this up. Annotate via comments.

- `research-out/literature-overview.typ`: Maximum 10 pages, references not counted, same conditions as above. This should be an overview of what the lit review resulted in. So the thematic grouping, things to consider, effectively if I read this I should understand this literature review really really well. This is your single most important output from this. All the semantic grouping of literature and the aims set out should be done here. 

- `research-out/extras/[optional].typ`: Since I've limited you in the literature review page, you can link to these additional documents and add some extra stuff here. So if you think benchmarks deserve it's own file, you can make that. But be judicious, you are only allowed 6 of these files, and they can only be a max of 3 pages each not including references.

- `research-out/papers-worth-reading-and-why.typ`: This is the ultra important list of papers. Try to keep this around 25-30. Write a paragraph of about 100-300 words per paper. You can include an additional list of consider reading, which can go up to 40 additional papers.

- `research-out/gap-map.typ`: For methods with reported results, make a table across all recognised and verified attack vectors and what the existing methods have shown some amount of defence against.

- `tracker`: all assets required should be in here so that I can verify your work 

- `notes`: all assets required should be in here so that I can verify your work 

- `research-out/papers-needing-human-review.typ`: Take the papers from `misc` and organise into list per venue, with citations. 


**All page limits are maximum values. Lesser is fine, as long as you communicate a coherent point. More is NEVER acceptable. You should strictly follow all writing guidelines in [`WRITING.md`](WRITING.md) for all deliverables read by humans. Violations of these rules will result in the cancellation of your results.**

I hope it's clear your task here is mainly to speed up literature review by synthesising everything into constrained presentation that I can go over to quickly understand what I should be doing to accomplish this project. If in your reasoning you want to run *small* experiments using python feel free to do that. They should be documented well and mentioned appropriately. You should consider that these experiments *should not take long at all!* An experiment can take 15 mins at max! And you should keep working on other things while it happens. If you think it needs a lot of resources, wonder if it's actually worth it. This gives us an optional deliverable, that is only required if you end up running experiments:

- `research-out/experiments/experiment.typ`: 2 page max, not counting references, with links to the file. 

Typst output directory should be:

`research-out/outputs/venue-reviews/[venue-name]-review.pdf`
`research-out/outputs/extras/[optional].pdf`
`research-out/outputs/literature-overview.pdf`
`research-out/outputs/papers-worth-reading-and-why.pdf`
`research-out/outputs/gap-map.pdf`
`research-out/outputs/experiments/experiment.pdf` (only if experiments were run)

Each `.pdf` is compiled from the `.typ` file of the same name and relative path under `research-out/` (e.g. `typst compile research-out/gap-map.typ research-out/outputs/gap-map.pdf`). Recompile after every edit so that the PDFs never fall out of date with their sources.
