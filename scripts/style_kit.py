"""House style for academic talks: burgundy title bar, grey and bright-red emphasis, thin bottom line with a large page number.

Works for English and Traditional Chinese decks (Arial + Microsoft JhengHei). Coordinates are on the 1920 x 1080 canvas of slide_kit.
Content area of a page: x 72-1848, y 130-1040.
"""
import logging
import os
import struct
import matplotlib
matplotlib.use("Agg")
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from slide_kit import *

WINE, BRIGHT, RED_TEXT = "722F42", "E5495A", "D92B45"
LIGHT, MID, DARK, BAR_GRAY, ARROW = "F2F2F2", "6E6E6E", "5A5A5A", "BDBDBD", "8C8C8C"
TEXT, BIG_NO = "2E1A1A", "E6E6E6"
ICON_FONT = ["Microsoft JhengHei", "Noto Sans CJK TC", "DejaVu Sans"]


def page(prs, title, n=None):
    """content page; build steps of one concept pass the same n; without n the page number is the slide's position"""
    s = blank_slide(prs)
    chrome(s, title, footer=False)
    rect(s, 0, 1062, 1920, 18, fill=WINE, radius=0)
    text(s, 1740, 985, 120, 72, str(len(prs.slides) if n is None else n), size=44, color=MID, bold=True, align="r", anchor="m")
    return s


def outline(prs, items, answer=None, title="Outline", n=1):
    """items: (number, section name, one line); answer: optional sentence in a callout below the rows"""
    s = page(prs, title, n)
    for i, (no, name, sub_) in enumerate(items):
        y = 150 + i * 150
        rect(s, 72, y, 1776, 132, fill=LIGHT)
        text(s, 100, y, 130, 132, no, size=46, bold=True, color=RED_TEXT, anchor="m")
        text(s, 240, y, 640, 132, name, size=32, bold=True, color=WINE, anchor="m")
        text(s, 880, y, 950, 132, sub_, size=27, color=TEXT, anchor="m")
    if answer:
        callout(s, 960, 150 + len(items) * 150 + 10, [answer], size=28, anchor="c")
    return s


def cover(prs, title_lines, subtitle, name, date, icon, alt="", title_size=50):
    s = blank_slide(prs)
    text(s, 110, 300, 1000, 220, title_lines, size=title_size, color=WINE, bold=True, anchor="m")
    rect(s, 110, 545, 120, 8, fill=BRIGHT, radius=0)
    text(s, 110, 585, 1000, 60, subtitle, size=28, color=MID)
    text(s, 110, 740, 1000, 50, name, size=30, color=TEXT)
    text(s, 110, 800, 1000, 46, date, size=22, color=MID)
    picture(s, icon, 1130, 210, 700, 630, alt=alt)
    return s


def section(prs, no, title, sub, icon, alt=""):
    s = blank_slide(prs)
    text(s, 110, 150, 700, 280, no, size=170, color=BIG_NO, bold=True, anchor="m")
    text(s, 110, 450, 1000, 100, title, size=56, color=WINE, bold=True, anchor="m")
    rect(s, 110, 570, 120, 8, fill=BRIGHT, radius=0)
    text(s, 110, 605, 1000, 60, sub, size=30, color=MID)
    picture(s, icon, 1140, 240, 680, 612, alt=alt)
    return s


def backup(slide):
    """keep a slide in the file but skip it in the show; put these after the last page"""
    slide._element.set("show", "0")
    return slide


def references(prs, items, title="References", size=21):
    """numbered list, one string per source, continued on more pages when it does not fit; returns the pages. Cite as [n] on the slides."""
    pages, y = [], 1041
    for i, item in enumerate(items, 1):
        h = 32 * (1 + int(text_width(item, size) // 1640)) + 12
        if y + h > 980:
            pages.append(page(prs, title))
            y = 130
        text(pages[-1], 72, y, 80, h, f"[{i}]", size=size, bold=True, color=WINE)
        text(pages[-1], 152, y, 1690, h, item, size=size)
        y += h
    return pages


def mp4_seconds(path):
    """length of an MP4 or MOV file, read from its movie header"""
    with open(path, "rb") as f:
        end = os.path.getsize(path)
        while f.tell() < end:
            start = f.tell()
            size, kind = struct.unpack(">I4s", f.read(8))
            if size == 1:
                size = struct.unpack(">Q", f.read(8))[0]
            if kind == b"moov":
                continue                        # step inside: mvhd is its child
            if kind == b"mvhd":
                long_ = f.read(4)[0] == 1
                f.read(16 if long_ else 8)
                scale, length = struct.unpack(">IQ" if long_ else ">II", f.read(12 if long_ else 8))
                return length / scale
            f.seek(start + size if size else end)
    raise ValueError(f"no movie header in {path}")


BADGE = "Video badge"


def tagged_video(slide, path, x, y, w, h, poster, alt, badge_h=62):
    """looping, muted video with a red "Video N" badge at its top right, numbered in the order of the calls.

    A video may not start by itself after going back to its slide, so a click on the badge plays it from the start;
    a click on the video pauses or resumes. alt says what the video shows and its speed. Returns (elements, box)."""
    deck = slide.part.package.presentation_part.presentation
    n = 1 + sum(sh.name == BADGE for s in deck.slides for sh in s.shapes)
    els, box = video(slide, path, x, y, w, h, poster=poster)
    props = els[0].find(".//" + qn("p:cNvPr"))
    props.set("descr", f"Video {n}: {alt}")
    k = badge_h / 62
    bw = (212 if n < 10 else 236) * k
    bx, by = box[0] + box[2] - bw, box[1]
    base = rect(slide, bx, by, bw, badge_h, fill=RED_TEXT, line="FFFFFF", line_w=3, radius=0)
    base[0].find(".//" + qn("p:cNvPr")).set("name", BADGE)
    play = rect(slide, bx + 16 * k, by + 17 * k, 28 * k, 28 * k, fill="FFFFFF", radius=0, shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
    play[0].find(".//" + qn("a:xfrm")).set("rot", "5400000")
    label = text(slide, bx + 40 * k, by, bw - 40 * k, badge_h, f"Video {n}", size=32 * k, bold=True, color="FFFFFF", align="c", anchor="m")
    badge = list(base) + list(play) + list(label)
    video_replay(slide, props.get("id"), [e.find(".//" + qn("p:cNvPr")).get("id") for e in badge], round(1000 * mp4_seconds(path)))
    return els + badge, box


def icon_canvas():
    """1000 x 900 drawing area for the talk's schematic, transparent background"""
    plt.rcParams["font.family"] = ICON_FONT
    fig = plt.figure(figsize=(5, 4.5), dpi=400)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1000)
    ax.set_ylim(900, 0)
    ax.axis("off")
    return fig, ax


def rbox(ax, x, y, w, h, r, **k):
    ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r},rounding_size={r}", joinstyle="round", **k))


def save_icon(fig, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    fig.savefig(path, transparent=True)
    plt.close(fig)
    return path
