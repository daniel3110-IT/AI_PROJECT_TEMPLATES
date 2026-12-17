#!/usr/bin/env python3
"""Deterministic placeholder 3D mesh generator (Tier 1, stdlib-only).

Writes a Wavefront .obj mesh (cube | pyramid | prism) as a placeholder asset.
No external API, no third-party package, no Blender required. For full Blender
scenes see examples/02_design_and_media/blender_scene_template.py.

  python3 generate_3d_placeholder.py --out box.obj --shape cube --size 2
"""
import argparse
import sys


def cube(s):
    h = s / 2.0
    v = [(-h, -h, -h), (h, -h, -h), (h, h, -h), (-h, h, -h),
         (-h, -h, h), (h, -h, h), (h, h, h), (-h, h, h)]
    f = [(1, 4, 3, 2), (5, 6, 7, 8), (1, 2, 6, 5),
         (2, 3, 7, 6), (3, 4, 8, 7), (4, 1, 5, 8)]
    return v, f


def pyramid(s):
    h = s / 2.0
    v = [(-h, 0, -h), (h, 0, -h), (h, 0, h), (-h, 0, h), (0, s, 0)]
    f = [(1, 2, 3, 4), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 1, 5)]
    return v, f


def prism(s):
    h = s / 2.0
    base = [(-h, -h * 0.5), (h, -h * 0.5), (0, h * 0.9)]
    v = [(x, 0.0, z) for (x, z) in base] + [(x, s, z) for (x, z) in base]
    f = [(1, 2, 3), (4, 5, 6), (1, 2, 5, 4), (2, 3, 6, 5), (3, 1, 4, 6)]
    return v, f


def write_obj(path, verts, faces, title):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(f"# placeholder mesh ({title})\n")
        fh.write(f"o placeholder_{title}\n")
        for (x, y, z) in verts:
            fh.write(f"v {x:.4f} {y:.4f} {z:.4f}\n")
        for face in faces:
            fh.write("f " + " ".join(str(i) for i in face) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Generate a placeholder .obj mesh.")
    ap.add_argument("--out", required=True, help="output .obj path")
    ap.add_argument("--shape", default="cube", choices=["cube", "pyramid", "prism"])
    ap.add_argument("--size", type=float, default=1.0, help="base size")
    args = ap.parse_args(argv)

    builder = {"cube": cube, "pyramid": pyramid, "prism": prism}[args.shape]
    verts, faces = builder(args.size)
    write_obj(args.out, verts, faces, args.shape)
    print(f"[3d] wrote {args.out} ({args.shape}, {len(verts)} verts, {len(faces)} faces)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
