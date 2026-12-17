#!/usr/bin/env python3
"""Initialize a new project from a domain example in 00_PROJECT_TEMPLATES.

Copies the chosen example, substitutes {{PROJECT_NAME}}, and symlinks the
central SYSTEM_INVENTORY.md into <target>/docs/.

  python3 init_project.py --name MY_PROJECT --domain media --target /path/to/new
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]  # 00_PROJECT_TEMPLATES root
DOMAINS = {
    "software": "01_software_engineering",
    "media": "02_design_and_media",
    "infra": "03_infrastructure_and_sysadmin",
}
TEXT_EXT = {".md", ".txt", ".yml", ".yaml", ".sh", ".py", ".xml",
            ".json", ".cfg", ".ini", ".mk"}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Bootstrap a project from a template.")
    ap.add_argument("--name", required=True, help="project name (replaces {{PROJECT_NAME}})")
    ap.add_argument("--domain", required=True, choices=list(DOMAINS))
    ap.add_argument("--target", required=True, help="path for the new project")
    ap.add_argument("--force", action="store_true", help="allow copying into a non-empty dir")
    args = ap.parse_args(argv)

    src = REPO / "examples" / DOMAINS[args.domain]
    dst = Path(args.target).expanduser().resolve()
    if not src.is_dir():
        print(f"ERROR: example not found: {src}", file=sys.stderr)
        return 1
    if dst.exists() and any(dst.iterdir()) and not args.force:
        print(f"ERROR: target not empty: {dst} (use --force to override)", file=sys.stderr)
        return 1
    dst.mkdir(parents=True, exist_ok=True)

    copied = 0
    for path in sorted(src.rglob("*")):
        if path.is_dir():
            continue
        out = dst / path.relative_to(src)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, out)
        copied += 1

    replaced = 0
    for path in dst.rglob("*"):
        if path.is_file() and (path.suffix in TEXT_EXT or path.name == "Makefile"):
            try:
                text = path.read_text(encoding="utf-8")
            except Exception:
                continue
            new = text.replace("{{PROJECT_NAME}}", args.name)
            if new != text:
                path.write_text(new, encoding="utf-8")
                replaced += 1

    inv = REPO / "SYSTEM_INVENTORY.md"
    if inv.is_file():
        docs = dst / "docs"
        docs.mkdir(exist_ok=True)
        link = docs / "SYSTEM_INVENTORY.md"
        if link.exists() or link.is_symlink():
            link.unlink()
        rel = os.path.relpath(inv, docs)
        try:
            link.symlink_to(rel)
            print(f"[init] linked SYSTEM_INVENTORY.md -> {rel}")
        except OSError:
            shutil.copy2(inv, link)
            print("[init] symlink unsupported; copied SYSTEM_INVENTORY.md instead")

    print(f"[init] created {copied} files in {dst} (domain={args.domain})")
    print(f"[init] replaced {{{{PROJECT_NAME}}}} in {replaced} files")
    print("[init] remaining {{...}} placeholders are for you to fill in.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
