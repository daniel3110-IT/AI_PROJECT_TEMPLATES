#!/usr/bin/env python3
"""Bootstrap a new project from this template (interactive wizard or CLI, stdlib only).

Copies ONLY what the chosen tier + domain need (tiers/scaling_matrix.md,
roles/_routing_matrix.md), substitutes {{PROJECT_NAME}}, installs the AI-IDE adapter(s),
pre-fills docs/finops/ledger.md and links SYSTEM_INVENTORY.md into <target>/docs/.

Interactive (default on a TTY; recommends tier + monthly cost, human decides - AGENTS.md §2c):
    python3 scripts/project_init/init_project.py --interactive
Non-interactive:
    python3 scripts/project_init/init_project.py --name MY_PROJECT --domain software \
        --tier 2 --ide claude --target /path/to/new/project [--force] [--dry-run]
"""
import argparse
import datetime
import os
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
EXAMPLES = {"software": "01_software_engineering",
            "design": "02_design_and_media",
            "media": "02_design_and_media",      # legacy alias for design
            "infra": "03_infrastructure_and_sysadmin"}
TEXT_EXT = {".md", ".txt", ".yml", ".yaml", ".sh", ".py", ".xml", ".json",
            ".cfg", ".ini", ".mk"}
IDE_TARGETS = {
    "claude": ("adapters/CLAUDE.md", "CLAUDE.md"),
    "cursor": ("adapters/.cursorrules", ".cursorrules"),
    "cline": ("adapters/.clinerules", ".clinerules"),
    "copilot": ("adapters/copilot-instructions.md", ".github/copilot-instructions.md"),
}
# dated Dec 2026 monthly USD estimates (finops/model-routing-table.md)
AI_RANGE = {1: (1, 5), 2: (5, 15), 3: (15, 45), 4: (30, 90)}
AI_CAP = {1: 5, 2: 15, 3: 45, 4: 90}
INFRA_CAP = {1: 0, 2: 10, 3: 40, 4: 150}
HOST_RANGE = {"local": (0, 0), "vps": (5, 15), "cloud": (50, 150)}
HOSTING = {"1": "local", "2": "vps", "3": "cloud"}
TIER_LABEL = {1: "T1 Simple / MVP", 2: "T2 Standard full-stack", 3: "T3 Multi-service",
              4: "T4 Enterprise"}
TIER_BEST = {1: "1 app, 1 DB, few screens", 2: "API, auth, migrations, CI", 3: "services, workers, cache, SLAs", 4: "distributed, HA, zero-downtime"}

ALWAYS = ["AGENTS.md", "adr/000-template.md", "tiers/scaling_matrix.md", "roles/_routing_matrix.md", "roles/README.md"]
TIER_DELTAS = {
    1: ["workflows/00-handoff-snapshot.md", "workflows/01-discovery-specification.md",
        "workflows/03-testing-verification.md", "workflows/04-debugging-postmortem.md",
        "workflows/05-vertical-slice-protocol.md", "finops/llm-token-optimization.md",
        "finops/model-routing-table.md", "skills/spec-writing/SKILL.md",
        "skills/debugging/SKILL.md", "blueprints/security/secrets-and-crypto.md",
        "blueprints/architecture/decoupling-core-integrations.md",
        "blueprints/architecture/database-migrations.md"],
    2: ["workflows/02-architecture-incremental.md", "blueprints/analysis/data-and-state-modeling.md",
        "blueprints/architecture/contract-first-design.md", "blueprints/architecture/rbac-auth.md",
        "blueprints/api/api-contract.md", "blueprints/frontend/frontend-architecture.md",
        "blueprints/backend/backend-architecture.md", "blueprints/security/security-headers.md",
        "blueprints/testing/test-pyramid.md", "blueprints/testing/layout-regression.md",
        "blueprints/cicd/pipeline-and-gates.md", "blueprints/cicd/commit-conventions.md",
        "finops/infrastructure-cost-control.md", "finops/cost-tracking-template.md",
        "skills/report-audit/SKILL.md", "skills/refactor/SKILL.md", "skills/testing/SKILL.md",
        "skills/finops/SKILL.md", "scripts/audit/verify_repo_integrity.py",
        "scripts/audit/secret_scanner.py", "scripts/audit/token_budget_estimator.py",
        "scripts/audit/decision_advisor.py", ".github/workflows/template-lint.yml"],
    3: ["blueprints/testing/integration-environments.md",
        "blueprints/infrastructure/docker-compose-hardened.yml",
        "blueprints/infrastructure/server-baseline-hardening.md"],
    4: ["blueprints/language-stacks/stack-agnostic-core.md",
        "blueprints/language-stacks/php-reference.md"],
}
ROLE_DELTAS = {
    1: ["engineering/senior-software-engineer.md", "design-ux/senior-ui-ux-designer.md",
        "strategy-management/senior-coordinator.md"],
    2: ["architecture/senior-principal-software-architect.md",
        "architecture/discovery-domain-analyst.md", "quality-docs/senior-documentation-specialist.md",
        "quality-docs/research-specialist.md"],
    3: ["architecture/senior-principal-system-architect.md", "engineering/senior-system-engineer.md",
        "engineering/senior-devops-engineer.md", "engineering/senior-ai-engineer.md",
        "engineering/ai-prompt-eval-engineer.md", "strategy-management/lead-senior-project-manager.md",
        "strategy-management/finops-controller.md", "quality-docs/lead-senior-audit-specialist.md",
        "quality-docs/security-hardening-auditor.md", "engineering/sre-disaster-recovery.md"],
    4: "ALL",
}
INFRA_ROLES = ["architecture/senior-principal-infrastructure-architect.md",
               "engineering/senior-infrastructure-engineer.md", "engineering/senior-system-engineer.md",
               "quality-docs/security-hardening-auditor.md", "engineering/sre-disaster-recovery.md"]
