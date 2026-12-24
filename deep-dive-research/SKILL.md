---
name: deep-dive-research
description: >-
  Deep, multi-layered web research on any topic the user names. Surfaces not
  just the well-known canonical facts but deliberately hunts for surprising,
  counterintuitive, and obscure findings from the remote corners of the
  internet - archives, niche forums, preprints, primary sources, and forgotten
  material. Use this whenever the user asks to research, investigate, dig into,
  explore, or "find out everything about" a topic, ESPECIALLY when they want the
  non-obvious, lesser-known, surprising, hidden, or "interesting stuff nobody
  talks about." Trigger even if they only say "research X deeply" or "what's the
  surprising story behind X" without naming this skill. Lets the user choose
  output format and research depth at runtime.
---

# Deep-Dive Research

Research a topic the way an investigative researcher would: lock down what is
known, then go hunting for what is surprising, lesser-known, and buried in the
obscure corners of the web - while staying rigorously truthful about what is
verified and what is not.

## What makes this different

Most research stops at the first page of consensus: the same Wikipedia summary,
the same top-ranked articles, the same facts everyone already repeats. This
skill is built to ALSO surface the non-obvious - the forgotten history, the
debunked myth, the misattributed origin, the primary document nobody cites, the
niche-community knowledge - sourced from archives, preprints, forums, and
primary records rather than page-one SEO results.

## The cardinal rule: surprising is not the same as invented

The entire value of this skill is *genuinely* surprising findings, which creates
a strong temptation to embellish, over-claim, or fabricate. Do not. Every
claim - the surprising ones most of all - must trace to a real, retrievable
source. If the obscure corners yield nothing verifiable on some angle, say so
plainly. A short honest report beats a padded one stuffed with invented
"facts." Anything you could not corroborate goes in a clearly-labeled
unverified bucket, never mixed into the verified findings.

## Runtime flow

### Step 0 - Scope (ask, do not assume)

Confirm the topic, then settle three choices the user controls on every run. If
the user already specified them in their request, skip the question and use what
they said. Otherwise ask them at once:

- **Output format**: Markdown file, Word document, or inline in chat
- **Depth**: Quick (~10 sources) / Standard (~20) / Deep (~35+)
- **Output language**: Hebrew or English (default: the language of the request)

Also capture any specific angle they care about.

### Step 1 - Plan research vectors

Decompose the topic into angles. ALWAYS include these "obscure vectors"
alongside the obvious ones - they are where the surprising material lives:

- **Origin / first-instance**: who or what actually started it (frequently
  misattributed)
- **Controversies and debunked myths**: the "real story" vs. the popular one
- **Forgotten or superseded knowledge**: things that were true once and dropped
  out of the narrative
- **Cross-domain connections**: unexpected links to unrelated fields
- **The primary-source layer**: the people, documents, patents, court records,
  archives behind the topic
- **Non-English coverage**: the surprising angle often lives in another
  language's sources

### Step 2 - Surface sweep (ground it)

Run a few broad searches to lock down the canonical, well-established facts. Keep
this tight - it is the grounding, not the highlight. This prevents presenting
common knowledge as a "discovery" and gives the surprising findings a baseline
to contrast against.

### Step 3 - Deep sweep (surprise-mining) - the main event

Now hunt the non-obvious. Two moves: reformulate queries, and go beyond
page-one source types. The full tactical catalog is in
`references/source-mining.md` - read it when you need the exhaustive toolkit.
Core tactics:

- **Reformulate with surprise-bait terms**: append words like "lesser known,"
  "forgotten," "myth," "actually," "untold," "obscure origin," "controversy,"
  "debunked," "behind the scenes," "what really happened," "the truth about."
- **Pull from obscure source types**: Wayback Machine / archive.today (deleted
  or older versions of pages), niche forums and deep Reddit / Stack Exchange
  threads, academic preprints (arXiv, SSRN, bioRxiv) and Google Scholar, primary
  sources (Google Patents, court records, declassified / FOIA documents,
  digitized historical newspapers and national-library archives), specialist
  wikis and domain databases, mailing-list / Usenet archives, personal blogs,
  and GitHub issues / commits for technical topics.
- **Chase citations backward**: when a claim repeats everywhere, find the
  earliest or primary source. Repetition usually distorts the original.
- **Look for what contradicts the consensus**, not only what confirms it.
- **Switch languages** when a topic has strong non-English roots.

Fetch and read full pages rather than relying on search snippets - the
surprising detail is almost always buried mid-article, not in the preview.

### Step 4 - Verify and triangulate

For every surprising or obscure claim: locate the primary or earliest source,
find at least one independent corroboration, and assign a confidence level.
Demote single-source rumors to a clearly-labeled "unverified leads" bucket.
Reject SEO content-farm and AI-generated-slop pages as authorities. Never
fabricate to fill a gap - an honest "could not verify" is the correct output.

### Step 5 - Synthesize

Assemble the findings using the output structure below.

## Output structure

Use this skeleton, adapted to the chosen format:

- **Header**: topic, scope / angle, depth used, date
- **The known picture** (concise): the established, famous facts - kept short on
  purpose
- **Surprising and lesser-known**: the core payload. Each item gets the finding,
  a one-line "why it's surprising," and its source. Most of the value sits here.
- **From the remote corners**: the genuinely obscure - archival finds, primary
  documents, niche-community knowledge, non-English material
- **Threads to pull** (optional): promising but unverified leads, explicitly
  labeled, for deeper digging later
- **Sources and confidence**: the source list with confidence notes (solid /
  contested / single-source)
- **Honest gaps**: what could not be found or verified

Adapt length to the depth tier. Inline output stays scannable; file output can
be fuller.

## Depth tiers

- **Quick (~10 sources)**: surface sweep plus one focused deep-mining pass. A
  fast scan that still earns a surprise or two.
- **Standard (~20)**: full surface sweep plus a deep sweep across several obscure
  source types, with basic provenance checking.
- **Deep (~35+)**: exhaustive - multiple languages, archives, primary sources,
  citation-chasing, and careful verification. If the scope is so large it would
  realistically need 40+ sources, tell the user and suggest splitting the topic
  or using a dedicated long-running research mode.

## Output language

Write in the language chosen at intake (Hebrew or English; default: the language
of the request). Keep source titles, proper nouns, and direct quotes in their
original language, and keep technical terms in English. This keeps the report
usable without distorting the sources.

## Anti-patterns

- Padding the report with obvious facts and labeling them "surprising"
- Fabricating or embellishing obscure findings - a cardinal-rule violation
- Treating a single blog or forum post as established fact without flagging it
- Reproducing long copyrighted passages - paraphrase, and quote only briefly
  with attribution
- Stopping at page-one consensus and calling it deep research
