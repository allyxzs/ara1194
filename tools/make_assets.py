#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark coral sunset horizon, sun rising with the
40% weighted progress, glass KPI cards and tickable action steps.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CORAL = (255, 122, 89); PEACH = (255, 177, 153); CREAM = (255, 233, 226)


def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else \
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (22, 8, 18)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):  # dark plum -> coral dusk gradient
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(22 + 70 * k), int(8 + 22 * k), int(18 + 26 * k)))
    # top bar + language pills
    d.rounded_rectangle([48, 32, 560, 88], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 46), "ARA 1194 · Healthy Relationships", font=font(24, True), fill=CREAM)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 32, x + 60, 88], 28, fill=CORAL if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 48), lab, font=font(20, True), fill=(43, 13, 18) if i == 0 else (255, 217, 207))
    d.text((52, 112), "Sunset horizon · weighted progress", font=font(30, True), fill=CREAM)
    # hero: sunset sky panel, sun rises with t (0 -> 40% progress)
    d.rounded_rectangle([48, 168, 700, 690], 32, fill=(255, 255, 255, 14), outline=(255, 255, 255, 50), width=2)
    for y in range(190, 610):  # sky inside panel
        k = (y - 190) / 420
        col = (int(43 + (255 - 43) * k * k), int(16 + (138 - 16) * k * k), int(48 + (92 - 48) * k))
        d.line([(70, y), (678, y)], fill=col)
    sun_cy = 610 - int(40 + 130 * t)  # rises as progress grows
    d.ellipse([374 - 105, sun_cy - 105, 374 + 105, sun_cy + 105], fill=CORAL + (70,))
    d.ellipse([374 - 78, sun_cy - 78, 374 + 78, sun_cy + 78], fill=(255, 150, 100))
    d.ellipse([374 - 52, sun_cy - 62, 374 + 52, sun_cy + 42], fill=(255, 205, 150))
    d.rectangle([70, 610, 678, 668], fill=(18, 6, 13))          # horizon land
    d.line([(70, 610), (678, 610)], fill=PEACH, width=4)
    pct = int(round(40 * t))
    d.text((330, 618), f"{pct}%", font=font(40, True), fill=CREAM)
    # side KPI cards
    cards = [("WEIGHTED PROGRESS", "40.0%"), ("STEPS DONE", "3/9"), ("OVERDUE", "2")]
    for i, (lab, val) in enumerate(cards):
        y = 168 + i * 118
        d.rounded_rectangle([732, y, 1152, y + 100], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
        d.text((762, y + 14), lab, font=font(18, True), fill=PEACH)
        d.text((762, y + 42), val, font=font(36, True), fill=(255, 255, 255))
    # checklist rows (checks appear with t)
    steps = [("Weekly check-in conversation", True), ("Apologize and repair…", False),
             ("Share the weekly calendar", False)]
    for i, (lab, done) in enumerate(steps):
        y = 540 + i * 52
        d.rounded_rectangle([732, y, 1152, y + 42], 14, fill=(255, 255, 255, 16),
                            outline=CORAL + (200,) if i == 1 else (255, 255, 255, 40))
        d.rounded_rectangle([748, y + 10, 770, y + 32], 6, outline=PEACH, width=2,
                            fill=CORAL if done and t > 0.25 else None)
        if done and t > 0.25:
            d.line([(752, y + 21), (758, y + 28), (767, y + 14)], fill=(43, 13, 18), width=3)
        d.text((784, y + 10), lab, font=font(19), fill=CREAM)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
