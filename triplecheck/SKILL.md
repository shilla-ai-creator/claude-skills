---
name: "triplecheck"
description: "Independently re-verify a finished deliverable (plan, document, calculation, drawings, code) for accuracy: recompute, cross-check, fix and report. Use on /triplecheck or 'בדוק נכונות'."
---

# TRIPLECHECK — independent accuracy audit

Goal: find every error in a deliverable that already exists, fix it, and say plainly what was checked, what was wrong, and what is still unverified. Never declare something correct without having checked it.

## 1. Inventory
- List every deliverable in scope (pages, files, messages, drawings).
- Pull out every number, quantity, dimension, price, date, name and factual claim. Scrape them from the actual output files (strip HTML), not from memory.

## 2. Independent recomputation (check #1)
- Write a NEW check script from first principles. Do not import or reuse the original code or formulas. Only the design inputs may be shared.
- Recompute every derived value and compare it with what the deliverable states, with explicit tolerances.
- Print OK / FAIL / WARN per check and finish with a count of failures.

## 3. Cross-consistency (check #2)
- The same value must be identical everywhere it appears (main page, manual, drawings, tables, chat summary).
- Per-step quantities must add up to the totals list (fasteners, materials, costs).
- Units, labels and step numbers must match across texts and drawings.

## 4. Real-world feasibility (check #3)
For anything physical:
- **Clashes:** do two parts occupy the same space (brackets vs blocks, bolts vs other members, anchors vs joists)?
- **Assembly order:** can each part physically be reached and installed at that step, given what is already in place?
- **Fasteners:** is each length right for the thickness it goes through (no poking out the other side, enough embedment, enough thread for washer and nut)? Are hole positions aligned between mating parts?
- **Tolerances:** what changes if the real material differs from the nominal size? Add a 'measure before cutting' warning when it matters.
- **Basic engineering checks:** loads, spans, deflection, wind, anchoring, with the assumptions stated.

For documents and code:
- Logic, edge cases, broken links, contradictory statements, outdated facts.

## 5. External facts
- Re-check prices, availability, rules and other changeable facts live (web or connectors), and note the date checked.
- Label anything that could not be verified as an estimate. Never present an estimate as verified.
- Note cheaper or better alternatives found along the way as options, without silently changing the design.

## 6. Visual check
- Render every drawing or page (headless browser or rsvg) and look at it: overlapping labels, cut-off text, wrong arrows, reversed RTL text, step numbers that don't match the text.

## 7. Fix and re-verify
- Fix every FAIL at the source (generator code or data), not by hand-editing the output.
- Rebuild, re-run every check until there are 0 FAILs, then republish or update the deliverables. Use version labels when republishing.

## 8. Report (Hebrew, short, plain language)
- What was checked, in one line.
- What passed, in one line with key numbers.
- A numbered list of errors found and how each was fixed.
- What remains unverified (estimates, assumptions, things only an engineer or a supplier can confirm).
- One next step, if there is a real one.

Rules:
- Be skeptical of your own earlier work: assume it contains errors until shown otherwise.
- Own your mistakes directly, without excuses.
- Cite live sources for any external fact.