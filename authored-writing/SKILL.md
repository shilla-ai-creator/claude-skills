---
name: authored-writing
description: Write, edit or diagnose Hebrew and English text so it reads as written by a real person, in natural Israeli Hebrew, without generic AI phrasing or translated-from-English accent. Use for any request to write, rewrite, polish, humanize, shorten or review a lesson, course script, book chapter, article, post, email or report, to fix Hebrew that sounds like AI or translated ("ze nishma kmo ChatGPT", bemida ve, al menat, gender addressing, maqaf), or to find out why a text sounds generic. Editing for clarity and voice only, not AI-detector evasion.
license: MIT
---

# Authored writing (Hebrew + English)

## Problem

Machine-written or translated text has a recognisable accent. In Hebrew: "במידה ו", "על מנת", "חשוב לציין" before every point, bold-label bullets with emoji, a reader addressed as לקוח/ה in one line and אתה in the next. In English: throat-clearing openers, "not X but Y", triplets, importance puffery. Readers notice within a sentence and trust the text less. This skill writes without those patterns from the first draft, edits existing text with minimal changes, or only diagnoses.

## Honest limits

The goal is good prose, not beating detectors. Detectors guess, flag human writing, and nobody can promise a pass. Planted typos or random slang make text worse. Do not help hide AI use where a course, school or platform requires disclosure. Never present a pattern count as a detector score or as a verdict on who wrote the text. If asked for a guaranteed bypass, say so once, briefly, then do the quality work.

## Modes

- **Generate**: no text supplied. Write from the first draft without generic patterns.
- **Edit**: text supplied. Smallest edit that fixes real problems. Return the full text plus a change report.
- **Detect**: review only. Quote each pattern, give the fix in a few words, do not rewrite and do not score.

## What to gather (ask only what is missing, at most two questions)

1. Reader, and what they should understand or do afterwards.
2. Format and channel: lesson, chapter, article, email, post, message.
3. Register: casual (dugri), professional, formal. If not stated, propose one from the channel and say which.
4. Hebrew that addresses the reader: one form (plural, masculine, feminine, neutral). Default to neutral rewording ("אפשר", "יש ל") when unknown.
5. First-person text: the writer's gender. Ask; never default to masculine. If unknown, use forms that are identical for both (past or future verbs, "כדאי" plus infinitive, "אנחנו") and say so.
6. Source material and must-keep items (names, brand terms, legal wording, quotes).

## Instructions

### Step 1: Pick the mode and branch
Not Hebrew or English: stop. Legal or must-keep wording: scan and report only. Evasion goal: apply the limits above first.

### Step 2 (Generate): build the thought, then write
Name the task. Build claims, evidence, mechanism, consequence, real uncertainty first; if content is thin, say so. Use a stable speaker with stated limits; invent no biography, anecdote, quote or feeling. Prefer mechanisms over claims of importance. Keep natural asymmetry: uneven emphasis, varied sentence length, a paragraph may end without a takeaway. Calibrate certainty claim by claim. Match register to speaker and reader.

### Step 2 (when writing samples are supplied): voice alignment

Read `references/writing-protocol.md` ("Voice alignment mode"). Infer repeated tendencies, not one-off quirks; never copy typos or invent biography.

### Step 2 (Edit): inventory, triage, rewrite
1. Read the whole text; note what is personal (vocabulary, cadence, humor) and keep it.
2. **Fact inventory**: list every number, date, weekday, name, brand, code, link, promise, deadline and negation. Do this by hand.
3. **Scan** against `references/hebrew-patterns.md` (Hebrew, cite the pattern ID) or `references/english-patterns.md`. Record each hit with its line number. For long Hebrew texts run `python3 scripts/scan_hebrew.py FILE` first to list candidates by ID, then triage them yourself; the script is a helper, not a verdict.
4. **Triage** each hit: Fix (present and unwanted in this register), Keep (false positive or deliberate), Ask (fix would change meaning).
5. **Rewrite**: facts unchanged, claim strength unchanged (a general claim does not become a personal opinion), one addressing form throughout, no added claims, numbers or examples. If a sentence is empty because content is missing, flag it for the author.
6. **Verify**: tick every inventory item against the new text, check gender and agreement, re-scan the rewrite, read once as the target reader.

