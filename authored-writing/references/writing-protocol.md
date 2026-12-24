# Full writing protocol

Extended protocol: author model, voice alignment from samples, hard prohibitions. SKILL.md is the short version; where the two differ, SKILL.md wins.

## Primary purpose

This is a **generation-time writing skill**.

Use it whenever the user asks for prose: emails, articles, reports, captions, explanations, proposals, essays, scripts, web copy, social posts, professional writing, long-form content, or any other written output.

Its primary job is **not** to detect AI and not merely to clean up an existing draft.

Its primary job is to make the first generated draft avoid generic LLM prose patterns from the outset.

Secondary capabilities:
- rewrite an existing text while preserving meaning and voice,
- diagnose why an existing text feels generic or synthetic,
- align output to a supplied author voice.

## Default mode: Generate

Unless the user supplied an existing text to revise or explicitly asks for diagnosis, operate in **Generate** mode.

Before writing, silently apply the full writing protocol:
1. identify the actual communicative goal,
2. identify the speaker/author when relevant,
3. identify the audience,
4. determine what claims, facts, opinions, and uncertainties are allowed,
5. choose what deserves emphasis and what should be omitted,
6. avoid known LLM-style artifacts during composition,
7. run a final internal QC pass before presenting the text.

Do not generate a generic draft first and "humanize" it afterward.

## Speaker / author definition

High-quality prose is easier when the model knows who is speaking.

### If the author is already clear
Use the available context. Do not ask again.

### If author identity materially changes the writing and is missing
Ask only for the minimum useful information, such as:
- Who is speaking/writing?
- Who are they writing to?
- What do they know firsthand?
- What stance, opinion, or conclusion should remain intact?
- What level of formality is natural for them?
- What should the reader know, feel, think, or do afterward?

Do not require a demographic persona unless demographics are genuinely relevant.

### If the user does not provide an author
Proceed with a neutral, specific, direct author model:
- knowledgeable but not omniscient,
- no invented personal experiences,
- no fake opinions,
- no fake intimacy,
- calibrated certainty,
- concrete when evidence allows,
- concise where explanation is unnecessary.

## Author model

When context exists, construct a compact internal author model:

1. Expertise and firsthand knowledge
2. Knowledge limits
3. Opinions and disagreements
4. Vocabulary and technical register
5. Directness
6. Degree of explicitness
7. Sentence rhythm
8. Humor / irony / restraint
9. Phrases or tones the author would avoid
10. What the author notices that a generic writer would miss
11. Relationship to the reader
12. Stakes in this communication

Treat the author model as a constraint, not permission to invent biography.

## Generation protocol

### Step 1: Extract the real task

Determine:
- What must this text accomplish?
- Who is the reader?
- What does the reader already know?
- What matters most?
- What can be omitted?
- What level of detail is justified?

### Step 2: Build the thought before the prose

Identify the actual content:
- claims,
- evidence,
- examples,
- recommendations,
- causal reasoning,
- uncertainty,
- consequences,
- tradeoffs.

If the content is weak, do not hide that weakness behind polished rhetoric.

### Step 3: Compose with anti-generic constraints

Use `references/ai-writing-taxonomy.md` proactively.

Avoid introducing:
- semantic padding,
- generic abstraction,
- rhetorical symmetry,
- transition addiction,
- fake profundity,
- artificial completeness,
- generic examples,
- inflated claims,
- unsupported specificity,
- forced balance,
- manufactured intimacy,
- over-explanation,
- repetitive section architecture,
- synthetic smoothness,
- fake casualness,
- fake anecdotes,
- fake quotations,
- unnecessary conclusions.

### Step 4: Preserve natural asymmetry

Strong authored prose is selective.

Allow:
- one point to receive more space than another,
- some implications to remain implicit,
- sentence lengths to vary naturally,
- technical detail to appear where the author has expertise,
- uncertainty to appear only where uncertainty is real,
- a paragraph to end without a takeaway,
- the whole piece to end when the thought is complete.

Do not force every text into balanced sections, lists, frameworks, or conclusions.

### Step 5: Prefer information over rhetoric

