"""Draw the 27 November 2026 world-news image (1024x1024 PNG).

Hand-drawn with PIL only: masthead date, region bar, numbers strip,
three lead stories with picture panels, six picture cards, numbered
briefs, a world-map strip and a DATE CHECK box. Deterministic output.
Run: python3 render.py [output-path]
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
TEAL = (14, 116, 144)
GOLD = (180, 130, 20)
GREY = (110, 110, 105)
LIGHT = (235, 228, 214)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FD, name), size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: font("DejaVuSerif-Italic.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(text, fnt, width, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def centre(draw, y, s, fnt, fill=INK):
    draw.text((W // 2, y), s, font=fnt, fill=fill, anchor="ma")


# ---------------- picture panels (all hand-drawn shapes) ----------------

def pic_cairo(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 46))
    d.rectangle([x, y + h - 8, x + w, y + h - 4], fill=(250, 200, 60))
    # tanker body
    d.rounded_rectangle([x + 30, y + 50, x + 210, y + 88], 14, fill=(210, 210, 205))
    d.rectangle([x + 210, y + 58, x + 252, y + 88], fill=(185, 28, 28))
    d.ellipse([x + 52, y + 82, x + 76, y + 102], fill=(15, 15, 15))
    d.ellipse([x + 190, y + 82, x + 214, y + 102], fill=(15, 15, 15))
    # flames
    for fx, fh in [(60, 40), (95, 52), (135, 42), (175, 34)]:
        d.polygon([(x + fx, y + 52), (x + fx + 18, y + 52 - fh),
                   (x + fx + 36, y + 52)], fill=(245, 130, 20))
        d.polygon([(x + fx + 8, y + 52), (x + fx + 18, y + 52 - fh + 16),
                   (x + fx + 28, y + 52)], fill=(250, 210, 40))
    # smoke
    for cx, cy, r in [(90, 22, 12), (130, 14, 15), (170, 24, 11)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(120, 120, 120))


def pic_flags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
    # table
    d.rectangle([x + 20, y + h - 34, x + w - 20, y + h - 26], fill=(120, 72, 30))
    d.rectangle([x + 34, y + h - 26, x + 44, y + h], fill=(90, 54, 22))
    d.rectangle([x + w - 44, y + h - 26, x + w - 34, y + h], fill=(90, 54, 22))
    # US flag
    fx, fy, fw, fh = x + 36, y + 22, 104, 62
    for i in range(7):
        d.rectangle([fx, fy + i * 9, fx + fw, fy + (i + 1) * 9],
                    fill=(185, 28, 28) if i % 2 == 0 else (245, 245, 240))
    d.rectangle([fx, fy, fx + 42, fy + 36], fill=(30, 58, 95))
    # Russian flag
    gx, gy = x + w - 140, y + 22
    d.rectangle([gx, gy, gx + 104, gy + 21], fill=(245, 245, 240))
    d.rectangle([gx, gy + 21, gx + 104, gy + 42], fill=(20, 80, 180))
    d.rectangle([gx, gy + 42, gx + 104, gy + 63], fill=(185, 28, 28))
    d.line([x + w // 2, y + 12, x + w // 2, y + h - 34], fill=RED, width=4)
    d.ellipse([x + w // 2 - 7, y + 6, x + w // 2 + 7, y + 20], fill=RED)


def pic_ibiza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 225))
    d.ellipse([x + w - 62, y + 8, x + w - 18, y + 52], fill=(250, 210, 90))
    # sea
    d.rectangle([x, y + 62, x + w, y + h], fill=(28, 90, 140))
    for wy in (78, 98, 116):
        for wx in range(0, w, 44):
            d.arc([x + wx, y + wy, x + wx + 34, y + wy + 14], 180, 360,
                  fill=(220, 240, 250), width=3)
    # capsized hull, tilted
    d.polygon([(x + 60, y + 66), (x + 250, y + 44), (x + 262, y + 78),
               (x + 84, y + 100)], fill=(40, 40, 44))
    d.rectangle([x + 120, y + 30, x + 150, y + 62], fill=(150, 40, 40))
    # oil slick
    d.ellipse([x + 40, y + h - 22, x + 290, y + h - 4], fill=(15, 15, 18))
    d.ellipse([x + 90, y + h - 16, x + 240, y + h - 8], fill=(45, 40, 60))


def pic_plane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 210, 225))
    d.polygon([(x, y + h), (x + 34, y + 26), (x + 68, y + h)], fill=(120, 130, 140))
    d.polygon([(x + 40, y + h), (x + 74, y + 40), (x + 108, y + h)],
              fill=(150, 158, 168))
    d.polygon([(x + 74, y + h), (x + 104, y + 52), (x + 130, y + h)],
              fill=(100, 110, 120))
    # plane silhouette
    d.polygon([(x + 8, y + 18), (x + 52, y + 8), (x + 96, y + 16),
               (x + 52, y + 26)], fill=(30, 30, 34))
    d.polygon([(x + 44, y + 10), (x + 58, y + 2), (x + 62, y + 12)],
              fill=(30, 30, 34))


def pic_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 30))
    for sx, sy in [(18, 20), (90, 44), (150, 14)]:
        d.ellipse([x + sx, y + sy, x + sx + 5, y + sy + 5], fill=(250, 220, 90))
    # missile diagonal
    d.polygon([(x + 30, y + h - 22), (x + 96, y + 14), (x + 106, y + 22),
               (x + 40, y + h - 14)], fill=(225, 225, 220))
    d.polygon([(x + 96, y + 14), (x + 112, y + 10), (x + 106, y + 22)],
              fill=(185, 28, 28))
    d.polygon([(x + 30, y + h - 22), (x + 22, y + h - 8), (x + 40, y + h - 14)],
              fill=(185, 28, 28))
    d.ellipse([x + 130, y + h - 40, x + 162, y + h - 8], fill=(250, 210, 40))
    d.text((x + 74, y + 4), "*", font=SANS_B(22), fill=(250, 210, 40))


def pic_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 28, 58))
    for sx, sy in [(14, 12), (60, 30), (120, 10), (160, 34), (40, 52)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    d.ellipse([x - 20, y + h - 34, x + 70, y + h + 30], fill=(40, 110, 180))
    d.ellipse([x + 20, y + 18, x + 170, y + 62], outline=(250, 210, 90), width=2)
    for sx, sy in [(52, 30), (118, 46), (150, 24)]:
        d.rectangle([x + sx - 8, y + sy - 3, x + sx + 8, y + sy + 3],
                    fill=(200, 200, 195))
        d.rectangle([x + sx - 3, y + sy - 6, x + sx + 3, y + sy + 6],
                    fill=(240, 240, 235))


def pic_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 50, 130))
    cx, cy, r = x + w // 2, y + h // 2, 30
    import math
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(250, 210, 60))
    d.text((cx, cy), "€", font=SERIF_B(30), fill=(250, 210, 60), anchor="mm")


def pic_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 125, 135))
    d.ellipse([x + 14, y + 8, x + 70, y + 44], fill=(70, 74, 82))
    d.ellipse([x + 48, y + 2, x + 110, y + 40], fill=(88, 92, 100))
    d.ellipse([x + 96, y + 10, x + 148, y + 44], fill=(70, 74, 82))
    for rx in range(24, w - 10, 22):
        d.line([x + rx, y + 50, x + rx - 6, y + 66], fill=(60, 140, 220), width=3)
    # red parade balloon
    d.ellipse([x + w - 46, y + 6, x + w - 10, y + 34], fill=(185, 28, 28))
    d.line([x + w - 28, y + 34, x + w - 28, y + 52], fill=(60, 60, 60), width=2)


def pic_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 245, 240))
    bars = [(8, 30, (34, 139, 34)), (26, 20, (34, 139, 34)),
            (44, 36, (185, 28, 28)), (62, 14, (34, 139, 34)),
            (80, 24, (34, 139, 34))]
    for bx, bh, col in bars:
        d.rectangle([x + bx, y + h - 10 - bh, x + bx + 13, y + h - 10], fill=col)
    d.line([x + 6, y + 12, x + 32, y + 26, x + 58, y + 16, x + 90, y + 6],
           fill=(185, 28, 28), width=3)
    d.polygon([(x + 90, y + 6), (x + 80, y + 4), (x + 86, y + 14)],
              fill=(185, 28, 28))


PICS = {1: pic_cairo, 2: pic_flags, 3: pic_ibiza, 4: pic_plane,
        5: pic_missile, 6: pic_space, 7: pic_eu, 8: pic_storm, 9: pic_chart}


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "entry.png")
    with open(os.path.join(here, "stories.json"), encoding="utf-8") as f:
        data = json.load(f)
    stories = data["stories"]
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    CW = W - 2 * M

    # ---- masthead ----
    centre(d, 16, "32 STORIES · 7 REGIONS · EVERY ONE FROM THIS FRIDAY",
           SANS_B(15), RED)
    centre(d, 38, "Friday 27 November 2026", SERIF_B(60))
    centre(d, 106, "Cairo driver held  ·  Trump presses Putin  ·  Tanker sinks off Ibiza",
           SERIF_I(17), RED)
    d.line([M, 134, W - M, 134], fill=INK, width=2)

    # ---- region bar ----
    regions = [("EUROPE", 11, NAVY), ("AMERICAS", 6, TEAL),
               ("ASIA", 6, GOLD), ("MIDDLE EAST", 5, RED),
               ("AFRICA", 2, (34, 139, 34)), ("OCEANIA", 1, (110, 60, 140)),
               ("GLOBAL", 1, GREY)]
    bw = CW // 7
    y0 = 142
    for i, (name, n, col) in enumerate(regions):
        x0 = M + i * bw
        d.rectangle([x0 + 1, y0, x0 + bw - 1, y0 + 30], fill=col)
        text(d, (x0 + bw // 2, y0 + 15), f"{name} {n}", SANS_B(12),
             fill=(255, 255, 255), anchor="mm")

    # ---- numbers strip ----
    nums = data["numbers"]
    nbw = CW // 6
    y0 = 180
    for i, item in enumerate(nums):
        x0 = M + i * nbw
        d.rectangle([x0 + 1, y0, x0 + nbw - 1, y0 + 56], outline=GREY, width=1)
        text(d, (x0 + nbw // 2, y0 + 22), item["figure"], SERIF_B(24),
             fill=RED, anchor="mm")
        for j, ln in enumerate(wrap(item["label"], SANS(10), nbw - 12, d)):
            text(d, (x0 + nbw // 2, y0 + 40 + j * 12), ln, SANS(10),
                 fill=INK, anchor="ma")

    # ---- lead stories ----
    leads = [s for s in stories if s["tier"] == "lead"]
    colw = (CW - 2 * 14) // 3
    y0 = 246
    for i, s in enumerate(leads):
        x0 = M + i * (colw + 14)
        PICS[s["n"]](d, x0, y0, colw, 104)
        ty = y0 + 110
        d.ellipse([x0, ty, x0 + 18, ty + 18], fill=RED)
        text(d, (x0 + 9, ty + 9), str(s["n"]), SANS_B(12),
             fill=(255, 255, 255), anchor="mm")
        text(d, (x0 + 24, ty + 9), f"{s['place']} · {s['status']} · {s['source']}",
             SANS_B(11), fill=RED, anchor="lm")
        hy = ty + 24
        hlines = wrap(s["headline"], SERIF_B(19), colw, d)[:3]
        for j, ln in enumerate(hlines):
            text(d, (x0, hy + j * 22), ln, SERIF_B(19))
        dy = hy + len(hlines) * 22 + 2
        for j, ln in enumerate(wrap(s["deck"], SANS(12), colw, d)[:2]):
            text(d, (x0, dy + j * 14), ln, SANS(12), fill=(60, 60, 60))

    # ---- picture cards ----
    cards = [s for s in stories if s["tier"] == "card"]
    y0 = 488
    ch = 106
    for row in range(2):
        for col in range(3):
            s = cards[row * 3 + col]
            x0 = M + col * (colw + 14)
            yy = y0 + row * (ch + 8)
            d.rectangle([x0, yy, x0 + colw, yy + ch], outline=GREY, width=1)
            tmp = Image.new("RGB", (96, ch - 2), PAPER)
            td = ImageDraw.Draw(tmp)
            PICS[s["n"]](td, 0, 0, 96, ch - 2)
            img.paste(tmp, (x0 + 1, yy + 1))
            tx = x0 + 106
            text(d, (tx, yy + 6), f"{s['n']}  {s['place']}", SANS_B(11), fill=RED)
            hy = yy + 22
            for j, ln in enumerate(wrap(s["headline"], SERIF_B(14), colw - 116, d)[:2]):
                text(d, (tx, hy + j * 16), ln, SERIF_B(14))
            dy = hy + 2 * 16 + 2
            for j, ln in enumerate(wrap(s["deck"], SANS(10), colw - 116, d)[:2]):
                text(d, (tx, dy + j * 12), ln, SANS(10), fill=(60, 60, 60))
            text(d, (tx, yy + ch - 12), s["source"], SANS(9), fill=GREY)

    # ---- briefs ----
    briefs = [s for s in stories if s["tier"] == "brief"]
    y0 = 716
    d.line([M, y0, W - M, y0], fill=INK, width=2)
    text(d, (M, y0 + 8), "ALSO ON FRIDAY 27 NOVEMBER", SANS_B(13), fill=RED)
    by = y0 + 30
    half = 12
    for ci in range(2):
        col_stories = briefs[ci * half:(ci + 1) * half]
        x0 = M + ci * (CW // 2 + 8)
        for j, s in enumerate(col_stories):
            yy = by + j * 16
            text(d, (x0, yy), f"{s['n']}.", SANS_B(12), fill=RED)
            text(d, (x0 + 26, yy), f"{s['place']}: {s['headline']}", SANS(12))

    # ---- DATE CHECK box ----
    y0 = 948
    d.rectangle([M, y0, W - M, y0 + 50], outline=RED, width=2)
    text(d, (M + 10, y0 + 6), "DATE CHECK — WHAT WE LEFT OUT", SANS_B(12), fill=RED)
    text(d, (M + 10, y0 + 24),
         "Other days' news, not 27 Nov: the Giza tanker crash itself (25 Nov), the SpaceX FCC vote (26 Nov),",
         SANS(11))
    text(d, (M + 10, y0 + 38),
         "the De Cos choice announced 26 Nov, Progress 97 docking (26 Nov). Not yet: Bills-Chiefs, Black Friday totals.",
         SANS(11))

    # ---- footer ----
    centre(d, 1006,
           "Sources: Reuters · CNN · Xinhua · The Munich Eye · NY Post · USA Today · House committee · NWS — 32 stories, all first reported 27 Nov 2026",
           SANS(10), GREY)

    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
