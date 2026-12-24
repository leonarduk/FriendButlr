"""Make the site's favicon, Apple touch icon and social preview image.

Input is the app's own icon, assets/icons/icon-512.png (copied from the app's
public/icon-512.png). assets/icons/favicon.svg is a plain copy of the app's
public/icon.svg: copy both when the app's icon changes. Run from the repository
root:

    python3 tools/make-images.py

Needs Pillow. The social preview uses the Inter font if it is installed
(fonts-inter on Debian/Ubuntu) and DejaVu Sans otherwise; the font is drawn into
the PNG, so the site itself loads no fonts. The image holds only the app icon,
its name and a short line about it: no notebook data.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "assets" / "icons"
CREAM = (245, 241, 232)
GOLD = (217, 164, 65)
NAME = "FriendButlr"
LINES = ["A private notebook for keeping in touch", "with the people who matter."]
FOOT = "Your notebook stays on your device."

FONT_DIRS = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/dejavu"]


def font(names, size):
    for d in FONT_DIRS:
        for n in names:
            p = Path(d) / n
            if p.exists():
                return ImageFont.truetype(str(p), size)
    return ImageFont.load_default(size)


def main():
    icon = Image.open(ICONS / "icon-512.png").convert("RGB")

    icon.resize((32, 32), Image.LANCZOS).save(ICONS / "favicon-32.png", optimize=True)
    # Apple touch icons are opaque squares; iOS rounds the corners itself.
    icon.resize((180, 180), Image.LANCZOS).save(ICONS / "apple-touch-icon.png", optimize=True)

    w, h = 1200, 630
    # The icon's own background colour, so it sits on the image without a
    # visible square.
    img = Image.new("RGB", (w, h), icon.getpixel((0, 0)))
    img.paste(icon.resize((400, 400), Image.LANCZOS), (20, (h - 400) // 2))
    d = ImageDraw.Draw(img)
    bold = font(["Inter-Bold.otf", "DejaVuSans-Bold.ttf"], 96)
    body = font(["Inter-Regular.otf", "DejaVuSans.ttf"], 38)
    small = font(["Inter-Medium.otf", "DejaVuSans.ttf"], 32)
    x = 430
    d.text((x, 170), NAME, font=bold, fill=CREAM)
    y = 310
    for line in LINES:
        d.text((x, y), line, font=body, fill=CREAM)
        y += 52
    d.text((x, y + 40), FOOT, font=small, fill=GOLD)
    right = max(d.textbbox((x, 0), t, font=f)[2] for t, f in
                [(NAME, bold), (FOOT, small)] + [(l, body) for l in LINES])
    assert right <= w - 40, f"text runs to x={right}, past the right margin"
    img.save(ICONS / "social-preview.png", optimize=True)


if __name__ == "__main__":
    main()
