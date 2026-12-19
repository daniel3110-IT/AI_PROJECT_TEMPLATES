#!/usr/bin/env python3
"""Human-in-the-Loop Decision Gate advisor (AGENTS.md §2c, stdlib only).

Presents 2-4 concrete, cost-annotated options with one [RECOMMENDED] choice and
records the human's decision as a ready-to-paste constraint snippet:

    Selected Option: <name> | Approved Budget: <budget>

Categories
  ai     model tier / routing options (85/12/3: cheap worker, medium, frontier)
  infra  execution/hosting options (local bare-metal, budget VPS, managed cloud)
  tier   project complexity tier (T1 MVP ... T4 enterprise)

Modes
  (default on a TTY, or --interactive)
         numbered menu: pick an option, enter the approved budget, get the snippet
  --category <ai|infra|tier> [--json] [--choice N] [--budget TEXT]
         non-interactive for CI/agents; --json prints the option set + recommendation
  no TTY and no --category -> usage error (exit 2)

Exit codes: 0 ok · 2 usage.
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys

CATEGORIES = {
    "ai": [
        {"name": "Cheap / Flash worker (85 %)", "best_for": "bulk coding, configs, scripts, TDD loops",
         "est_cost": "~$0.02 in / $0.45 out per 1M tokens", "recommended": True},
        {"name": "Medium / Reasoning (12 %)", "best_for": "architecture planning, refactors, security audit",
         "est_cost": "~$0.90 in / $1.50 out per 1M tokens", "recommended": False},
        {"name": "Frontier (<= 3 %)", "best_for": "critical migrations, hard bugs — evidence required",
         "est_cost": "~$1.43 in / $4.28 out per 1M tokens", "recommended": False},
    ],
    "infra": [
        {"name": "Local bare-metal / Proxmox", "best_for": "self-hosted services, dev, homelab; full control",
         "est_cost": "$0/mo marginal (owned hardware)", "recommended": True},
        {"name": "Budget VPS", "best_for": "small public service, low ops effort",
         "est_cost": "$5-$15/mo", "recommended": False},
        {"name": "Managed cloud", "best_for": "compliance, HA, managed backups, team scale",
         "est_cost": "$50+/mo", "recommended": False},
    ],
    "tier": [
        {"name": "Tier 1 - Simple / MVP", "best_for": "1 app, 1 DB, few screens",
         "est_cost": "lowest; gate: lint + smoke", "recommended": True},
        {"name": "Tier 2 - Standard full-stack", "best_for": "API, auth, migrations, CI",
         "est_cost": "moderate; gate: unit + API contract", "recommended": False},
        {"name": "Tier 3 - Multi-service", "best_for": "services, workers, cache, SLAs",
         "est_cost": "higher; gate: + integration + layout", "recommended": False},
        {"name": "Tier 4 - Enterprise", "best_for": "distributed, HA, zero-downtime",
         "est_cost": "highest; gate: + staging parity + canary", "recommended": False},
    ],
}
def recommended_index(category):
    return next(i for i, opt in enumerate(CATEGORIES[category]) if opt["recommended"])


def print_options(category):
    print("Decision Gate - category: %s" % category)
    print("  Option | Best For | Est. Cost | Recommendation")
    for index, opt in enumerate(CATEGORIES[category], 1):
        mark = "[RECOMMENDED]" if opt["recommended"] else "not recommended"
        print("%d. %s  %s" % (index, opt["name"], mark))
        print("   best for : %s" % opt["best_for"])
        print("   est cost : %s" % opt["est_cost"])


def build_snippet(category, option, budget):
    return ("Decision Gate: category=%s - date=%s - human-approved (AGENTS.md §2c)\n"
            "Selected Option: %s | Approved Budget: %s"
            % (category, datetime.date.today().isoformat(), option["name"], budget))


def run_interactive(preset_category=None):
    category = preset_category
    while category not in CATEGORIES:
        print("Select a decision category:")
        print("  [1] ai    - model tier / routing")
        print("  [2] infra - local vs VPS vs managed cloud")
        print("  [3] tier  - project complexity tier")
        try:
            choice = input("Category > ").strip()
        except (EOFError, KeyboardInterrupt):
            return 0
        if choice == "1":
            category = "ai"
        elif choice == "2":
            category = "infra"
        elif choice == "3":
            category = "tier"
        elif choice in ("0", "q", ""):
            print("cancelled - no decision recorded")
            return 0
    print_options(category)
    options = CATEGORIES[category]
    default = recommended_index(category) + 1
    try:
        raw = input("Choose option 1-%d [Enter = %d, recommended] > "
                    % (len(options), default)).strip()
    except (EOFError, KeyboardInterrupt):
        raw = ""
    if raw == "":
        chosen = default
    elif raw.isdigit() and 1 <= int(raw) <= len(options):
        chosen = int(raw)
    else:
        print("invalid choice - aborting, no decision recorded")
        return 2
    option = options[chosen - 1]
    try:
        budget = input("Approved budget (e.g. $10/mo or 20k tokens) [Enter = %s] > "
                       % option["est_cost"]).strip()
    except (EOFError, KeyboardInterrupt):
        budget = ""
    if not budget:
        budget = option["est_cost"]
    print("\n--- Constraint snippet (paste into the task / ADR) ---")
    print(build_snippet(category, option, budget))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Human-in-the-Loop Decision Gate advisor (AGENTS.md §2c).")
    parser.add_argument("--category", choices=sorted(CATEGORIES),
                        help="decision category (non-interactive)")
    parser.add_argument("--interactive", action="store_true", help="force the interactive menu")
    parser.add_argument("--json", action="store_true", help="machine-readable option set")
    parser.add_argument("--choice", type=int, help="non-interactive: selected 1-based option index")
    parser.add_argument("--budget", default="", help="non-interactive: approved budget text")
    args = parser.parse_args(argv)

    if args.interactive and not sys.stdin.isatty():
        print("note: --interactive requires a TTY; falling back to non-interactive mode")
        args.interactive = False

    if args.category and not args.interactive:
        options = CATEGORIES[args.category]
        rec = recommended_index(args.category)
        if args.json and args.choice is None:
            print(json.dumps({"category": args.category, "recommended_index": rec + 1,
                              "human_decision_required": True, "options": options}, indent=2))
            return 0
        if args.choice is not None:
            if not 1 <= args.choice <= len(options):
                print("ERROR: --choice must be 1-%d" % len(options))
                return 2
            option = options[args.choice - 1]
            print(build_snippet(args.category, option, args.budget or option["est_cost"]))
            return 0
        print_options(args.category)
        print("\nnote: the human decides (AGENTS.md §2c). Use --choice N --budget <text> to record it.")
        return 0

    if not sys.stdin.isatty():
        print("ERROR: no TTY and no --category; use --category <ai|infra|tier> [--json]")
        return 2
    return run_interactive(args.category)


if __name__ == "__main__":
    sys.exit(main())
