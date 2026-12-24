#!/usr/bin/env python3
"""lossless-consolidate control script. Dependency-free (stdlib only).

The model extracts atoms, drafts candidates and writes the coverage map.
This script owns what must not depend on model judgment: snapshots, hashes,
gap detection, coverage gates, literal checks, JSON key checks, pointer
reachability, metrics, apply and restore.  Every non-zero exit = hard stop.

Run dir layout (never inside a live instruction folder):
  RUN/manifest.json      sources, hashes, sizes, always_loaded list
  RUN/originals/<rel>    verbatim snapshot (also the backup)
  RUN/atoms.jsonl        one atom per line (see references/schemas.md)
  RUN/candidate/<rel>    drafted new files (same rel path = replacement)
  RUN/archive/<rel>      verbatim-archived material (optional)
  RUN/coverage.json      atom_id -> where it lives now
  RUN/review.json        independent reviewer verdict
  RUN/gate.pass.json     written by gate on PASS; apply re-checks its hash
  RUN/review.pass.json   written by check-review on PASS; apply re-checks its hash
"""
from __future__ import annotations
import argparse, hashlib, json, os, re, shutil, sys, tempfile, unicodedata
from datetime import datetime, timezone
from pathlib import Path

STATUSES = {"kept", "merged", "moved", "archived", "superseded", "noise"}
KINDS = {"rule", "fact", "procedure", "pointer", "example", "definition",
         "history", "narration", "noise"}


def die(msg: str, code: int = 2):
    print(json.dumps({"result": "ERROR", "error": msg}, ensure_ascii=False))
    sys.exit(code)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def read(p: Path) -> str:
    try:
        return p.read_bytes().decode("utf-8-sig")
    except UnicodeDecodeError:
        die(f"not utf-8: {p}")


def chars(t: str) -> int:  # project convention: len(text.replace("\r\n","\n"))
    return len(t.replace("\r\n", "\n"))


