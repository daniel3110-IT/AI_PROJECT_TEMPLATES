#!/usr/bin/env python3
"""Deterministic placeholder icon generator (Tier 1, stdlib-only).

SVG output includes a text label; PNG output is a colour-coded tile with a
deterministic geometric motif. Pillow (if installed) overlays the label on PNG.
No external API, no third-party package required.

  python3 generate_icon.py --out icon.svg --label KU --color "#2563eb"
  python3 generate_icon.py --out icon.png --size 256 --label KU
"""
import argparse, hashlib, math, struct, sys, zlib


def _hex_to_rgb(v):
    v = v.lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    return int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16)


def _motif_for(label):
    d = hashlib.sha256(label.encode("utf-8")).digest()
    accent = (60 + d[0] % 160, 60 + d[1] % 160, 60 + d[2] % 160)
    return accent, ("circle", "ring", "diamond", "bar")[d[3] % 4]


def _in_rrect(px, py, w, h, r):
    x, y = px + 0.5, py + 0.5
    if x < 0 or y < 0 or x > w or y > h:
        return False
    if x < r and y < r:
        return (x - r) ** 2 + (y - r) ** 2 <= r * r
    if x > w - r and y < r:
        return (x - (w - r)) ** 2 + (y - r) ** 2 <= r * r
    if x < r and y > h - r:
        return (x - r) ** 2 + (y - (h - r)) ** 2 <= r * r
    if x > w - r and y > h - r:
        return (x - (w - r)) ** 2 + (y - (h - r)) ** 2 <= r * r
    return True


def _in_motif(dx, dy, s, m):
    if m == "circle":
        return dx * dx + dy * dy <= (s * 0.22) ** 2
    if m == "ring":
        return abs(math.hypot(dx, dy) - s * 0.20) <= s * 0.045
    if m == "diamond":
        return abs(dx) + abs(dy) <= s * 0.26
    return abs(dx) <= s * 0.20 and abs(dy) <= s * 0.10


def build_svg(size, label, color):
    r, g, b = _hex_to_rgb(color)
    (ar, ag, ab), m = _motif_for(label)
    c = size / 2.0
    rad = size * 0.18
    if m == "circle":
        body = (f'<circle cx="{c}" cy="{c}" r="{size*0.22:.1f}" '
                f'fill="rgb({ar},{ag},{ab})" opacity="0.9"/>')
    elif m == "ring":
        body = (f'<circle cx="{c}" cy="{c}" r="{size*0.20:.1f}" fill="none" '
                f'stroke="rgb({ar},{ag},{ab})" stroke-width="{size*0.08:.1f}"/>')
    elif m == "diamond":
        d = size * 0.22
        body = (f'<polygon points="{c},{c-d} {c+d},{c} {c},{c+d} {c-d},{c}" '
                f'fill="rgb({ar},{ag},{ab})" opacity="0.9"/>')
    else:
        body = (f'<rect x="{c-size*0.2:.1f}" y="{c-size*0.1:.1f}" '
                f'width="{size*0.4:.1f}" height="{size*0.2:.1f}" '
                f'rx="{size*0.05:.1f}" fill="rgb({ar},{ag},{ab})"/>')
    txt = (label or "?")[:4]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" '
            f'height="{size}" viewBox="0 0 {size} {size}">\n'
            f'  <rect width="{size}" height="{size}" rx="{rad:.1f}" '
            f'fill="rgb({r},{g},{b})"/>\n  {body}\n'
            f'  <text x="{c}" y="{c}" text-anchor="middle" '
            f'dominant-baseline="middle" font-family="sans-serif" font-weight="bold" '
            f'font-size="{size*0.30:.1f}" fill="#ffffff">{txt}</text>\n</svg>\n')


class _Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.buf = bytearray(w * h * 4)

    def save(self, path):
        raw = bytearray()
        stride = self.w * 4
        for y in range(self.h):
            raw.append(0)
            raw += self.buf[y * stride:(y + 1) * stride]

        def chunk(tag, data):
            return (struct.pack(">I", len(data)) + tag + data
                    + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))

        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 6, 0, 0, 0)
        png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
               + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
               + chunk(b"IEND", b""))
        with open(path, "wb") as fh:
            fh.write(png)


def _overlay_text(path, size, label):
    try:
        from PIL import Image, ImageDraw, ImageFont
        img = Image.open(path).convert("RGBA")
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", int(size * 0.34))
        except Exception:
            font = ImageFont.load_default()
        txt = (label or "?")[:4]
        bb = draw.textbbox((0, 0), txt, font=font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        draw.text(((size - tw) / 2, (size - th) / 2 - bb[1]), txt,
                  fill=(255, 255, 255, 255), font=font)
        img.save(path)
    except Exception:
        return


def render_png(path, size, label, color):
    r, g, b = _hex_to_rgb(color)
    (ar, ag, ab), m = _motif_for(label)
    rad = size * 0.18
    c = size / 2.0
    cv = _Canvas(size, size)
    buf = cv.buf
    for y in range(size):
        for x in range(size):
            if not _in_rrect(x, y, size, size, rad):
                continue
            i = (y * size + x) * 4
            if _in_motif(x + 0.5 - c, y + 0.5 - c, size, m):
                buf[i:i + 4] = bytes((ar, ag, ab, 255))
            else:
                buf[i:i + 4] = bytes((r, g, b, 255))
    cv.save(path)
    _overlay_text(path, size, label)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Generate a placeholder SVG/PNG icon.")
    ap.add_argument("--out", required=True, help="output path (.svg or .png)")
    ap.add_argument("--size", type=int, default=256)
    ap.add_argument("--label", default="?")
    ap.add_argument("--color", default="#2563eb")
    args = ap.parse_args(argv)
    if args.out.lower().endswith(".png"):
        render_png(args.out, args.size, args.label, args.color)
    else:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(build_svg(args.size, args.label, args.color))
    print(f"[icon] wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