INFRA_T34 = ["engineering/network-edge-specialist.md"]
def norm_domain(domain):
    return "design" if domain == "media" else domain


def ide_list(ide):
    if ide == "all":
        return list(IDE_TARGETS)
    if ide in (None, "", "none"):
        return []
    return [ide]


def roles_for(tier, domain):
    if tier == 4:
        rels = [p.relative_to(REPO / "roles").as_posix()
                for p in sorted((REPO / "roles").rglob("*.md"))
                if p.name not in ("README.md", "_routing_matrix.md")]
    else:
        rels = []
        for step in range(1, tier + 1):
            rels.extend(ROLE_DELTAS[step])
    if domain == "infra":
        rels = [r for r in rels if not r.startswith("design-ux/")]
        rels += INFRA_ROLES
        if tier >= 3:
            rels += INFRA_T34
    elif domain == "design":
        rels.append("design-ux/lead-designer.md")
    out = []
    for rel in rels:
        if rel not in out:
            out.append(rel)
    return ["roles/" + rel for rel in out]


def build_plan(tier, domain, ide, i18n):
    srcs = list(ALWAYS)
    for step in range(1, tier + 1):
        srcs.extend(TIER_DELTAS[step])
    srcs.extend(roles_for(tier, domain))
    if i18n:
        if domain == "infra":
            print("[init] note: localization-i18n excluded for infra (English-only) - skipped")
        else:
            srcs.append("skills/localization-i18n/SKILL.md")
    if domain == "design": srcs.append("blueprints/frontend/opendesign-integration.md")
    pairs = []
    for rel in srcs:
        if (rel, rel) not in pairs:
            pairs.append((rel, rel))
    for name in ide_list(ide):
        pairs.append(IDE_TARGETS[name])
    return pairs


def copy_example(dst, domain, dry):
    src = REPO / "examples" / EXAMPLES[domain]
    written, count = [], 0
    for path in sorted(src.rglob("*")):
        if path.is_dir() or "reference_run" in path.parts:
            continue
        out = dst / path.relative_to(src)
        written.append(out)
        count += 1
        if not dry:
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, out)
    return written, count


def copy_plan(pairs, dst, dry):
    written, missing = [], []
    for src_rel, dst_rel in pairs:
        source = REPO / src_rel
        if not source.is_file():
            missing.append(src_rel)
            continue
        out = dst / dst_rel
        written.append(out)
        if not dry:
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, out)
    return written, missing


def substitute(written, name):
    count = 0
    for path in written:
        if path.suffix not in TEXT_EXT and path.name not in ("Makefile", ".cursorrules",
                                                             ".clinerules"):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        new = text.replace("{{PROJECT_NAME}}", name)
        if new != text:
            path.write_text(new, encoding="utf-8")
            count += 1
    return count


