#!/usr/bin/env python3
"""Friday 4 December 2026: The World in One Image.

Draws a newspaper front page (1024x1024 PNG) summing up the world's news
of Friday 4 December 2026: 3 headline stories and 30 briefs, drawn 100%
by code with Pillow. No network, no image assets, no randomness, no
timestamps in the output: two runs write identical bytes.

Usage: python3 main.py [output-path]
  Default output is /output/entry.png when /output exists, else entry.png
  next to this file.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

PAPER = (246, 241, 231)
INK = (25, 25, 25)
RED = (163, 29, 29)
MUTED = (107, 101, 90)
RULE = (25, 25, 25)
PANEL = (233, 226, 210)
SEA = (38, 74, 110)
SKY = (214, 228, 238)

BASE = os.path.dirname(os.path.abspath(__file__))


def font(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)      # masthead
F_SERIF_R = lambda s: font("DejaVuSerif.ttf", s)
F_BLACK = lambda s: font("DejaVuSans-Bold.ttf", s)       # headlines
F_SANS = lambda s: font("DejaVuSans.ttf", s)             # body
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)      # tags / labels

CAT_COLORS = {
    "WORLD": (163, 29, 29),
    "MARKETS": (29, 92, 46),
    "TECH": (29, 78, 140),
    "US": (74, 45, 122),
    "SPACE": (59, 45, 143),
    "HEALTH": (14, 107, 107),
    "CLIMATE": (90, 122, 29),
    "SPORT": (194, 94, 16),
    "CULTURE": (107, 45, 122),
}

# ---------------------------------------------------------------- data
HEADLINES = [
    {
        "tag": "WORLD",
        "icon": "ship",
        "head": "Tankers hit mines in Strait of Hormuz",
        "deck": "Three oil tankers struck naval mines overnight; the US says it "
                "sank an Iranian sea drone laying mines.",
    },
    {
        "tag": "MARKETS",
        "icon": "chart",
        "head": "Markets tumble in global AI sell-off",
        "deck": "The S&P 500 fell 1.47% and the Nasdaq 2.37%; Korea's Kospi "
                "plunged 5.01% as AI-stock fears spread worldwide.",
    },
    {
        "tag": "WORLD",
        "icon": "blast",
        "head": "Russian strike hits Kyiv shopping centre",
        "deck": "A drone strike killed at least four on the third straight day of "
                "daytime attacks; 33 civilians have died in three days.",
    },
]

BRIEFS = [
    ("WORLD", "Houthis strike Saudi base, kill Syrian navy chief",
     "Missiles also hit Riyadh; four officers dead."),
    ("WORLD", "Russia summons UK and French envoys",
     "Moscow protested a transcript denounced as fake."),
    ("WORLD", "Germany sends more air-defence missiles to Kyiv",
     "Berlin rushes extra IRIS-T missiles to Kyiv."),
    ("WORLD", "Gaza force plans 500 troops within 60 days",
     "US Gen. Jeffers says the force starts from Rafah."),
    ("WORLD", "Kim Jong Un returns home after China visit",
     "Kim returned by special train early Friday."),
    ("WORLD", "Venezuela's González returns after 27 months in exile",
     "Landed in Caracas; pressed for an election date."),
    ("WORLD", "Gambia votes as Barrow seeks a third term",
     "Gambians voted in an election testing Barrow's grip."),
    ("WORLD", "PNG parliament rejects Bougainville independence",
     "MPs voted 81-25 against the bid."),
    ("WORLD", "Papua riots kill 62, displace thousands",
     "Separatist-linked violence left 11,100 displaced."),
    ("US", "Democrats win 260th House seat in Minnesota",
     "A recount flip hands Democrats a record House majority."),
    ("US", "Trump clears Syria for US military aid",
     "The White House reversed restrictions dating to 1979."),
    ("MARKETS", "US jobs stall as employers cut 6,000",
     "Payrolls fell far short of forecasts; jobless rate 4.0%."),
    ("TECH", "OpenAI revenue trails internal targets",
     "Ran ~20% below its Q4 goal after a weak GPT-6.2 debut."),
    ("MARKETS", "Bitcoin sinks to a 28-month low",
     "Fears over crypto's cryptography drove the slide."),
    ("TECH", "Big Tech backs post-quantum encryption switch",
     "Big Tech jointly backed the US move to new standards."),
    ("MARKETS", "India's central bank surprises with jumbo hike",
     "RBI raised rates 50 points to 6.00%."),
    ("MARKETS", "OECD: AI boom to accelerate global growth",
     "OECD: AI boom to drive faster global growth in 2027."),
    ("MARKETS", "Anthropic fast-tracked into the Nasdaq-100",
     "The AI firm joins the index on 21 December."),
    ("MARKETS", "Oil prices fall more than 2%",
     "Improving supplies outweighed disruption fears."),
    ("MARKETS", "Canada unemployment drops to 6.4%",
     "Jobless rate hit a four-month low as fewer sought work."),
    ("SPACE", "SpaceX launches Canadian radar satellites",
     "Falcon 9 lifted two Canadian radar satellites."),
    ("HEALTH", "Bird flu infects five US dairy workers",
     "Five workers caught H5N1; one died, officials say."),
    ("CLIMATE", "UN: El Niño strongest on record",
     "Current El Niño is the strongest since records began."),
    ("SPORT", "Texas Tech leads Utah in Big 12 final",
     "No. 9 Texas Tech led the last unbeaten team 33-28."),
    ("SPORT", "Azim wins IBF title eliminator in London",
     "Azim stayed unbeaten at 16-0 with a decision win."),
    ("CULTURE", "Art Basel Miami Beach opens to public",
     "Fair opened with 272 exhibitors from 40-plus countries."),
    ("CULTURE", "The Odyssey sets Critics Choice record",
     "Nolan's epic earned a record 19 nominations."),
    ("CULTURE", "Beyond the Spider-Verse trailer debuts",
     "Sony showed the first trailer at CCXP in São Paulo."),
    ("CULTURE", "Warren Buffett buried in small ceremony",
     "The investor, dead at 96, was buried with family only."),
    ("TECH", "YouTube cuts AI songs from royalties",
     "AI tracks excluded from Music and Premium payouts."),
]

SOURCES = ("Sources: AP, Reuters, Bloomberg, Wall Street Journal, BLS, OECD, UN, "
           "Spaceflight Now, Morningstar/Dow Jones, The Art Newspaper, Den of Geek")

# ---------------------------------------------------------------- helpers
def text_w(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap(draw, s, fnt, max_w, max_lines=None):
    """Greedy word wrap; returns list of lines (truncated with ellipsis)."""
    words = s.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "…", font=fnt) > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + "…"
    return lines


def wrap2(draw, s, fnt, first_w, rest_w, max_lines=None):
    """Greedy wrap where the first line is narrower (prefix already drawn)."""
    words = s.split()
    lines, cur, w = [], "", first_w
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur, w = w_, rest_w
    if cur:
        lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "…", font=fnt) > rest_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + "…"
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def tag_chip(draw, x, y, tag):
    """Small filled category chip; returns width used."""
    fnt = F_SANS_B(11)
    tw = draw.textlength(tag, font=fnt)
    w = int(tw) + 12
    h = 17
    draw.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=CAT_COLORS[tag])
    draw.text((x + 6, y + 2), tag, font=fnt, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- icons
def icon_ship(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SEA)
    # sun + clouds
    draw.ellipse([x + w - 52, y + 12, x + w - 22, y + 42], fill=(240, 200, 90))
    draw.ellipse([x + 18, y + 14, x + 58, y + 30], fill=(255, 255, 255))
    draw.ellipse([x + 44, y + 10, x + 84, y + 26], fill=(255, 255, 255))
    # sea
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(22, 52, 82))
    # tanker hull
    draw.polygon([(x + 30, y + h - 52), (x + w - 30, y + h - 52),
                  (x + w - 52, y + h - 30), (x + 52, y + h - 30)],
                 fill=(30, 30, 30))
    # containers
    for i, c in enumerate([(200, 60, 50), (60, 120, 180), (220, 170, 60)]):
        cx = x + 62 + i * 56
        draw.rectangle([cx, y + h - 74, cx + 50, y + h - 52], fill=c)
    # bridge
    draw.rectangle([x + w - 96, y + h - 78, x + w - 66, y + h - 52], fill=(240, 240, 240))
    # mines (spiked circles) in the water
    for mx, my in [(x + 26, y + h - 18), (x + w - 30, y + h - 14)]:
        draw.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=(20, 20, 20))
        for dx, dy in [(-8, 0), (8, 0), (0, -8), (0, 8)]:
            draw.line([mx, my, mx + dx, my + dy], fill=(20, 20, 20), width=2)
    # warning triangle
    tx, ty = x + w // 2 - 14, y + 8
    draw.polygon([(tx + 14, ty), (tx + 28, ty + 24), (tx, ty + 24)], fill=(255, 210, 60))
    draw.text((tx + 11, ty + 8), "!", font=F_SANS_B(14), fill=(25, 25, 25))


def icon_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(18, 40, 26))
    # grid
    for gy in range(1, 4):
        gyv = y + h * gy // 4
        draw.line([x + 10, gyv, x + w - 10, gyv], fill=(52, 84, 62), width=1)
    # falling line
    pts = [(x + 16, y + 22), (x + 60, y + 34), (x + 104, y + 28),
           (x + 148, y + 52), (x + 192, y + 62), (x + 236, y + 78),
           (x + w - 16, y + h - 22)]
    draw.line(pts, fill=(255, 90, 70), width=5, joint="curve")
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 90))
    # red down arrow (shaft + head)
    ax, ay = x + w - 48, y + 8
    draw.rectangle([ax + 8, ay, ax + 16, ay + 16], fill=(255, 90, 70))
    draw.polygon([(ax, ay + 16), (ax + 24, ay + 16), (ax + 12, ay + 32)],
                 fill=(255, 90, 70))
    draw.text((x + 14, y + h - 26), "-1.47%  S&P 500", font=F_SANS_B(15), fill=(255, 255, 255))


def icon_blast(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    # skyline
    for bx, bw, bh in [(0, 46, 52), (52, 34, 74), (92, 52, 44), (150, 40, 66),
                       (196, 56, 48), (258, 42, 60)]:
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(52, 58, 72))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            for wx in range(x + bx + 7, x + bx + bw - 6, 13):
                draw.rectangle([wx, wy, wx + 5, wy + 7], fill=(240, 200, 90))
    # blast star
    cx, cy = x + w - 74, y + 42
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        r = 34 if i % 2 == 0 else 15
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=(255, 170, 30))
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 230, 120))
    # smoke
    for sx, sy, sr in [(x + 60, y + 26, 14), (x + 84, y + 18, 18), (x + 112, y + 28, 12)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 120, 120))

# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer double border
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)

    # ---- masthead
    y = 30
    kicker = "T H E   W O R L D   I N   O N E   I M A G E"
    kw = d.textlength(kicker, font=F_SANS_B(17))
    d.text(((W - kw) / 2, y), kicker, font=F_SANS_B(17), fill=RED)
    y += 30
    title = "Friday 4 December 2026"
    tw = d.textlength(title, font=F_SERIF(56))
    d.text(((W - tw) / 2, y), title, font=F_SERIF(56), fill=INK)
    y += 74
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=1)
    y += 8
    left = "FRIDAY, 4 DECEMBER 2026"
    right = "33 STORIES  •  ONE PAGE"
    d.text((MARGIN, y), left, font=F_SANS_B(13), fill=INK)
    rw = d.textlength(right, font=F_SANS_B(13))
    d.text((W - MARGIN - rw, y), right, font=F_SANS_B(13), fill=INK)
    mid = "THE DAY THE WORLD MADE THE NEWS"
    mw = d.textlength(mid, font=F_SANS(13))
    d.text(((W - mw) / 2, y), mid, font=F_SANS(13), fill=MUTED)
    y += 24
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=4)
    y += 14

    # ---- three headline stories
    col_w = (CW - 2 * 26) // 3  # 300
    head_top = y
    icons = {"ship": icon_ship, "chart": icon_chart, "blast": icon_blast}
    for i, hs in enumerate(HEADLINES):
        x = MARGIN + i * (col_w + 26)
        icons[hs["icon"]](d, x, y, col_w, 118)
        yy = y + 118 + 10
        tag_chip(d, x, yy, hs["tag"])
        yy += 26
        head_lines = wrap(d, hs["head"], F_BLACK(21), col_w, max_lines=3)
        assert "…" not in "".join(head_lines), f"headline too long: {hs['head']}"
        yy = draw_lines(d, head_lines, x, yy, F_BLACK(21), INK, 26)
        yy += 4
        deck_lines = wrap(d, hs["deck"], F_SANS(14), col_w, max_lines=3)
        assert "…" not in "".join(deck_lines), f"deck too long: {hs['deck']}"
        yy = draw_lines(d, deck_lines, x, yy, F_SANS(14), (60, 60, 60), 19)
        assert yy <= head_top + 272, f"headline block overflow: {hs['head']}"
        if i < 2:
            d.line([x + col_w + 13, head_top, x + col_w + 13, y + 268],
                   fill=(200, 192, 175), width=1)
    y = head_top + 272
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=2)
    y += 10

    # ---- briefs header
    sec = "THE DAY IN BRIEF  —  30 STORIES"
    sw = d.textlength(sec, font=F_SANS_B(15))
    d.text(((W - sw) / 2, y), sec, font=F_SANS_B(15), fill=INK)
    y += 26
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=1)
    y += 8

    # ---- 30 briefs: 3 columns x 10 rows
    # Each cell: line 1 = "01 TAG headline…", line 2 = headline wrap,
    # line 3 = deck. Overflow raises, so text must fit the fixed sizes.
    rows = 10
    cell_h = 46
    for r in range(rows):
        for c in range(3):
            idx = r * 3 + c
            tag, head, deck = BRIEFS[idx]
            x = MARGIN + c * (col_w + 26)
            yy = y + r * cell_h
            num = f"{idx + 1:02d} "
            d.text((x, yy), num, font=F_SANS_B(12), fill=RED)
            nx = x + d.textlength(num, font=F_SANS_B(12))
            tag_txt = tag + " "
            d.text((nx, yy), tag_txt, font=F_SANS_B(12), fill=CAT_COLORS[tag])
            tx = nx + d.textlength(tag_txt, font=F_SANS_B(12)) + 4
            first_w = x + col_w - tx
            lines = wrap2(d, head, F_SANS_B(13), first_w, col_w)
            assert len(lines) <= 2, f"brief {idx+1} headline too long: {head}"
            hy = yy
            hy = draw_lines(d, lines[:1], tx, hy, F_SANS_B(13), INK, 15)
            if len(lines) == 2:
                hy = draw_lines(d, lines[1:], x, hy, F_SANS_B(13), INK, 15)
            else:
                hy = yy + 15
            dl = wrap(d, deck, F_SANS(10), col_w, max_lines=1)
            assert len(dl) == 1 and "…" not in dl[0], f"brief {idx+1} deck too long: {deck}"
            draw_lines(d, dl, x, hy, F_SANS(10), (80, 76, 68), 13)
    y = y + rows * cell_h + 4
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=1)
    y += 8

    # ---- footer
    fw = d.textlength(SOURCES, font=F_SANS(10))
    d.text(((W - fw) / 2, y), SOURCES, font=F_SANS(10), fill=MUTED)
    y += 16
    foot = "Drawn entirely by code — no photographs.  •  All events happened or were first reported on Friday 4 December 2026."
    fw2 = d.textlength(foot, font=F_SANS(10))
    d.text(((W - fw2) / 2, y), foot, font=F_SANS(10), fill=MUTED)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else None
    if out is None:
        out = "/output/entry.png" if os.path.isdir("/output") else os.path.join(BASE, "entry.png")
    img = build()
    assert img.size == (1024, 1024)
    img.save(out, format="PNG")
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