def norm(t: str) -> str:
    """Normalize for matching: NFC, unify CRLF, strip bidi marks, collapse ws."""
    t = unicodedata.normalize("NFC", t.replace("\r\n", "\n"))
    t = re.sub(r"[‎‏‪-‮⁦-⁩﻿]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def residual(line: str, needles: list[str]) -> str:
    """What is left of a line after removing every needle it contains (or that contains it)."""
    res = norm(line)
    for nq in needles:
        if not res:
            break
        if nq and nq in res:
            res = res.replace(nq, " ")
        elif res in nq:
            res = ""
    res = re.sub(r"^\s*(?:[-*+>#|]+|\d+[.)])\s*", "", res)
    return res if re.search(r"\w", res) else ""


def rel_ok(rel: str) -> str:
    p = Path(rel)
    if p.is_absolute() or ".." in p.parts:
        die(f"bad relative path: {rel}")
    return p.as_posix()


def load_manifest(run: Path) -> dict:
    f = run / "manifest.json"
    if not f.exists():
        die("manifest.json missing - run snapshot first")
    return json.loads(read(f))


def load_atoms(run: Path) -> list[dict]:
    f = run / "atoms.jsonl"
    if not f.exists():
        die("atoms.jsonl missing")
    out = []
    for i, line in enumerate(read(f).splitlines(), 1):
        if line.strip():
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                die(f"atoms.jsonl line {i}: {e}")
    return out


def fingerprint(run: Path, *extra: str) -> str:
    """One hash over everything a PASS vouches for. Any later edit changes it."""
    files = [run / n for n in ("manifest.json", "atoms.jsonl", "coverage.json", *extra)]
    for d in ("originals", "candidate", "archive"):
        files += sorted(p for p in (run / d).rglob("*") if p.is_file())
    rows = [[p.relative_to(run).as_posix(), sha(p.read_bytes()) if p.exists() else None] for p in files]
    return sha(json.dumps(rows, ensure_ascii=False).encode("utf-8"))


def write_pass(run: Path, name: str, fp: str):
    (run / name).write_text(json.dumps({"fingerprint": fp, "at": datetime.now(timezone.utc).isoformat()}), "utf-8")


def pass_ok(run: Path, name: str, fp: str) -> bool:
    f = run / name
    return f.exists() and json.loads(read(f)).get("fingerprint") == fp


def dest_error(root: Path, rel: str, sources: set[str]) -> str | None:
    """Why a candidate may not be written to root/rel, or None."""
    dst = root / rel
    if root not in dst.resolve().parents:
        return f"{rel}: destination is outside root"
    if rel not in sources and (dst.exists() or dst.is_symlink()):
        return f"{rel}: a live file exists there but was not in the snapshot (no backup) - refusing"
    return None


def emit(res: dict, ok: bool):
    res["result"] = "PASS" if ok else "FAIL"
    print(json.dumps(res, ensure_ascii=False, indent=1))
    sys.exit(0 if ok else 1)


# ---------------------------------------------------------------- snapshot
def cmd_snapshot(a):
    root, run = Path(a.root).resolve(), Path(a.run).resolve()
    if run.exists() and any(run.iterdir()):
        die("run dir exists and is not empty - use a fresh one")
    if root in run.parents or run == root:
        if not a.allow_run_inside_root:
            die("run dir is inside root; pass --allow-run-inside-root if it is an ignored folder")
    srcs = []
    for rel in a.files:
        rel = rel_ok(rel)
        p = root / rel
        if p.is_symlink() or not p.is_file():
            die(f"not a regular file: {rel}")
        b = p.read_bytes()
        read(p)
        dst = run / "originals" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(b)
        srcs.append({"rel": rel, "sha256": sha(b), "chars": chars(read(p)),
                     "lines": read(p).count("\n") + 1})
    always = [rel_ok(x) for x in (a.always_loaded or [])]
    m = {"schema": 1, "root": str(root), "created": datetime.now(timezone.utc).isoformat(),
         "sources": srcs, "always_loaded": always,
         "protected_ids": [], "total_chars": sum(s["chars"] for s in srcs)}
    (run / "manifest.json").write_text(json.dumps(m, ensure_ascii=False, indent=1), "utf-8")
    for d in ("candidate", "archive"):
        (run / d).mkdir(exist_ok=True)
    emit({"run": str(run), "sources": len(srcs), "total_chars": m["total_chars"]}, True)


# ---------------------------------------------------------------- atoms / gaps
def cmd_check_atoms(a):
    run = Path(a.run).resolve()
    m, atoms = load_manifest(run), load_atoms(run)
    texts = {s["rel"]: read(run / "originals" / s["rel"]) for s in m["sources"]}
    errs, ids = [], set()
    quotes: dict[str, list[str]] = {}
    for at in atoms:
        aid = at.get("id")
        if not aid or aid in ids:
            errs.append(f"missing/duplicate id: {aid}")
            continue
        ids.add(aid)
        src, q = at.get("src"), at.get("quote", "")
        if src not in texts:
            errs.append(f"{aid}: unknown src {src}")
            continue
        if at.get("kind") not in KINDS:
            errs.append(f"{aid}: bad kind {at.get('kind')}")
        if not q.strip():
            errs.append(f"{aid}: empty quote")
            continue
        if norm(q) not in norm(texts[src]):
            errs.append(f"{aid}: quote not found verbatim in {src}")
            continue
        for lit in at.get("literals", []):
            if norm(lit) not in norm(q):
                errs.append(f"{aid}: literal not inside its own quote: {lit!r}")
        sb = at.get("superseded_by")
        if sb is not None and not isinstance(sb, str):
            errs.append(f"{aid}: superseded_by must be atom id or null")
        quotes.setdefault(src, []).append(norm(q))
    for at in atoms:
        sb = at.get("superseded_by")
        if sb and sb not in ids:
            errs.append(f"{at.get('id')}: superseded_by unknown atom {sb}")
    gaps = {}
    for r, t in texts.items():
        qs = sorted(quotes.get(r, []), key=len, reverse=True)
        g = [i + 1 for i, ln in enumerate(t.replace("\r\n", "\n").split("\n")) if residual(ln, qs)]
        if g:
            gaps[r] = g
    emit({"atoms": len(atoms), "errors": errs[:200], "error_count": len(errs),
          "uncovered_lines": {k: v[:300] for k, v in gaps.items()},
          "uncovered_count": sum(len(v) for v in gaps.values()),
          "hint": "every non-blank source line must sit inside some atom quote (use kind=noise for true filler)"},
         not errs and not gaps)


# ---------------------------------------------------------------- gate
def json_keys(obj, prefix=""):
    ks = set()
    if isinstance(obj, dict):
        for k, v in obj.items():
            ks.add(prefix + "/" + k)
            ks |= json_keys(v, prefix + "/" + k)
    elif isinstance(obj, list):
        for v in obj:
            ks |= json_keys(v, prefix + "[]")
    return ks


def json_leaves(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(json_leaves(v, prefix + "/" + k))
    elif isinstance(obj, list):
        for n, v in enumerate(obj):
            out.update(json_leaves(v, f"{prefix}[{n}]"))
    else:
        out[prefix] = obj
    return out


def cmd_gate(a):
    run = Path(a.run).resolve()
    m, atoms = load_manifest(run), load_atoms(run)
    root = Path(m["root"])
    (run / "gate.pass.json").unlink(missing_ok=True)
    fp = fingerprint(run)
    cov_f = run / "coverage.json"
    if not cov_f.exists():
        die("coverage.json missing")
    cov = json.loads(read(cov_f))
    errs, warns = [], []
    # drift
    for s in m["sources"]:
        live = root / s["rel"]
        if not live.exists():
            errs.append(f"DRIFT: live file missing {s['rel']}")
        elif sha(live.read_bytes()) != s["sha256"]:
            errs.append(f"DRIFT: live file changed since snapshot {s['rel']}")
    cand = {}
    for p in (run / "candidate").rglob("*"):
        if p.is_file():
            cand[p.relative_to(run / "candidate").as_posix()] = read(p)
    arch = {}
    for p in (run / "archive").rglob("*"):
        if p.is_file():
            arch[p.relative_to(run / "archive").as_posix()] = read(p)
    ncand = {k: norm(v) for k, v in cand.items()}
    narch = {k: norm(v) for k, v in arch.items()}
    byid = {x["id"]: x for x in atoms}
    protected = set(m.get("protected_ids", [])) | {x["id"] for x in atoms if x.get("protected")}
    may_drop = set(a.allow_protected_drop or [])
    for rel in cand:
        e = dest_error(root, rel, {s["rel"] for s in m["sources"]})
        if e:
            errs.append(e)
    for at in atoms:
        aid = at["id"]
        c = cov.get(aid)
        if not c:
            errs.append(f"{aid}: no coverage entry (LOST)")
            continue
        st = c.get("status")
        if st not in STATUSES:
            errs.append(f"{aid}: bad status {st}")
            continue
        if aid in protected and st in ("noise", "superseded", "archived"):
            if aid not in may_drop:
                errs.append(f"{aid}: PROTECTED atom cannot be {st} - ask the user, then pass --allow-protected-drop {aid}")
            else:
                warns.append(f"{aid}: PROTECTED atom leaves the live files as {st} by --allow-protected-drop")
        if st == "noise":
            if at.get("kind") not in ("noise", "narration"):
                errs.append(f"{aid}: status noise allowed only for kind noise/narration, not {at.get('kind')}")
            if at.get("literals"):
                errs.append(f"{aid}: noise atom carries literals {at['literals']}")
            continue
        if st == "superseded":
            sb = at.get("superseded_by") or c.get("by")
            if not sb or sb not in byid:
                errs.append(f"{aid}: superseded without valid 'by' atom")
            elif cov.get(sb, {}).get("status") in (None, "superseded", "noise"):
                errs.append(f"{aid}: superseding atom {sb} is not itself preserved")
            if not c.get("evidence"):
                errs.append(f"{aid}: superseded needs evidence (date/ruling that overrides)")
            continue
        tgt, ex = c.get("target"), c.get("excerpt", "")
        pool, npool = (arch, narch) if st == "archived" else (cand, ncand)
        if tgt not in pool:
            errs.append(f"{aid}: target {tgt} not in {'archive' if st=='archived' else 'candidate'}")
            continue
        if not ex.strip() or norm(ex) not in npool[tgt]:
            errs.append(f"{aid}: excerpt not found in {tgt}")
        for lit in at.get("literals", []):
            if norm(lit) not in npool[tgt]:
                errs.append(f"{aid}: literal missing in {tgt}: {lit!r}")
        if aid in protected and norm(at["quote"]) not in npool[tgt]:
            errs.append(f"{aid}: PROTECTED atom not verbatim in {tgt}")
        if st == "archived" and at.get("kind") in ("rule", "procedure") and not c.get("reason"):
            errs.append(f"{aid}: archiving an operative {at.get('kind')} needs a reason")
        if st == "moved" and m.get("always_loaded") and tgt not in m["always_loaded"]:
            base = Path(tgt).name
            if not any(base in cand.get(al, "") for al in m["always_loaded"]):
                errs.append(f"{aid}: moved to {tgt} but no always-loaded file points to it (unreachable)")
    extra = set(cov) - set(byid)
    if extra:
        errs.append(f"coverage has unknown atom ids: {sorted(extra)[:20]}")
    # json structure
    for rel, txt in cand.items():
        if rel.endswith(".json"):
            try:
                new = json.loads(txt)
            except json.JSONDecodeError as e:
                errs.append(f"{rel}: invalid JSON {e}")
                continue
            orig = run / "originals" / rel
            if orig.exists():
                old = json.loads(read(orig))
                miss = json_keys(old) - json_keys(new)
                if miss:
                    errs.append(f"{rel}: JSON keys removed {sorted(miss)[:15]}")
                lo, ln_ = json_leaves(old), json_leaves(new)
                for k, v in lo.items():
                    if k in ln_ and ln_[k] != v:
                        if isinstance(v, str) and isinstance(ln_[k], str):
                            warns.append(f"{rel}{k}: string value rewritten - needs atom coverage")
                        else:
                            errs.append(f"{rel}{k}: non-string value changed {v!r} -> {ln_[k]!r}")
    # unsupported additions: candidate lines not backed by any excerpt
    ex_by_t = {}
    for c in cov.values():
        if c.get("target") in cand:
            ex_by_t.setdefault(c["target"], []).append(norm(c.get("excerpt", "")))
    for rel, txt in cand.items():
        needles = sorted(ex_by_t.get(rel, []), key=len, reverse=True)
        orig_t = norm(read(run / "originals" / rel)) if (run / "originals" / rel).exists() else ""
        unbacked = []
        for ln in txt.split("\n"):
            r = residual(ln, needles)
            if len(r) > 12 and norm(ln) not in orig_t:
                unbacked.append(ln.strip()[:120])
        if unbacked:
            warns.append({rel: unbacked[:25], "count": len(unbacked)})
    before = m["total_chars"]
    after = sum(chars(v) for k, v in cand.items())
    replaced = {s["rel"] for s in m["sources"]} & set(cand)
    untouched = sum(s["chars"] for s in m["sources"] if s["rel"] not in cand)
    always_before = sum(s["chars"] for s in m["sources"] if s["rel"] in m.get("always_loaded", []))
    always_after = sum(chars(cand[x]) if x in cand else 0 for x in m.get("always_loaded", []))
    metrics = {"chars_before": before, "chars_after_candidates": after,
               "chars_untouched_sources": untouched, "replaced_files": len(replaced),
               "always_loaded_before": always_before, "always_loaded_after": always_after,
               "archive_chars": sum(chars(v) for v in arch.values())}
    if before and (after + untouched) / before < a.floor and not a.allow_below_floor:
        warns.append(f"result below floor {a.floor:.0%} of original - justify or raise; pass --allow-below-floor")
    counts = {}
    for c in cov.values():
        counts[c.get("status")] = counts.get(c.get("status"), 0) + 1
    if not errs:
        write_pass(run, "gate.pass.json", fp)
    emit({"atoms": len(atoms), "status_counts": counts, "metrics": metrics,
          "errors": errs[:300], "error_count": len(errs), "warnings": warns}, not errs)


# ---------------------------------------------------------------- review
def cmd_check_review(a):
    run = Path(a.run).resolve()
    atoms = load_atoms(run)
    (run / "review.pass.json").unlink(missing_ok=True)
    fp = fingerprint(run, "review.json")
    rv = json.loads(read(run / "review.json"))
    errs = []
    if rv.get("reviewer_mode") != "independent-read-only":
        errs.append("reviewer_mode must be independent-read-only")
    per = {x.get("id"): x for x in rv.get("atoms", [])}
    for at in atoms:
        r = per.get(at["id"])
        if not r:
            errs.append(f"{at['id']}: not reviewed")
        elif r.get("verdict") not in ("PRESERVED", "WEAKENED", "LOST", "ALTERED", "OK_NOISE", "OK_SUPERSEDED"):
            errs.append(f"{at['id']}: bad verdict {r.get('verdict')}")
        elif r["verdict"] in ("WEAKENED", "LOST", "ALTERED"):
            errs.append(f"{at['id']}: {r['verdict']} - {r.get('note','')}")
    for x in rv.get("unsupported_additions", []):
        errs.append(f"UNSUPPORTED ADDITION: {x}")
    for x in rv.get("cross_rule_conflicts", []):
        errs.append(f"CONFLICT introduced: {x}")
    if not errs:
        write_pass(run, "review.pass.json", fp)
    emit({"reviewed": len(per), "errors": errs[:300], "error_count": len(errs)}, not errs)


# ---------------------------------------------------------------- apply / restore
def cmd_apply(a):
    run = Path(a.run).resolve()
    m = load_manifest(run)
    root = Path(m["root"])
    if not a.confirm:
        die("apply needs --confirm (after gate PASS, review PASS and user OK)")
    for s in m["sources"]:
        if sha((root / s["rel"]).read_bytes()) != s["sha256"]:
            die(f"DRIFT: {s['rel']} changed since snapshot - re-run from snapshot")
    if not pass_ok(run, "gate.pass.json", fingerprint(run)):
        die("no gate PASS for the current files - run gate again")
    if not pass_ok(run, "review.pass.json", fingerprint(run, "review.json")):
        die("no check-review PASS for the current files - run the review again")
    # every destination is checked before the first write
    sources = {s["rel"] for s in m["sources"]}
    cands = {p.relative_to(run / "candidate").as_posix() for p in (run / "candidate").rglob("*") if p.is_file()}
    errs = [e for e in (dest_error(root, rel, sources) for rel in sorted(cands)) if e]
    if not a.archive_dir and any(p.is_file() for p in (run / "archive").rglob("*")):
        die("nothing written: the run has archived files - pass --archive-dir so they are not lost")
    if a.archive_dir:
        a.archive_dir = rel_ok(a.archive_dir)
        for p in sorted((run / "archive").rglob("*")):
            if p.is_file():
                rel = (Path(a.archive_dir) / p.relative_to(run / "archive")).as_posix()
                e = f"{rel}: also a candidate file" if rel in cands else dest_error(root, rel, set())
                if e:
                    errs.append(e)
    if errs:
        die("nothing written: " + "; ".join(errs))
    ops = []
    for p in sorted((run / "candidate").rglob("*")):
        if p.is_file():
            rel = p.relative_to(run / "candidate").as_posix()
            dst = root / rel
            existed = dst.exists()
            dst.parent.mkdir(parents=True, exist_ok=True)
            fd, tmp = tempfile.mkstemp(dir=dst.parent, prefix=".lc-")  # exclusive, unpredictable name
            with os.fdopen(fd, "wb") as fh:
                fh.write(p.read_bytes())
            if existed:
                shutil.copymode(dst, tmp)
            else:
                os.chmod(tmp, 0o644)
            os.replace(tmp, dst)
            ops.append({"rel": rel, "existed": existed, "new_sha256": sha(dst.read_bytes())})
    for p in sorted((run / "archive").rglob("*")):
        if p.is_file() and a.archive_dir:
            rel = p.relative_to(run / "archive").as_posix()
            dst = root / a.archive_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, dst)
            ops.append({"rel": (Path(a.archive_dir) / rel).as_posix(), "existed": False,
                        "new_sha256": sha(dst.read_bytes())})
    (run / "applied.json").write_text(json.dumps({"applied": datetime.now(timezone.utc).isoformat(),
                                                  "ops": ops}, indent=1), "utf-8")
    emit({"applied": ops, "restore": f"lc.py restore --run {run} --confirm"}, True)


def cmd_restore(a):
    run = Path(a.run).resolve()
    m = load_manifest(run)
    root = Path(m["root"])
    ap = json.loads(read(run / "applied.json"))
    plan, errs = [], []
    for op in ap["ops"]:
        dst = root / op["rel"]
        if dst.exists() and sha(dst.read_bytes()) != op["new_sha256"]:
            errs.append(f"{op['rel']} changed after apply - refusing")
        if op["existed"] and not (run / "originals" / op["rel"]).exists():
            errs.append(f"{op['rel']} was overwritten but has no original in the run dir - cannot restore")
        plan.append(op["rel"])
    if errs or not a.confirm:
        emit({"plan": plan, "errors": errs, "note": "dry run; add --confirm"}, not errs and not a.confirm)
    for op in ap["ops"]:
        dst = root / op["rel"]
        orig = run / "originals" / op["rel"]
        if orig.exists():
            shutil.copyfile(orig, dst)
        elif not op["existed"] and dst.exists():
            dst.rename(dst.with_name(dst.name + ".lc-removed"))
    emit({"restored": plan}, True)


def main():
    ap = argparse.ArgumentParser(prog="lc.py")
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("snapshot"); s.add_argument("--root", required=True); s.add_argument("--run", required=True)
    s.add_argument("--always-loaded", action="append"); s.add_argument("--allow-run-inside-root", action="store_true")
    s.add_argument("files", nargs="+"); s.set_defaults(f=cmd_snapshot)
    s = sp.add_parser("check-atoms"); s.add_argument("--run", required=True); s.set_defaults(f=cmd_check_atoms)
    s = sp.add_parser("gate"); s.add_argument("--run", required=True)
    s.add_argument("--floor", type=float, default=0.5); s.add_argument("--allow-below-floor", action="store_true")
    s.add_argument("--allow-protected-drop", action="append", metavar="ATOM_ID")
    s.set_defaults(f=cmd_gate)
    s = sp.add_parser("check-review"); s.add_argument("--run", required=True); s.set_defaults(f=cmd_check_review)
    s = sp.add_parser("apply"); s.add_argument("--run", required=True); s.add_argument("--confirm", action="store_true")
    s.add_argument("--archive-dir"); s.set_defaults(f=cmd_apply)
    s = sp.add_parser("restore"); s.add_argument("--run", required=True); s.add_argument("--confirm", action="store_true")
    s.set_defaults(f=cmd_restore)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
