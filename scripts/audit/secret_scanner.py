#!/usr/bin/env python3
"""Secret scanner for the Enterprise AI Project Template (stdlib only).

Detects leaked credentials and hardcoded secrets in text files:
  - API keys: sk-... (OpenAI-style), gh[pousr]_ (GitHub), github_pat_ (fine-grained
    PAT), AKIA... (AWS), AIza... (Google), xox*- (Slack)
  - PEM private-key headers
  - hardcoded `password|secret|api_key|token = "..."` assignments (placeholder-safe)

Ignore directives: a line (or the line directly above it) containing
`secret-scan: ignore` skips that line; `secret-scan: ignore-file` skips the file.

Modes
  (default)      scan the repository tree; exit 1 when findings exist
  --staged       scan only `git diff --cached` added/modified files (pre-commit)
  --interactive  on a TTY: show the masked finding and offer
                 [1] Ignore once · [2] Append ignore comment · [3] Abort.
                 Without a TTY it falls back to non-interactive (never blocks CI).

Exit codes: 0 clean · 1 findings/abort · 2 usage or git error.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
MAX_BYTES = 1_000_000
IGNORE = "secret-scan: ignore"

PATTERNS = [
    ("openai-style key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{16,}")),
    ("github token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}")),
    ("github fine-grained PAT", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}")),
    ("aws access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google api key", re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}")),
    ("slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}")),
    ("private key header", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    ("hardcoded secret", re.compile(
        r"(?i)\b(?:password|passwd|secret|api[_-]?key|access[_-]?token|auth[_-]?token)"
        r"\s*[:=]\s*[\"']([^\"'\s]{8,})[\"']")),
]
PLACEHOLDER_HINTS = ("${", "<", "\u00ab", "\u2026", "changeme", "change_me", "example",
                     "placeholder", "your-", "your_", "xxxx", "****", "redacted",
                     "dummy", "sample", "0000", "none", "null", "false", "true")
def is_placeholder(value):
    low = value.lower()
    return any(hint in low for hint in PLACEHOLDER_HINTS)


def mask(value):
    if len(value) <= 10:
        return value[:2] + "\u2026" + value[-1:]
    return value[:6] + "\u2026" + value[-4:]


def iter_candidates(root):
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file() or path.stat().st_size > MAX_BYTES:
            continue
        yield path


def scan_text(rel, text):
    findings = []
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        previous = lines[number - 2] if number >= 2 else ""
        if IGNORE in line or IGNORE in previous:
            continue
        for kind, pattern in PATTERNS:
            for match in pattern.finditer(line):
                if pattern.groups and is_placeholder(match.group(1)):
                    continue
                findings.append({"file": rel, "line": number, "kind": kind,
                                 "masked": mask(match.group(0))})
                break
    return findings


def scan_files(root, paths):
    findings = []
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if "secret-scan: ignore-file" in text:
            continue
        try:
            rel = path.resolve().relative_to(root).as_posix()
        except ValueError:
            rel = str(path)
        findings.extend(scan_text(rel, text))
    return findings


def git_staged_files(root):
    try:
        out = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"],
                             cwd=str(root), capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError) as exc:
        print("ERROR: --staged needs a git repository with staged changes (%s)" % exc)
        return None
    return [root / line.strip() for line in out.stdout.splitlines() if line.strip()]


def append_ignore(path, line_no):
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (UnicodeDecodeError, OSError):
        return False
    if line_no < 1 or line_no > len(lines):
        return False
    marker = (" <!-- secret-scan: ignore -->" if path.suffix == ".md"
              else "  # secret-scan: ignore")
    lines[line_no - 1] = lines[line_no - 1] + marker
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return True


def run_interactive(root, findings):
    remaining = []
    for finding in findings:
        print("\n%s:%d  [%s]" % (finding["file"], finding["line"], finding["kind"]))
        print("  masked: %s" % finding["masked"])
        choice = ""
        while choice not in ("1", "2", "3"):
            try:
                choice = input("  [1] Ignore once  [2] Append ignore comment  [3] Abort > ").strip()
            except (EOFError, KeyboardInterrupt):
                choice = "3"
        if choice == "1":
            continue
        if choice == "2":
            path = root / finding["file"]
            if append_ignore(path, finding["line"]):
                print("  appended ignore comment to %s:%d" % (finding["file"], finding["line"]))
            else:
                print("  could not edit %s - kept as finding" % finding["file"])
                remaining.append(finding)
            continue
        print("aborted by human - no further scanning")
        return None
    return remaining


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Scan for leaked secrets and hardcoded credentials.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    parser.add_argument("--staged", action="store_true",
                        help="scan only git-staged changes (pre-commit)")
    parser.add_argument("--interactive", action="store_true",
                        help="human mode: masked finding + [1] ignore / [2] comment / [3] abort")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if args.staged:
        paths = git_staged_files(root)
        if paths is None:
            return 2
        scope = "staged files (%d)" % len(paths)
    else:
        paths = list(iter_candidates(root))
        scope = "repository tree (%d files)" % len(paths)

    findings = scan_files(root, paths)
    print("secret scan: %s - %d finding(s)" % (scope, len(findings)))

    interactive = args.interactive
    if interactive and not sys.stdin.isatty():
        print("note: --interactive requires a TTY; falling back to non-interactive mode")
        interactive = False

    if interactive and findings:
        findings = run_interactive(root, findings)
        if findings is None:
            return 1
        print("after human review: %d finding(s) remain" % len(findings))

    for finding in findings:
        print("FINDING [%s] %s:%d - %s"
              % (finding["kind"], finding["file"], finding["line"], finding["masked"]))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