def init_ledger(dst, name, tier, hosting):
    tpl = (REPO / "finops" / "cost-tracking-template.md").read_text(encoding="utf-8")
    ai_cap = AI_CAP[tier]
    infra_cap = max(INFRA_CAP[tier], HOST_RANGE[hosting][0])
    today = datetime.date.today().isoformat()
    text = (tpl.replace("Project: <name>", "Project: %s" % name)
               .replace("Tier: T<N>", "Tier: T%d" % tier)
               .replace("Monthly AI/token ceiling:  <amount> <currency>",
                        "Monthly AI/token ceiling:  $%d/mo (tier default)" % ai_cap)
               .replace("Monthly infra ceiling:     <amount> <currency>",
                        "Monthly infra ceiling:     $%d/mo (hosting: %s)"
                        % (infra_cap, hosting))
               .replace("Start date:                YYYY-MM-DD",
                        "Start date:                %s" % today))
    out = dst / "docs" / "finops" / "ledger.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return out, ai_cap, infra_cap


def link_inventory(dst):
    inv = REPO / "SYSTEM_INVENTORY.md"
    if not inv.is_file():
        return
    docs = dst / "docs"
    docs.mkdir(exist_ok=True)
    link = docs / "SYSTEM_INVENTORY.md"
    if link.exists() or link.is_symlink():
        link.unlink()
    rel = os.path.relpath(inv, docs)
    try:
        link.symlink_to(rel)
        print("[init] linked SYSTEM_INVENTORY.md -> %s" % rel)
    except OSError:
        shutil.copy2(inv, link)
        print("[init] symlink unsupported; copied SYSTEM_INVENTORY.md instead")
def ask(prompt, default=""):
    try:
        raw = input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        return default
    return raw or default


def interactive_flow(args):
    print("\n== Bootstrap - Recommend + Estimate Costs, then YOU decide (AGENTS.md §2c) ==\n")
    name = args.name or ask("Project name [MY_PROJECT]: ", "MY_PROJECT")
    target = args.target or ask("Target directory [./%s]: " % name, "./%s" % name)
    print("1) Project complexity:  [1] simple MVP  [2] standard full-stack  "
          "[3] multi-service  [4] enterprise")
    pick = ask("   Choice [1]: ", "1")
    suggested = int(pick) if pick in ("1", "2", "3", "4") else 1
    print("2) Hosting:  [1] local / self-hosted (Proxmox, $0)  [2] budget VPS  "
          "[3] managed cloud")
    hosting = HOSTING.get(ask("   Choice [1]: ", "1"), "local")
    i18n = ask("3) Multi-language UI needed? [y/N]: ", "n").lower().startswith("y")
    raw_domain = args.domain or ask(
        "Domain: [1] software  [2] design/media  [3] infra  [1]: ", "1")
    domain = {"1": "software", "2": "design", "3": "infra"}.get(raw_domain, raw_domain)
    raw_ide = args.ide or ask(
        "IDE adapter: [1] claude [2] cursor [3] cline [4] copilot [5] all [0] none [0]: ", "0")
    ide = {"1": "claude", "2": "cursor", "3": "cline", "4": "copilot", "5": "all",
           "0": "none"}.get(raw_ide, raw_ide)

    print("\nTier options - estimated MONTHLY cost (infra + AI tokens, dated Dec 2026):")
    print("  %-24s %-32s %-14s %s" % ("Option", "Best For", "Est. Cost", "Recommendation"))
    for tier in (1, 2, 3, 4):
        lo = AI_RANGE[tier][0] + HOST_RANGE[hosting][0]
        hi = AI_RANGE[tier][1] + HOST_RANGE[hosting][1]
        verdict = "[RECOMMENDED]" if tier == suggested else "not recommended"
        print("  %d. %-21s %-32s %-14s %s"
              % (tier, TIER_LABEL[tier], TIER_BEST[tier], "$%d-$%d/mo" % (lo, hi), verdict))
    print("\n  Primary recommendation: %s (from your complexity answer)." % TIER_LABEL[suggested])
    raw_tier = ask("  Accept? [Enter = T%d, or type 1-4]: " % suggested, str(suggested))
    tier = int(raw_tier) if raw_tier in ("1", "2", "3", "4") else suggested
    return {"name": name, "target": target, "tier": tier, "domain": domain,
            "ide": ide, "i18n": i18n, "hosting": hosting}
