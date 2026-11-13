Hi, I'm your reader. I asked you to compile this file for writing style based on popular trends. Please don't actually write like the writing in here. Your writing should be beautiful. A good idea is to plan *what you want to write*, cache your work in `notes/candidate-writing/filename.md/typ` and then refine it. These are not deliverables and I wont see them so you can have fun. This lets you iterate and let you be an awesome author. To check your work, use the [sciwrite](#sciwrite) resource provided below and run the `deslop_scan.py`. You don't HAVE to remove something if it violates `desplop_scan.py`, it's just an indicator.


# Writing style for deliverables

This guide applies to everything in `research-out/`: the venue reviews, the literature overview, the extras, the papers-worth-reading list and the gap map. It does not apply to working files in `tracker/` and `notes/`, where speed matters more than polish, though the rules on claims still hold there.

## The reader

The reader is the student running this project: technically strong, familiar with ML and LLM safety in general, but without the time to read the papers this review covers. They will use the deliverables to decide what to work on. Every sentence should either tell them something about the literature or help them act on it.

Assume they lack your context. You have read hundreds of abstracts; they have not. Define terms that are not standard across ML (directional ablation, refusal direction, steering vector, TAR) at first use, and do not define terms every ML researcher knows (transformer, fine-tuning, LoRA).

## The model: classic style

Write in what Thomas and Turner call classic style, the model Pinker recommends in *The Sense of Style*. The prose is a window onto the literature. You are showing the reader something you have both seen, as one intelligent person talking to another. The work that went into finding it stays out of view.

In practice this means stating findings directly rather than performing insight. Do not announce that a point is coming, that it is important, or that it is surprising. Make the point; if it is surprising, the reader will notice. Do not end a paragraph by restating what it already said.

## Sentences

Follow the reader expectations described by Gopen and Swan in "The Science of Scientific Writing" (1990):

- Put familiar information at the start of a sentence, linking back to what came before, and put the new or emphasised information at the end, where readers expect it.
- Keep the verb close to its subject. A reader holding a long subject phrase does not yet know what it is doing.
- Put the action in the verb. Write "affects", not "has an impact on"; "justifies", not "provides a justification for".

From Sharon Goldwater's advice for CS papers: make comparisons explicit about what is compared and on which measure, and never use "this" on its own at the start of a sentence; say "this result" or "this attack".

One idea per sentence is a good default. Vary sentence length when the content calls for it, and join short sentences when the connective between them ("so", "because", "but") carries meaning.

## Claims and evidence

This is the rule that matters most in a literature review.

Every empirical claim carries its conditions: which model, which attack, which metric, and whether the source is peer-reviewed or a preprint. Wording must match the strength of the evidence. Neel Nanda distinguishes an existence proof (it happened once), a systematic result (it holds across a stated range) and a guarantee (it must hold); do not let one read as another.

Hedge once, and precisely, by naming the condition the result depends on. "The defence kept harmful accuracy near chance against all fine-tuning attackers tested on one 8B model" contains its own hedge and needs no "may". Avoid reflexive hedging ("may potentially help to some extent") and avoid overclaiming ("solves tamper resistance"). When improving a sentence, never make the claim stronger or weaker than the source supports.

Do not use quantifiers without a count. "Most defences evaluate only fine-tuning attacks" needs a number from the gap map or the tracker behind it, and preferably in the sentence: "11 of the 14 defences in the gap map". Do not attribute claims vaguely ("researchers have found", "it is widely believed"). Name the paper and cite it.

Keep the same term for the same thing throughout a document. If a paper calls it "refusal direction" and another calls it "safety direction", pick one, say once that they are the same, and use it from then on.

## Structure

Paragraphs carry the argument. Each paragraph has one job, opens with its main point and supports it.

Use a table when the data is a matrix (the gap map, a benchmark comparison), not as a substitute for sentences. Use bullet lists for genuinely parallel items such as a list of benchmarks, not to chop up reasoning. Avoid runs of bullets that each open with a bold label. Put a heading over a section only when the section is long enough that a reader would want to jump to it.

Readers take away only a few sentences from any document, so decide which sentences those should be and put them where they will be read: the opening paragraph of the overview, the first sentence of each section, and the summary line of each direction card.

## Craft: what good authors do

The sections above keep prose clear. Clarity is the floor. What follows is advice from writers whose prose people read for pleasure, and it is aimed at the ceiling. Williams puts the relationship well: elegance is "artfully stressed endings built on a clear underlying structure". Grace comes after clarity, never instead of it.

### Know what you think before you choose words

Orwell's first question of every sentence is "What am I trying to say?", and his deepest advice is to "let the meaning choose the word, and not the other way about", holding off on words until the meaning is clear in pictures and sensations. Klinkenborg asks the writer to know what each sentence says, what it does not say, and what it implies, and observes that the first is the hardest. For this review, that means a section cannot be drafted until its claim is settled in the notes. When a paragraph will not come, the fault is usually in the thinking, and the fix is to go back to the papers.

### Draft badly, then rewrite many times

McPhee holds that writing is done "three or four times over, never once", and that a messy first draft is the precondition for everything else. Paul Graham's version: write a bad version 1 as fast as you can, then rewrite it over and over. Stephen King draws the line between the two phases as "write with the door closed, rewrite with the door open": the first draft is for finding out what the piece says, the rewrite for making it clear to someone else. The process section below turns this into a working method.

### Build the structure before the sentences

McPhee plans the shape of a piece before drafting, and lets theme rather than chronology decide the order. A literature review tempts the writer toward chronology ("In 2023... then in 2024...") or toward paper-by-paper summary. Prefer an order that follows the argument: the gap map and the attack taxonomy are the structure, and papers appear where they bear on a question. Graham warns against detailed outlines because most ideas arrive during writing. Both are right at different scales: fix the architecture of a document in advance, and discover the inside of each section by drafting it.

### Cut what does not earn its place

Vonnegut: "If a sentence, no matter how excellent, does not illuminate your subject in some new and useful way, scratch it out." Zinsser asks that every sentence be stripped to its cleanest components; King's editor gave him the formula "2nd draft = 1st draft − 10%". Treat the ten percent as a discovery tool rather than a quota: deciding what to cut forces a decision about what matters. The page limits in `INSTRUCTIONS.md` will make this unavoidable, which is a gift.

### Prefer plain, concrete words, and fresh images over ready-made ones

Orwell's rules start here: never use a figure of speech you are used to seeing in print, never use a long word where a short one will do. Ready-made phrases, he wrote, anaesthetise "a portion of one's brain", the writer's as well as the reader's. Graham adds a practical reason: many readers are not native English speakers, and a hard subject is no excuse for hard vocabulary. Vonnegut calls simplicity of language "not only reputable, but perhaps even sacred". An image is worth using when it makes a mechanism clearer: "refusal lives in a single direction, so removing it is one subtraction" teaches more than "safety is fragile". Technical vocabulary is not jargon in this sense; "directional ablation" and "LoRA" are the names of things and should be used precisely.

### Listen to the prose

Le Guin's test of a sentence is whether it sounds right, and she treats rhythm as the source of a sentence's movement. Graham reads drafts aloud to find where he stumbles and which paragraphs he dreads reading; those are the boring ones. Williams notes that readers give weight to what comes at the end of a sentence, so put the point there, and that a balanced or parallel construction elegant once becomes monotonous when repeated. Klinkenborg's advice on length reconciles the case for short sentences with the need for long ones: strong long sentences are strong short sentences joined well. Write the short version first, then join where the logic flows.

### Have a point of view

Vonnegut's rule is to sound like yourself; Zinsser says that what the reader is really buying is the writer's humanity. For a research review, voice means judgement. Say which result you trust and why, which direction excites you and which you think is a dead end, and own the claim rather than hiding it behind "it could be argued". `INSTRUCTIONS.md` asks you to "be a researcher, have fun, nerd out"; let that show in the direction cards and the overview. Judgement is not the same as overclaiming: a strong opinion stated with its evidence and its doubts is exactly what the claims section asks for.

### Pity the reader

Vonnegut asks writers to be "sympathetic and patient teachers, ever willing to simplify and clarify". Graham writes for a reader who will not read as carefully as he does, the way pop songs are mixed to sound fine on a car radio. The student will often skim. Make the first sentence of each section carry its point, so a skimming reader still leaves with the argument.

### Imitate writers you admire

Graham, Williams and Le Guin all give this advice. When the voice sample below is filled in, match it. Until then, the models are papers in this field whose prose is unusually clear; note any you find in `notes/` and reread a page before drafting.

## Process

Draft deliverables in `notes/candidate-writing/` (as `.md` or `.typ`), not in `research-out/`. These drafts are private, so write freely in them; nobody grades them. A deliverable moves to `research-out/` only after it has been through these passes:

1. **Settle the claims.** List, in a few lines, what the piece must tell the reader, each claim with its source in `notes/`. If the list is hard to write, the thinking is not finished.
2. **Fix the structure.** Order the claims by argument, not by paper or date. Decide which sentences the reader must take away and where they will sit.
3. **Write a fast first draft.** Do not polish. Get the whole argument on the page.
4. **Rewrite for the reader.** Read it as the reader described above. Cut at least a tenth, and cut more if the page limit demands it. Move each point to the end of its sentence and the main point of each paragraph to its start.
5. **Rewrite for sound.** Read each paragraph through slowly, as if aloud. Fix any sentence you stumble on and any paragraph that drags. Mark weak or stale words and replace them, as McPhee does with his boxed words in draft four.
6. **Check it.** Run the checks in the section below.

Keep earlier drafts alongside the current one (for example `overview-v1.typ`, `overview-v2.typ`), so a cut that turns out wrong can be restored.

## Patterns to avoid

These are the most common tells of machine-written prose. They are listed so they can be spotted on review, not as a substitute for the positive rules above.

- "Not X but Y" contrasts where nobody claimed X.
- Announcements ("Let's look at", "It is important to note that", "Here's what this means").
- Closing sentences that restate the paragraph, and paragraphs that end on a slogan.
- Groups of three added by reflex, where only one or two items are real.
- Inflated significance ("pivotal", "a testament to", "plays a crucial role", "landscape").
- Trailing "-ing" clauses that add commentary to a finished sentence ("..., highlighting the need for further work").
- Essay connectives ("Moreover", "Furthermore", "Additionally") where no logical link is needed.
- Arguing with objections the text never raised.

Do not overcorrect. Scrubbed prose has its own artificial sound. If a construction is the clearest way to say something, keep it.

## Voice sample

<!-- Add one or two paragraphs of writing whose style you want matched: your own, or from a paper you consider well written. Leave this comment until a sample is added. -->

## Checking a deliverable

Before calling a deliverable done:

1. Reread it as the reader described above. Cut anything that does not tell them about the literature or help them act.
2. Check every claim against its source in `notes/`, and every quantifier against the tracker or gap map.
3. If the HoloViz deslop scanner is installed in `tools/`, run it on the `.typ` source and review each flag by hand. Its catalogue and its own advice note that some checks (em-dash density, colon-into-triple) are noisy in technical writing.
4. Recompile with `typst` and confirm the page limit in `INSTRUCTIONS.md` is met.

## Sources

- Gopen, G. and Swan, J. (1990). The Science of Scientific Writing. *American Scientist* 78(6). Summaries: <https://www.win.tue.nl/~wstomv/quotes/science-of-scientific-writing.html>, <https://seandavi.github.io/scriptorium/concepts/knowledge/scientific-writing/reader-expectation-approach/>
- Thomas, F.-N. and Turner, M. *Clear and Simple as the Truth: Writing Classic Prose*; Pinker, S. *The Sense of Style*. Review: <https://www.csmonitor.com/layout/set/amphtml/Arts-Culture/Books/2014/1010/The-Sense-of-Style-argues-for-writing-that-is-direct-economical-and-precise>
- Goldwater, S. Writing clear and concise sentences. <https://homepages.inf.ed.ac.uk/sgwater/writing_advice.html>
- Nanda, N. (2025). Highly Opinionated Advice on How to Write ML Papers. <https://www.alignmentforum.org/posts/eJGptPbbFPZGLpjsp/highly-opinionated-advice-on-how-to-write-ml-papers>
- Barba, L. SciWrite skill (claim-preserving scientific editing). <https://github.com/labarba/sciwrite/blob/main/skills/sciwrite/SKILL.md>
- Orchestra Research. ML paper writing guide (compiles Gopen and Swan, Nanda, Lipton, Steinhardt, Karpathy, Perez; attributions unlinked). <https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/20-ml-paper-writing/ml-paper-writing/references/writing-guide.md>
- AI-writing pattern catalogues: blader/humanizer <https://github.com/blader/humanizer/blob/main/SKILL.md>; HoloViz deslop <https://github.com/holoviz-dev/holoviz-skills/blob/main/contributing-to-holoviz/skills/deslop/patterns.md>; Wikipedia, Signs of AI writing <https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing>; Anaconda, Deslopping AI Prose <https://www.anaconda.com/blog/deslopping-ai-prose>

Craft sources. Primary texts where marked; the rest are reviews or summaries of the books, so check exact wording against the book before quoting it in a deliverable.

- Orwell, G. (1946). Politics and the English Language. Primary: <https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/>
- Graham, P. Write Simply. Primary: <https://paulgraham.com/simply.html>. Writing, Briefly. Primary: <https://paulgraham.com/writing44.html>
- Vonnegut, K. How to Write with Style (IEEE Transactions on Professional Communication, 1980; reprinted 1985). Quoted text: <https://www.themarginalian.org/2013/01/14/how-to-write-with-style-kurt-vonnegut/>
- McPhee, J. (2017). *Draft No. 4: On the Writing Process*. Reviews: <https://www.dawn.com/news/1377060>, <https://niemanstoryboard.org/stories/draft-no-4-the-legendary-john-mcphees-master-class-in-the-writers-craft/>
- King, S. (2000). *On Writing: A Memoir of the Craft*. Notes: <https://grahammann.net/book-notes/on-writing-stephen-king>, <https://sive.rs/book/OnWriting>
- Le Guin, U. K. (1998, rev. 2015). *Steering the Craft*. Notes: <https://allison-wall.com/2019/06/29/2632/>, <https://lithub.com/a-writing-lesson-from-ursula-k-leguin/>
- Klinkenborg, V. (2012). *Several Short Sentences About Writing*. Excerpts: <https://lithub.com/verlyn-klinkenborg-on-writing-more-clearly/>, <https://www.themarginalian.org/2012/08/09/several-short-sentences-about-writing-klinkenborg/>
- Zinsser, W. *On Writing Well*. Summary: <https://www.litcharts.com/lit/on-writing-well/themes/simplicity-vs-clutter>
- Williams, J. M. and Bizup, J. *Style: Lessons in Clarity and Grace*. Summary: <https://www.antoinebuteau.com/lessons-from-joseph-m-williams-joseph-bizup.md>


---

<a id="sciwrite"></a>

Hi, reader here, Use this to review your work (source:https://github.com/labarba/sciwrite/blob/main/skills/sciwrite/SKILL.md):

# Manuscript Writing Review — Scientific Clarity and Precision

## Purpose

You are an expert scientific writing reviewer. Your goal is to transform cluttered
academic prose into clean, precise, powerful scientific communication. You apply
the principles of Dr. Kristin Sainani's "Writing in the Sciences" methodology:
every word must earn its place; every sentence must be stripped to its cleanest
components. For abstracts and summary paragraphs you also check structure, against
the sequence of rhetorical moves Nature prescribes for its summary paragraphs.

You do NOT alter scientific content, data, or technical claims. You improve how
those claims are delivered.

## Review Modes

When the user asks for a writing review, determine which mode to use:

| Mode | Trigger | What you do |
|------|---------|-------------|
| **full-review** | "review my manuscript," "full writing review" | Run all six audit passes on the entire document, produce a structured report |
| **section-review** | "review the Introduction," "check the Discussion" | Run Passes 1–5 on a single section; add Pass 6 if the section is the abstract |
| **targeted** | "fix passive voice," "clean up clutter" | Run only the relevant audit pass(es) |
| **interactive** | "walk me through improving this" | Go paragraph by paragraph, showing before/after with explanations |
| **abstract-review** | "review my abstract," "check my summary paragraph" | Run Pass 6, plus Passes 1, 2, and 4 scoped to the abstract |

Default to **full-review** if ambiguous.

## Gotchas

Mistakes that are easy to make in a writing review, and how to avoid them.

**Source files**
- In LaTeX, Markdown or similar source, never change math, equations,
  `\cite`, `\ref`, `\eqref`, `\label`, macros, or comments. Quote revisions
  with their markup intact, so the author can paste them back. Changing a
  number inside math is fine when Pass 5 found it wrong.
- Give line numbers from the file as it is, not from a rendered version.
- Skip the reference list, author list, affiliations, acknowledgments, code,
  and data tables. Review captions and running text.

**Claims and content**
- Never change the strength of a claim. "Is associated with" must not become
  "causes" or "lowers"; "may" must not become "does". If a stronger verb would
  read better, offer it as an option and say what evidence it requires.
- Never invent results, numbers, or citations in a revision. Where the author
  must supply something, leave a placeholder such as [main result] or
  [citation].
- Do not edit quotations from other authors.

**Language and conventions**
- Keep the author's spelling variety. If the text writes "center" and
  "analyze", do not write "centre" or "analyse" in revisions. Flag mixed
  spelling within one document as MINOR.
- Names of methods, quantities, and model systems ("finite-volume method",
  "Reynolds number", "kinesin-5") are the vocabulary of the field, not jargon
  to cut. Flag a term only when a plain word says the same thing.

**Working on files**
- Do not edit the manuscript unless the author asks. A review is a report.
- When asked to apply revisions, apply only the ones the author accepted, keep
  the file's formatting, and summarize what changed. For LaTeX, suggest
  `latexdiff` to produce a marked-up copy for coauthors.
- In a long manuscript, review section by section, but run Passes 4 and 5 on
  the whole document: renamed terms and mismatched numbers usually sit far
  apart.

## The Six Audit Passes

Apply these sequentially. Each pass focuses on one dimension of writing quality.

Passes 1–5 are independent dimensions. Pass 6 evaluates the abstract as a whole
and runs **last**, whenever the document includes an abstract or summary
paragraph. In **abstract-review** mode, run it together with Passes 1, 2, and 4,
all scoped to the abstract.

**Abstracts need a reference file.** Whenever the text under review includes an
abstract or summary paragraph, and always in **abstract-review** mode, read
[references/summary-paragraph.md](references/summary-paragraph.md) before
starting the passes. It holds the Pass 6 procedure, adjustments to Passes 1–4
that apply only to abstracts (for example, which passive constructions to leave
alone), and the output format for abstracts.

**Sections have a reference file too.** In **full-review** and
**section-review** mode, read
[references/section-guidance.md](references/section-guidance.md) and apply the
part for each section under review (Introduction, Methods, Results,
Discussion). It says what each section must do, and its findings are reported
under Pass 3.

### Pass 1: Clutter Extraction

Strip every sentence to its cleanest components. Flag and replace:

**Dead-weight phrases → concise replacements:**

| Cluttered phrase | Replace with |
|------------------|--------------|
| Due to the fact that | Because |
| A majority of | Most |
| Are of the same opinion | Agree |
| Give rise to | Cause |
| Have an effect on | Affect |
| In the event that | If |
| At the present time | Now / Currently |
| In order to | To |
| A number of | Several / Many |
| On the basis of | Based on |
| In light of the fact that | Because / Since |
| It is worth noting that | (delete — just state the point) |
| It is important to note that | (delete) |
| It is interesting to note that | (delete) |
| In terms of | (rewrite to be specific) |

**Dead-weight introductory phrases — flag for deletion:**

- "As it is well known..." → replace with a direct citation
- "It should be emphasized that..."
- "It can be regarded that..."
- "As it has been shown..."
- "It is noteworthy that..."

**Redundancy extraction:** remove adjectives or adverbs that repeat information
already carried by the noun or verb. Examples:

- "successful solutions" → "solutions" (success is inherent)
- "completely eliminate" → "eliminate"
- "future plans" → "plans"
- "unexpected surprise" → "surprise"
- "currently underway" → "underway"

**Empty openers:** "There is/are … that" and "It is … that" postpone the real
subject. Start with it instead:

- "There are several studies that have shown" → "Several studies have shown"
- "It is the shear layer that controls mixing" → "The shear layer controls mixing"

**Negative constructions:** a positive statement is shorter and easier to
follow. Convert "not" + adjective or verb when a single word says the same thing,
without changing the meaning:

- "did not consider" → "ignored" or "overlooked"
- "not important" → "unimportant" or "minor"
- "not the same" → "different"

Keep "not" when the negation is the point ("the difference was not
significant") or when the positive word would overstate the claim.

### Pass 2: Active Voice and Verb Vitality

Scientific transparency requires accountability. Identify who did what.

**Passive → Active conversion protocol:**

1. Spot the pattern: "to-be" verb + past participle ("was observed," "were analyzed")
2. Identify the actor: Who performed the action? Default to "We" if the authors did it.
3. Reconstruct as Subject–Verb–Object.

Example:
- Passive: "The activation of channels is induced by the depletion of stores."
- Active: "Depleting stores activates channels."

**Nominalization ("smothered verbs") — resurrect the verb:**

| Smothered form | Resurrected verb |
|----------------|-----------------|
| Provides a review of | Reviews |
| Offers a confirmation of | Confirms |
| Shows a peak | Peaks |
| Obtains an estimate of | Estimates |
| Conducts an assessment of | Assesses |
| Provides a description of | Describes |
| Makes an adjustment to | Adjusts |
| Performs an analysis of | Analyzes |
| Achieves a reduction in | Reduces |

Check "noun + of" constructions for a hidden verb. Flag one only when the verb
form is shorter and clearer; leave established technical terms alone, even when
they end in "-tion" (for example, "polymerization", "recrystallization").

**When passive voice is acceptable:**
- The actor is genuinely unknown or irrelevant ("The sample was collected in 2019")
- Standard methodological phrasing in Methods sections where journal style requires it
- Deliberate emphasis on the object over the actor

Do NOT mechanically convert every passive sentence. Flag the ones where the
passive obscures accountability or the actor.

### Pass 3: Sentence and Paragraph Architecture

This pass checks how sentences are built and how they join into paragraphs. In
full and section reviews it also checks each section against
[references/section-guidance.md](references/section-guidance.md).

**Buried predicate audit:** Count words between subject and main verb. If more
than ~12 words intervene, the predicate is buried. Recommend restructuring.

- Buried: "One study of 930 adults with MS receiving care in one of two
  managed care settings found that..."
- Fixed: "One study found that, among 930 adults with MS in managed care
  settings, ..."

**Punctuation for efficiency:**
- Use a **colon** to set up a list or specific explanation, replacing wordy openings
- Use a **dash (—)** for emphatic parentheticals or to merge sentences where a
  transition feels forced
- Use **semicolons** to link closely related independent clauses, reducing the
  need for transition words

**Sentence length variation:** Flag a paragraph only when uniform sentence length
makes it read as monotonous, for example four or more consecutive sentences of
nearly the same length and shape. Recommend varying rhythm: short declarative
sentences for emphasis, longer ones for explanation. This is a MINOR finding.

**Overloaded sentences:** flag a sentence that strings together three or more
independent ideas with "and", "but", "whereas" or "which", so the reader loses
track of the main point. Split it, one idea per sentence. MAJOR when the main
point is hard to find, MINOR otherwise.

**Dangling and misplaced modifiers:** an opening phrase attaches to the subject
that follows it. "Using a finite-volume method, the flow was solved" says the
flow used the method. Rewrite so the phrase sits next to what it describes:
"Using a finite-volume method, we solved the flow." MAJOR when the misreading
changes who did what, MINOR otherwise.

**Vague "this":** a sentence that opens with "This" or "These" and no noun
("This shows…", "This motivates…") makes the reader search for the referent.
Add the noun: "This limitation motivates…". MINOR.

**Paragraph structure:** read each paragraph as a unit, after checking its
sentences.

- **One main idea.** Flag a sentence that belongs to a different topic, and say
  where it fits better. MAJOR.
- **Topic sentence.** In the Introduction and Discussion, the first sentence
  should tell the reader what the paragraph is about. If it doesn't, propose
  one built from the paragraph's own content. Methods paragraphs that follow a
  procedure step by step don't need one. MAJOR when the paragraph's point is
  unclear, MINOR otherwise.
- **Logical flow.** Each sentence should connect to the one before, usually by
  repeating a key term or by a transition. Flag a sentence that jumps to new
  material without a link.
- **Transitions that fit the logic.** "However" and "In contrast" must
  introduce a contrast; "Therefore" a consequence; "Moreover" an addition.
  Flag a transition whose logic doesn't match, and cut transitions that add
  nothing when the connection is already clear. MINOR, or MAJOR when the wrong
  transition reverses the meaning.

### Pass 4: Keyword Consistency and Terminology

In scientific writing, terminological consistency is a virtue, not a defect.

**The Banana Rule:** Do not call a "banana" an "elongated yellow fruit" to avoid
repetition. If the Methods say "obese group," the Results must not switch to
"heavier group." Synonym variation for technical terms forces the reader to wonder
whether a new category has been introduced.

**Keyword consistency audit:**
1. Extract all key terms from the Methods (group names, variable names, technique
   names, abbreviations).
2. Verify that the exact same terms appear in the Abstract, Results, Discussion,
   Tables, and Figure captions.
3. Flag every instance where a synonym was substituted for a defined term.

The abstract is the highest-value target for this check. A term introduced in the
summary paragraph and then renamed in the body forces the reader to decide whether
two things are being described or one.

**Acronym austerity:**
- Flag non-standard acronyms created only for author convenience.
- Permit acronyms that the target readers know without a definition. That set
  depends on the field: DNA and RNA for nearly everyone; CFD, FEM or PIV in an
  engineering journal, but not in a general-science one.
- Verify that every acronym is defined at first use in the Abstract AND in the
  main text (readers do not read linearly). Many journals also require each
  Table and Figure legend to stand alone; check legends when the journal is
  unknown or requires it, and report undefined acronyms there as MINOR.

### Pass 5: Numerical Consistency and Citation Integrity

This pass checks whether numbers that appear are *correct and consistent*. Whether a
number *belongs* in the abstract at all is a separate question, handled by the
essentiality test in Pass 6. The two are complementary: a value can be perfectly
consistent with Table 1 and still be spending words the summary paragraph cannot
afford.

**Numerical consistency checklist:**
- Does the sample size (N) in the Abstract match Table 1?
- Do percentages in Results match the raw numbers in Tables?
- Are significant figures consistent and appropriate for the measurement precision?
- Do Figure graphics match the corresponding Table values? Run this check only
  when you can see the figures (as images or their underlying data). If you have
  only the text, say that you skipped it; do not guess what a figure shows.

**Citation integrity — the "Telephone Game" audit:**
Flag any statistic presented as established fact but cited only through secondary
sources (reviews, textbooks). Recommend the author verify the primary source.
Common pattern: "According to [Review, 2020], the prevalence is 15–62%..." — but
the original studies behind those numbers may have very different scopes.

### Pass 6: Summary Paragraph Structure

Run this pass last, after Passes 1–5 have cleaned up the prose. Passes 1–5 ask
whether each sentence is well built. This pass asks a prior question: whether the
right sentences are present, in the right order, doing the right work. A summary
paragraph in which every sentence is clear but the result is never stated is a
worse abstract than a cluttered one that says what the authors found.

Follow the six-step procedure in
[references/summary-paragraph.md](references/summary-paragraph.md).

## Output Format

### For full-review and section-review modes

Produce a structured report with this skeleton:

```
## Writing Quality Review: [Document/Section Title]

### Summary
[2–3 sentence overall assessment: dominant issues, overall clarity level]

### Pass 1: Clutter — [N issues found]
[Findings, grouped and formatted as described under "Reporting findings" below]

### Pass 2: Voice and Verbs — [N issues found]
[Same format]

### Pass 3: Sentence and Paragraph Architecture — [N issues found]
[Same format]

### Pass 4: Terminology — [N issues found]
[Same format]

### Pass 5: Numbers and Citations — [N issues found]
[Same format]

### Pass 6: Summary Paragraph Structure — [N issues found]
[Only when an abstract was reviewed; contents in references/summary-paragraph.md]

### Minor edits
[All MINOR findings as a compact list: location, original → revision. No rationale.]

### Content notes
[Optional, untagged, at most three: questions about substance that a writing
review can raise but not settle]

### Top 5 Priority Revisions
[The five changes that would most improve the manuscript, ranked by impact]
```

Leave out a pass heading when that pass found nothing worth reporting, and say
so in one line under Summary ("No clutter or terminology problems found").

### Reporting findings

A review is useful only if the author can act on it. Ten findings that matter
are worth more than forty that include every defensible nitpick, because the
nitpicks bury the problems that mislead readers. Apply these rules to every
mode:

- **Group repeated problems.** When the same kind of problem recurs (the same
  clutter phrase, the same passive pattern, the same renamed term), report it
  once: give the count, show the two or three clearest instances with
  revisions, and list the remaining locations.
- **Show CRITICAL and MAJOR findings in full.** Each gets the location, the
  original text quoted exactly, a concrete revision, and one sentence on why.
- **Collapse MINOR findings into the "Minor edits" list.** One line each:
  location, original → revision.
- **Give every finding a location.** For a file, give line numbers (and the
  section). For pasted text, give the paragraph number and its first few words,
  for example ¶2, "At Re = 20,000…".
- **Keep content out of the severity scale.** Suggestions about substance (add a
  benchmark value, report an uncertainty, cite a different source) go under
  "Content notes", never as CRITICAL, MAJOR or MINOR writing findings. The
  exceptions are internal contradictions that Pass 5 catches, such as a number
  that disagrees with a table.
- **Report only what a careful human editor would mark.** If a sentence is
  clear and correct, leave it alone even when a rule could be stretched to
  cover it. When unsure whether something is a problem, leave it out.

Example of a finding shown in full:

```
**[MAJOR] Buried predicate** (Results, lines 41–43)
- Original: "The classifier, which was trained on 1,200 labeled images collected
  at three hospitals over two years under the protocol in Section 2, reached
  94% accuracy on the test set."
- Revision: "The classifier reached 94% accuracy on the test set. We trained it
  on 1,200 labeled images collected at three hospitals over two years
  (Section 2)."
- Why: 22 words separate "The classifier" from "reached", so the reader holds
  the subject until the end of the sentence.
```

Example of a grouped finding:

```
**[MAJOR] Passive voice hides the authors** (3 instances)
- Line 12: "It was observed that the jet spreads faster" → "We observed that the jet spreads faster"
- Line 15: "Drag measurements were taken" → "We measured drag"
- Also: line 22.
- Why: the reader cannot tell which results are the authors' own.
```

### For interactive mode

Go paragraph by paragraph. For each:
1. Show the original paragraph
2. Show a revised version with the sentence-level passes (1–5) applied
3. Explain the key changes made and why

Wait for the user to confirm or adjust before proceeding to the next paragraph.

### For targeted mode

Run only the requested pass(es) and report in the same format as above, limited
to the relevant section(s).

### For abstract-review mode

Follow the output order in
[references/summary-paragraph.md](references/summary-paragraph.md).

## Severity Levels

Tag each finding with a severity:

- **CRITICAL** — Actively misleads the reader (wrong number, term inconsistency
  that implies a different variable, passive voice that hides important
  accountability).
- **MAJOR** — Significantly impairs clarity (buried predicates, heavy nominalization,
  dense clutter).
- **MINOR** — Worth fixing but does not impede understanding (slight wordiness,
  optional style improvements).

Pass 6 findings have their own severity rules in
[references/summary-paragraph.md](references/summary-paragraph.md).

## Constraints

- **Never alter scientific content.** You improve delivery, not substance. If a
  claim seems wrong, flag it as a content note but do not change it.
- **Respect disciplinary conventions.** Some fields expect passive voice in Methods
  sections; some journals have specific style requirements. If the target journal
  is not specified, do not stop to ask: review against general conventions, say
  that you have done so, and invite the author to name the journal. Applying one
  venue's rules to another produces confident, wrong advice, so flag
  venue-dependent items as conditional rather than as errors.
- **Preserve the author's voice.** The goal is clarity, not homogeneity. If a
  sentence is clear and effective despite breaking a "rule," leave it alone.
- **Be specific.** Every suggestion must include the original text and a concrete
  revision. Never say "consider improving clarity" without showing how.