<img src="assets/banner.jpg" width="100%" alt="Claude skills">

# Claude skills by Shilla

## lossless-consolidate
Merges sprawling Claude instructions (CLAUDE.md, memory files, rules, skills) into fewer, shorter files.
Every original line is mapped to its new home and checked by a script before anything is replaced.

סקיל שמאחד הוראות וכללים מפוזרים לפחות קבצים, קצרים וברורים, עם בדיקה שכל שורה מקורית מופתה לבית החדש שלה.

**Needs:** the script needs Python 3 and no packages.

## deep-dive-research
Deep web research that also looks for surprising, lesser-known findings, and separates verified facts from unverified leads.

סקיל למחקר עומק ברשת: מחפש גם עובדות מפתיעות ופחות מוכרות, ומפריד בין מה שאומת למה שלא.

## authored-writing
Writes, edits or diagnoses Hebrew and English text so it reads as written by a person. Includes a Hebrew pattern catalogue and a small scanner script (Python 3, no packages).

סקיל לכתיבה ולעריכה בעברית ובאנגלית, בלי ניסוחים גנריים ובלי עברית שנשמעת מתורגמת.

## multi-agent-file-protocol
Rules that stop several AI agents working in the same folder from overwriting each other's files.

כללים שמונעים מכמה סוכני AI שעובדים באותה תיקייה לדרוס אחד לשני את העבודה.

## showme
Turns any process (assembly, workflow, procedure) into an interactive page that shows it step by step, with animation and captions. Hebrew by default.

סקיל שהופך כל תהליך לעמוד אינטראקטיבי שמראה אותו שלב אחר שלב.

## triplecheck
Re-checks a finished document, calculation, drawing or piece of code: recomputes, cross-checks, fixes and reports what is still unverified.

סקיל שבודק מחדש עבודה גמורה, מתקן טעויות ומדווח מה עדיין לא אומת.

## image-style-json-transfer
Extracts the visual style of a reference image into JSON, or applies such a JSON to another image while keeping the target's identity.

סקיל שמחלץ סגנון מתמונה לקובץ JSON, ומחיל אותו על תמונה אחרת בלי לשנות את הזהות שלה.

## Install and licence
Copy the skill folder you want into `~/.claude/skills/`. MIT, see `LICENSE`.

Credits: some skills build on open-source projects under the MIT licence; their notices are in each skill's `references/THIRD_PARTY_LICENSES.txt`.
