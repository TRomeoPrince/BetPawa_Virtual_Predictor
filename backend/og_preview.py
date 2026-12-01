"""Static public BPV social link preview, rendered as a JPEG and cached.

No private accounts, match data, prediction rules, odds or external assets.
Uses Pillow, already included in the project's runtime requirements.
"""
from __future__ import annotations

from functools import lru_cache
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
GREEN = (70, 235, 121)
LIME = (151, 254, 110)
WHITE = (248, 252, 249)


def _font(size: int, bold: bool = False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(name, size)
    except OSError:
        # Pillow's own bitmap fallback works on minimal container images.
        return ImageFont.load_default(size=size)


@lru_cache(maxsize=1)
def render_social_preview() -> bytes:
    """Create a 1200x630 share card, using no runtime network requests."""
    im = Image.new("RGB", (W, H), "#071b19")
    pixels = im.load()
    for y in range(H):
        v = y / H
        glow = max(0.0, (y - 414) / 216)
        horizon = max(0.0, 1 - abs(y - 420) / 190)
        for x in range(W):
            xr = 1 - abs(x - W / 2) / (W / 2)
            pixels[x, y] = (
                int(5 + 5 * v + 16 * glow + 7 * horizon * xr),
                int(19 + 19 * v + 72 * glow + 16 * horizon * xr),
                int(19 + 10 * v + 24 * glow + 8 * horizon * xr),
            )
    light_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    light = ImageDraw.Draw(light_layer)
    for cx in (74, 1137):
        for ix in (-20, 0, 20):
            for iy in (-13, 7, 27):
                light.ellipse(
                    (cx + ix - 9, 48 + iy - 9, cx + ix + 9, 48 + iy + 9),
                    fill=(213, 255, 233, 205),
                )
    im = Image.alpha_composite(im.convert("RGBA"), light_layer.filter(ImageFilter.GaussianBlur(24)))
    im = Image.alpha_composite(im, light_layer)
    d = ImageDraw.Draw(im)
    d.arc((-160, 145, 1370, 700), 190, 352, fill=(35, 91, 83, 115), width=11)
    for j in range(42):
        x = (j * 59) % W
        y = 495 + (j % 6) * 27
        d.line((x, y, x + 14, y - 6), fill=(83, 184, 89, 45), width=1)
    d.rounded_rectangle(
        (72, 105, 309, 286), radius=35,
        fill=(3, 43, 33, 188), outline=(83, 227, 120, 160), width=3,
    )
    d.text((95, 120), "BPV", font=_font(83, True), fill=WHITE)
    for i, height in enumerate((21, 34, 48)):
        d.rounded_rectangle(
            (132 + i * 29, 260 - height, 149 + i * 29, 260),
            radius=3, fill=LIME,
        )
    d.line((346, 98, 346, 315), fill=(209, 242, 215, 180), width=3)
    d.text((380, 105), "BetPawa", font=_font(74, True), fill=WHITE)
    d.text((380, 186), "Predictor", font=_font(74, True), fill=GREEN)
    d.text((382, 279), "Virtual Football Insights", font=_font(32), fill=(212, 231, 226))
    for x, label in (
        (93, "Market Picks"), (333, "Personal Combos"),
        (609, "Historical Results"),
    ):
        d.rounded_rectangle((x, 373, x + 14, 385), radius=4, fill=GREEN)
        d.text((x + 27, 358), label, font=_font(23, True), fill=WHITE)
    d.line((93, 418, 863, 418), fill=(115, 186, 152, 100), width=2)
    d.rounded_rectangle((105, 482, 864, 575), radius=46, fill=GREEN)
    d.text((163, 496), "bpvirtual.cc.cd", font=_font(52, True), fill=(5, 38, 25))
    # Stylized football in the lower right.
    cx, cy, radius = 1031, 477, 140
    d.ellipse((cx - radius, cy - radius, cx + radius, cy + radius),
              fill=(233, 245, 239), outline=(108, 165, 148), width=4)
    d.polygon(
        [(cx - 17, cy - 57), (cx + 46, cy - 36), (cx + 59, cy + 31),
         (cx + 5, cy + 72), (cx - 63, cy + 23)], fill=(15, 36, 35),
    )
    for vertices in (
        [(cx - 21, cy - 58), (cx - 81, cy - 111),
         (cx - 123, cy - 68), (cx - 62, cy + 24)],
        [(cx + 46, cy - 36), (cx + 91, cy - 88),
         (cx + 135, cy - 19), (cx + 60, cy + 31)],
        [(cx + 5, cy + 72), (cx + 52, cy + 135),
         (cx - 31, cy + 134), (cx - 63, cy + 25)],
    ):
        d.line(vertices + [vertices[0]], fill=(94, 141, 134), width=4)
    buffer = BytesIO()
    im.convert("RGB").save(
        buffer, "JPEG", quality=79, optimize=True, progressive=False, subsampling=2,
    )
    return buffer.getvalue()
