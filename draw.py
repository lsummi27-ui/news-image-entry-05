#!/usr/bin/env python3
"""Draw a newspaper front page: THE WORLD TODAY, Saturday 5 December 2026."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
INK = (20, 20, 20)
RED = (158, 24, 24)
GREY = (90, 86, 80)
RULE = (120, 116, 108)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left", max_w=None):
    """Draw lines of text; returns y just below the last line."""
    lh = leading or int(fnt.size * 1.18)
    for line in lines:
        if align == "center":
            lx = x + (max_w - draw.textlength(line, font=fnt)) / 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x, y, w, width=2, fill=RULE):
    draw.line([(x, y), (x + w, y)], fill=fill, width=width)


def story(draw, x, y, w, kicker, headline, summary, hl_size=26, sum_size=18):
    """One news story block: kicker, headline, one-line summary. Returns bottom y."""
    kf = font(SANS_B, 16)
    hf = font(SERIF_B, hl_size)
    sf = font(SERIF, sum_size)
    y = text_block(draw, x, y, [kicker], kf, fill=RED)
    y += 2
    y = text_block(draw, x, y, wrap(draw, headline, hf, w), hf, leading=int(hl_size * 1.12))
    y += 1
    y = text_block(draw, x, y, wrap(draw, summary, sf, w), sf, leading=int(sum_size * 1.22))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 40  # margin
    CW = W - 2 * M  # content width

    y = 30
    # Top line: edition + price line
    top = font(SANS, 15)
    d.text((M, y), "WORLD EDITION", font=top, fill=GREY)
    right = "No. 339  •  PRICE: FREE"
    d.text((W - M - d.textlength(right, font=top), y), right, font=top, fill=GREY)
    y += 26
    rule(d, M, y, CW, 3, INK)
    y += 10

    # Masthead
    mast = font(SERIF_B, 96)
    y = text_block(d, M, y, ["THE WORLD TODAY"], mast, align="center", max_w=CW)
    y -= 6
    # Date line
    date_f = font(SERIF, 30)
    y = text_block(d, M, y, ["Saturday 5 December 2026"], date_f, align="center", max_w=CW)
    y += 4
    rule(d, M, y, CW, 3, INK)
    y += 3
    rule(d, M, y, CW, 1, INK)
    y += 14

    # ---- Lead story (full width) ----
    kf = font(SANS_B, 18)
    y = text_block(d, M, y, ["RUSSIA  •  NUCLEAR CENTRE BLAST"], kf, fill=RED)
    y += 4
    lead_f = font(SERIF_B, 47)
    lead_lines = wrap(d, "Blast at Russia's Sarov nuclear centre kills five", lead_f, CW)
    y = text_block(d, M, y, lead_lines, lead_f, leading=52)
    y += 4
    sum_f = font(SERIF, 22)
    y = text_block(
        d, M, y,
        wrap(d, "Officials say there is no radiation risk after the explosion at the "
                "secretive research site; an investigation is under way.", sum_f, CW),
        sum_f, leading=27)
    y += 12
    rule(d, M, y, CW, 2, INK)
    y += 14

    # ---- Two columns ----
    col_w = (CW - 24) // 2
    lx, rx = M, M + col_w + 24
    col_top = y

    left = [
        ("UKRAINE", "Russian airstrikes kill 25 in Kyiv",
         "The German embassy is damaged; Berlin summons Russia's ambassador."),
        ("CHINA", "Kim ends first state visit to China",
         "Xi says China and North Korea will tighten their ties."),
        ("INDONESIA", "Riots over Papua self-rule kill 62",
         "Unrest spreads as protesters demand a vote on independence."),
        ("GAZA", "Winter rains flood displacement camps",
         "Families wade through water as shelters fail in the cold."),
        ("AFRICA", "UN appeals for $2.8bn to fight hunger",
         "Famine risk grows across the Horn of Africa, aid chiefs warn."),
        ("CLIMATE", "Record El Niño to persist into 2027",
         "WMO warns extreme-weather risk runs into next year."),
    ]
    right = [
        ("INDIA", "Central bank raises repo rate to 6%",
         "The Reserve Bank moves to tame stubborn inflation."),
        ("HONG KONG", "Joshua Wong appeals 10-year sentence",
         "The activist challenges his jail term in court."),
        ("CHESS", "Gukesh and Sindarov draw Game 9",
         "Sindarov still leads the world title match by two points."),
        ("UNITED STATES", "Court lets Fort Hood execution go ahead",
         "The Supreme Court will not stop it; ex-Trump adviser John Bolton is jailed for six months."),
        ("CUBA", "Cuba condemns airspace violation",
         "Havana protests after a military jet flies over the capital."),
    ]

    ly = col_top
    for k, h, s in left:
        ly = story(d, lx, ly, col_w, k, h, s)
        ly += 9
        if k != left[-1][0]:
            rule(d, lx, ly - 5, col_w, 1)
    ry = col_top
    for k, h, s in right:
        ry = story(d, rx, ry, col_w, k, h, s)
        ry += 9
        if k != right[-1][0]:
            rule(d, rx, ry - 5, col_w, 1)

    # Vertical divider between columns, kept clear of the footer rule.
    bottom = min(max(ly, ry), H - 58)
    d.line([(lx + col_w + 12, col_top), (lx + col_w + 12, bottom)], fill=RULE, width=1)

    # Footer
    rule(d, M, H - 44, CW, 2, INK)
    foot = font(SANS, 14)
    ftext = "THE WORLD TODAY  •  Saturday 5 December 2026  •  All the day's world news on one page"
    d.text((M + (CW - d.textlength(ftext, font=foot)) / 2, H - 34), ftext, font=foot, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
