"""Make a simple 1600x900 news card for @AIMasteryGuy.
Usage: python make_card.py "LABEL" "Headline text" "small footer line" out.png
LABEL is short, e.g. "NEW MODEL", "TOOL", "BREAKING", "THIS WEEK IN AI".
"""
import sys, textwrap
from PIL import Image, ImageDraw, ImageFont
label, headline, footer, out = sys.argv[1:5]
W, H = 1600, 900
BG, FG, ACC, MUTED = (250, 250, 248), (17, 17, 17), (37, 99, 235), (110, 110, 110)
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
import os
def font(kind, size):
    """Segoe UI on Windows, DejaVu or Liberation on Linux (cloud), else Pillow's built-in font."""
    names = {"bold": ["C:/Windows/Fonts/segoeuib.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"],
             "semi": ["C:/Windows/Fonts/seguisb.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"],
             "reg":  ["C:/Windows/Fonts/segoeui.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]}[kind]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size)
    return ImageFont.load_default(size)
f_label = font("semi", 38)
f_foot = font("reg", 34)
# label pill
lw = d.textlength(label.upper(), font=f_label)
d.rounded_rectangle((100, 100, 100 + lw + 56, 168), radius=34, fill=ACC)
d.text((128, 106), label.upper(), font=f_label, fill="white")
# headline: largest size that fits
for size in range(96, 40, -4):
    f_head = font("bold", size)
    chars = max(10, int(1400 / (size * 0.52)))
    lines = textwrap.wrap(headline, chars)
    lh = int(size * 1.18)
    if len(lines) * lh <= 520 and all(d.textlength(l, font=f_head) <= 1400 for l in lines):
        break
y = 230
for l in lines:
    d.text((100, y), l, font=f_head, fill=FG); y += lh
d.line((100, 760, 1500, 760), fill=(225, 225, 220), width=3)
d.text((100, 785), footer, font=f_foot, fill=MUTED)
handle = "@AIMasteryGuy"
d.text((1500 - d.textlength(handle, font=f_foot), 785), handle, font=f_foot, fill=ACC)
img.save(out)
print(out)
