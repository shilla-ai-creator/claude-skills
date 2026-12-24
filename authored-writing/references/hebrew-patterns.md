# Hebrew pattern catalogue (with IDs)

Status tags: **Rule** = the Academy of the Hebrew Language rules it non-standard or prescribes the mark (verify at hebrew-academy.org.il when quoting). **Style** = legal Hebrew that reads as translated or templated. **Check** = read the sentence before changing. No pattern proves who wrote a text; people write all of these.

## A. Calques and inflated connectors
- CAL01 עבור meaning "for" everywhere (Style; the Academy calls it a style question): ל, בשביל, or nothing.
- CAL02 ניתן (Style, register): אפשר. Leave alone when it means "was given".
- CAL03 במידה ו (Rule): אם.
- CAL04 במידה ש in a plain condition (Check; the Academy allows it only for real degree): אם.
- CAL05 היה ו as a conditional opener (Check).
- CAL06 היות ו (Rule): כי, כיוון ש.
- CAL07 על מנת (Style): כדי.
- CAL08 אשר where ש works (Style). Fine in formal text or as a name.
- CAL09 Importance preambles (Style): חשוב לציין, יש לציין, ראוי לציין, חשוב להדגיש. Delete.
- CAL10 Scene-setting openers (Style): בעולם של היום, בעידן הדיגיטלי, בימינו אנו. Delete.
- CAL11 "Not X but Y" and "not only X but also Y" used reflexively (Style).
- CAL12 להבטיח ש for "to ensure" (Style): דאגו ש, כדי ש.
- CAL13 English idioms carried over (Style): בסוף היום, התוצאות מדברות בעד עצמן, צעד בדרך. Also "בכדי" for plain כדי, "זה עושה סנס", a hitpael verb with את (להתחבר את החשבון becomes לחבר את החשבון).
- CAL14 Stacked openers (Style): בנוסף לכך, יתרה מזאת, מעבר לכך, לאור זאת.
- CAL15 באופן + adjective (Style): באופן משמעותי becomes a plain adverb or a number.
- CAL16 A sentence that leads with an English noun (Style).

## B. Register
- REG01 Office-form markers in casual or professional text (Style): הננו, ברצוננו, בנוגע ל, בהתאם ל. Fine in a formal letter.
- REG02 Slang in a formal text (Style).
- Targets: casual = short sentences, direct verbs, אנחנו. Professional = full sentences, no office forms, loanwords people actually say (פידבק, מייל, אפליקציה). Formal = אנו and impersonal directives allowed, never במידה ו.

## C. Addressing and agreement
- ADR01 Slash gender forms: לקוח/ה, יקר/ה, כתוב/י (Style). Use plural for a mixed audience, or neutral wording.
- ADR02 Mixed address in one text: לקוח/ה, אתה, את, אתם.
- Agreement slips (manual): verbs, adjectives and numbers match gender and number. Numbers 3 to 10 take the opposite-looking form (שלושה ימים, שלוש שנים). Smichut: the article goes on the second noun only (בית הספר). "את" only before definite direct objects.

## D. Structure
- STR01 List-itis: a list where prose reads better. Keep a list only for parallel items the reader scans.
- STR02 Bold label lines (**יעילות:** ...).
- STR03 Emoji bullets.
- STR04 Dash overuse and unspaced English-style dashes. The dash is a legitimate Hebrew mark with a space on each side; use it rarely.
- STR05 Triads.
- STR06 A summary sentence ending every paragraph.
- STR07 Headings in a short text.
- STR08 Many exclamation marks.
- STR09 Hook openers: דמיינו, תארו לעצמכם, האם ידעתם, רוצים לדעת.

## E. Punctuation, scripts, direction
- PUN01 Prefix glued to a number: ב2025 (Rule). Keyboard hyphen (ב-2025) in social and marketing copy, maqaf (ב־2025) in print and formal text; keep one choice throughout.
- PUN02 Prefix glued to a Latin word: בGoogle (Rule).
- PUN03 Spaced dash where a maqaf belongs (Rule).
- PUN04 Abbreviations with periods: מס. 48213, צ.ה.ל. (Rule). Use geresh and gershayim: מס', צה"ל.
- PUN05 Space before punctuation (Academy recommendation).
- PUN06 Prefix separated from its number by a space.
- PUN07 Direction: when an English phrase is followed by a separate number, rephrase so the number does not sit right after it, or insert RLM (U+200F) in plain text. Never put RLM inside a name that contains a number.
- A range takes no spaces (עמ' 46-53).

## F. Channel tells (LinkedIn and announcements, Style)
- LNK01 "אני נרגש/ת לשתף", "גאה להכריז". LNK02 "מסע". LNK03 "ממלא אותי בגאווה". LNK04 "4 שנים מדהימות". LNK05 blanket thanks. LNK06 buzzwords (לרתום, להעצים, פורץ דרך, סינרגיה, ערך מוסף). LNK07 more than about three hashtags. LNK08 the news must be in the first line, before the "see more" fold.

## G. Grammar-level translationese (Style)
- GRM01 Redundant subject pronoun: אני הובלתי becomes הובלתי.
- GRM02 Light verb + action noun: ביצענו הטמעה becomes הטמענו.
- GRM03 האם opening a casual or professional question.
- GRM04 על ידי passives.

## H. Vocabulary and spelling
- VOC01 Over-Hebraised words in casual and professional text; keep what Israelis say.
- SPL01 Mixed spelling of one word (תוכנית or תכנית, not both). Use ktiv maleh consistently.
- Numbers: digits in body copy, words in formal text or at a sentence start. Nikud only for children's material, poetry or one ambiguous word.

## Heblish
Keep established terms, transliterate what people really say, translate what has a common Hebrew word. Give the English term in parentheses on first mention of a professional term.

## Scanner script
scripts/scan_hebrew.py is a small scanner (standard library only). Run `python3 scripts/scan_hebrew.py FILE` (or `-` for stdin; `--json`, `--only ID,ID`, `--skip ID,ID`). It prints candidates with line number, ID, status tag and a suggested fix.
It finds most patterns by exact wording. CAL16, STR05, STR06, LNK08, VOC01, REG02, AGR01 (number-noun agreement, short noun list) and AGR02 (smichut, short list) are found only by simple heuristics, so expect misses and false alarms. Verb and adjective agreement, "את" before indefinite objects and text-level judgement still need a human read; the script says so at the end of every run.
Tested only on short invented samples. Triage every line as Fix, Keep or Ask. It is not a detector and says nothing about who wrote a text.
