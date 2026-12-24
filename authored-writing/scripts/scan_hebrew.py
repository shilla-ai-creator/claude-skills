#!/usr/bin/env python3
"""scan_hebrew.py - candidate scanner for the authored-writing Hebrew pattern catalogue.

Usage:
  python3 scan_hebrew.py FILE [--json] [--only ID,ID] [--skip ID,ID]
  cat text.txt | python3 scan_hebrew.py -

Prints one line per candidate: line number, pattern ID, status tag, matched text, suggested fix.
Pattern IDs follow references/hebrew-patterns.md.

HONEST LIMITS
- Output is a list of CANDIDATES to triage (Fix / Keep / Ask), never a verdict.
- It does not score text, does not say who or what wrote it, and is not a detector.
- Some patterns cannot be found by regex; they are listed at the end as "manual checks".
"""
import argparse
import json
import re
import sys
from collections import Counter

HEB = "א-ת"
PFX = "בלכמהוש"  # one-letter prefixes

# (id, status, regex, fix hint)
RULES = [
    ("CAL01", "Style", r"(?<![%s])עבור(?![%s])" % (HEB, HEB), "ל / בשביל / delete"),
    ("CAL02", "Style", r"(?<![%s])ניתן(?![%s])" % (HEB, HEB), "אפשר (keep if it means 'was given')"),
    ("CAL03", "Rule", r"במידה\s+ו", "אם"),
    ("CAL04", "Check", r"במידה\s+ש", "אם (keep if it means real degree)"),
    ("CAL05", "Check", r"(?<![%s])היה\s+ו(?=[%s])" % (HEB, HEB), "אם"),
    ("CAL06", "Rule", r"היות\s+ו", "כי / כיוון ש"),
    ("CAL07", "Style", r"על\s+מנת", "כדי"),
    ("CAL08", "Style", r"(?<![%s])אשר(?![%s])" % (HEB, HEB), "ש (fine in formal text or names)"),
    ("CAL09", "Style", r"(?:חשוב|יש|ראוי)\s+(?:לציין|להדגיש)", "delete"),
    ("CAL10", "Style", r"בעולם\s+(?:ה)?של\s+היום|בעידן\s+ה[א-ת]+י|בימינו\s+אנו", "delete"),
    ("CAL11", "Style", r"לא\s+רק[^.!?\n]{0,80}אלא\s+גם|לא\s+[^.!?\n,]{1,40},\s*אלא\s", "state the point once"),
    ("CAL12", "Style", r"להבטיח\s+ש", "דאגו ש / כדי ש"),
    ("CAL13", "Style", r"בסוף\s+היום|מדברות\s+בעד\s+עצמן|מדברות\s+בעד\s+עצמם|צעד\s+בדרך|עושה\s+סנס|(?<![%s])בכדי" % HEB, "natural Hebrew equivalent"),
    ("CAL14", "Style", r"בנוסף\s+לכך|יתרה\s+מזאת|מעבר\s+לכך|לאור\s+זאת", "delete or merge sentences"),
    ("CAL15", "Style", r"(?<![%s])באופן\s+[%s]+" % (HEB, HEB), "plain adverb or number"),
    ("REG01", "Style", r"הננו|ברצוננו|בנוגע\s+ל|בהתאם\s+ל", "plain wording (fine in formal letters)"),
    ("ADR01", "Style", r"[%s]{2,}/(?:ה|י|ת|ות|ים)(?![%s])" % (HEB, HEB), "plural or neutral wording"),
    ("STR02", "Style", r"\*\*[^*\n]{1,40}:\*\*", "plain sentence"),
    ("STR03", "Style", r"^\s*(?:[-*•]\s*)?[\U0001F300-\U0001FAFF☀-➿✅❌]", "plain bullet or prose"),
    ("STR04", "Style", r"[–—]", "short hyphen (-) in published text; spaced dash used rarely"),
    ("STR09", "Style", r"דמיינו|תארו\s+לעצמכם|האם\s+ידעתם|רוצים\s+לדעת", "start with the point"),
    ("PUN01", "Rule", r"(?<![%s])[%s]{1,2}\d+" % (HEB + "A-Za-z", PFX), "ב-2025 or ב־2025"),
    ("PUN02", "Rule", r"(?<![%s])[%s]{1,2}[A-Za-z]+" % (HEB + "A-Za-z", PFX), "ה־API / ב-Google"),
    ("PUN03", "Rule", r"(?<![%s])[%s]\s+[-–]\s+(?:\d|[A-Za-z])" % (HEB, PFX), "maqaf or hyphen without spaces"),
    ("PUN04", "Rule", r"(?<![%s])[%s]?(?:מס|עמ|סע|פס)\.(?!\.)|(?<![%s])[%s]\.[%s]\.(?:[%s]\.)?" % (HEB, PFX, HEB, HEB, HEB, HEB), "geresh / gershayim: מס', צה\"ל"),
    ("PUN05", "Check", r"[%s0-9A-Za-z]\s+[,;:!?]|[%s]\s+\.(?!\.)" % (HEB, HEB), "no space before punctuation"),
    ("PUN06", "Check", r"(?<![%s])[בלכמש]\s+\d{1,4}(?!\d)" % HEB, "attach the prefix to the number"),
    ("PUN07", "Check", r"[A-Za-z][A-Za-z.\-]*\s+\d", "direction: check the number does not jump (rephrase or RLM)"),
    ("LNK01", "Style", r"נרגש(?:/ת|ת)?\s+לשתף|גאה\s+להכריז|גאה\s+ונרגש|גאה\s+לבשר", "state the news in the first line"),
    ("LNK02", "Style", r"(?<![%s])מסע(?![%s])" % (HEB, HEB), "the actual thing"),
    ("LNK03", "Style", r"ממלא\s+אותי\s+בגאווה|ממלאת\s+אותי\s+בגאווה", "delete"),
    ("LNK04", "Style", r"\d+\s+שנים\s+מדהימות", "a fact instead"),
    ("LNK05", "Style", r"תודה\s+(?:מקרב\s+לב\s+)?לכולם|תודה\s+לכל\s+מי\s+ש", "thank the specific people"),
    ("LNK06", "Style", r"לרתום|להעצים|פורץ\s+דרך|פורצת\s+דרך|סינרגיה|ערך\s+מוסף", "plain words"),
    ("GRM01", "Check", r"(?<![%s])(?:אני|אנחנו|אנו)\s+[%s]{2,}(?:תי|נו)(?![%s])" % (HEB, HEB, HEB), "drop the pronoun if the verb carries it"),
    ("GRM02", "Style", r"(?:ביצענו|ביצעתי|ביצעה|ביצעו|מבצעים|מבצעות|נבצע|אבצע)\s+[הל]?[%s]{3,}|נעשה\s+שימוש" % HEB, "one plain verb"),
    ("GRM03", "Style", r"(?:^|[.!?]\s+)האם\s", "drop האם in casual or professional text"),
    ("CAL16", "Check", r"^\s*(?:[-*\u2022]\s*)?[A-Za-z][A-Za-z'\-]*\s+[%s]|(?<=[.!?]\s)[A-Za-z][A-Za-z'\-]*\s+[%s]" % (HEB, HEB), "start the sentence with a Hebrew word"),
    ("STR05", "Check", r"(?<![%s])[%s]{2,},\s+[%s]{2,}\s+ו[%s]{2,}(?![%s])" % (HEB, HEB, HEB, HEB, HEB), "triad: keep only if all three carry a fact"),
    ("VOC01", "Check", r"דוא\"ל|דואר\s+אלקטרוני|מסרון|יישומון|תוכנת\s+מסרים", "word people say: מייל, הודעה, אפליקציה, וואטסאפ"),
    ("REG01", "Style", r"(?<![%s])(?:בכבוד\s+רב|הרינו)(?![%s])" % (HEB, HEB), "plain wording unless a formal letter"),
    ("AGR01", "Check", r"(?<![%s])ו?(?:שלוש|ארבע|חמש|שש|שבע|תשע|עשר)\s+(?:ימים|חודשים|אנשים|שיעורים|טיפולים|צעדים|דברים|שלבים|ילדים|קורסים|מוצרים|פרקים)(?![%s])" % (HEB, HEB), "masculine noun takes שלושה / ארבעה / חמישה..."),
    ("AGR01", "Check", r"(?<![%s])ו?(?:שלושה|ארבעה|חמישה|שישה|שבעה|תשעה|עשרה)\s+(?:שנים|שעות|דקות|פעמים|נשים|מטרות|שיטות|בעיות|דרכים|פגישות|תמונות|משימות|שאלות)(?![%s])" % (HEB, HEB), "feminine noun takes שלוש / ארבע / חמש..."),
    ("AGR02", "Rule", r"(?<![א-ת])[בלכמש]?הבית\s+(?:ספר|חולים|קפה|מלון)", "smichut: the article goes on the second noun only (בית הספר)"),
    ("GRM04", "Style", r"(?<![%s])על\s+ידי(?![%s])|ע\"י" % (HEB, HEB), "active verb"),
]

