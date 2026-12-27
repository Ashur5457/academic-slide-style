"""Put explanatory text on simulation frames and write an MP4: one panel, or two or more side by side to compare.

    from sim_video import Panel, compose
    compose("compare.mp4", [
        Panel("Version 1: rotate in place", frames_a, steps=[(0, "Tilt"), (4, "Full tilt")], results=[(5, "Outside", True)]),
        Panel("Version 2: shift halfway", frames_b, steps=[(0, "Tilt"), (4, "Full tilt")], results=[(5, "Inside", False)]),
    ], note="MuJoCo simulation, not real footage. The offset is exaggerated.", poster_at=5)

frames are equally sized PIL images or numpy arrays, for example from mujoco.Renderer. Needs ffmpeg, Pillow and numpy.
"""
import os
import subprocess
from dataclasses import dataclass, field

import numpy as np
from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont

WINE, RED, GREY, INK = "#722F42", "#D92B45", "#6E6E6E", "#2E1A1A"
FONTS = ["Microsoft JhengHei", "Noto Sans CJK TC", "Noto Sans CJK JP", "PingFang TC", "WenQuanYi Zen Hei", "Arial", "DejaVu Sans"]
TITLE_H, STEP_H, RESULT_H, NOTE_H, GAP = 66, 60, 60, 44, 4
BADGE_W = 330   # kept free at the top right for the "Video N" badge that tagged_video puts there


@dataclass
class Panel:
    title: str
    frames: list
    steps: list = field(default_factory=list)     # (start in seconds, text): what is happening now
    results: list = field(default_factory=list)   # (start in seconds, text, is_problem): what came out, red for a problem


def font(size):
    for name in FONTS:
        try:
            return ImageFont.truetype(font_manager.findfont(name, fallback_to_default=False), size)
        except ValueError:
            continue
    return ImageFont.load_default(size)


def current(entries, t):
    """the last entry that has started, or None"""
    return next((e for e in reversed(entries) if e[0] <= t), None)


def line(draw, x, y, width, words, size, colour, anchor="mm"):
    """one line at (x, y), made smaller until it fits width"""
    f = font(size)
    while draw.textlength(words, font=f) > width and size > 14:
        size -= 1
        f = font(size)
    draw.text((x, y), words, font=f, fill=colour, anchor=anchor)


def draw_frame(panels, i, fps, note):
    t = i / fps
    images = [Image.fromarray(f) if isinstance(f, np.ndarray) else f for f in (p.frames[min(i, len(p.frames) - 1)] for p in panels)]
    w, h = images[0].size
    width = len(panels) * (w + GAP) - GAP
    height = TITLE_H + STEP_H + h + RESULT_H + NOTE_H
    out = Image.new("RGB", (width + width % 2, height + height % 2), "white")
    draw = ImageDraw.Draw(out)
    for k, (p, image) in enumerate(zip(panels, images)):
        x = k * (w + GAP)
        last = k == len(panels) - 1               # the last panel is the proposed version
        draw.rectangle((x, 0, x + w, TITLE_H), fill=WINE if last else GREY)
        line(draw, x + 24, TITLE_H / 2, w - (BADGE_W if last else 48), p.title, 34, "white", "lm")
        out.paste(image.convert("RGB"), (x, TITLE_H + STEP_H))
        step, result = current(p.steps, t), current(p.results, t)
        if step:
            line(draw, x + w / 2, TITLE_H + STEP_H / 2, w - 24, step[1], 32, INK)
        if result:
            line(draw, x + w / 2, TITLE_H + STEP_H + h + RESULT_H / 2, w - 24, result[1], 34, RED if result[2] else WINE)
    line(draw, width / 2, height - NOTE_H / 2, width - 24, note, 22, GREY)
    return out


def compose(path, panels, note, fps=30, poster_at=0):
    """write the video and a poster next to it (same name, .jpg); note says it is a simulation and what is exaggerated or left out"""
    if not note:
        raise ValueError("note is required: say that this is a simulation and what is exaggerated or left out")
    count = max(len(p.frames) for p in panels)
    poster = os.path.splitext(path)[0] + ".jpg"
    first = draw_frame(panels, min(int(poster_at * fps), count - 1), fps, note)
    first.save(poster, quality=92)
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % first.size, "-r", str(fps), "-i", "-",
               "-c:v", "libx264", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", path]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as p:
        for i in range(count):
            p.stdin.write(draw_frame(panels, i, fps, note).tobytes())
        p.stdin.close()
    if p.returncode:
        raise RuntimeError(f"ffmpeg failed on {path}")
    return path, poster
