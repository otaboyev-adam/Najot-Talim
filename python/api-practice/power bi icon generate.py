"""
Power BI Emoji – v3
Fixes: 
  • Supersampled 4x then downscaled → glass-smooth anti-aliased corners
  • Taller, slimmer bars matching official proportions
  • Proper vertical gradients (light-top → dark-bottom per bar)
  • No overlapping, clean small gaps
"""

from PIL import Image, ImageDraw
import numpy as np

# ── Supersampling scale ───────────────────────────────────────────────────────
SCALE  = 4
S      = 100 * SCALE   # 400 px working canvas

# ── Geometry (in full-res coords, will be scaled) ────────────────────────────
PAD    = 5  * SCALE
GAP    = 4  * SCALE
RADIUS = 10 * SCALE    # large radius → very round tops

available_w = S - 2 * PAD
bar_w       = (available_w - 2 * GAP) // 3   # ~117 px @4x ≈ 29 px final

bottom      = S - PAD
usable_h    = S - 2 * PAD                     # 360 px @4x

h_right = usable_h
h_mid   = round(usable_h * 0.695)
h_left  = round(usable_h * 0.455)

x_left  = PAD
x_mid   = PAD + bar_w + GAP
x_right = PAD + 2 * (bar_w + GAP)

# ── Gradient colours (official Power BI palette) ──────────────────────────────
BARS = [
    # (x0,    height,  top_hex,   bot_hex)
    (x_right, h_right, "#C8820A", "#7B3800"),   # right  – darkest orange-brown
    (x_mid,   h_mid,   "#E8AE00", "#B06A00"),   # middle – medium gold
    (x_left,  h_left,  "#F5DC50", "#D4A000"),   # left   – lightest yellow-gold
]

# ── Render at 4× ─────────────────────────────────────────────────────────────
def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

canvas = np.zeros((S, S, 4), dtype=np.uint8)

for x0, h, ctop, cbot in BARS:
    y0 = bottom - h
    x1, y1 = x0 + bar_w, bottom

    # Mask from PIL rounded_rectangle
    mask_img  = Image.new("L", (S, S), 0)
    mask_draw = ImageDraw.Draw(mask_img)
    mask_draw.rounded_rectangle([x0, y0, x1, y1], radius=RADIUS, fill=255)
    mask = np.array(mask_img) > 0   # bool (S, S)

    # Vertical gradient
    ct = np.array(hex_rgb(ctop), dtype=float)
    cb = np.array(hex_rgb(cbot), dtype=float)
    ys = np.arange(S)
    t  = np.clip((ys - y0) / max(h - 1, 1), 0.0, 1.0)
    grad = (ct[None, :] * (1 - t[:, None]) +
            cb[None, :] *      t[:, None]).astype(np.uint8)   # (S, 3)

    bar_rgba = np.zeros((S, S, 4), dtype=np.uint8)
    for c in range(3):
        bar_rgba[:, :, c] = np.where(mask, grad[:, c:c+1], 0)
    bar_rgba[:, :, 3] = np.where(mask, 255, 0)

    # Alpha-composite onto canvas
    base = Image.fromarray(canvas, "RGBA")
    over = Image.fromarray(bar_rgba, "RGBA")
    canvas = np.array(Image.alpha_composite(base, over))

# ── Downscale 4× → 100×100 (LANCZOS = highest quality) ──────────────────────
hi_res  = Image.fromarray(canvas, "RGBA")
final   = hi_res.resize((100, 100), Image.LANCZOS)

OUTPUT = "powerbi_emoji.png"
final.save(OUTPUT, "PNG")
print(f"✅  {OUTPUT} saved (100×100 RGBA)")

# Sanity
img = Image.open(OUTPUT)
assert img.size == (100, 100) and img.mode == "RGBA"
for c in [(0,0),(99,0),(0,99),(99,99)]:
    assert img.getpixel(c)[3] == 0, f"corner {c} not transparent"
print("    Checks: ✓")