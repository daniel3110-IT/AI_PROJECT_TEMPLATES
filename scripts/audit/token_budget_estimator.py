#!/usr/bin/env python3
"""Token & cost budget estimator for the Enterprise AI Project Template (stdlib only).

Estimates characters / words / tokens for files or folders (heuristic: ~4 chars per
token) and compares the result against the context budgets of TEMPLATE_INDEX.md §2:

    micro <= 3k · small <= 8k · feature <= 20k · review <= 30k tokens
    tier heuristic: T1 <= 8k · T2 <= 20k · T3 <= 30k · T4 <= 60k tokens

Cost mode (--cost) estimates USD across the three routing tiers using the dated
Dec 2026 reference prices (finops/reference/model-routing-recommendations.md):
cheap/flash worker, medium/reasoning, frontier. Output tokens are assumed at 20 %
of input tokens. Re-verify prices before relying on them.

Modes
  (default)      paths ... [--tier N] [--cost] [--json]; exit 1 when the estimate
                 exceeds 2x the applicable budget (the repository hard-stop rule)
  --interactive  numbered menu to simulate a context bundle and its cost before
                 starting a chat (asks for paths or simulates the budget ceiling).
                 Without a TTY it falls back to non-interactive.

Exit codes: 0 within budget · 1 over 2x budget · 2 usage.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
TEXT_SUFFIXES = {".md", ".txt", ".py", ".yml", ".yaml", ".json", ".sh", ".sql", ".php",
                 ".css", ".html", ".js", ".ts", ".toml", ".ini", ".conf", ".xml", ".csv"}

TASK_BUDGETS = {"micro": 3000, "small": 8000, "feature": 20000, "review": 30000}
TIER_BUDGETS = {1: 8000, 2: 20000, 3: 30000, 4: 60000}
TIER_NAMES = {1: "T1 simple MVP", 2: "T2 standard full-stack",
              3: "T3 multi-service", 4: "T4 enterprise"}

# dated Dec 2026 USD per 1M tokens (finops/reference/model-routing-recommendations.md)
COST_TIERS = [
    ("Cheap / Flash (worker)", 0.02, 0.45, "deepseek/deepseek-v4.1-flash-1214"),
    ("Medium / Reasoning", 0.90, 1.50, "deepseek/deepseek-v4-pro"),
    ("Frontier (rare)", 1.425, 4.275, "qwen/qwen4-max"),
]
OUTPUT_RATIO = 0.20
def estimate_text(text):
    chars = len(text)
    words = len(text.split())
    return {"chars": chars, "words": words, "tokens": max(1, math.ceil(chars / 4))}


def collect_paths(root, raw_paths):
    files = []
    for raw in raw_paths:
        path = Path(raw)
        if not path.is_absolute():
            path = root / raw
        if path.is_dir():
            files.extend(p for p in sorted(path.rglob("*"))
                         if p.is_file() and p.suffix in TEXT_SUFFIXES
                         and not any(part in SKIP_DIRS for part in p.parts))
        elif path.is_file():
            files.append(path)
    return files


def estimate_paths(root, raw_paths):
    files = collect_paths(root, raw_paths)
    total = {"chars": 0, "words": 0, "tokens": 0, "files": len(files)}
    per_file = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        est = estimate_text(text)
        total["chars"] += est["chars"]
        total["words"] += est["words"]
        total["tokens"] += est["tokens"]
        try:
            rel = path.resolve().relative_to(root).as_posix()
        except ValueError:
            rel = str(path)
        per_file.append({"path": rel, "tokens": est["tokens"]})
    return total, per_file


def task_class(tokens):
    for name in ("micro", "small", "feature", "review"):
        if tokens <= TASK_BUDGETS[name]:
            return name, TASK_BUDGETS[name]
    return "over-review", TASK_BUDGETS["review"]


def cost_table(tokens):
    out_tokens = max(200, round(tokens * OUTPUT_RATIO))
    rows = []
    for name, price_in, price_out, model in COST_TIERS:
        usd = (tokens * price_in + out_tokens * price_out) / 1_000_000
        rows.append({"tier": name, "model": model, "est_usd": round(usd, 6)})
    return rows


def print_report(total, per_file, tier, show_cost, as_json):
    name, budget = task_class(total["tokens"])
    applicable = TIER_BUDGETS[tier] if tier else budget
    costs = cost_table(total["tokens"]) if show_cost else []
    payload = {"files": total["files"], "chars": total["chars"], "words": total["words"],
               "tokens": total["tokens"], "task_class": name, "budget_tokens": applicable,
               "tier": tier, "tier_name": TIER_NAMES.get(tier),
               "within_budget": total["tokens"] <= applicable,
               "hard_stop_2x": total["tokens"] > 2 * applicable, "costs": costs,
               "file_estimates": per_file}
    if as_json:
        print(json.dumps(payload, indent=2))
        return payload
    print("files: %d | chars: %d | words: %d | est. tokens: %d"
          % (total["files"], total["chars"], total["words"], total["tokens"]))
    if total["tokens"] <= applicable:
        verdict = "within budget"
    elif total["tokens"] <= 2 * applicable:
        verdict = "OVER BUDGET (stop if > 2x)"
    else:
        verdict = "OVER 2x BUDGET - narrow the scope"
    print("task class: %s | budget: %d tokens | %s" % (name, applicable, verdict))
    for row in per_file[:15]:
        print("  %-52s %8d tokens" % (row["path"], row["tokens"]))
    if len(per_file) > 15:
        print("  ... %d more file(s)" % (len(per_file) - 15))
    if show_cost:
        out_tokens = max(200, round(total["tokens"] * OUTPUT_RATIO))
        print("\nEst. USD for this context (input %d tok, output %d tok):"
              % (total["tokens"], out_tokens))
        print("  %-26s %-34s %12s" % ("Tier", "Example model (Dec 2026)", "Est. USD"))
        for row in costs:
            print("  %-26s %-34s %12.6f" % (row["tier"], row["model"], row["est_usd"]))
        print("  note: dated Dec 2026 prices - re-verify before relying on them")
    return payload
def run_interactive(root):
    print("Context budget simulator - pick a bundle before starting a chat:\n")
    names = list(TASK_BUDGETS.items())
    for index, (name, budget) in enumerate(names, 1):
        print("  [%d] %-8s <= %6d tokens" % (index, name, budget))
    print("  [5] custom paths\n  [0] quit")
    try:
        choice = input("\nSelect bundle > ").strip()
    except (EOFError, KeyboardInterrupt):
        return 0
    if choice in ("0", ""):
        return 0
    ceiling = None
    if choice in ("1", "2", "3", "4"):
        bundle_name, ceiling = names[int(choice) - 1]
        raw = input("Paths (blank = simulate at the %s ceiling %d) > "
                    % (bundle_name, ceiling)).strip()
    elif choice == "5":
        raw = input("Paths (comma or space separated) > ").strip()
    else:
        print("invalid selection")
        return 2
    raw_paths = [p for p in raw.replace(",", " ").split() if p]
    if raw_paths:
        total, per_file = estimate_paths(root, raw_paths)
    elif ceiling:
        total = {"chars": ceiling * 4, "words": ceiling * 3, "tokens": ceiling, "files": 0}
        per_file = []
        print("simulating a context at the %d-token ceiling" % ceiling)
    else:
        print("no paths given")
        return 0
    try:
        raw_tier = input("Tier budget 1-4 (Enter = infer from task class) > ").strip()
    except (EOFError, KeyboardInterrupt):
        raw_tier = ""
    tier = int(raw_tier) if raw_tier in ("1", "2", "3", "4") else None
    payload = print_report(total, per_file, tier, True, False)
    print("\nBudget line for the task / hand-off:")
    print("Context Budget: %d tokens (%s) | cheap $%.6f / medium $%.6f / frontier $%.6f"
          % (total["tokens"], payload["task_class"],
             payload["costs"][0]["est_usd"],
             payload["costs"][1]["est_usd"],
             payload["costs"][2]["est_usd"]))
    return 1 if payload["hard_stop_2x"] else 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Estimate tokens and USD cost against the repository context budgets.")
    parser.add_argument("paths", nargs="*", help="files or folders to estimate")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    parser.add_argument("--tier", type=int, choices=[1, 2, 3, 4],
                        help="compare against TIER_BUDGETS[tier]")
    parser.add_argument("--cost", action="store_true",
                        help="estimate USD across cheap / medium / frontier tiers")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--interactive", action="store_true",
                        help="human mode: numbered bundle menu")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()

    if args.interactive or (not args.paths and not args.json and not args.tier):
        if not sys.stdin.isatty():
            if args.interactive:
                print("note: --interactive requires a TTY; falling back to non-interactive mode")
            else:
                parser.error("provide at least one path, or run --interactive")
        else:
            return run_interactive(root)

    if not args.paths:
        parser.error("provide at least one path, or run --interactive")
    total, per_file = estimate_paths(root, args.paths)
    payload = print_report(total, per_file, args.tier, args.cost, args.json)
    return 1 if payload["hard_stop_2x"] else 0


if __name__ == "__main__":
    sys.exit(main())
