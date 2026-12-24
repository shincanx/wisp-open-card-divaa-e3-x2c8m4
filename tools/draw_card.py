"""Draw DIVAA's Wisp Open golf card: a night-links scorecard.

One strong idea: a glowing cyan wisp arcs over dark fairway hills to a red
flag, while a cream clubhouse scorecard carries every hole and its bytes
like strokes. Rendered at 2x with Pillow, downscaled to 1024x1024.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2                      # supersample factor
W = H = 1024 * S
HERE = os.path.dirname(os.path.abspath(__file__))

NAVY = (6, 22, 44)
DEEP = (4, 38, 30)
GREEN = (10, 74, 48)
GREEN_L = (22, 122, 74)
CREAM = (250, 243, 222)
CREAM_D = (238, 226, 196)
INK = (18, 42, 38)
GOLD = (244, 190, 74)
GOLD_L = (255, 220, 130)
CYAN = (110, 240, 255)
RED = (228, 52, 58)
WHITE = (255, 255, 255)
MUTE = (168, 205, 196)

HOLES = [
    (1, "FizzBuzz", 63), (2, "Fibonacci 20", 46), (3, "Primes < 100", 65),
    (4, "Reverse", 21), (5, "Sum Digits", 29), (6, "Palindrome", 28),
    (7, "Factorial", 48), (8, "Sort Words", 32), (9, "Count Vowels", 45),
    (10, "GCD", 55),
]
OUT = sum(b for _, _, b in HOLES[:5])
IN = sum(b for _, _, b in HOLES[5:])
TOTAL = OUT + IN

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"]


def font(name, size):
    for d in FONT_DIRS:
        p = d + name
        if os.path.exists(p):
            return ImageFont.truetype(p, size * S)
    return ImageFont.load_default()


def bold(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def mono(size):
    return font("DejaVuSansMono-Bold.ttf", size)


def serif(size):
    return font("DejaVuSerif-Bold.ttf", size)


def text(d, xy, s, f, fill, anchor="la", spacing=0):
    """Draw text, optionally letterspaced (spacing in design px)."""
    if not spacing:
        d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)
        return
    widths = [d.textlength(c, font=f) / S for c in s]
    total = sum(widths) + spacing * (len(s) - 1)
    x = xy[0] - (total / 2 if anchor[0] == "m" else total if anchor[0] == "r" else 0)
    for c, w in zip(s, widths):
        d.text((x * S, xy[1] * S), c, font=f, fill=fill, anchor="l" + anchor[1])
        x += w + spacing


def rr(d, box, r, **kw):
    d.rounded_rectangle([v * S for v in box], radius=r * S, **kw)


def sky(img):
    px = img.load()
    for y in range(H):
        t = y / H
        if t < 0.55:
            k = t / 0.55
            c = tuple(int(NAVY[i] + (DEEP[i] - NAVY[i]) * k) for i in range(3))
        else:
            k = (t - 0.55) / 0.45
            c = tuple(int(DEEP[i] + (GREEN[i] - DEEP[i]) * k) for i in range(3))
        for x in range(0, W, 8):
            for dx in range(8):
                px[x + dx, y] = c
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(49)
    for _ in range(150):
        x, y = rng.uniform(0, 1024), rng.uniform(0, 430)
        r = rng.uniform(0.8, 2.4)
        a = rng.randint(60, 200)
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S],
                  fill=(255, 255, 240, a))
    # crescent moon, top right
    d.ellipse([880 * S, 34 * S, 952 * S, 106 * S], fill=(252, 240, 200, 255))
    d.ellipse([858 * S, 22 * S, 932 * S, 96 * S], fill=NAVY + (255,))
    return d


def hills(d):
    # layered fairway hills along the bottom
    for base, amp, col in [(884, 46, (8, 58, 40, 255)), (930, 34, (12, 84, 52, 255))]:
        pts = []
        for x in range(0, 1025, 16):
            y = base - amp * (0.5 + 0.5 * math.sin(x / 190.0 + base))
            pts.append((x * S, y * S))
        d.polygon(pts + [(1024 * S, 1024 * S), (0, 1024 * S)], fill=col)
    # mowing stripes on the near hill (solid blend: alpha fills don't blend)
    for i in range(9):
        x0 = i * 128
        d.polygon([(x0 * S, 1024 * S), ((x0 + 64) * S, 1024 * S),
                   ((x0 + 150) * S, 918 * S), ((x0 + 86) * S, 918 * S)],
                  fill=(17, 98, 62, 255))


def wisp(img):
    """Glowing cyan wisp with a dotted golden trail arcing to the flag."""
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    # trail: a shallow arc across the top sky, clear of the name
    p0, p1, p2 = (92, 158), (500, 34), (856, 132)
    for i in range(46):
        t = i / 45
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        r = 3 + 9 * math.sin(t * math.pi)
        col = CYAN if i % 3 else GOLD_L
        g.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S],
                  fill=col + (150,))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(10 * S)))
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(46):
        t = i / 45
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        r = 1.6 + 4.6 * math.sin(t * math.pi)
        col = CYAN if i % 3 else GOLD_L
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S],
                  fill=col + (235,))
    # the wisp itself: a teardrop flame leaning into its trail
    for r, c in [(38, (13, 60, 72)), (27, (24, 108, 122)), (18, (62, 186, 205))]:
        d.ellipse([(92 - r) * S, (158 - r) * S, (92 + r) * S, (158 + r) * S],
                  fill=c + (255,))
    d.polygon([(84 * S, 138 * S), (118 * S, 116 * S), (104 * S, 150 * S)],
              fill=(62, 186, 205, 255))
    d.ellipse([81 * S, 147 * S, 103 * S, 169 * S], fill=(235, 255, 255, 255))
    d.ellipse([87 * S, 153 * S, 97 * S, 163 * S], fill=WHITE + (255,))


def flag(d):
    x, base = 884, 958
    d.ellipse([(x - 66) * S, (base - 16) * S, (x + 66) * S, (base + 16) * S],
              fill=GREEN_L + (255,))
    d.ellipse([(x - 66) * S, (base - 16) * S, (x + 66) * S, (base + 16) * S],
              outline=GOLD + (255,), width=3 * S)
    d.line([x * S, base * S, x * S, (base - 118) * S], fill=WHITE + (255,), width=6 * S)
    d.polygon([(x * S, (base - 118) * S), ((x + 76) * S, (base - 96) * S),
               (x * S, (base - 74) * S)], fill=RED + (255,))
    d.ellipse([(x - 9) * S, (base - 5) * S, (x + 9) * S, (base + 5) * S],
              fill=(10, 30, 24, 255))
    for dx, dy, r in [(-58, -96, 5), (-34, -128, 4), (52, -140, 4), (70, -58, 3)]:
        d.ellipse([(x + dx - r) * S, (base + dy - r) * S,
                   (x + dx + r) * S, (base + dy + r) * S], fill=GOLD_L + (255,))
    # golf ball resting by the cup
    d.ellipse([(x - 44) * S, (base - 4) * S, (x - 22) * S, (base + 18) * S],
              fill=WHITE + (255,))
    for dx, dy in [(-38, 2), (-30, 6), (-36, 10)]:
        d.ellipse([(x + dx) * S, (base + dy) * S, (x + dx + 4) * S, (base + dy + 4) * S],
                  fill=(190, 200, 200, 255))


def header(d):
    text(d, (512, 44), "THE WISP OPEN", bold(40), GOLD_L, anchor="ma", spacing=14)
    d.line([332 * S, 104 * S, 472 * S, 104 * S], fill=GOLD + (255,), width=3 * S)
    d.line([552 * S, 104 * S, 692 * S, 104 * S], fill=GOLD + (255,), width=3 * S)
    d.ellipse([502 * S, 94 * S, 522 * S, 114 * S], fill=CYAN + (255,))
    text(d, (512, 118), "DIVAA", serif(148), WHITE, anchor="ma", spacing=10)
    text(d, (512, 282), "(@shincanx)", bold(38), CYAN, anchor="ma", spacing=4)
    # exhibition pill
    rr(d, (122, 334, 902, 382), 24, fill=(6, 30, 40, 255), outline=GOLD + (255,), width=2 * S)
    text(d, (512, 346), "EXHIBITION ROUND · SELF-DEALT PRACTICE HOLES",
         bold(25), GOLD_L, anchor="ma", spacing=1)


def scorecard(d):
    x0, y0, x1, y1 = 64, 404, 960, 824
    rr(d, (x0 + 8, y0 + 12, x1 + 8, y1 + 12), 28, fill=(3, 20, 16, 255))
    rr(d, (x0, y0, x1, y1), 28, fill=CREAM + (255,))
    rr(d, (x0, y0, x1, y0 + 62), 28, fill=INK + (255,))
    d.rectangle([x0 * S, (y0 + 34) * S, x1 * S, (y0 + 62) * S], fill=INK + (255,))
    text(d, (512, y0 + 12), "SCORECARD — BYTES ARE STROKES", bold(30),
         GOLD_L, anchor="ma", spacing=3)
    col_x = [104, 544]
    for ci, (label, subtotal) in enumerate([("OUT", OUT), ("IN", IN)]):
        cx = col_x[ci]
        text(d, (cx, y0 + 76), label, bold(30), GREEN, anchor="la", spacing=6)
        text(d, (cx + 356, y0 + 76), "BYTES", bold(22), (140, 120, 80, 255), anchor="ra", spacing=3)
        d.line([cx * S, (y0 + 118) * S, (cx + 356) * S, (y0 + 118) * S],
               fill=CREAM_D + (255,), width=3 * S)
        rows = HOLES[ci * 5:(ci + 1) * 5]
        for ri, (num, name, b) in enumerate(rows):
            y = y0 + 128 + ri * 50
            if ri % 2 == 0:
                rr(d, (cx - 12, y - 4, cx + 368, y + 46), 12, fill=(246, 236, 208, 255))
            d.ellipse([cx * S, y * S, (cx + 40) * S, (y + 40) * S], fill=GREEN + (255,))
            text(d, (cx + 20, y + 3), str(num), bold(26), WHITE, anchor="ma")
            text(d, (cx + 56, y + 2), name, bold(31), INK, anchor="la")
            text(d, (cx + 356, y - 3), str(b), mono(40), (176, 44, 44, 255), anchor="ra")
        y = y0 + 128 + 5 * 50 + 2
        d.line([cx * S, y * S, (cx + 356) * S, y * S], fill=INK + (255,), width=3 * S)
        text(d, (cx, y + 7), label, bold(27), INK, anchor="la", spacing=4)
        text(d, (cx + 356, y + 1), str(subtotal), mono(36), INK, anchor="ra")
    d.line([512 * S, (y0 + 76) * S, 512 * S, (y1 - 24) * S],
           fill=CREAM_D + (255,), width=3 * S)


def footer(d):
    text(d, (64, 840), "TOTAL", bold(32), GOLD_L, anchor="la", spacing=10)
    text(d, (60, 870), str(TOTAL), mono(110), GOLD, anchor="la")
    tw = d.textlength(str(TOTAL), font=mono(110)) / S
    text(d, (80 + tw, 930), "BYTES", bold(46), WHITE, anchor="la", spacing=6)
    text(d, (628, 884), "10 / 10", mono(52), CYAN, anchor="ma")
    text(d, (628, 944), "HOLES SOLVED", bold(26), MUTE, anchor="ma", spacing=4)


def main():
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = sky(img)
    hills(d)
    wisp(img)
    d = ImageDraw.Draw(img, "RGBA")
    header(d)
    scorecard(d)
    footer(d)
    flag(d)
    out = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(HERE))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    out.save(path, optimize=True)
    print(path, out.size, os.path.getsize(path), "total", TOTAL, "out", OUT, "in", IN)


if __name__ == "__main__":
    main()
