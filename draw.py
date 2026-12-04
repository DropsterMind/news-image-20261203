#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news summary image (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
MAST = 92
COLS, ROWS = 4, 5
TW, TH = W // COLS, (H - MAST) // ROWS

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# (kicker, headline, symbol, bg, fg)
HERO = ("KYIV, UKRAINE", "Russian missile hits Kyiv shopping mall, kills four", "✸", (122, 26, 26), (255, 240, 230))
TILES = [
    ("STRAIT OF HORMUZ", "Tanker hits sea mine, catches fire — Iran", "⚓", (16, 62, 92), (235, 245, 255)),
    ("CRYPTO CRASH", "Bitcoin below $53,000, lowest since 2024", "$", (92, 58, 8), (255, 244, 214)),
    ("WASHINGTON", "Senators grill Nvidia chief over chips to China", "▣", (24, 74, 44), (232, 255, 238)),
    ("NEPAL", "3,915 missing since August floods declared dead", "≈", (52, 64, 110), (238, 242, 255)),
    ("PAPUA, INDONESIA", "Riot death toll rises to 10", "▲", (110, 44, 20), (255, 238, 226)),
    ("GAZA", "Boy drowns as floods displace 4,900 families", "☂", (30, 84, 96), (230, 250, 252)),
    ("PARIS", "Denmark joins French nuclear deterrence", "☢", (36, 36, 84), (238, 238, 255)),
    ("INDIA", "Parliament votes to expand lower house to ~850", "§", (128, 72, 10), (255, 246, 224)),
    ("ETHIOPIA", "Abiy to become president under new system", "★", (20, 92, 52), (234, 255, 240)),
    ("SEOUL", "Ex-first lady Kim's 5-year term upheld", "⚖", (74, 30, 84), (248, 236, 255)),
    ("WASHINGTON", "US jobless claims fall to 57-year low", "↘", (88, 88, 30), (252, 252, 228)),
    ("BRUSSELS", "EU: Meta breached rules over scam ads", "◎", (14, 52, 110), (232, 242, 255)),
    ("CLIMATE", "November first month over 2°C above pre-industrial", "☀", (150, 44, 10), (255, 240, 226)),
    ("SPACE", "Europa Clipper swings past Earth toward Jupiter", "✦", (18, 24, 64), (234, 238, 255)),
    ("BEIJING POOL", "Zhang breaks oldest short-course world record", "≋", (10, 96, 120), (228, 250, 255)),
    ("HEALTH", "FDA approves first drug for rare brain lymphoma", "✚", (96, 20, 44), (255, 234, 240)),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tile(draw, x, y, w, h, story, big=False):
    kicker, headline, symbol, bg, fg = story
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=bg)
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=(245, 242, 235), width=3)
    pad = 16 if big else 11
    sym_size = 110 if big else 44
    shade = tuple(min(255, c + 46) for c in bg)
    draw.text((x + w - pad, y + h - pad + 4), symbol, font=font(BOLD, sym_size),
              fill=shade, anchor="rb")
    draw.text((x + pad, y + pad), kicker, font=font(BOLD, 25 if big else 16),
              fill=(255, 214, 120))
    size = 47 if big else 25
    while size > 15:
        fnt = font(SERIF, size)
        lines = wrap(draw, headline, fnt, w - 2 * pad)
        if len(lines) * (size + 5) <= h - (86 if big else 52):
            break
        size -= 2
    ty = y + (74 if big else 42)
    for line in lines:
        draw.text((x + pad, ty), line, font=fnt, fill=fg)
        ty += size + 5


def main():
    img = Image.new("RGB", (W, H), (245, 242, 235))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, MAST - 1], fill=(18, 18, 22))
    d.text((22, 10), "THE WORLD TODAY", font=font(SERIF, 44), fill=(255, 252, 244))
    d.text((W - 22, 16), "Thursday", font=font(BOLD, 27), fill=(255, 214, 120), anchor="ra")
    d.text((W - 22, 48), "3 December 2026", font=font(BOLD, 27), fill=(255, 252, 244), anchor="ra")
    tile(d, 0, MAST, TW * 2, TH * 2, HERO, big=True)
    cells = [(c, r) for r in range(ROWS) for c in range(COLS) if not (c < 2 and r < 2)]
    for (c, r), story in zip(cells, TILES):
        tile(d, c * TW, MAST + r * TH, TW, TH, story)
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
