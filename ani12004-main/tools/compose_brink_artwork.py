#!/usr/bin/env python3
"""Compose the BRINK-themed profile banner from its bundled landscape artwork.
Requires Pillow. Run from the repository root with:
    python tools/compose_brink_artwork.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SOURCE = ASSETS / "brink-landscape-source.jpg"


def font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def make_hero():
    source = Image.open(SOURCE).convert("RGB")
    sw, sh = source.size
    target_ratio = 1100 / 430
    crop_h = int(sw / target_ratio)
    top = max(0, min(sh - crop_h, 38))
    source = source.crop((0, top, sw, top + crop_h)).resize((1100, 430), Image.Resampling.LANCZOS)
    base = source.convert("RGBA")

    # Left-to-right shade keeps the headline readable without hiding the landscape.
    shade = Image.new("RGBA", base.size, (0, 0, 0, 0))
    px = shade.load()
    for x in range(base.width):
        alpha = int(142 * max(0, 1 - x / 760) ** 1.55)
        for y in range(base.height):
            px[x, y] = (3, 19, 16, alpha)
    base = Image.alpha_composite(base, shade)
    draw = ImageDraw.Draw(base, "RGBA")

    # Fine frame and quiet editorial markers.
    draw.rounded_rectangle((15, 15, 1085, 415), radius=20, outline=(168, 211, 177, 105), width=1)
    draw.ellipse((42, 34, 52, 44), fill=(126, 224, 184, 255))
    draw.text((64, 30), "BIOME / OS", font=font(15, True), fill=(227, 239, 224, 255))
    draw.text((189, 33), "PERSONAL DEVELOPER PROFILE", font=font(10, True), fill=(160, 198, 173, 255))

    draw.text((43, 119), "ANIL", font=font(74, True), fill=(246, 245, 229, 255), stroke_width=1, stroke_fill=(13, 34, 27, 150))
    draw.text((43, 196), "SUTHAR", font=font(74, True), fill=(246, 245, 229, 255), stroke_width=1, stroke_fill=(13, 34, 27, 150))
    draw.rounded_rectangle((48, 286, 151, 291), radius=3, fill=(113, 220, 172, 255))
    draw.text((48, 307), "CLOUD  /  DEVOPS  /  BACKEND SYSTEMS", font=font(14, True), fill=(221, 237, 218, 255))
    draw.text((48, 337), "Building useful things, one careful iteration at a time.", font=font(14), fill=(197, 218, 199, 255))

    # BRINK is presented as the flagship project, not as an admin product or website.
    card = (679, 286, 1045, 384)
    draw.rounded_rectangle(card, radius=13, fill=(7, 29, 24, 218), outline=(132, 187, 151, 190), width=1)
    draw.text((699, 302), "CURRENT FLAGSHIP", font=font(9, True), fill=(133, 222, 181, 255))
    draw.text((699, 321), "BRINK  /  DISCORD BOT", font=font(18, True), fill=(244, 242, 225, 255))
    draw.text((699, 351), "A better foundation for growing communities", font=font(10), fill=(196, 218, 199, 255))
    draw.text((1048, 398), "BENGALURU, INDIA  •  2026", font=font(9, True), fill=(207, 226, 208, 235), anchor="ra")

    base.convert("RGB").save(ASSETS / "brink-hero.png", optimize=True)


if __name__ == "__main__":
    if not SOURCE.exists():
        raise SystemExit(f"Missing bundled source artwork: {SOURCE}")
    make_hero()
    print("Created assets/brink-hero.png")
