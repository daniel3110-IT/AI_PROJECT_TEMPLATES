#!/usr/bin/env python3
"""Deterministic SVG block/flow diagram generator (Tier 1, stdlib-only).

Reads a JSON spec (or a built-in demo) and lays out nodes on a grid with
directed edges. No external API, no third-party package required.

Spec JSON:
  {
    "title": "System overview",
    "nodes": [{"id": "a", "label": "Proxy"}, {"id": "b", "label": "App"}],
    "edges": [["a", "b"]]
  }

  python3 generate_diagram.py --out diagram.svg --spec spec.json
  python3 generate_diagram.py --out demo.svg --demo
"""
import argparse
import json
import math
import sys

BOX_W, BOX_H, GAP, PAD, TOP = 170, 68, 64, 40, 70

DEMO = {
    "title": "Example pipeline",
    "nodes": [
        {"id": "a", "label": "Source / Script"},
        {"id": "b", "label": "Tier 1 Generator"},
        {"id": "c", "label": "Tier 2 Local AI"},
        {"id": "d", "label": "Tier 3 Cloud API"},
        {"id": "e", "label": "Assembly / Export"},
    ],
    "edges": [["a", "b"], ["b", "c"], ["c", "d"], ["b", "e"], ["d", "e"]],
}


def layout(nodes):
    n = len(nodes)
    cols = max(1, math.ceil(math.sqrt(n)))
    pos = {}
    for idx, node in enumerate(nodes):
        r, c = divmod(idx, cols)
        x = PAD + c * (BOX_W + GAP)
        y = TOP + r * (BOX_H + GAP)
        pos[node["id"]] = (x, y)
    return pos, cols


def build_svg(spec):
    nodes = spec.get("nodes", [])
    edges = spec.get("edges", [])
    title = spec.get("title", "Diagram")
    pos, cols = layout(nodes)
    rows = max(1, math.ceil(len(nodes) / cols))
    width = PAD * 2 + cols * BOX_W + (cols - 1) * GAP
    height = TOP + rows * BOX_H + (rows - 1) * GAP + PAD

    defs = ('<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="9" '
            'refY="3" orient="auto"><path d="M0,0 L9,3 L0,6 z" fill="#475569"/>'
            '</marker></defs>')
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
             f'height="{height}" viewBox="0 0 {width} {height}">',
             defs,
             f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
             f'<text x="{PAD}" y="40" font-family="sans-serif" font-size="20" '
             f'font-weight="bold" fill="#0f172a">{title}</text>']

    for a, b in edges:
        if a in pos and b in pos:
            ax, ay = pos[a]
            bx, by = pos[b]
            x1, y1 = ax + BOX_W, ay + BOX_H / 2
            x2, y2 = bx, by + BOX_H / 2
            if abs(ax - bx) < 1:  # same column -> top/bottom
                x1, y1 = ax + BOX_W / 2, ay + BOX_H
                x2, y2 = bx + BOX_W / 2, by
            parts.append(f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" '
                         f'stroke="#475569" stroke-width="2" marker-end="url(#arr)"/>')

    for node in nodes:
        x, y = pos[node["id"]]
        label = node.get("label", node["id"])
        parts.append(f'<rect x="{x}" y="{y}" width="{BOX_W}" height="{BOX_H}" '
                     f'rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>')
        parts.append(f'<text x="{x + BOX_W / 2:.0f}" y="{y + BOX_H / 2:.0f}" '
                     f'text-anchor="middle" dominant-baseline="middle" '
                     f'font-family="sans-serif" font-size="13" fill="#0f172a">'
                     f'{label}</text>')

    parts.append("</svg>\n")
    return "\n".join(parts)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Generate an SVG block/flow diagram.")
    ap.add_argument("--out", required=True, help="output .svg path")
    ap.add_argument("--spec", help="path to JSON spec")
    ap.add_argument("--demo", action="store_true", help="use built-in demo spec")
    args = ap.parse_args(argv)

    if args.spec:
        with open(args.spec, encoding="utf-8") as fh:
            spec = json.load(fh)
    else:
        spec = DEMO
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(build_svg(spec))
    print(f"[diagram] wrote {args.out} ({len(spec.get('nodes', []))} nodes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
