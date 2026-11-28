#!/usr/bin/env python3
"""Render the news-image-20261127 front page: 1024x1024, 6 stories, one image."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 48
BG = (253, 251, 245)      # paper white
INK = (18, 18, 18)
RULE = (18, 18, 18)
ACCENT = (150, 30, 25)    # deep red accent

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def wrap_hanging(draw, text, fnt, first_w, rest_w):
    """Greedy word wrap; first line fits first_w, the rest fit rest_w."""
    words = text.split()
    lines, cur = [], ""
    limit = first_w
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= limit:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
            limit = rest_w
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("EU SUMMIT ENDS IN DEADLOCK",
     "After 12 hours in Brussels, EU leaders fail to agree the 2028-2034 "
     "budget and a \u20ac45bn loan for Ukraine. 24 nations back the plan; "
     "a decision is delayed to December."),
    ("RUSSIA PASSES RECORD DEFENCE BUDGET",
     "Moscow approves a $609bn defence budget, the highest since the "
     "Soviet era, as military spending keeps climbing."),
    ("HOUTHIS STRIKE SAUDI ARAMCO REFINERY",
     "A strike on the Jazan refinery kills one Nepalese worker and partly "
     "halts operations. A Saudi-led coalition bombs Sanaa in retaliation."),
    ("HACKERS BREACH USAF FLAGSHIP CLOUD",
     "Cloud One, the US Air Force's flagship cloud platform, is breached. "
     "A security investigation is now under way."),
    ("NEW ZEALAND: COALITION ONE SEAT SHORT",
     "The final count leaves the governing coalition with 65 of 130 seats, "
     "one short of a majority. Luxon must negotiate with a centrist party "
     "to stay in office."),
    ("ISRAELI STRIKE ON GAZA KILLS 10",
     "A strike on an apartment in Deir al-Balah kills 10 people, including "
     "senior Hamas official Khaled Abu Nada."),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Outer frame
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
    d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

    # Masthead
    title_f = font(SERIF_B, 58)
    title = "THE WORLD FRONT PAGE"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 44), title, font=title_f, fill=INK)

    date_f = font(SANS, 24)
    date = "27 November 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 118), date, font=date_f, fill=ACCENT)

    # Double rule under masthead
    d.line([MARGIN, 164, W - MARGIN, 164], fill=RULE, width=4)
    d.line([MARGIN, 172, W - MARGIN, 172], fill=RULE, width=1)

    # Grid: 2 columns x 3 rows
    grid_top = 196
    grid_bottom = 936
    grid_left = MARGIN
    grid_right = W - MARGIN
    gutter = 28
    col_w = (grid_right - grid_left - gutter) // 2
    row_h = (grid_bottom - grid_top) // 3

    head_f = font(SANS_B, 26)
    body_f = font(SANS, 19)
    num_f = font(SERIF_B, 20)

    for i, (headline, summary) in enumerate(STORIES):
        row, col = divmod(i, 2)
        x0 = grid_left + col * (col_w + gutter)
        y0 = grid_top + row * row_h
        x1 = x0 + col_w

        # story number, inline with the headline's first line
        # (was a line of its own: wasted ~30px per story and pushed
        # every summary down; the hanging indent keeps the number
        # attached to its headline instead)
        num = "%d." % (i + 1)
        num_w = d.textlength(num + " ", font=num_f)
        lines = wrap_hanging(d, headline, head_f,
                             col_w - num_w - 10, col_w)
        y = y0
        d.text((x0, y), num, font=num_f, fill=ACCENT)
        for j, ln in enumerate(lines[:3]):
            lx = x0 + num_w + 10 if j == 0 else x0
            d.text((lx, y), ln, font=head_f, fill=INK)
            y += 33

        # thin divider under headline
        d.line([x0, y + 4, x1, y + 4], fill=(120, 120, 120), width=1)
        y += 16

        # summary, wrapped, max 4 lines (28px leading: the inline
        # number freed ~30px per story, so the body gets airier
        # leading instead of leaving the slack at the row bottom)
        for ln in wrap(d, summary, body_f, col_w)[:4]:
            d.text((x0, y), ln, font=body_f, fill=(40, 40, 40))
            y += 28

    # Footer
    d.line([MARGIN, 958, W - MARGIN, 958], fill=RULE, width=1)
    foot_f = font(SANS, 17)
    foot = "Six stories, one page  |  The World Front Page  |  27 November 2026"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 968), foot, font=foot_f, fill=(90, 90, 90))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "news-frontpage.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