COMPILED = [(i, s, re.compile(rx, re.M), fix) for (i, s, rx, fix) in RULES]

SPELLING_PAIRS = [
    ("תוכנית", "תכנית"),
    ("תוכנה", "תכנה"),
    ("שירות", "שרות"),
    ("פרויקט", "פרוייקט"),
]

MANUAL = [
    ("CAL16/STR05/STR06/LNK08/VOC01/REG02", "found only by simple heuristics, so many misses and false alarms: read the text too"),
    ("AGR", "verb and adjective agreement with the subject, numbers outside a short noun list, and 'את' before indefinite objects"),
    ("ADR02", "mixed address is found only when אתה / אתם / אתן appear together"),
    ("STR01", "list-itis is flagged only for runs of 5 or more bullet lines"),
]


def read_text(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def scan(text):
    findings = []
    lines = text.splitlines()
    in_code = False
    nonblank_words = 0
    heading_lines = []
    bullet_run = []
    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        nonblank_words += len(line.split())
        if re.match(r"\s*#{1,6}\s", line):
            heading_lines.append(n)
        if re.match(r"\s*[-*•]\s", line):
            bullet_run.append(n)
        else:
            if len(bullet_run) >= 5:
                findings.append((bullet_run[0], "STR01", "Check", "%d bullet lines in a row" % len(bullet_run), "prose if the items are not parallel"))
            bullet_run = []
        for (i, s, rx, fix) in COMPILED:
            for m in rx.finditer(line):
                findings.append((n, i, s, m.group(0).strip(), fix))
        if line.count("!") >= 2:
            findings.append((n, "STR08", "Style", "%d exclamation marks" % line.count("!"), "keep one at most"))
        tags = re.findall(r"(?<!\w)#[\w֐-׿]+", line)
        if len(tags) > 3:
            findings.append((n, "LNK07", "Style", "%d hashtags" % len(tags), "about three at most"))
    if len(bullet_run) >= 5:
        findings.append((bullet_run[0], "STR01", "Check", "%d bullet lines in a row" % len(bullet_run), "prose if the items are not parallel"))
    if nonblank_words and nonblank_words < 150 and heading_lines:
        findings.append((heading_lines[0], "STR07", "Style", "heading in a text of %d words" % nonblank_words, "remove the heading"))
    # text-level checks
    for a, b in SPELLING_PAIRS:
        ra = re.search(r"(?<![%s])[%s]{0,2}%s" % (HEB, PFX, a), text)
        rb = re.search(r"(?<![%s])[%s]{0,2}%s" % (HEB, PFX, b), text)
        if ra and rb:
            findings.append((0, "SPL01", "Check", "%s and %s both appear" % (a, b), "pick one spelling"))
    kb = len(re.findall(r"(?<![%s])[%s]-\d" % (HEB, PFX), text))
    mq = len(re.findall(r"(?<![%s])[%s]־\d" % (HEB, PFX), text))
    if kb and mq:
        findings.append((0, "PUN01", "Check", "hyphen (%d) and maqaf (%d) before numbers" % (kb, mq), "one form per text"))
    forms = [w for w in ("אתה", "אתם", "אתן") if re.search(r"(?<![%s])ו?%s(?![%s])" % (HEB, w, HEB), text)]
    if len(forms) >= 2:
        findings.append((0, "ADR02", "Check", "addresses the reader as " + " and ".join(forms), "one address form throughout"))
    # REG02: slang next to formal markers
    slang = re.findall(r"(?<![%s])(?:אחי|אחלה|וואלה|יאללה|סבבה|חבל\s+על\s+הזמן|מטורף|פיצוץ|בקטנה)(?![%s])" % (HEB, HEB), text)
    formal = re.findall(r"(?<![%s])(?:הננו|הרינו|בכבוד\s+רב|ברצוננו|אנו\s+מתכבדים|הנדון)(?![%s])" % (HEB, HEB), text)
    if slang and formal:
        findings.append((0, "REG02", "Check", "slang (%s) and formal markers (%s) in one text" % (", ".join(sorted(set(slang))), ", ".join(sorted(set(formal)))), "pick one register"))
    # STR06: paragraphs that end with a summary sentence
    paras = [p for p in re.split(r"\n\s*\n", text) if len(p.split()) >= 12]
    summ = []
    for p in paras:
        sents = [x.strip() for x in re.split(r"(?<=[.!?])\s+", p.strip()) if x.strip()]
        if len(sents) >= 3 and re.match(r"(?:לסיכום|בסיכום|בקיצור|במילים\s+אחרות|בסופו\s+של\s+דבר|כך\s+ש|לכן|אז\s+מה\s+למדנו)", sents[-1]):
            summ.append(sents[-1][:40])
    if len(summ) >= 2:
        findings.append((0, "STR06", "Style", "%d paragraphs end with a summary sentence (e.g. %s)" % (len(summ), summ[0]), "end the paragraph on its last real point"))
    # LNK08: news not in the first line
    first = next((l.strip() for l in lines if l.strip()), "")
    if first and re.match(r"(?:היי|שלום|בוקר\s+טוב|ערב\s+טוב|תודה|חברים|שלום\s+לכולם|רציתי|רציתי\s+לשתף)", first):
        findings.append((1, "LNK08", "Check", "first line is a greeting or intro: " + first[:40], "put the news in the first line (posts and announcements only)"))
    findings.sort(key=lambda f: (f[0], f[1]))
    return findings


def main():
    ap = argparse.ArgumentParser(description="Candidate scanner for Hebrew AI-style patterns.")
    ap.add_argument("file", help="text or markdown file, or - for stdin")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--skip", default="")
    args = ap.parse_args()
    only = {x for x in args.only.split(",") if x}
    skip = {x for x in args.skip.split(",") if x}
    text = read_text(args.file)
    found = [f for f in scan(text) if (not only or f[1] in only) and f[1] not in skip]
    if args.json:
        print(json.dumps([{"line": a, "id": b, "status": c, "match": d, "fix": e} for (a, b, c, d, e) in found], ensure_ascii=False, indent=2))
        return 0
    if not found:
        print("No candidates found. That does not mean the text is clean: see the list below.")
    for (n, i, s, m, fix) in found:
        loc = "L%d" % n if n else "text"
        print("%-5s %-6s [%s] %s  ->  %s" % (loc, i, s, m, fix))
    counts = Counter(f[1] for f in found)
    print("\nTotal candidates: %d" % len(found))
    if counts:
        print("Most frequent: " + ", ".join("%s x%d" % (k, v) for k, v in counts.most_common(3)))
    print("\nTriage each candidate: Fix / Keep / Ask. This is not a detector score and says nothing about who wrote the text.")
    print("Still needs a human read: " + "; ".join("%s - %s" % (i, d) for i, d in MANUAL))
    return 0


if __name__ == "__main__":
    sys.exit(main())
