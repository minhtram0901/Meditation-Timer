"""Sinh icon, splash và ảnh store (Pillow). Chạy: python3 tools/gen_icons.py
Kết quả: assets/* cho @capacitor/assets và store/* cho Google Play Console."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, S = os.path.join(ROOT, 'assets'), os.path.join(ROOT, 'store')
os.makedirs(A, exist_ok=True); os.makedirs(S, exist_ok=True)
SAGE, CREAM, DARK = (223, 232, 214), (238, 241, 230), (28, 36, 32)
GREENS = [(95, 138, 102), (111, 154, 115), (127, 163, 131), (147, 185, 150)]

def tree_layer(size):
    """Cây trong ô vuông size x size, nền trong suốt, vẽ ở 4x rồi thu nhỏ cho mượt."""
    k = 4; n = size * k
    im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda x, y: (x * n, y * n)
    d.ellipse([*P(.27, .835), *P(.73, .895)], fill=(122, 100, 69, 255))
    d.polygon([P(.465, .87), P(.535, .87), P(.52, .56), P(.48, .56)], fill=(122, 90, 58, 255))
    for (x1, y1, x2, y2, w) in [(.5, .68, .37, .52, .022), (.5, .63, .64, .47, .02)]:
        d.line([P(x1, y1), P(x2, y2)], fill=(122, 90, 58, 255), width=int(w * n))
    blobs = [(.5, .38, .2, 0), (.35, .47, .14, 1), (.65, .46, .15, 1), (.44, .27, .13, 2), (.59, .29, .14, 2),
             (.5, .36, .12, 3), (.4, .4, .07, 3), (.62, .4, .07, 3)]
    for (cx, cy, r, c) in blobs:
        d.ellipse([*P(cx - r, cy - r), *P(cx + r, cy + r)], fill=GREENS[c] + (255,))
    return im.resize((size, size), Image.LANCZOS)

def paste_center(base, layer, scale, dy=0.0):
    w = int(base.width * scale); l = layer.resize((w, w), Image.LANCZOS)
    base.alpha_composite(l, ((base.width - w) // 2, int((base.height - w) / 2 + dy * base.height)))

T = tree_layer(1200)
Image.new('RGBA', (1024, 1024), SAGE + (255,)).save(f'{A}/icon-background.png')
fg = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0)); paste_center(fg, T, .66, .01); fg.save(f'{A}/icon-foreground.png')
full = Image.new('RGBA', (1024, 1024), SAGE + (255,)); paste_center(full, T, .8, .01); full.save(f'{A}/icon-only.png')
for name, bg in [('splash.png', CREAM), ('splash-dark.png', DARK)]:
    sp = Image.new('RGBA', (2732, 2732), bg + (255,)); paste_center(sp, T, .22); sp.save(f'{A}/{name}')
full.resize((512, 512), Image.LANCZOS).save(f'{S}/icon-512.png')
W, H = 1024, 500
g = Image.new('RGBA', (W, H)); px = g.load()
for y in range(H):
    for x in range(W):
        t = x / W * .6 + y / H * .4
        px[x, y] = tuple(int(SAGE[i] + (c - SAGE[i]) * t) for i, c in enumerate((190, 208, 182))) + (255,)
g.alpha_composite(tree_layer(480), (40, 10))
d = ImageDraw.Draw(g)
def font(name, size):
    for p in (f'/usr/share/fonts/truetype/dejavu/{name}', f'/usr/share/fonts/truetype/liberation/{name}'):
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
d.text((520, 150), 'Zen Seed', font=font('DejaVuSans-Bold.ttf', 84), fill=(52, 72, 59))
d.text((522, 258), 'Meditation Timer', font=font('DejaVuSans.ttf', 44), fill=(52, 72, 59))
d.text((522, 330), 'Interval bells  |  A tree that grows daily', font=font('DejaVuSans.ttf', 23), fill=(90, 112, 94))
g.convert('RGB').save(f'{S}/feature-graphic-1024x500.png')
print('OK')
