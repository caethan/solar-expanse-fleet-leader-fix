"""Render the Steam Workshop preview image.

The game's uploader looks for <dll base name>.png next to the DLL, and Steam requires it under 1 MB.
The 143% figure is from the diagnosed save: 'SOLAR ORBIT 7', a 153-ship sail fleet.

    python workshop/make_preview.py
"""
import os
import random

from PIL import Image, ImageDraw, ImageFont

SIZE = 512
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "SolarExpanseFleetLeaderFix.png")
FONTS = r"C:\Windows\Fonts"

RED = (235, 90, 80)
GREEN = (110, 220, 140)
DIM = (120, 135, 165)
TEXT = (225, 230, 245)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def ship(d, x, y, s, fill):
    """A small arrowhead pointing right."""
    d.polygon([(x + s, y), (x - s, y - s * 0.7), (x - s * 0.45, y), (x - s, y + s * 0.7)], fill=fill)


def fleet(d, x, y, leader_fill, follower_fill):
    ship(d, x, y, 11, leader_fill)
    for i, (dx, dy) in enumerate([(-24, -16), (-24, 16), (-46, -30), (-46, 0), (-46, 30)]):
        ship(d, x + dx, y + dy, 6, follower_fill)


def progress(d, left, right, y, frac_shown, frac_full, col, track):
    h = 18
    d.rounded_rectangle([left, y, right, y + h], radius=6, fill=track)
    w = int((right - left) * min(frac_shown, frac_full))
    d.rounded_rectangle([left, y, left + w, y + h], radius=6, fill=col)


def main():
    img = Image.new("RGB", (SIZE, SIZE))
    d = ImageDraw.Draw(img)

    for y in range(SIZE):
        t = y / SIZE
        d.line([(0, y), (SIZE, y)], fill=(int(14 - 8 * t), int(20 - 12 * t), int(44 - 28 * t)))

    rnd = random.Random(11)
    for _ in range(140):
        x, y = rnd.randrange(SIZE), rnd.randrange(SIZE)
        b = rnd.randrange(90, 230)
        r = 1 if rnd.random() < 0.85 else 2
        d.ellipse([x, y, x + r - 1, y + r - 1], fill=(b, b, min(255, b + 20)))

    title = font("segoeuib.ttf", 48)
    sub = font("segoeui.ttf", 21)
    label = font("segoeuib.ttf", 22)
    small = font("segoeui.ttf", 17)
    num = font("consolab.ttf", 22)

    d.text((SIZE // 2, 58), "FLEET LEADER FIX", font=title, fill=(240, 244, 255), anchor="mm")
    d.text((SIZE // 2, 104), "Fleet missions no longer get stuck", font=sub, fill=(170, 185, 215), anchor="mm")
    d.text((SIZE // 2, 130), "in transit past 100%", font=sub, fill=(170, 185, 215), anchor="mm")

    left, right = 150, 470

    # Before: leader frozen at the launch point, progress overflowing.
    y0 = 190
    d.text((40, y0), "BEFORE", font=label, fill=RED, anchor="lm")
    fleet(d, 105, y0 + 62, RED, tuple(int(c * 0.55) for c in RED))
    progress(d, left, right, y0 + 40, 1.0, 1.0, tuple(int(c * 0.75) for c in RED), (40, 30, 40))
    d.text((right, y0 + 80), "143%  never arrives", font=num, fill=RED, anchor="rm")
    d.text((left, y0 + 108), "reload: cargo delivered, ships left behind", font=small, fill=DIM, anchor="lm")

    # After: fleet at destination.
    y1 = 340
    d.text((40, y1), "AFTER", font=label, fill=GREEN, anchor="lm")
    fleet(d, 105, y1 + 62, GREEN, tuple(int(c * 0.55) for c in GREEN))
    progress(d, left, right, y1 + 40, 1.0, 1.0, GREEN, (25, 40, 35))
    d.text((right, y1 + 80), "100%  arrived", font=num, fill=GREEN, anchor="rm")

    d.text((SIZE // 2, SIZE - 22), "BepInEx 5 plugin  \u00b7  sails, haulers, any fleet",
           font=small, fill=DIM, anchor="mm")

    img.save(OUT, optimize=True)
    print(f"{OUT}: {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
