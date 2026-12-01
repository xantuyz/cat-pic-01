#!/usr/bin/env python3
"""Render the make.fun entry image: "The Almost-Yawn".

Draws ONE grey-blue tabby kitten, sitting upright on a mint pillow,
caught mid-yawn with eyes closed, a small pink "O" mouth, one ear
flopped sideways, whiskers fanned. Warm cream background, no props.

Everything is drawn from scratch with PIL primitives (ellipses,
polygons, lines, gradients) - no downloaded or copied pixels.
Deterministic: no randomness anywhere. Rendered at 2x supersampling
and downscaled with LANCZOS for smooth edges.

Usage: python3 render.py  -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2                 # supersampling factor
W = H = 1024          # final size
CW, CH = W * S, H * S

# ---- palette ---------------------------------------------------------
CREAM_TOP = (249, 240, 224)
CREAM_BOT = (240, 221, 190)
FUR = (154, 167, 181)        # grey-blue tabby fur
FUR_DARK = (110, 123, 138)   # tabby stripes
FUR_LIGHT = (195, 205, 214)  # chest / highlights
PINK = (231, 140, 160)       # nose / tongue
MOUTH = (163, 74, 94)        # open yawning mouth
MOUTH_IN = (126, 53, 71)
PILLOW = (169, 214, 187)     # mint-green pillow
PILLOW_DARK = (143, 191, 159)
LINE = (74, 68, 64)          # eyes / lashes / mouth line
WHISKER = (245, 239, 230)
TEXT_BROWN = (138, 109, 75)


def pt(x, y):
    return (x * S, y * S)


def bb(x0, y0, x1, y1):
    return (x0 * S, y0 * S, x1 * S, y1 * S)


def lw(w):
    return max(1, int(round(w * S)))


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def vertical_gradient(size, top, bottom):
    """1px-wide vertical gradient, stretched to full size."""
    w, h = size
    strip = Image.new("RGB", (1, h))
    strip.putdata([lerp(top, bottom, y / max(1, h - 1)) for y in range(h)])
    return strip.resize(size)


def soft_layer(draw_fn, blur):
    """Draw on a transparent layer, blur it, return the layer."""
    layer = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    draw_fn(d)
    return layer.filter(ImageFilter.GaussianBlur(blur * S))


def main():
    img = vertical_gradient((CW, CH), CREAM_TOP, CREAM_BOT).convert("RGBA")
    d = ImageDraw.Draw(img)

    # ---- warm vignette (soft darkening toward the corners) ----------
    grad = Image.radial_gradient("L").resize((CW, CH))
    vign = grad.point(lambda p: int((255 - p) * 0.30))
    overlay = Image.new("RGBA", (CW, CH), (120, 80, 40, 255))
    img.paste(overlay, (0, 0), vign)

    # ---- mint pillow -------------------------------------------------
    d.rounded_rectangle(bb(180, 782, 844, 922), radius=58 * S,
                        fill=PILLOW, outline=PILLOW_DARK, width=lw(4))
    d.rounded_rectangle(bb(196, 796, 828, 830), radius=16 * S,
                        fill=(186, 224, 200))

    # soft shadow of the body on the pillow
    shadow = soft_layer(
        lambda sd: sd.ellipse(bb(330, 828, 694, 906), fill=(90, 70, 50, 70)),
        18)
    img.alpha_composite(shadow)

    # ---- tail: thick curve hugging the right side of the body ------
    d.arc(bb(560, 690, 810, 900), start=270, end=90, fill=FUR, width=lw(36))
    d.ellipse(bb(685 - 18, 900 - 18, 685 + 18, 900 + 18), fill=FUR)

    # ---- body: sitting, upright -------------------------------------
    d.ellipse(bb(322, 480, 702, 872), fill=FUR)
    # lighter chest patch
    d.ellipse(bb(438, 560, 586, 812), fill=FUR_LIGHT)
    # tabby stripes on the body sides
    for (x0, y0, x1, y1) in [(348, 640, 392, 668), (352, 700, 396, 724),
                             (632, 640, 676, 668), (628, 700, 672, 724)]:
        d.line([pt(x0, y0), pt(x1, y1)], fill=FUR_DARK, width=lw(13))

    # ---- ears (upright left ear behind the head; flopped right ear
    #      drawn after the head so it folds over the head's edge) -----
    d.polygon([pt(368, 255), pt(395, 115), pt(490, 205)], fill=FUR)
    d.polygon([pt(390, 232), pt(398, 152), pt(452, 208)], fill=PINK)

    # ---- head --------------------------------------------------------
    d.ellipse(bb(318, 196, 706, 566), fill=FUR)

    # flopped right ear: folded down over the head's right edge
    d.polygon([pt(598, 205), pt(706, 218), pt(688, 312), pt(632, 300)],
              fill=FUR)
    d.polygon([pt(618, 228), pt(678, 236), pt(668, 288), pt(640, 282)],
              fill=PINK)

    # ---- forehead tabby stripes -------------------------------------
    for (x0, y0, x1, y1) in [(470, 262, 478, 302), (512, 252, 512, 294),
                             (554, 262, 546, 302)]:
        d.line([pt(x0, y0), pt(x1, y1)], fill=FUR_DARK, width=lw(13))
    # cheek stripes
    for (x0, y0, x1, y1) in [(352, 470, 388, 486), (360, 505, 394, 518),
                             (636, 486, 672, 470), (630, 518, 664, 505)]:
        d.line([pt(x0, y0), pt(x1, y1)], fill=FUR_DARK, width=lw(10))

    # ---- closed eyes: soft downward arcs, squeezed shut mid-yawn ----
    d.arc(bb(398, 392, 462, 442), start=10, end=170, fill=LINE, width=lw(8))
    d.arc(bb(562, 392, 626, 442), start=10, end=170, fill=LINE, width=lw(8))
    # tiny lashes at the outer corners
    d.line([pt(400, 428), pt(388, 438)], fill=LINE, width=lw(6))
    d.line([pt(624, 428), pt(636, 438)], fill=LINE, width=lw(6))

    # ---- nose: wider, rounder triangle ------------------------------
    d.polygon([pt(486, 450), pt(538, 450), pt(512, 478)], fill=PINK)
    for (cx, cy) in [(486, 450), (538, 450), (512, 478)]:
        d.ellipse(bb(cx - 7, cy - 7, cx + 7, cy + 7), fill=PINK)

    # ---- yawning "O" mouth ------------------------------------------
    d.line([pt(512, 478), pt(512, 500)], fill=LINE, width=lw(5))
    d.ellipse(bb(488, 498, 536, 552), fill=MOUTH)
    d.ellipse(bb(496, 508, 528, 544), fill=MOUTH_IN)
    d.ellipse(bb(498, 530, 526, 550), fill=PINK)

    # ---- whiskers: fanned, slightly asymmetric ----------------------
    for points in [[(415, 470), (330, 445), (300, 438)],
                   [(412, 495), (325, 495), (292, 500)],
                   [(415, 520), (335, 548), (308, 560)]]:
        d.line([pt(x, y) for x, y in points], fill=WHISKER, width=lw(5))
    for points in [[(609, 470), (694, 442), (724, 432)],
                   [(612, 495), (700, 492), (732, 496)],
                   [(609, 520), (688, 552), (714, 568)]]:
        d.line([pt(x, y) for x, y in points], fill=WHISKER, width=lw(5))

    # ---- front paws: folded neatly, side by side --------------------
    d.ellipse(bb(400, 800, 505, 872), fill=FUR)
    d.ellipse(bb(519, 800, 624, 872), fill=FUR)
    for cx in (452, 571):
        d.arc(bb(cx - 26, 830, cx + 26, 872), start=0, end=180,
              fill=FUR_DARK, width=lw(5))

    # ---- soft highlights: forehead + paws ---------------------------
    hl = soft_layer(
        lambda sd: (sd.ellipse(bb(430, 238, 522, 292), fill=(255, 255, 255, 46)),
                    sd.ellipse(bb(414, 812, 470, 846), fill=(255, 255, 255, 60)),
                    sd.ellipse(bb(554, 812, 610, 846), fill=(255, 255, 255, 60))),
        10)
    img.alpha_composite(hl)

    # ---- caption ------------------------------------------------------
    img = img.convert("RGB")
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 44 * S)
    d.text(pt(512, 962), "caught mid-yawn", font=font, fill=TEXT_BROWN,
           anchor="mm")

    # ---- downscale to 1024x1024 and save ---------------------------
    img = img.resize((W, H), Image.LANCZOS)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