def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Bootstrap a project from the template (tier/domain selective, cost-aware).")
    parser.add_argument("--name", help="project name (replaces {{PROJECT_NAME}})")
    parser.add_argument("--domain", choices=sorted(EXAMPLES),
                        help="software | design | infra (media = legacy alias)")
    parser.add_argument("--tier", type=int, choices=[1, 2, 3, 4], help="project tier T1-T4")
    parser.add_argument("--ide", choices=["claude", "cursor", "cline", "copilot", "all", "none"],
                        help="AI-IDE adapter(s) to install")
    parser.add_argument("--target", help="path for the new project")
    parser.add_argument("--force", action="store_true", help="allow copying into a non-empty dir")
    parser.add_argument("--dry-run", action="store_true", help="print the plan; copy nothing")
    parser.add_argument("--interactive", action="store_true",
                        help="run the wizard (default on a TTY when args are missing)")
    args = parser.parse_args(argv)

    tty = sys.stdin.isatty()
    complete = bool(args.name and args.domain and args.target)
    interactive = tty and (args.interactive or not complete)
    if args.interactive and not tty:
        print("note: --interactive requires a TTY; falling back to non-interactive mode")

    if interactive:
        cfg = interactive_flow(args)
    else:
        missing = [flag for flag in ("name", "domain", "target") if not getattr(args, flag)]
        if missing:
            print("ERROR: non-interactive mode needs --" + ", --".join(missing), file=sys.stderr)
            return 2
        if not args.tier:
            print("note: --tier not given; defaulting to T1 (pass --tier 1-4 to decide explicitly)")
        if not args.ide:
            print("note: --ide not given; no IDE adapter installed")
        cfg = {"name": args.name, "target": args.target, "tier": args.tier or 1,
               "domain": args.domain, "ide": args.ide or "none", "i18n": False,
               "hosting": "local"}

    domain = norm_domain(cfg["domain"])
    dst = Path(cfg["target"]).expanduser().resolve()
    dry = args.dry_run

    if dst.exists() and any(dst.iterdir()) and not (args.force or dry):
        print("ERROR: target not empty: %s (use --force to override)" % dst, file=sys.stderr)
        return 1
    print("\n[init] name=%s target=%s tier=T%d domain=%s ide=%s%s%s"
          % (cfg["name"], dst, cfg["tier"], domain, cfg["ide"],
             " i18n=yes" if cfg["i18n"] else "", " (dry-run)" if dry else ""))

    written, example_count = copy_example(dst, cfg["domain"], dry)
    pairs = build_plan(cfg["tier"], domain, cfg["ide"], cfg["i18n"])
    plan_written, missing_files = copy_plan(pairs, dst, dry)
    written += plan_written

    if dry:
        for _, dst_rel in pairs:
            print("   + %s" % dst_rel)
        print("[init] dry-run: %d example file(s) + %d template file(s) planned | %d missing"
              % (example_count, len(plan_written), len(missing_files)))
        return 0

    replaced = substitute(written, cfg["name"])
    out, ai_cap, infra_cap = init_ledger(dst, cfg["name"], cfg["tier"], cfg["hosting"])
    link_inventory(dst)

    print("[init] example files: %d | template files: %d | placeholders replaced: %d"
          % (example_count, len(plan_written), replaced))
    for source in missing_files:
        print("[init] WARN: missing template file: %s" % source)
    adapters = ide_list(cfg["ide"])
    if adapters:
        print("[init] IDE adapter(s): "
              + ", ".join("%s -> %s" % IDE_TARGETS[name] for name in adapters))
    print("[init] ledger: %s (cap $%d/mo AI, $%d/mo infra)" % (out, ai_cap, infra_cap))
    print("\nNext steps:")
    print("  1. Open AGENTS.md and fill the project slots ({{...}} placeholders).")
    print("  2. Review docs/finops/ledger.md - tier T%d ceiling pre-filled." % cfg["tier"])
    print("  3. Start discovery: workflows/01-discovery-specification.md, "
          "then workflows/05-vertical-slice-protocol.md.")
    if adapters:
        print("  4. Reload your AI tool so it picks up the new adapter file.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
