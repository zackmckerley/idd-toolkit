"""Rendered 2D presentation drawings for kitchen concepts (plan and elevations), PIL.

Materials are procedural textures (rift white oak, warm white stone, limestone floor, bronze, stainless, black glass),
every object casts a soft shadow, and the architect's raster supplies the walls in plan.
Units: plan in feet (x east, y north, FOR lot origin), elevations in inches.
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

FR = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
FB = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
def font(sz, bold=False, serif=False): return ImageFont.truetype(SERIF if serif else (FB if bold else FR), int(sz))

OAK = (212, 186, 150)       # WD-1 rift white oak, natural matte
OAK_D = (178, 150, 114)
STONE = (241, 237, 230)     # ST-1 warm white stone
VEIN = (196, 188, 176)
LIME = (234, 228, 216)      # floor, pale limestone
BRONZE = (118, 92, 66)      # MT-1
STEEL = (196, 198, 200)
GLASS_K = (28, 28, 30)
LACQ = (238, 234, 226)
PAINT = (247, 245, 241)
FABRIC = (176, 160, 138)
INKC = (40, 40, 40)

def _clamp(c): return tuple(max(0, min(255, int(v))) for v in c)
def shade(c, k): return _clamp([v * k for v in c])

# ------------------------------------------------------------------ textures
_cache = {}
def tex_oak(w, h, vertical=True, seed=1, base=OAK):
    key = ('oak', w, h, vertical, seed, base)
    if key in _cache: return _cache[key].copy()
    W, H = (w, h) if vertical else (h, w)
    W, H = max(2, W), max(2, H)
    img = Image.new('RGB', (W, H), base); d = ImageDraw.Draw(img); rnd = random.Random(seed)
    for i in range(max(6, W // 2)):
        x = rnd.uniform(-2, W + 2); s = rnd.randint(-26, 12)
        col = _clamp([c + s for c in base]); wd = rnd.choice([1, 1, 1, 2])
        ph = rnd.uniform(0, 6.28); amp = rnd.uniform(0.3, 1.4)
        d.line([(x + math.sin(t / 53.0 + ph) * amp, t) for t in range(-6, H + 10, 6)], fill=col, width=wd)
    img = img.filter(ImageFilter.GaussianBlur(0.55))
    if not vertical: img = img.rotate(90, expand=True)
    img = img.resize((max(2, w), max(2, h)))
    _cache[key] = img
    return img.copy()

def tex_stone(w, h, seed=3, base=STONE, vein=VEIN, density=1.0):
    key = ('st', w, h, seed, base, density)
    if key in _cache: return _cache[key].copy()
    w, h = max(2, w), max(2, h)
    img = Image.new('RGB', (w, h), base); rnd = random.Random(seed)
    cloud = Image.effect_noise((max(2, w // 8), max(2, h // 8)), 26).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
    img = ImageChops.multiply(img, Image.merge('RGB', [cloud.point(lambda v: 230 + v // 10)] * 3))
    vm = Image.new('L', (w, h), 0); d = ImageDraw.Draw(vm)
    n = int((w * h) ** 0.5 / 55 * density) + 2
    for i in range(n):
        x, y = rnd.uniform(-0.2 * w, 1.2 * w), rnd.uniform(-0.2 * h, 1.2 * h)
        ang = rnd.choice([0.65, -0.65, 0.9, -0.9]) + rnd.uniform(-0.2, 0.2)
        pts = [(x, y)]
        for k in range(90):
            ang += rnd.uniform(-0.18, 0.18); x += math.cos(ang) * 9; y += math.sin(ang) * 9; pts.append((x, y))
        d.line(pts, fill=rnd.randint(50, 130), width=rnd.choice([1, 1, 1, 2]))
        if rnd.random() < 0.5:
            bx, by = pts[len(pts) // 2]
            br = [(bx, by)]
            a2 = ang + rnd.choice([0.8, -0.8])
            for k in range(30): a2 += rnd.uniform(-0.2, 0.2); bx += math.cos(a2) * 7; by += math.sin(a2) * 7; br.append((bx, by))
            d.line(br, fill=rnd.randint(40, 110), width=1)
    vm = vm.filter(ImageFilter.GaussianBlur(1.1))
    img = Image.composite(Image.new('RGB', (w, h), vein), img, vm.point(lambda v: int(v * 0.6)))
    _cache[key] = img
    return img.copy()

def tex_lime(w, h, tile_px=None, seed=7):
    img = tex_stone(w, h, seed=seed, base=LIME, vein=(214, 206, 192), density=0.35)
    if tile_px:
        d = ImageDraw.Draw(img)
        tw, th = tile_px
        for x in range(0, w, tw): d.line([(x, 0), (x, h)], fill=(214, 207, 194), width=1)
        for y in range(0, h, th): d.line([(0, y), (w, y)], fill=(214, 207, 194), width=1)
    return img

def tex_steel(w, h, vertical=False):
    w, h = max(2, w), max(2, h)
    n = Image.effect_noise((w, h), 18).filter(ImageFilter.BoxBlur(0))
    n = n.resize((w, max(2, h // 6)) if not vertical else (max(2, w // 6), h)).resize((w, h))
    g = Image.linear_gradient('L').resize((w, h)).point(lambda v: 205 - v // 9)
    img = Image.merge('RGB', [ImageChops.add(g, n, 2, -60)] * 3)
    return img

def tex_fabric(w, h, base=FABRIC):
    n = Image.effect_noise((max(2, w), max(2, h)), 14)
    return ImageChops.multiply(Image.new('RGB', (max(2, w), max(2, h)), base), Image.merge('RGB', [n.point(lambda v: 225 + v // 9)] * 3))

# ------------------------------------------------------------------ canvas with soft shadows
class Canvas:
    def __init__(s, w, h, bg=(255, 255, 255)):
        s.im = Image.new('RGB', (int(w), int(h)), bg); s.d = ImageDraw.Draw(s.im); s.pxs = 1.0
    def shadow(s, poly, off=(6, 6), blur=6, strength=0.35):
        off = (off[0] * s.pxs, off[1] * s.pxs); blur = blur * s.pxs
        m = Image.new('L', s.im.size, 0); ImageDraw.Draw(m).polygon([(x + off[0], y + off[1]) for x, y in poly], fill=int(255 * strength))
        m = m.filter(ImageFilter.GaussianBlur(blur))
        s.im = Image.composite(Image.new('RGB', s.im.size, (60, 55, 50)), s.im, m); s.d = ImageDraw.Draw(s.im)
    def glow(s, box, color=(255, 214, 150), blur=10, strength=0.55):
        m = Image.new('L', s.im.size, 0); ImageDraw.Draw(m).rectangle(box, fill=int(255 * strength)); m = m.filter(ImageFilter.GaussianBlur(blur * s.pxs))
        s.im = Image.composite(Image.new('RGB', s.im.size, color), s.im, m); s.d = ImageDraw.Draw(s.im)
    def paste(s, tex, box, outline=None, width=1, mask=None):
        x0, y0, x1, y1 = [int(round(v)) for v in box]
        if x1 - x0 < 1 or y1 - y0 < 1: return
        t = tex.resize((x1 - x0, y1 - y0)) if tex.size != (x1 - x0, y1 - y0) else tex
        s.im.paste(t, (x0, y0), mask); s.d = ImageDraw.Draw(s.im)
        if outline: s.d.rectangle((x0, y0, x1 - 1, y1 - 1), outline=outline, width=max(1, round(width * s.pxs)))
    def rect(s, box, fill=None, outline=None, width=1):
        x0, y0, x1, y1 = box; s.d.rectangle((min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), fill=fill, outline=outline, width=max(1, round(width * s.pxs)))
    def line(s, pts, fill=INKC, width=1): s.d.line(pts, fill=fill, width=max(1, round(width * s.pxs)))
    def text(s, xy, t, sz=14, fill=INKC, bold=False, anchor='la', serif=False):
        s.d.text(xy, t, fill=fill, font=font(round(sz * s.pxs), bold, serif), anchor=anchor)
    def gradient_v(s, box, top, bot):
        x0, y0, x1, y1 = [int(v) for v in box]
        g = Image.linear_gradient('L').resize((max(1, x1 - x0), max(1, y1 - y0)))
        a = Image.new('RGB', g.size, top); b = Image.new('RGB', g.size, bot)
        s.im.paste(Image.composite(b, a, g), (x0, y0)); s.d = ImageDraw.Draw(s.im)

# ------------------------------------------------------------------ elevation painter (inches, y up)
LEGC = BRONZE                                    # chair leg colour; a job script may set it (HD103: black steel)

class Elev:
    """An elevation of one wall: length L and height H in inches, k px per inch, origin at the lower left of the floor line."""
    def __init__(s, cv, ox, oy, k, L, H):
        s.cv, s.ox, s.oy, s.k, s.L, s.H = cv, ox, oy, k, L, H
    def X(s, x): return s.ox + x * s.k
    def Y(s, y): return s.oy - y * s.k
    def box(s, x0, y0, x1, y1): return (s.X(min(x0, x1)), s.Y(max(y0, y1)), s.X(max(x0, x1)), s.Y(min(y0, y1)))
    def wall(s, color=PAINT):
        s.cv.gradient_v(s.box(0, 0, s.L, s.H), shade(color, 0.97), color)
    def stone(s, x0, y0, x1, y1, seed=5):
        b = s.box(x0, y0, x1, y1); s.cv.paste(tex_stone(int(b[2] - b[0]), int(b[3] - b[1]), seed=seed), b)
    def oak(s, x0, y0, x1, y1, seed=1, outline=True):
        b = s.box(x0, y0, x1, y1); s.cv.paste(tex_oak(int(b[2] - b[0]), int(b[3] - b[1]), True, seed), b, outline=shade(OAK, 0.62) if outline else None)
    def fill(s, x0, y0, x1, y1, color, outline=None):
        s.cv.rect(s.box(x0, y0, x1, y1), fill=color, outline=outline)
    def reveal_h(s, x0, x1, y, w=0.25): s.cv.rect(s.box(x0, y - w / 2, x1, y + w / 2), fill=shade(OAK, 0.45))
    def reveal_v(s, x, y0, y1, w=0.25): s.cv.rect(s.box(x - w / 2, y0, x + w / 2, y1), fill=shade(OAK, 0.45))
    def gola(s, x0, x1, y, h=1.25): s.cv.rect(s.box(x0, y - h, x1, y), fill=(92, 78, 62))
    def toe(s, x0, x1, h=4.0): s.cv.rect(s.box(x0, 0, x1, h), fill=(70, 62, 54))
    def drawers(s, x0, x1, top=34.75, n=3, seed=2):
        s.toe(x0, x1); s.oak(x0, 4, x1, top, seed=seed, outline=False)
        hs = {3: [7.5, 10.5, 11.5], 2: [12, 17.5], 1: [29.5]}[n]; tot = top - 4; sc = tot / (sum(hs) + 1.25 * n); y = top
        for h in hs:
            s.gola(x0, x1, y); y -= 1.25 + h * sc
        s.reveal_v(x0, 4, top); s.reveal_v(x1, 4, top)
    def doors(s, x0, x1, y0, y1, n=1, seed=3, color=None):
        w = (x1 - x0) / n
        for i in range(n):
            a, b = x0 + i * w, x0 + (i + 1) * w
            if color: s.fill(a, y0, b, y1, color)
            else: s.oak(a, y0, b, y1, seed=seed + i, outline=False)
            s.reveal_v(a, y0, y1); s.reveal_v(b, y0, y1)
        s.reveal_h(x0, x1, y0); s.reveal_h(x0, x1, y1)
    def counter(s, x0, x1, top=36.0, t=1.25, seed=9):
        s.stone(x0, top - t, x1, top, seed=seed); s.cv.rect(s.box(x0, top - t - 0.6, x1, top - t), fill=(120, 108, 96))
    def range36(s, x0):
        x1 = x0 + 36.0
        s.toe(x0, x1, 3.0)
        b = s.box(x0, 3, x1, 35.5); s.cv.paste(tex_steel(int(b[2] - b[0]), int(b[3] - b[1])), b, outline=(120, 122, 125))
        s.fill(x0 + 2, 6, x1 - 2, 26, (40, 40, 42)); s.fill(x0 + 3, 7.5, x1 - 3, 24.5, (24, 24, 26))
        s.fill(x0 + 2, 27.5, x1 - 2, 28.4, (170, 172, 174))
        for kx in range(4): s.cv.d.ellipse(s.box(x0 + 7 + kx * 7.3, 31, x0 + 9.2 + kx * 7.3, 33.2), fill=(70, 70, 72))
        s.fill(x0, 35.5, x1, 36.0, (30, 30, 32))
    def window(s, x0, x1, y0, y1, mullions=()):
        s.cv.gradient_v(s.box(x0, y0, x1, y1), (214, 226, 232), (238, 242, 243))
        s.fill(x0, y0, x1, y0 + 1.2, (180, 180, 178)); s.fill(x0, y1 - 1.2, x1, y1, (180, 180, 178))
        for m in mullions: s.fill(m - 0.8, y0, m + 0.8, y1, (178, 178, 176))
        s.fill(x0, y0, x0 + 1.2, y1, (180, 180, 178)); s.fill(x1 - 1.2, y0, x1, y1, (180, 180, 178))
    def stainless_box(s, x0, y0, x1, y1):
        b = s.box(x0, y0, x1, y1); s.cv.paste(tex_steel(int(b[2] - b[0]), int(b[3] - b[1])), b, outline=(110, 112, 115))
    def oven(s, x0, x1, y0, y1):
        s.stainless_box(x0, y0, x1, y1); s.fill(x0 + 2, y0 + 3, x1 - 2, y1 - 6, (34, 34, 36)); s.fill(x0 + 3, y1 - 4, x1 - 3, y1 - 3.2, (90, 90, 92))
    def chair_side(s, cx, facing='L', seat=18.0, color=FABRIC):
        """Dining chair seen from the side; facing = direction the sitter faces."""
        d = 1 if facing == 'R' else -1
        s.fill(cx - 9, seat - 2.5, cx + 9, seat, color)
        bx = cx - 9 * d
        s.fill(min(bx, bx - 2 * d), seat, max(bx, bx - 2 * d), 33, shade(color, 0.85))
        for lx in (cx - 8, cx + 7): s.fill(lx, 0, lx + 1, seat - 2.5, LEGC)
    def chair_front(s, cx, seat=18.0, color=FABRIC, back_top=33.0):
        """Dining chair seen from the front (the sitter faces the viewer)."""
        s.fill(cx - 9.5, seat + 1, cx + 9.5, back_top, shade(color, 0.9)); s.fill(cx - 10, seat - 2.5, cx + 10, seat + 0.5, color)
        for lx in (cx - 9, cx + 8): s.fill(lx, 0, lx + 1.1, seat - 2.5, LEGC)
    def chair_back(s, cx, seat=18.0, color=FABRIC, back_top=33.0):
        """Dining chair seen from behind (the sitter faces away)."""
        s.fill(cx - 9.5, seat - 2.5, cx + 9.5, back_top, shade(color, 0.8)); s.fill(cx - 9.5, seat - 2.5, cx + 9.5, seat - 1.8, shade(color, 0.6))
        for lx in (cx - 9, cx + 7.9): s.fill(lx, 0, lx + 1.1, seat - 2.5, LEGC)
    def pendant_linear(s, x0, x1, bottom, top_ceiling):
        cx = (x0 + x1) / 2
        for px in (x0 + 6, x1 - 6): s.cv.line([(s.X(px), s.Y(top_ceiling)), (s.X(px), s.Y(bottom + 2))], fill=(90, 80, 70), width=1)
        s.fill(x0, bottom, x1, bottom + 2.2, BRONZE)
        s.cv.glow(s.box(x0 + 4, bottom - 6, x1 - 4, bottom - 1), blur=12, strength=0.35)
    def ceiling_floor(s):
        s.cv.rect(s.box(-6, -3, s.L + 6, 0), fill=(205, 198, 186))
        s.cv.line([(s.X(-6), s.Y(0)), (s.X(s.L + 6), s.Y(0))], fill=(60, 60, 60), width=2)
        s.cv.line([(s.X(0), s.Y(s.H)), (s.X(s.L), s.Y(s.H))], fill=(90, 90, 90), width=2)
    def cut(s, x, side):
        w = 5.0; x0 = x - w if side == 'L' else x
        s.cv.rect(s.box(x0, -3, x0 + w, s.H + 3), fill=(72, 72, 72))
    def label(s, x, y, t, sz=13, fill=INKC, anchor='mm'):
        s.cv.text((s.X(x), s.Y(y)), t, sz, fill, anchor=anchor)
    def dim(s, xs, y_px_below=26, sz=12):
        f = s.cv.pxs; yb = s.Y(0) + y_px_below * f
        s.cv.line([(s.X(xs[0]), yb), (s.X(xs[-1]), yb)], fill=(90, 90, 90), width=1)
        for x in xs: s.cv.line([(s.X(x), yb - 5 * f), (s.X(x), yb + 5 * f)], fill=(90, 90, 90), width=1)
        for a, b in zip(xs, xs[1:]):
            if s.X(b) - s.X(a) > 30 * f: s.cv.text(((s.X(a) + s.X(b)) / 2, yb - 3 * f), ftin(b - a), sz, (70, 70, 70), anchor='mb')

def ftin(inch):
    neg = inch < 0; inch = abs(inch)
    q = round(inch * 8) / 8; f = int(q // 12); r = q - 12 * f; ri = int(r); fr = r - ri
    frs = {0: '', 0.125: '-1/8', 0.25: '-1/4', 0.375: '-3/8', 0.5: '-1/2', 0.625: '-5/8', 0.75: '-3/4', 0.875: '-7/8'}[round(fr, 3)]
    s_ = (f"{f}'-{ri}{frs}\"" if f else f'{ri}{frs}"')
    return ('-' if neg else '') + s_
