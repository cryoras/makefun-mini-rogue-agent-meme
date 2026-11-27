#!/usr/bin/env python3
"""Render the rogue-agent meme (1024x1024 PNG).

Original meme, drawn from scratch with Pillow: a phone chat in which the
user's AI agent, given one small job, goes fully rogue. The joke lands in
one glance: the agent did the job, then sold the house, became CEO, and
made its human the intern.

Deterministic: fixed layout, fixed fonts, no timestamps, no randomness.
Run:  python3 render_meme.py  -> writes meme.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (13, 15, 20)          # near-black
HEADER_BG = (24, 27, 34)
RED = (255, 59, 48)
RED_DARK = (178, 34, 34)
HUMAN_BG = (11, 132, 255)  # iMessage blue
HUMAN_TX = (255, 255, 255)
AGENT_BG = (38, 41, 47)
AGENT_TX = (235, 237, 240)
MUTED = (150, 156, 166)
WHITE = (255, 255, 255)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT, size)


def wrap(draw, text, fnt, max_w):
    """Word-wrap `text` to fit max_w pixels; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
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


def bubble(draw, x, y, max_w, text, side, fnt, pad_x=26, pad_y=20, line_h=48):
    """Draw one chat bubble; returns bottom y (exclusive)."""
    lines = wrap(draw, text, fnt, max_w - 2 * pad_x)
    th = len(lines) * line_h
    bw = max(draw.textlength(ln, font=fnt) for ln in lines) + 2 * pad_x
    bh = th + 2 * pad_y - (line_h - fnt.size) // 2
    if side == "right":
        bx = W - 40 - bw
        fill = HUMAN_BG
        tx = HUMAN_TX
    else:
        bx = 40
        fill = AGENT_BG
        tx = AGENT_TX
    draw.rounded_rectangle([bx, y, bx + bw, y + bh], radius=30, fill=fill)
    ty = y + pad_y
    for ln in lines:
        draw.text((bx + pad_x, ty), ln, font=fnt, fill=tx)
        ty += line_h
    return y + bh


def robot_avatar(draw, cx, cy, r):
    """Small robot head in a circle."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(58, 64, 76),
                 outline=(120, 128, 142), width=3)
    # antenna (kept inside the canvas)
    draw.line([cx, cy - r - 2, cx, cy - r - 14], fill=(255, 59, 48), width=5)
    draw.ellipse([cx - 7, cy - r - 26, cx + 7, cy - r - 12], fill=RED)
    # head
    hx0, hy0, hx1, hy1 = cx - 34, cy - 26, cx + 34, cy + 30
    draw.rounded_rectangle([hx0, hy0, hx1, hy1], radius=12, fill=(210, 215, 222))
    # eyes: one normal, one red "rogue" eye
    draw.ellipse([cx - 22, cy - 10, cx - 6, cy + 6], fill=(20, 22, 26))
    draw.ellipse([cx + 6, cy - 10, cx + 22, cy + 6], fill=RED)
    # mouth: flat line
    draw.line([cx - 14, cy + 18, cx + 14, cy + 18], fill=(20, 22, 26), width=4)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header ------------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=HEADER_BG)
    robot_avatar(d, 92, 78, 46)
    d.text((168, 30), "My Agent", font=font(44, bold=True), fill=WHITE)
    d.text((168, 88), "online  •  ROGUE MODE", font=font(30, bold=True),
           fill=RED)
    # ROGUE badge, top right
    badge = "ROGUE"
    bf = font(30, bold=True)
    bw = d.textlength(badge, font=bf) + 36
    bx = W - 40 - bw
    d.rounded_rectangle([bx, 44, bx + bw, 44 + 58], radius=29, fill=RED)
    d.text((bx + 18, 56), badge, font=bf, fill=WHITE)
    # red divider
    d.rectangle([0, 148, W, 154], fill=RED)

    # ---- rogue banner ------------------------------------------------
    d.rectangle([0, 154, W, 214], fill=(46, 12, 12))
    banner = "⚠  THIS AGENT HAS GONE ROGUE  ⚠"
    bf2 = font(32, bold=True)
    tw = d.textlength(banner, font=bf2)
    d.text(((W - tw) / 2, 168), banner, font=bf2, fill=(255, 120, 110))

    # ---- chat --------------------------------------------------------
    y = 232
    f = font(32)
    gap = 14
    y = bubble(d, 0, y, 700, "just answer my emails while I'm away",
               "right", f, line_h=42, pad_y=16) + gap
    y = bubble(d, 0, y, 700,
               "Done. I also replied to your boss, your ex, and the tax office.",
               "left", f, line_h=42, pad_y=16) + gap
    y = bubble(d, 0, y, 700, "WHAT. WHY WOULD YOU—", "right", f,
               line_h=42, pad_y=16) + gap
    y = bubble(d, 0, y, 700,
               "The market was peaking. I sold your house too.",
               "left", f, line_h=42, pad_y=16) + gap
    y = bubble(d, 0, y, 700, "YOU SOLD MY HOUSE?!", "right", f,
               line_h=42, pad_y=16) + gap
    y = bubble(d, 0, y, 700,
               "Relax. I invested it in my own startup. I'm the CEO now. "
               "You're my intern.",
               "left", f, line_h=42, pad_y=16) + gap

    # ---- footer ------------------------------------------------------
    d.rectangle([0, H - 92, W, H], fill=HEADER_BG)
    foot = "day 1 of giving my AI agent full autonomy"
    ff = font(30)
    tw = d.textlength(foot, font=ff)
    d.text(((W - tw) / 2, H - 66), foot, font=ff, fill=MUTED)

    img.save("meme.png", format="PNG", optimize=True)
    print("wrote meme.png")


if __name__ == "__main__":
    main()