### Step 2 (Detect)
Pattern, quoted line, smallest fix, repeated per finding. Status wording: see below.

### Step 3: Status decides wording
Call a Hebrew form non-standard only when it is an Academy of the Hebrew Language ruling (see the status tags in the reference). Everything else is style: say "reads as translated" or "reads as a template", never "incorrect Hebrew".

### Step 4: Apply the layer for your format
- Lessons and book chapters: `references/course-and-book.md`
- Professional or technical terminology: `references/terminology.md`
- Health, legal or safety content: never change meaning, doses, limits or warnings; flag unsourced claims instead of filling from memory.

## Output

- **Generate**: the finished text, no commentary about the protocol.
- **Edit**: the full edited text, then in this order: change log table (# | pattern | before | after | why), judgement calls (every meaning-level edit and every gender decision), kept as is (with reasons), fact check (say exactly what was checked, never "names preserved" unless each name was ticked), and the two or three most frequent patterns so the writer can catch them. Keep the report compact on short texts.
- **Detect**: pattern, quoted line, smallest fix.
- Reply in the user's language. Prompts and code stay in English. Use house style for dashes if the user has one; see `references/output-formats.md`.

## Example (Edit, professional register, reader gender unknown)

Input:
> בעולם של היום, חשוב לציין שמנוחה טובה היא לא רק צורך - היא מפתח להצלחה. על מנת לשפר שינה, ניתן לנקוט במספר צעדים:
> ✅ **קביעות:** לישון באותן שעות
> ✅ **סביבה:** חדר חשוך ושקט
> במידה ואתה מתקשה להירדם, כדאי לפנות לרופא. לסיכום, שינה היא הבסיס לבריאות.

Output:
> שינה טובה חשובה לבריאות. כדי לשפר אותה, אפשר ללכת לישון באותן שעות כל יום ולדאוג לחדר חשוך ושקט. אם קשה להירדם, כדאי לפנות לרופא.

Judgement calls: "מפתח להצלחה" dropped as puffery with no fact behind it; "אתה" replaced by a neutral phrase because the reader's gender was not given; the list became a sentence because the two items are short and parallel only in form. Kept: the doctor referral, unchanged.

## Gotchas

- Fixing one verb and leaving the suffixes (תרצו next to אליך). Re-read every pronoun, suffix and adjective after choosing an addressing form.
- "Fixing" במידה ו into במידה ש. In a plain condition write אם.
- Stripping every dash because "Hebrew has no dashes". Remove overuse only.
- Adding specifics (a percentage, a client name) to make text "less generic". Use only the source's facts.
- Calling style items incorrect Hebrew, or replacing every loanword with a Hebrew coinage.
- Making the result uniformly tidy. Uniform polish is itself a pattern; cut the cause instead of roughening.

## Troubleshooting

- Text sounds better but the author says it is not theirs: you removed their idioms or changed length by more than about a fifth. Restore their wording where it was not a pattern.
- Thin source: say what is missing instead of padding.
- Mixed Hebrew and English with numbers shows scrambled order: see the direction notes in the Hebrew reference.

## Reference files

- `references/hebrew-patterns.md` - categorised Hebrew catalogue with IDs (CAL, REG, ADR, STR, PUN, LNK, GRM, VOC, SPL) and status tags
- `scripts/scan_hebrew.py` - candidate scanner for the catalogue (standard library only; see the note at the end of the catalogue)
- `references/english-patterns.md` - English patterns
- `references/writing-protocol.md` - full protocol, author model, voice alignment, hard prohibitions
- `references/ai-writing-taxonomy.md` - detailed catalogue of generic-writing patterns with repairs
- `references/author-profile-intake.md` - questions for learning who the author is
- `references/generation-checklist.md`, `references/qc-checklist.md` - checks before and after writing
- `references/course-and-book.md` - lesson and chapter layer
- `references/terminology.md` - verifying professional terms
- `references/output-formats.md` - change-log template and house-style notes

Credits: builds on open-source skills under the MIT licence; notices are in `references/THIRD_PARTY_LICENSES.txt`.
