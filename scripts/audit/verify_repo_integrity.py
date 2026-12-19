#!/usr/bin/env python3
"""Repository integrity audit for the Enterprise AI Project Template (stdlib only).

Checks
  1. Broken relative Markdown links                                        [link]
  2. Role-count consistency: roles/ files vs EXPERT_ROLES.md, README.md,
     TEMPLATE_INDEX.md and roles/_routing_matrix.md §2 rows                [count]
  3. English-only heuristic: German umlauts / stop-words outside fenced
     code blocks and inline code                                           [i18n]
  4. Unregistered artifacts: workflows, skills, blueprints, adr, tiers,
     scripts/audit and .github/workflows missing from TEMPLATE_INDEX.md    [index]

Modes
  (default)      report; exit 1 when errors exist
  --strict       warnings fail too (exit 1) — used by CI
  --interactive  on a TTY: prints fix hints and asks `[y/N]` to auto-sync the
                 role counts in EXPERT_ROLES.md / README.md / TEMPLATE_INDEX.md.
                 Without a TTY it falls back to non-interactive (never blocks CI).

Exit codes: 0 clean · 1 findings (--strict: warnings included) · 2 usage.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
SKIP_NAMES = {"README.md", "_manifest.md"}

GERMAN_WORDS = [
    "nicht", "und", "werden", "wird", "oder", "aber", "auch", "sich", "auf", "kann",
    "muss", "soll", "wenn", "durch", "gegen", "ohne", "unter", "zwischen", "beim",
    "vom", "zum", "zur", "einer", "eines", "einem", "einen", "diese", "dieser",
    "dieses", "nur", "noch", "schon", "sehr", "mehr", "alle", "allen", "wurde",
    "wurden", "haben", "hatte", "sind", "waren", "bitte", "danke", "hinweis",
    "anleitung", "beispiel", "datei", "ordner",
]
UMLAUT_RE = re.compile(r"[\u00e4\u00f6\u00fc\u00c4\u00d6\u00dc\u00df]")
GERMAN_RE = re.compile(r"\b(" + "|".join(GERMAN_WORDS) + r")\b", re.IGNORECASE)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"^\s*```")
INLINE_CODE_RE = re.compile(r"`[^`]*`")


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, code, where, message):
        self.errors.append((code, where, message))

    def warning(self, code, where, message):
        self.warnings.append((code, where, message))

    def emit(self):
        for code, where, msg in self.errors:
            print("ERROR [%s] %s: %s" % (code, where, msg))
        for code, where, msg in self.warnings:
            print("WARN  [%s] %s: %s" % (code, where, msg))
        print("summary: %d error(s), %d warning(s)"
              % (len(self.errors), len(self.warnings)))
def iter_files(root, suffix):
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix == suffix:
            yield path


def strip_code(text):
    """Yield (line_no, line) for lines outside fences, inline code removed."""
    in_fence = False
    for number, line in enumerate(text.splitlines(), 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        yield number, INLINE_CODE_RE.sub("", line)


def role_files(root):
    rdir = root / "roles"
    if not rdir.is_dir():
        return []
    return [p for p in rdir.rglob("*.md")
            if p.name not in ("README.md", "_routing_matrix.md")]


def routing_rows(root):
    matrix = root / "roles" / "_routing_matrix.md"
    if not matrix.is_file():
        return []
    rows = []
    for line in matrix.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and all(c in ("\u2705", "opt", "\u2013") for c in cells[1:5]):
            rows.append(cells)
    return rows


def check_links(root, rep):
    for md in iter_files(root, ".md"):
        text = md.read_text(encoding="utf-8")
        rel = md.relative_to(root).as_posix()
        for number, line in strip_code(text):
            for match in LINK_RE.finditer(line):
                target = match.group(1).strip()
                if not target or target.startswith(("http://", "https://", "mailto:", "#", "<")):
                    continue
                path_part = target.split("#", 1)[0]
                if not path_part:
                    continue
                if not (md.parent / path_part).resolve().exists():
                    rep.error("link", "%s:%d" % (rel, number),
                              "broken relative link -> %s" % target)


def check_counts(root, rep, actual):
    claims = [
        ("EXPERT_ROLES.md", re.compile(r"roster of (\d+) domain experts", re.I)),
        ("EXPERT_ROLES.md", re.compile(r"\*\*(\d+) personas\*\*")),
        ("README.md", re.compile(r"Roster of \*\*(\d+)\*\* expert personas")),
        ("README.md", re.compile(r"T4: all (\d+)")),
        ("TEMPLATE_INDEX.md", re.compile(r"`roles/\*`[^\n]*?all (\d+)")),
    ]
    for filename, pattern in claims:
        path = root / filename
        if not path.is_file():
            continue
        for match in pattern.finditer(path.read_text(encoding="utf-8")):
            if int(match.group(1)) != actual:
                rep.error("count", filename,
                          "says %s personas but roles/ contains %d persona files"
                          % (match.group(1), actual))
    rows = routing_rows(root)
    if rows and len(rows) != actual:
        rep.error("count", "roles/_routing_matrix.md",
                  "\u00a72 lists %d persona rows but roles/ contains %d persona files"
                  % (len(rows), actual))


def auto_sync_counts(root, actual):
    edits = {
        "EXPERT_ROLES.md": [
            (re.compile(r"(roster of )\d+( domain experts)", re.I), r"\g<1>%d\g<2>" % actual),
            (re.compile(r"\*\*\d+ personas\*\*"), "**%d personas**" % actual),
        ],
        "README.md": [
            (re.compile(r"(Roster of \*\*)\d+(\*\* expert personas)"), r"\g<1>%d\g<2>" % actual),
            (re.compile(r"(T4: all )\d+"), r"\g<1>%d" % actual),
        ],
        "TEMPLATE_INDEX.md": [
            (re.compile(r"(`roles/\*`[^\n]*?all )\d+"), r"\g<1>%d" % actual),
        ],
    }
    changed = []
    for filename, rules in edits.items():
        path = root / filename
        if not path.is_file():
            continue
        before = path.read_text(encoding="utf-8")
        after = before
        for pattern, replacement in rules:
            after = pattern.sub(replacement, after)
        if after != before:
            path.write_text(after, encoding="utf-8")
            changed.append(filename)
    return changed
def check_i18n(root, rep, per_file_limit=10):
    for md in iter_files(root, ".md"):
        raw = md.read_text(encoding="utf-8")
        if any("lang-scan: ignore" in line for line in raw.splitlines()[:5]):
            continue
        rel = md.relative_to(root).as_posix()
        reported = 0
        for number, line in strip_code(raw):
            if "lang-scan: ignore" in line:
                continue
            hits = UMLAUT_RE.findall(line) + GERMAN_RE.findall(line)
            if not hits:
                continue
            reported += 1
            if reported <= per_file_limit:
                rep.warning("i18n", "%s:%d" % (rel, number),
                            "possible non-English text: %s" % ", ".join(sorted(set(hits))))
        if reported > per_file_limit:
            rep.warning("i18n", rel, "%d more non-English line(s) suppressed"
                        % (reported - per_file_limit))


def check_index(root, rep):
    index = root / "TEMPLATE_INDEX.md"
    if not index.is_file():
        rep.error("index", "TEMPLATE_INDEX.md", "missing from repository root")
        return
    text = index.read_text(encoding="utf-8")
    candidates = []
    for pattern in ("workflows/*.md", "skills/*/SKILL.md", "adr/*.md", "tiers/*.md",
                    "scripts/audit/*", ".github/workflows/*", "adapters/*",
                    "examples/*/reference_run/*"):
        candidates.extend(p for p in root.glob(pattern) if p.is_file())
    blueprints = root / "blueprints"
    if blueprints.is_dir():
        candidates.extend(p for p in blueprints.rglob("*") if p.is_file())
    for path in sorted(set(candidates)):
        if path.name in SKIP_NAMES:
            continue
        rel = path.relative_to(root).as_posix()
        parts = rel.split("/")
        parent = "/".join(parts[:-1])
        top = parts[0]
        forms = {rel, top + "/*"}
        if parent:
            forms.update({parent + "/*", parent + "/"})
        # a referenced ancestor folder (depth >= 2) also registers nested files
        for depth in range(2, len(parts)):
            forms.add("/".join(parts[:depth]) + "/")
        if any(form in text for form in forms):
            continue
        rep.error("index", "TEMPLATE_INDEX.md", "unregistered artifact: %s" % rel)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Repository integrity audit: links, role counts, English-only, index coverage.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[2]),
                        help="repository root (default: two levels above this script)")
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors (exit 1)")
    parser.add_argument("--interactive", action="store_true",
                        help="human mode: fix hints and [y/N] role-count auto-sync")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if not (root / "roles").is_dir():
        print("ERROR: %s does not look like the template repository (no roles/)" % root)
        return 2
    actual = len(role_files(root))
    rep = Report()
    check_links(root, rep)
    check_counts(root, rep, actual)
    check_i18n(root, rep)
    check_index(root, rep)
    rep.emit()

    interactive = args.interactive
    if interactive and not sys.stdin.isatty():
        print("note: --interactive requires a TTY; falling back to non-interactive mode")
        interactive = False

    if interactive and any(code == "count" for code, _, _ in rep.errors):
        print("\nfix hint: role counts must equal the %d persona files under roles/." % actual)
        print("          files: EXPERT_ROLES.md, README.md, TEMPLATE_INDEX.md, roles/_routing_matrix.md")
        try:
            answer = input("Auto-sync role counts to %d personas? [y/N] " % actual)
        except (EOFError, KeyboardInterrupt):
            answer = ""
        if answer.strip().lower() == "y":
            changed = auto_sync_counts(root, actual)
            print("synced: %s" % (", ".join(changed) if changed else "nothing to change"))
            rep.errors = [e for e in rep.errors if e[0] != "count"]
            check_counts(root, rep, actual)
            print("re-check after sync:")
            rep.emit()
        else:
            print("left unchanged (no files modified)")

    failed = bool(rep.errors) or (args.strict and bool(rep.warnings))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