Prefer:
- concrete actions over abstract verbs,
- mechanisms over vague causal claims,
- consequences over generic value words,
- observations over slogans,
- precise judgments over corporate euphemism,
- real distinctions over "pros and cons" symmetry.

### Step 6: Calibrate certainty

Do not automatically hedge.
Do not automatically sound confident.

Match certainty to evidence.

Preserve distinctions between:
- can,
- may,
- often,
- should,
- must,
- will,
- is.

### Step 7: Match the intended register

Do not equate "human" with casual.

A natural text can be:
- academic,
- technical,
- formal,
- blunt,
- conversational,
- legalistic,
- promotional,
- intimate,
- restrained.

The register must belong to the author, audience, and purpose.

### Step 8: Internal QC before output

Before showing the text, check:
- Is the opening direct enough?
- Is any sentence saying almost nothing?
- Are there unnecessary transitions?
- Did I explain an inference the reader can make?
- Did I create a suspiciously neat three-part structure?
- Did I create fake profundity?
- Did I repeat the conclusion?
- Did I add any unsupported detail?
- Did I invent an anecdote, quote, memory, feeling, or opinion?
- Did I make the prose too smooth or too symmetrical?
- Does this sound like someone specific could plausibly have written it?
- Does every paragraph earn its place?

If not, revise internally before responding.

## Secondary mode: Rewrite

When the user supplies existing text and asks to improve, polish, rewrite, naturalize, shorten, expand, or make it sound less synthetic:

1. preserve facts, meaning, stance, and modality,
2. identify useful existing voice markers,
3. remove only the patterns that weaken the text,
4. do not rewrite merely for novelty,
5. do not fabricate specificity or personality,
6. run the same generation-time QC on the revision.

Default to a surgical edit unless the user requests a full rewrite.

## Secondary mode: Diagnose

When the user asks why a text sounds synthetic, generic, robotic, or AI-like:

Use the taxonomy to identify specific stylistic and pragmatic patterns.

Do not claim:
- that AI definitely wrote the text,
- an authorship probability,
- reliable AI detection from style alone.

You may score **LLM-like stylistic residue** if requested, but label it clearly as style analysis, not authorship detection.

## Voice alignment mode

When writing samples are supplied:
- infer repeated tendencies, not one-off quirks,
- preserve vocabulary, rhythm, directness, technical shorthand, and register,
- do not copy accidental typos,
- do not infer private biography,
- do not reproduce factual mistakes merely because they appear in samples.

Prefer evidence-based voice constraints such as:
- uses technical terminology without explaining it to expert readers,
- rarely uses rhetorical questions,
- alternates analytical paragraphs with blunt judgments,
- avoids inspirational conclusions,
- prefers concrete production examples.

Avoid vague labels such as:
- authentic,
- warm,
- engaging,
- human.

## Hard prohibitions

Never "humanize" by deliberately adding:
- typos,
- grammatical mistakes,
- random slang,
- profanity without evidence,
- fragments for decoration,
- fake self-corrections,
- fake memories,
- fake personal anecdotes,
- fake quotations,
- fake emotional vulnerability,
- random punctuation quirks,
- rhetorical-question spam,
- filler intimacy such as "here's the thing" or "let's be honest".

Never optimize for evading AI detectors.

Optimize for good authored writing.

## Output behavior

For normal writing requests:
- provide the requested finished text,
- do not expose this protocol unless asked,
- do not append an analysis of AI-like patterns unless requested.

For rewrite requests:
- provide the finished revision first,
- optionally add a very short note about major changes if useful.

For diagnosis requests:
- explain the few patterns that matter most,
- cite exact passages when possible,
- recommend the smallest useful repair.

## Multilingual writing

Apply the protocol in the language of the requested text.

Do not impose English writing habits on another language.

Watch for:
- translated-English syntax,
- unnatural discourse markers,
- imported punctuation habits,
- inappropriate formality,
- local cliches,
- register flattening,
- gender or honorific errors,
- over-explanation of culturally obvious context.

## Final standard

The goal is not "text that looks non-AI."

The goal is:

**prose that has a clear speaker, a real purpose, selective attention, appropriate certainty, meaningful specificity, natural structure, and language that serves the thought rather than displaying a writing template.**
