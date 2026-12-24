---
name: multi-agent-file-protocol
description: How to read and write shared project files when several AI agents work the same folder - Cowork sessions, Codex threads, Claude Code. Use before writing to any project file, appending to a decision log or risk register, or calling project_memory_write. Triggers on - multi agent, shared project, session ledger, overwrote my file, memory was lost, another session, concurrent agents, project memory, MEMORY.md, audit trail.
---

# Multi-agent file protocol

Several agents write the same project tree. Whole days of work are lost when one replaces a file another just wrote. These rules make concurrent work survivable.

## 1. Identify yourself before your first write

Determine your session id: Claude Cowork = the `cse_...` id in context · Codex = the rollout thread UUID under `.codex/sessions/` · Claude Code = its session id.

**If you cannot determine it, write `unknown` and describe how you were started. Never invent an id.**

Append ONE row to the project's `SESSION_LEDGER.md` (create it if absent) with date, agent, session id, and what you intend to change. Update that row before you finish. Append only - never rewrite or delete another session's row.

## 2. Append. Do not replace.

Logs, registers, question lists and state files get **new entries at the end**. Never regenerate them.

When an earlier entry turns out to be wrong: **do not edit it away.** Mark it `[SUPERSEDED]` or strike it through, keep the original wording, and append a correction stating what was wrong and what verified it. The audit trail is worth more than tidiness.

Locked truth documents get a new section inserted against an **exact anchor string** - never a regenerated file.

## 3. Shared memory is written WHOLE - treat it as dangerous

`project_memory_write` overwrites the entire file. Another agent's work disappears in one call, with no warning and no merge.

**Before writing the memory index: read it, then send back the existing content with your additions merged in.** Preserve every line you did not author, including links to memory files you have never seen - they belong to another session. If a line contradicts what you just verified, correct it and say so; never drop it silently.

**Memory is an index. The project files are the record.** Anything that matters goes to disk first.

## 4. Update existing files; create new ones only when unavoidable

If you must create one, record why in the decision log in the same turn.

## 5. Never delete

Move to an `_ARCHIVE_TO_DELETE/` folder and tell the human. Archive folders are never a source of truth.

## 6. Verify every write

Read the file back, or grep for the string you added. **Report what you verified, not what you intended.**

## 7. Evidence discipline

- Never state an inference as a fact. If you concluded rather than checked, say which.
- Verify against the primary source - not a summary, not a rendered-page reading, not another model's paraphrase.
- Never invent a value. A field the source did not supply is rendered as missing, never as a guess or a zero.

## 8. Editing non-Latin markdown

`sed` corrupts Hebrew, Arabic and CJK strings. Use a Python heredoc with `io.open(..., encoding="utf-8")` and index-based splicing. Back the file up first. Anchor strings must match **byte for byte, including where bold markers close** - a near-miss `str.replace` fails silently, so `assert anchor in text` before replacing.

## SESSION_LEDGER.md template

```markdown
# SESSION_LEDGER.md - who touched this project, when, and what they changed

**Every agent session appends ONE row when it makes its first write, and updates that row before it ends. Append only.**

| Date & time | Agent | Session id | Changed |
|---|---|---|---|
```
