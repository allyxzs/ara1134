#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Mirrors the real UI: dark premium dashboard, blue->green weekly ramp steps.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BLUE, GREEN = (56, 189, 248), (52, 211, 153)
MINUTES = [10, 11, 12.1, 13.3, 14.6, 16.1, 17.7, 18]


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = "/usr/share/fonts/truetype/dejavu/" + name
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def mix(t):
    return tuple(round(BLUE[i] + (GREEN[i] - BLUE[i]) * t) for i in range(3))


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (4, 18, 31))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(4 + int(6 * y / H), 18 + int(16 * y / H),
                                       31 + int(14 * y / H)))
    d.ellipse([-200, -240, 420, 320], fill=BLUE + (52,))
    d.ellipse([840, 430, 1380, 920], fill=GREEN + (44,))
    d.rounded_rectangle([48, 36, 540, 92], 28, fill=(255, 255, 255, 18),
                        outline=(255, 255, 255, 45))
    d.text((72, 50), "ARA 1134 · Posture Plan", font=font(26, True),
           fill=(232, 247, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=GREEN if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True),
               fill=(4, 32, 46) if i == 0 else (220, 240, 250))
    d.text((52, 118), "Weekly ramp · minutes per session", font=font(30, True),
           fill=(240, 250, 255))
    # hero glass panel with the ramp steps
    d.rounded_rectangle([48, 180, 800, 690], 32, fill=(255, 255, 255, 14),
                        outline=(255, 255, 255, 50), width=2)
    base, top = 640, 260
    slot = 700 / len(MINUTES)
    active = min(len(MINUTES) - 1, int(t * len(MINUTES)))
    for i, m in enumerate(MINUTES):
        grow = 1.0 if i <= active else 0.55
        h = (m / 18) * (base - top) * grow
        x = 74 + i * slot
        col = mix(i / (len(MINUTES) - 1))
        d.rounded_rectangle([x, base - h, x + slot - 14, base], 14, fill=col + (235,),
                            outline=(255, 255, 255, 255) if i == active else None,
                            width=3 if i == active else 1)
        d.text((x + 8, base - h + 12), f"{m:g}", font=font(21, True), fill=(4, 32, 46))
        d.text((x + 14, base + 12), f"W{i + 1}", font=font(18, True),
               fill=(165, 216, 245))
    # side KPI cards
    cards = [("START", "10 min"), ("GOAL", "18 min"), ("WEEKS", "8")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([832, y, 1152, y + 112], 28, fill=(255, 255, 255, 18),
                            outline=(255, 255, 255, 45))
        d.text((862, y + 18), lab, font=font(19, True), fill=GREEN)
        d.text((862, y + 48), val, font=font(38, True), fill=(255, 255, 255))
    d.rounded_rectangle([832, 576, 1152, 690], 28, fill=(52, 211, 153, 40),
                        outline=GREEN + (160,), width=2)
    d.text((862, 600), "Stop if it hurts.", font=font(22, True), fill=(220, 252, 231))
    d.text((862, 636), "Not a prescription.", font=font(20), fill=(190, 242, 220))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.99).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
