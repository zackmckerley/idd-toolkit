"""HD103 kitchen concepts 12.15.26: three whole-room schemes, rendered plan + rendered elevations per scheme.

Owner 12.15.26: start from scratch; small casual table (2 to 3) off the island; FOR's 8-seat dining table stays;
scullery, pantry, powder and bar walls may move; west and south windows stay.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFilter
import krender as K
from krender import Canvas, Elev, tex_oak, tex_stone, tex_lime, tex_steel, tex_fabric, shade, ftin

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hd103_k2'
SRC = '/home/claude/hd103_1212/for-03.png'
KF, OXF, OYF = 36.98, 1459, 3474                 # FOR raster calibration (px/ft, origin)

# ------------------------------------------------------------------ fixed plan facts (ft), scaled from FOR 12.11.26
KW, KS, KE = 20.80, 18.56, 35.93                 # great room west face, kitchen south face, kitchen east face
JAMB = 36.07                                     # west wall: solid to here, dining windows north of it
WIN_S = (22.47, 35.93); MULL = 29.10             # south strip window
SC = (36.27, 18.56, 44.95, 28.30)                # scullery clear; pantry front at 28.30
PANTRY_BACK, POWDER_S = 30.30, 30.62
NICHE = (35.93, 30.62, 38.05, 35.66)
OPEN_FOR = (20.95, 24.08)                        # FOR's scullery opening (y)
FOYER = (36.06, 43.53)                           # opening from the foyer on the east side of the dining (measured on FOR)
WIN_W = (36.25, 46.85)                           # west dining window group; centre 41.55
CONSOLE = 50.85                                  # FOR's sofa console, south face
FOR_DINING = (38.75, 46.95)                      # FOR's table (y), 3'-4" x 8'-2", 10 chairs
TDF = 25.75 / 12                                 # tall units flush with the counters
RANGE_D = 28.5 / 12                              # Wolf IR36550/S/T to the front of the tubular handle (pro handle 29-1/2)
LEAF = 29.75 / 12                                # 30 in. column door leaf
LIVING_S = 50.4

# ------------------------------------------------------------------ plan canvas
R = 50.0                                         # px per ft
X0, Y1, X1_, Y0 = 19.4, 52.2, 46.6, 17.2         # region: x from X0 to X1_, y from Y0 to Y1
def P(x, y): return ((x - X0) * R, (Y1 - y) * R)
def PB(x0, y0, x1, y1):
    a = P(min(x0, x1), max(y0, y1)); b = P(max(x0, x1), min(y0, y1)); return (a[0], a[1], b[0], b[1])
W, H = int((X1_ - X0) * R), int((Y1 - Y0) * R)

def base_linework(clean):
    """FOR's raster for the region at R px/ft, with the rectangles in `clean` (ft) whitened."""
    im = Image.open(SRC).convert('L')
    a = (OXF + X0 * KF, OYF - Y1 * KF); b = (OXF + X1_ * KF, OYF - Y0 * KF)
    c = im.crop((int(a[0]), int(a[1]), int(b[0]), int(b[1]))).resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(c)
    for r in clean: d.rectangle(PB(*r), fill=255)
    return c

CLEAN = [(20.87, 18.63, 35.87, 44.4), (20.87, 44.4, 35.30, 50.15),     # kitchen and dining (FOR's furniture out)
         (36.33, 18.63, 44.89, 30.24), (35.96, 30.67, 37.99, 35.61)]     # scullery and pantry, bar niche
FLOORS = [(KW, KS, KE, 52.5), (KE, FOYER[0], 47.0, FOYER[1]), (36.27, KS, 44.95, PANTRY_BACK), (NICHE[0], NICHE[1], NICHE[2], NICHE[3])]

def dashed(cv, pts, dash=8, gap=6, fill=(110, 110, 110), width=1):
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        L = math.hypot(xb - xa, yb - ya); n = int(L // (dash + gap)) + 1
        for i in range(n):
            t0 = i * (dash + gap) / L; t1 = min(1, (i * (dash + gap) + dash) / L)
            if t0 >= 1: break
            cv.d.line([(xa + (xb - xa) * t0, ya + (yb - ya) * t0), (xa + (xb - xa) * t1, ya + (yb - ya) * t1)], fill=fill, width=width)
def dashed_rect(cv, r, **kw):
    x0, y0, x1, y1 = PB(*r); dashed(cv, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], **kw)

class Plan:
    def __init__(s, clean=CLEAN):
        s.cv = Canvas(W, H, (250, 249, 246))
        for i, r in enumerate(FLOORS): s.cv.paste(tex_lime(int(PB(*r)[2] - PB(*r)[0]), int(PB(*r)[3] - PB(*r)[1]), (int(4 * R), int(2 * R)), seed=11 + i), PB(*r))
        s.lw = base_linework(clean)
        s.late = []
    # ---- objects (all ft)
    def counter(s, x0, y0, x1, y1, seed=1, edge='all'):
        b = PB(x0, y0, x1, y1)
        s.cv.shadow([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], off=(4, 5), blur=5, strength=0.28)
        s.cv.paste(tex_stone(int(b[2] - b[0]), int(b[3] - b[1]), seed=seed), b, outline=(150, 142, 130))
    def tall(s, x0, y0, x1, y1, label='', seed=2, sz=12):
        b = PB(x0, y0, x1, y1)
        s.cv.shadow([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], off=(9, 10), blur=9, strength=0.42)
        s.cv.paste(tex_oak(int(b[2] - b[0]), int(b[3] - b[1]), False, seed, base=K.OAK_D), b, outline=(110, 92, 70), width=2)
        if label:
            cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            vertical = (b[3] - b[1]) > (b[2] - b[0]) * 1.2
            if vertical:
                t = Image.new('RGBA', (int(b[3] - b[1]), int(b[2] - b[0])), (0, 0, 0, 0)); ImageDraw.Draw(t).text((t.size[0] / 2, t.size[1] / 2), label, fill=(255, 255, 255), font=K.font(sz, True), anchor='mm')
                t = t.rotate(90, expand=True); s.cv.im.paste(t, (int(b[0]), int(b[1])), t); s.cv.d = ImageDraw.Draw(s.cv.im)
            else: s.cv.text((cx, cy), label, sz, (255, 255, 255), True, 'mm')
    def range36(s, x0, y0):                     # against the west wall, y0 = south edge; body 26-1/8 in., handle to 28-1/2 in.
        b = PB(x0, y0 + 0.01, KW + 26.125 / 12, y0 + 2.99); s.cv.rect(b, fill=(34, 34, 36), outline=(20, 20, 20))
        s.cv.rect(PB(KW + 27.0 / 12, y0 + 0.25, KW + RANGE_D, y0 + 2.75), fill=(150, 152, 155), outline=(90, 90, 92))
        for cx, cy, r in ((0.6, 0.7, 0.42), (0.6, 2.25, 0.42), (1.55, 0.75, 0.33), (1.55, 2.2, 0.36)):
            p = P(x0 + cx, y0 + cy); s.cv.d.ellipse((p[0] - r * R, p[1] - r * R, p[0] + r * R, p[1] + r * R), outline=(110, 110, 112), width=2)
    def cooktop(s, x0, y0, x1, y1):
        b = PB(x0, y0, x1, y1); s.cv.rect(b, fill=(34, 34, 36), outline=(20, 20, 20))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        for dx, dy, r in ((-0.45, -0.75, 0.38), (0.45, -0.75, 0.32), (-0.45, 0.75, 0.32), (0.45, 0.75, 0.38)):
            p = P(cx + dx, cy + dy); s.cv.d.ellipse((p[0] - r * R, p[1] - r * R, p[0] + r * R, p[1] + r * R), outline=(110, 110, 112), width=2)
    def sink(s, x0, y0, x1, y1, faucet_side='E'):
        b = PB(x0, y0, x1, y1)
        s.cv.paste(tex_steel(int(b[2] - b[0]), int(b[3] - b[1])), b, outline=(90, 92, 95), width=2)
        c = P((x0 + x1) / 2, (y0 + y1) / 2); s.cv.d.ellipse((c[0] - 4, c[1] - 4, c[0] + 4, c[1] + 4), fill=(80, 80, 80))
        fx = {'E': (x1 + 0.18, (y0 + y1) / 2), 'W': (x0 - 0.18, (y0 + y1) / 2), 'S': ((x0 + x1) / 2, y0 - 0.18), 'N': ((x0 + x1) / 2, y1 + 0.18)}[faucet_side]
        f = P(*fx); s.cv.d.ellipse((f[0] - 5, f[1] - 5, f[0] + 5, f[1] + 5), fill=(60, 60, 60))
    def table(s, x0, y0, x1, y1, seed=4, wood=False):
        b = PB(x0, y0, x1, y1)
        s.cv.shadow([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], off=(7, 9), blur=9, strength=0.32)
        tex = tex_oak(int(b[2] - b[0]), int(b[3] - b[1]), (y1 - y0) > (x1 - x0), seed) if wood else tex_stone(int(b[2] - b[0]), int(b[3] - b[1]), seed=seed)
        s.cv.paste(tex, b, outline=(140, 130, 118), width=2)
    def chair(s, cx, cy, facing):                # facing: direction the sitter looks: N, S, E, W
        w, d = 1.6, 1.6
        r = (cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2); b = PB(*r)
        s.cv.shadow([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], off=(4, 5), blur=4, strength=0.25)
        s.cv.paste(tex_fabric(int(b[2] - b[0]), int(b[3] - b[1])), b, outline=(120, 108, 92))
        bk = {'N': (r[0], r[1], r[2], r[1] + 0.28), 'S': (r[0], r[3] - 0.28, r[2], r[3]), 'E': (r[0], r[1], r[0] + 0.28, r[3]), 'W': (r[2] - 0.28, r[1], r[2], r[3])}[facing]
        s.cv.rect(PB(*bk), fill=shade(K.FABRIC, 0.72))
    def swing(s, hx, hy, r, a_open, a_closed):
        """Door swing: hinge at (hx, hy) ft, leaf r ft; angles in image degrees (0 = east, 90 = south on the sheet)."""
        import math
        c = P(hx, hy); rp = r * R; lo, hi = sorted((a_open, a_closed))
        s.cv.d.arc((c[0] - rp, c[1] - rp, c[0] + rp, c[1] + rp), lo, hi, fill=(130, 130, 130), width=1)
        t = math.radians(a_open); s.cv.line([c, (c[0] + rp * math.cos(t), c[1] + rp * math.sin(t))], fill=(110, 110, 110), width=2)
    def late_dash(s, a, b): s.late.append(('dash', (P(*a), P(*b))))
    def marker(s, x, y, letter, d):
        s.late.append(('mark', (P(x, y), letter, d)))
    def wall_fill(s, x0, y0, x1, y1): s.late.append(('wall', (x0, y0, x1, y1)))
    def opening(s, x0, y0, x1, y1): s.late.append(('open', (x0, y0, x1, y1)))
    def label(s, x, y, t, sz=15, fill=(70, 64, 58), serif=True):
        p = P(x, y); s.late.append(('text', (p, t, sz, fill, serif)))
    def note(s, x, y, t, sz=12, fill=(96, 60, 40)):
        p = P(x, y); s.late.append(('text', (p, t, round(sz * 1.6), fill, False)))
    def dimline(s, a, b, t, off=(0, 0), sz=19):
        s.late.append(('dim', (P(*a), P(*b), t, off, sz)))
    def render(s):
        # walls and the architect's linework multiply over the colour
        lw = s.lw.copy(); d = ImageDraw.Draw(lw)
        for kind, v in s.late:
            if kind == 'open': d.rectangle(PB(*v), fill=255)
        rgb = Image.merge('RGB', [lw] * 3)
        im = ImageChops_multiply(s.cv.im, rgb); cv = Canvas(W, H); cv.im = im; cv.d = ImageDraw.Draw(im)
        for kind, v in s.late:
            if kind == 'wall': cv.rect(PB(*v), fill=(118, 112, 104), outline=(60, 60, 60))
        for kind, v in s.late:
            if kind == 'dash': dashed(cv, list(v), dash=10, gap=6, fill=(150, 60, 40), width=3)
            if kind == 'mark':
                (cx, cy), letter, d = v; r = 22
                tip = {'W': (cx - r - 18, cy), 'E': (cx + r + 18, cy), 'N': (cx, cy - r - 18), 'S': (cx, cy + r + 18)}[d]
                if d in 'WE': base = [(cx, cy - r + 2), (cx, cy + r - 2)]
                else: base = [(cx - r + 2, cy), (cx + r - 2, cy)]
                cv.d.polygon([tip] + base, fill=(150, 60, 40))
                cv.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255), outline=(150, 60, 40), width=3)
                cv.text((cx, cy + 1), letter, 24, (150, 60, 40), True, 'mm')
            if kind == 'text':
                p, t, sz, fill, serif = v; cv.text(p, t, sz, fill, anchor='mm', serif=serif)
            if kind == 'dim':
                a, b, t, off, sz = v
                cv.line([a, b], fill=(150, 60, 40), width=1)
                for q in (a, b): cv.d.ellipse((q[0] - 2.5, q[1] - 2.5, q[0] + 2.5, q[1] + 2.5), fill=(150, 60, 40))
                m = ((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1])
                tw = cv.d.textlength(t, font=K.font(sz, True))
                cv.rect((m[0] - tw / 2 - 4, m[1] - sz / 2 - 3, m[0] + tw / 2 + 4, m[1] + sz / 2 + 3), fill=(255, 255, 255), outline=(150, 60, 40))
                cv.text(m, t, sz, (150, 60, 40), True, 'mm')
        return cv.im

def ImageChops_multiply(a, b):
    from PIL import ImageChops
    return ImageChops.multiply(a, b)

# ------------------------------------------------------------------ shared pieces
def scullery_common(p, tower_label):
    """Scullery: 24 in. landing inside the door, DW, sink to the corner, trash on the east run, tall bay, pantry north; coffee and bar niche."""
    p.counter(36.27, KS, 44.95, KS + 25.75 / 12, seed=21)                                   # south run
    dashed_rect(p.cv, (38.27, 18.62, 40.27, 20.66)); p.note(39.27, 19.6, 'DW', 11)
    p.sink(40.395, 18.82, 42.645, 20.25, 'S')
    p.counter(42.86, KS + 25.75 / 12, 44.95, 23.18, seed=22); p.counter(42.86, 26.15, 44.95, 28.30, seed=23)
    dashed_rect(p.cv, (42.92, 20.71, 44.95, 22.21)); p.note(43.9, 21.46, 'T', 11)
    p.tall(42.95, 23.18, 44.95, 26.15, tower_label, seed=24, sz=16)
    p.tall(36.27, 28.30, 42.86, 30.30, 'PANTRY', seed=25, sz=17)
    p.counter(42.86, 28.30, 44.95, 30.30, seed=26)
    p.tall(NICHE[0] + 0.05, NICHE[1], NICHE[2], NICHE[1] + 25.5 / 12, 'COFFEE', seed=27, sz=16)
    p.counter(NICHE[0] + 0.05, NICHE[1] + 25.5 / 12, NICHE[2], NICHE[3], seed=28)
    p.label(40.6, 24.6, 'SCULLERY', 17); p.note(37.0, 34.4, 'BAR', 11)

def dining_ns(p, y0=39.3, cx=(KW + KE) / 2):
    """FOR's table (3'-4" x 8'-2"), north-south, 4 chairs a side, no end chairs."""
    x0, x1 = cx - 1.667, cx + 1.667; y1 = y0 + 98 / 12
    p.table(x0, y0, x1, y1, seed=31, wood=True)
    for k in range(4):
        cy = y0 + (98 / 12) / 8 * (2 * k + 1)
        p.chair(x0 - 0.6, cy, 'E'); p.chair(x1 + 0.6, cy, 'W')
    return (x0, y0, x1, y1)

def dining_ew(p, cy, cx, length=9.0, out=0.62):
    """8 seats, east-west, 4 chairs a side, no end chairs. out = chair centre beyond the table edge in ft (0.62 in use, about 0.03 half way in)."""
    x0, x1 = cx - length / 2, cx + length / 2; y0, y1 = cy - 1.75, cy + 1.75
    if out >= 0.5: p.table(x0, y0, x1, y1, seed=31, wood=True)
    for k in range(4):
        x = x0 + length / 8 * (2 * k + 1)
        p.chair(x, y0 - out, 'N'); p.chair(x, y1 + out, 'S')
    if out < 0.5: p.table(x0, y0, x1, y1, seed=31, wood=True)
    return (x0, y0, x1, y1)

def leg_pair(e, a, b, top=28.0):
    """Two bronze legs at the far corners of a table seen end on."""
    e.fill(a + 1.5, 0, a + 3.5, top, K.BRONZE); e.fill(b - 3.5, 0, b - 1.5, top, K.BRONZE)

def drum(e, cx, bottom=64.0, d=20.0):
    """Round drum pendant, seen from the side."""
    e.fill(cx - 0.3, bottom + 7, cx + 0.3, 132, K.BRONZE); e.fill(cx - 2.5, 130.6, cx + 2.5, 132, K.BRONZE)      # bronze stem and canopy, heavier than a door joint
    e.fill(cx - d / 2, bottom, cx + d / 2, bottom + 7, K.BRONZE)
    e.cv.glow(e.box(cx - d / 2 + 2, bottom - 7, cx + d / 2 - 2, bottom - 1), blur=12, strength=0.35)

def tall_doors(e, a, b, n_low=1, n_up=1, low=(4, 84), seed=0):
    """Tall unit: n_low doors from 4 to 84, n_up doors from 84 to the ceiling: one reveal line at 84 across the wall."""
    e.oak(a, 4, b, 132, seed=seed); e.toe(a, b)
    e.doors(a, b, low[0], low[1], n_low, seed=seed + 1); e.doors(a, b, 84, 132, n_up, seed=seed + 3)

def oven_tower(e, a, b, seed=7):
    e.oak(a, 4, b, 132, seed=seed); e.toe(a, b)
    e.doors(a, b, 4, 20, 1, seed=seed + 1); e.oven(a + 1.5, b - 1.5, 20, 49); e.oven(a + 1.5, b - 1.5, 50, 68)
    e.doors(a, b, 68, 84, 1, seed=seed + 2); e.doors(a, b, 84, 132, 1, seed=seed + 3)
    e.label((a + b) / 2, 34.5, 'OVEN', 11, (230, 230, 230)); e.label((a + b) / 2, 59, 'SPEED', 11, (230, 230, 230))

def pull_v(e, x, y0=30, y1=66): e.fill(x, y0, x + 1, y1, (92, 78, 62))

def ledge(e, a, b, y=46.0, seed=42):
    e.cv.shadow([(e.X(a), e.Y(y)), (e.X(b), e.Y(y)), (e.X(b), e.Y(y - 2)), (e.X(a), e.Y(y - 2))], off=(0, 6), blur=5, strength=0.3)
    e.stone(a, y, b, y + 1.75, seed=seed); e.cv.line([(e.X(a), e.Y(y)), (e.X(b), e.Y(y))], fill=(150, 140, 128), width=2)
    e.cv.glow(e.box(a + 2, y - 8, b - 2, y - 0.5), blur=9, strength=0.4)

def hood(e, cx, w=42, bottom=66):
    h0, h1 = cx - w / 2, cx + w / 2
    e.cv.shadow([(e.X(h0), e.Y(bottom)), (e.X(h1), e.Y(bottom)), (e.X(h1), e.Y(bottom - 2)), (e.X(h0), e.Y(bottom - 2))], off=(0, 10), blur=10, strength=0.45)
    e.stone(h0, bottom, h1, 132, seed=43); e.cv.line([(e.X(h0), e.Y(bottom)), (e.X(h1), e.Y(bottom))], fill=(120, 110, 100), width=2)
    for x in (h0, h1): e.cv.line([(e.X(x), e.Y(bottom)), (e.X(x), e.Y(132))], fill=(196, 188, 176), width=2)

def cut_block(e, a, b, y0, y1): e.fill(a, y0, b, y1, (196, 192, 186), outline=(120, 116, 110))

LACQ = (236, 231, 221)                           # light lacquer (owner 12.14.26: oak below and on the tall wall, light lacquer uppers)
def uppers(e, a, b, y0=54.0, y1=96.0, n=None):
    """Light lacquer wall cabinets, flush doors, LED under."""
    n = n or max(1, round((b - a) / 25))
    e.cv.shadow([(e.X(a), e.Y(y0)), (e.X(b), e.Y(y0)), (e.X(b), e.Y(y0 - 1.5)), (e.X(a), e.Y(y0 - 1.5))], off=(0, 6), blur=6, strength=0.3)
    e.doors(a, b, y0, y1, n, color=LACQ); e.fill(a, y0, b, y0 + 0.6, shade(LACQ, 0.86))
    e.cv.glow(e.box(a + 2, y0 - 9, b - 2, y0 - 0.5), blur=9, strength=0.38)

# ------------------------------------------------------------------ S1: tall ends
def s1_geom():
    g = {}
    g['run_y'] = KS + 25.75 / 12                                           # window counter edge
    y = g['run_y'] + 1 / 12
    g['tower'] = (y, y + 33 / 12); y += 33 / 12
    g['freezer'] = (JAMB - 1.3 / 12 - 19.5 / 12, JAMB - 1.3 / 12)          # owner 12.14.26: fridge and freezer columns together at the north end
    g['fridge'] = (g['freezer'][0] - 30 / 12, g['freezer'][0])
    a = (g['fridge'][0] - y - 3.0) / 2                                     # bases each side of the range
    g['baseA'] = (y, y + a); y += a
    g['range'] = (y, y + 3.0); y += 3.0
    g['baseB'] = (y, y + a)
    g['rcl'] = sum(g['range']) / 2
    x0 = KW + RANGE_D + 4.0                                                # 48 in. from the range handle
    sb = (g['rcl'] - 1.5, g['rcl'] + 1.5); g['sinkbase'] = sb             # sink centred on the range
    y0 = g['run_y'] + 3.5
    g['trash'] = (sb[0] - 1.5, sb[0]); g['drawer'] = (y0 + 2 / 12, sb[0] - 1.5)
    g['dw'] = (sb[1], sb[1] + 2.0)
    g['isl'] = (x0, y0, x0 + 3.5, g['dw'][1] + 2 / 12)
    cx = x0 + 1.75
    g['tbl'] = (cx - 1.5, g['isl'][3], cx + 1.5, g['isl'][3] + 4.0)
    g['dining'] = (39.3, 39.3 + 98 / 12); g['dining_cx'] = cx
    return g

def plan_s1():
    g = s1_geom(); p = Plan(); ce = KW + 25.75 / 12; tf = KW + TDF
    p.counter(KW, KS, KE, g['run_y'], seed=1)
    p.tall(KW, g['tower'][0], tf, g['tower'][1], 'OVENS', seed=3, sz=17)
    p.counter(KW, g['baseA'][0], ce, g['baseA'][1], seed=2); p.counter(KW, g['baseB'][0], ce, g['baseB'][1], seed=4)
    p.range36(KW + 0.05, g['range'][0]); dashed_rect(p.cv, (KW, g['rcl'] - 1.75, KW + 2.0, g['rcl'] + 1.75))
    p.tall(KW, g['fridge'][0], tf, g['fridge'][1], 'FRIDGE', seed=5, sz=17); p.tall(KW, g['freezer'][0], tf, g['freezer'][1], 'FRZR', seed=8, sz=15)
    p.swing(tf, g['fridge'][1], LEAF, 0, 90); p.swing(tf, g['freezer'][1], 17.75 / 12, 0, 90)     # both hinged north
    x0, y0, x1, y1 = g['isl']; p.counter(x0, y0, x1, y1, seed=6)
    p.sink(x0 + 0.25, g['rcl'] - 1.375, x0 + 1.75, g['rcl'] + 1.375, 'E')
    dashed_rect(p.cv, (x0, g['dw'][0], x0 + 2.0, g['dw'][1])); p.note(x0 + 1.0, sum(g['dw']) / 2, 'DW', 11)
    dashed_rect(p.cv, (x0, g['trash'][0], x0 + 2.0, g['trash'][1])); p.note(x0 + 1.0, sum(g['trash']) / 2, 'T', 11)
    tx0, ty0, tx1, ty1 = g['tbl']; p.table(tx0, ty0, tx1, ty1, seed=7)
    for cy in (ty0 + 1.0, ty0 + 3.0): p.chair(tx1 + 0.7, cy, 'W')
    dn = dining_ns(p, g['dining'][0], g['dining_cx'])
    scullery_common(p, 'TALL STORAGE')
    p.label(25.2, 22.2, 'KITCHEN', 19); p.label(23.6, 44.6, 'DINING', 19)
    p.marker(25.4, g['rcl'] - 1.9, 'A', 'W'); p.marker(25.4, g['tbl'][1] + 0.4, 'B', 'E'); p.marker(31.8, 22.6, 'C', 'S')
    p.dimline((KW + RANGE_D, g['baseB'][0] + 1.0), (x0, g['baseB'][0] + 1.0), ftin(round((x0 - KW - RANGE_D) * 12)), (0, -15))
    p.dimline((x0 + 0.5, g['run_y']), (x0 + 0.5, y0), ftin(round((y0 - g['run_y']) * 12)), (18, 0))
    p.dimline((tx1 + 1.5, ty0 + 2.0), (KE, ty0 + 2.0), ftin(round((KE - tx1 - 1.5) * 12)), (0, -15))
    p.dimline((x1, y0 + 1.5), (KE, y0 + 1.5), ftin(round((KE - x1) * 12)), (0, -15))
    p.dimline(((tx0 + tx1) / 2, ty1), ((tx0 + tx1) / 2, dn[1]), ftin(round((dn[1] - ty1) * 12)), (18, 0))
    p.dimline(((dn[0] + dn[2]) / 2, dn[3]), ((dn[0] + dn[2]) / 2, CONSOLE), ftin(round((CONSOLE - dn[3]) * 12)), (18, 0))
    return p.render(), g, dn

def elev_s1_west(cv, ox, oy, k, g):
    """Looking west: window counter cut at left, oven tower, range wall with lacquer uppers either side of the stone hood, fridge and freezer at right."""
    L = (JAMB - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xi = lambda y: (y - KS) * 12
    t0, t1 = xi(g['tower'][0]), xi(g['tower'][1]); a0, a1 = xi(g['baseA'][0]), xi(g['baseA'][1]); r0, r1 = xi(g['range'][0]), xi(g['range'][1])
    b1 = xi(g['baseB'][1]); f0, f1 = xi(g['fridge'][0]), xi(g['fridge'][1]); z1 = xi(g['freezer'][1]); rc = (r0 + r1) / 2
    e.stone(t1, 36, f0, 54, seed=41)
    hood(e, rc); uppers(e, t1, rc - 21); uppers(e, rc + 21, f0)
    e.stone(0, 36, t0, 72, seed=44); ledge(e, 0, t0, seed=45)
    cut_block(e, 0, 25.75, 4, 34.75); e.counter(0, t0)
    e.drawers(a0, a1, n=3, seed=5); e.counter(a0, a1); e.range36(r0); e.drawers(r1, b1, n=3, seed=6); e.counter(r1, b1)
    oven_tower(e, t0, t1)
    tall_doors(e, f0, f1, seed=11); pull_v(e, f0 + 2.0)                       # fridge hinged north: pull on the south edge
    tall_doors(e, f1, z1, seed=14); pull_v(e, f1 + 2.0)                       # freezer hinged north
    e.fill(z1, 0, L, 132, (238, 236, 232))
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    e.label(rc, 120, 'STONE HOOD', 12, (110, 100, 90)); e.label((rc + 21 + f0) / 2, 104, 'LACQUER', 10, (120, 112, 100)); e.label((t1 + rc - 21) / 2, 104, 'LACQUER', 10, (120, 112, 100))
    e.label((f0 + f1) / 2, 60, 'FRIDGE', 12, (90, 70, 50)); e.label((f1 + z1) / 2, 60, 'FRZR', 11, (90, 70, 50))
    e.dim([0, t0, t1, a1, r0, r1, b1, f1, z1])
    return e

def elev_s1_south(cv, ox, oy, k, g):
    """Looking south: the window counter; the oven tower's side at right, in front of the blind corner."""
    L = (KE - KW) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    w1 = (KE - WIN_S[0]) * 12; wm = (KE - MULL) * 12; tw = (KE - (KW + TDF)) * 12
    e.stone(0, 36, L, 72, seed=51); e.window(0, w1, 72, 96, (wm,))
    ledge(e, 0, tw, seed=52)
    xs = [1 + i * (tw - 1) / 4 for i in range(5)]
    e.fill(0, 4, 1, 34.75, K.OAK)
    for a, b in zip(xs, xs[1:]): e.drawers(a, b, seed=int(a))
    e.counter(0, L)
    e.oak(tw, 0, L, 132, seed=62)                                                                 # oven tower side panel
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    e.dim(xs + [L])
    return e

def elev_s1_island(cv, ox, oy, k, g):
    """Looking east from the range aisle: casual table at left (north), the island's working face."""
    x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    xn = lambda y: (ty1 - y) * 12
    L = xn(y0); e = Elev(cv, ox, oy, k, L, 132); e.wall((250, 249, 246))
    for cy in (ty0 + 1.0, ty0 + 3.0): e.chair_front(xn(cy))                    # east seats, beyond the table
    i0 = xn(ty0)
    cv.shadow([(e.X(0), e.Y(28)), (e.X(i0), e.Y(28)), (e.X(i0), e.Y(27)), (e.X(0), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    e.fill(1.5, 0, 3.5, 28, K.BRONZE); e.stone(0, 28, i0 - 0.25, 30, seed=71)
    e.stone(i0, 0, i0 + 2, 36, seed=72); e.stone(L - 2, 0, L, 36, seed=73); e.toe(i0 + 2, L - 2)
    w0, w1 = xn(g['dw'][1]), xn(g['dw'][0]); s0, s1 = xn(g['sinkbase'][1]), xn(g['sinkbase'][0]); t0_, t1_ = xn(g['trash'][1]), xn(g['trash'][0]); d0, d1 = xn(g['drawer'][1]), xn(g['drawer'][0])
    e.doors(w0, w1, 4, 33.5, 1, seed=74); e.doors(s0, s1, 4, 33.5, 2, seed=75); e.doors(t0_, t1_, 4, 33.5, 1, seed=76)
    if d1 - d0 > 4: e.drawers(d0, d1, top=34, n=3, seed=77)
    e.gola(i0 + 2, t1_, 34); e.stone(i0, 34, L, 36, seed=77)
    cx = (s0 + s1) / 2; cv.line([(e.X(cx), e.Y(36)), (e.X(cx), e.Y(50)), (e.X(cx - 6), e.Y(50)), (e.X(cx - 6), e.Y(46))], fill=(70, 70, 72), width=3)
    e.pendant_linear(i0 + 12, L - 12, 66, 132); e.pendant_linear(6, i0 - 6, 62, 132)
    e.ceiling_floor()
    e.label(i0 / 2, 46, 'TABLE AT 30"', 11)
    for a, b, t in ((w0, w1, 'DW'), (s0, (s0 + s1) / 2, 'SINK'), (t0_, t1_, 'TRASH')): e.label((a + b) / 2, 22, t, 10, (60, 50, 40))
    e.dim([0, i0, i0 + 2, w1, s1, t1_, L - 2, L])
    return e

# ------------------------------------------------------------------ S2: window table
def s2_geom():
    g = {}
    td = RANGE_D                                                          # deep talls: fridge, freezer and oven faces on the range handle line
    x0 = KW + RANGE_D + 4.0                                               # island 48 in. from the range handle and the tall faces
    g['td'] = td
    top = JAMB - 1.5 / 12
    g['freezer'] = (top - 19.5 / 12, top)                                 # owner 12.14.26: fridge and freezer together at the north end of the range wall
    g['fridge'] = (g['freezer'][0] - 30 / 12, g['freezer'][0])
    g['ovens'] = (g['fridge'][0] - 30.75 / 12, g['fridge'][0])
    g['baseN'] = (g['ovens'][0] - 15 / 12, g['ovens'][0])
    g['range'] = (g['baseN'][0] - 3.0, g['baseN'][0]); g['rcl'] = sum(g['range']) / 2
    g['baseS'] = (KS + 1 / 12, g['range'][0])
    cx = x0 + 2.0
    g['tbl'] = (cx - 1.5, KS + 33 / 12, cx + 1.5, KS + 33 / 12 + 3.5)    # 36 x 42 in. stone table at 30 in., centred on the island
    y = g['tbl'][3]; e = y + 2 / 12
    for nm, w in (('sinkbase', 36), ('trash', 18), ('dw', 24), ('dish', 36)):
        g[nm] = (e, e + w / 12); e += w / 12
    g['isl'] = (x0, y, x0 + 4.0, e + 2 / 12)
    g['scl'] = sum(g['sinkbase']) / 2                                     # sink centred on the range (owner 12.14.26)
    g['open'] = (24.1, 27.1)                                              # scullery opening moved north, pocket door
    g['dining_cy'] = sum(WIN_W) / 2; g['dining_len'] = 9.0
    g['dining_cx'] = KW + 34 / 12 + g['dining_len'] / 2
    return g

def plan_s2():
    g = s2_geom(); p = Plan(); ce = KW + 25.75 / 12; tf = KW + g['td']
    p.counter(KW, g['baseS'][0], ce, g['baseS'][1], seed=2); p.counter(KW, g['baseN'][0], ce, g['baseN'][1], seed=4)
    p.range36(KW + 0.05, g['range'][0]); dashed_rect(p.cv, (KW, g['rcl'] - 1.75, KW + 2.0, g['rcl'] + 1.75))
    dashed_rect(p.cv, (KW, KS + 1 / 12, KW + 13 / 12, g['rcl'] - 1.75), fill=(170, 160, 140))          # lacquer uppers over the south run
    p.tall(KW, g['ovens'][0], tf, g['ovens'][1], 'OVENS', seed=3, sz=17); p.tall(KW, g['fridge'][0], tf, g['fridge'][1], 'FRIDGE', seed=5, sz=17)
    p.tall(KW, g['freezer'][0], tf, g['freezer'][1], 'FRZR', seed=8, sz=15)
    p.swing(tf, g['fridge'][1], LEAF, 0, 90); p.swing(tf, g['freezer'][1], 17.75 / 12, 0, 90)     # both hinged north
    x0, y0, x1, y1 = g['isl']; p.counter(x0, y0, x1, y1, seed=6)
    p.sink(x0 + 0.25, g['scl'] - 1.375, x0 + 1.75, g['scl'] + 1.375, 'E')
    dashed_rect(p.cv, (x0, g['dw'][0], x0 + 2.0, g['dw'][1])); p.note(x0 + 1.0, sum(g['dw']) / 2, 'DW', 11)
    dashed_rect(p.cv, (x0, g['trash'][0], x0 + 2.0, g['trash'][1])); p.note(x0 + 1.0, sum(g['trash']) / 2, 'T', 11)
    tx0, ty0, tx1, ty1 = g['tbl']; p.table(tx0, ty0, tx1, ty1, seed=7)
    p.chair((tx0 + tx1) / 2, ty0 - 0.7, 'N'); p.chair(tx0 - 0.75, (ty0 + ty1) / 2, 'E'); p.chair(tx1 + 0.75, (ty0 + ty1) / 2, 'W')
    dn = dining_ew(p, g['dining_cy'], g['dining_cx'], g['dining_len'])
    p.wall_fill(KE, OPEN_FOR[0], SC[0], OPEN_FOR[1]); p.opening(KE - 0.02, g['open'][0], SC[0] + 0.02, g['open'][1])
    p.late_dash(((KE + SC[0]) / 2, g['open'][1]), ((KE + SC[0]) / 2, g['open'][0] - 3.25))
    scullery_common(p, 'TALL STORAGE')
    p.label(33.6, 31.6, 'KITCHEN', 19); p.label(24.2, 45.6, 'DINING', 19)
    p.marker(25.2, g['baseN'][1] + 0.3, 'A', 'W'); p.marker(33.4, ty1, 'B', 'S'); p.marker(25.5, g['dish'][0], 'C', 'E')
    p.dimline((KW + RANGE_D, g['rcl'] + 0.6), (x0, g['rcl'] + 0.6), ftin(round((x0 - KW - RANGE_D) * 12)), (0, -15))
    p.dimline((x1, y0 + 4.9), (KE, y0 + 4.9), ftin(round((KE - x1) * 12)), (0, -15))
    p.dimline((tx1 + 2.1, ty0), (tx1 + 2.1, KS), ftin(round((ty0 - KS) * 12)), (20, 0))
    p.dimline((ce, ty0 + 0.6), (tx0 - 1.55, ty0 + 0.6), ftin(round((tx0 - 1.55 - ce) * 12)), (0, -15))
    p.dimline(((x0 + x1) / 2, y1), ((x0 + x1) / 2, dn[1] - 1.42), ftin(round((dn[1] - 1.42 - y1) * 12)), (24, 0))
    p.note(37.9, g['open'][0] - 1.2, 'POCKET DOOR', 10); p.note(38.6, sum(OPEN_FOR) / 2 - 1.0, "FOR'S OPENING CLOSED", 10)
    return p.render(), g

def elev_s2_west(cv, ox, oy, k, g):
    L = (JAMB - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xi = lambda y: (y - KS) * 12
    r0, r1 = xi(g['range'][0]), xi(g['range'][1]); o0, o1 = xi(g['ovens'][0]), xi(g['ovens'][1]); f1 = xi(g['fridge'][1]); z1 = xi(g['freezer'][1]); rc = (r0 + r1) / 2
    e.stone(0, 36, o0, 54, seed=41)
    hood(e, rc); uppers(e, 1, rc - 21)
    e.fill(0, 4, 1, 34.75, K.OAK)
    xs = [1, 1 + (r0 - 1) / 2, r0]
    for a, b in zip(xs, xs[1:]): e.drawers(a, b, seed=int(a))
    e.counter(0, r0); e.range36(r0); e.drawers(r1, o0, seed=6); e.counter(r1, o0)
    oven_tower(e, o0, o1)
    tall_doors(e, o1, f1, seed=11); pull_v(e, o1 + 2.0)                       # fridge hinged north: pull on the south edge
    tall_doors(e, f1, z1, seed=14); pull_v(e, f1 + 2.0)                       # freezer hinged north
    e.fill(z1, 0, L, 132, (238, 236, 232))
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    e.label(rc, 120, 'STONE HOOD', 12, (110, 100, 90)); e.label((1 + rc - 21) / 2, 104, 'LIGHT LACQUER UPPERS', 10, (120, 112, 100))
    e.label((o1 + f1) / 2, 60, 'FRIDGE', 12, (90, 70, 50)); e.label((f1 + z1) / 2, 60, 'FRZR', 11, (90, 70, 50))
    e.dim([0, r0, r1, o0, o1, f1, z1])
    return e

def elev_s2_south(cv, ox, oy, k, g):
    """Section at the island's south end, looking south: the window table and its three seats; the west run, uppers and hood at right."""
    L = (KE - KW) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    w1 = (KE - WIN_S[0]) * 12; wm = (KE - MULL) * 12
    e.oak(0, 0, L, 66, seed=81)
    for x in [i * L / 6 for i in range(1, 6)]: e.reveal_v(x, 0, 66)
    e.stone(0, 66, L, 72, seed=82); e.window(0, w1, 72, 96, (wm,))
    xr = lambda x: (KE - x) * 12
    tx0, ty0, tx1, ty1 = g['tbl']
    e.fill(xr(KW + 13 / 12), 54, L, 96, shade(LACQ, 0.95), outline=(170, 162, 150))                 # end of the lacquer upper run, beyond
    cut_block(e, xr(KW + 25.75 / 12), L, 0, 36); cut_block(e, xr(KW + 24 / 12), L, 66, 132)          # base run and hood, in section
    a, b = xr(tx1), xr(tx0)
    e.chair_front((a + b) / 2)                                                        # south seat, beyond the table
    cv.shadow([(e.X(a), e.Y(28)), (e.X(b), e.Y(28)), (e.X(b), e.Y(27)), (e.X(a), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    leg_pair(e, a, b); e.stone(a, 28, b, 30, seed=83)
    e.chair_side(a - 10, 'R'); e.chair_side(b + 10, 'L')
    drum(e, (a + b) / 2)
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    e.label((a + b) / 2 + 26, 40, 'TABLE AT 30"', 11)
    e.dim([0, a, b, xr(KW + 25.75 / 12), L])
    return e

def elev_s2_island(cv, ox, oy, k, g):
    """Looking east from the range aisle: the island's working face (north at left), the window table at right."""
    x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    xn = lambda y: (y1 - y) * 12
    L = xn(KS); e = Elev(cv, ox, oy, k, L, 132); e.wall((250, 249, 246))
    i1 = xn(y0)
    e.stone(0, 0, 2, 36, seed=72); e.stone(i1 - 2, 0, i1, 36, seed=73); e.toe(2, i1 - 2)
    d0, d1 = xn(g['dish'][1]), xn(g['dish'][0]); w0, w1 = xn(g['dw'][1]), xn(g['dw'][0]); s0, s1 = xn(g['sinkbase'][1]), xn(g['sinkbase'][0]); t0_, t1_ = xn(g['trash'][1]), xn(g['trash'][0])
    e.drawers(d0, d1, top=34, n=3, seed=74); e.doors(w0, w1, 4, 33.5, 1, seed=78); e.doors(t0_, t1_, 4, 33.5, 1, seed=76); e.doors(s0, s1, 4, 33.5, 2, seed=75)
    e.gola(d1, i1 - 2, 34); e.stone(0, 34, i1, 36, seed=77)
    cx = (s0 + s1) / 2; cv.line([(e.X(cx), e.Y(36)), (e.X(cx), e.Y(50)), (e.X(cx - 6), e.Y(50)), (e.X(cx - 6), e.Y(46))], fill=(70, 70, 72), width=3)
    t0, t1 = xn(ty1), xn(ty0)
    e.chair_front((t0 + t1) / 2)                                                     # east seat, beyond
    cv.shadow([(e.X(t0), e.Y(28)), (e.X(t1), e.Y(28)), (e.X(t1), e.Y(27)), (e.X(t0), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    e.fill(t1 - 3.5, 0, t1 - 1.5, 28, K.BRONZE); e.stone(t0, 28, t1, 30, seed=71)
    e.chair_side(t1 + 10, 'L')                                                       # south seat, side on
    e.chair_back((t0 + t1) / 2)                                                      # west seat, nearest
    e.pendant_linear(10, i1 - 10, 66, 132); drum(e, (t0 + t1) / 2)
    e.ceiling_floor()
    for a, b, t in ((d0, d1, 'DISHES'), (w0, w1, 'DW'), (t0_, t1_, 'TRASH'), (s0, cx, 'SINK')): e.label((a + b) / 2, 22, t, 10, (60, 50, 40))
    e.dim([0, 2, d1, w1, t1_, s1, i1, t1, L])
    return e

# ------------------------------------------------------------------ S3: tall wall and island cooktop
def s3_geom():
    g = {}
    g['run_y'] = KS + 25.75 / 12
    y = g['run_y'] + 1 / 12
    for nm, w in (('pantry', 52), ('ovens', 33), ('fridge', 33), ('freezer', 21), ('niche', 44)):
        g[nm] = (y, y + w / 12); y += w / 12
    x0 = KW + TDF + 4.0                                                      # 48 in. from the tall faces
    g['isl'] = (x0, g['run_y'] + 3.5, x0 + 4.5, g['run_y'] + 3.5 + 7.0)
    cy = (g['isl'][1] + g['isl'][3]) / 2; g['cook'] = (cy - 1.5, cy + 1.5)
    cx = x0 + 2.25
    g['tbl'] = (cx - 1.5, g['isl'][3], cx + 1.5, g['isl'][3] + 4.0)
    g['sink_x'] = (WIN_S[0] + MULL) / 2                                      # centred on the west pane
    g['sinkbase'] = (g['sink_x'] - 1.5, g['sink_x'] + 1.5); g['dw'] = (g['sinkbase'][1], g['sinkbase'][1] + 2.0)
    g['dining'] = (39.3, 39.3 + 98 / 12); g['dining_cx'] = cx
    return g

def plan_s3():
    g = s3_geom(); p = Plan(); tf = KW + TDF
    p.counter(KW, KS, KE, g['run_y'], seed=1)
    p.sink(g['sink_x'] - 1.25, 18.82, g['sink_x'] + 1.25, 20.25, 'S')
    dashed_rect(p.cv, (g['dw'][0], 18.62, g['dw'][1], 20.66)); p.note(sum(g['dw']) / 2, 19.6, 'DW', 11)
    for nm, lab in (('pantry', 'PANTRY'), ('ovens', 'OVENS'), ('fridge', 'FRIDGE'), ('freezer', 'FRZR'), ('niche', 'COFFEE + DRINKS')):
        p.tall(KW, g[nm][0], tf, g[nm][1], lab, seed=len(nm) * 7, sz=17)
    p.swing(tf, g['fridge'][1], LEAF, 0, 90); p.swing(tf, g['freezer'][1], 17.75 / 12, 0, 90)     # both hinged north: the fridge door swings away from the cook
    x0, y0, x1, y1 = g['isl']; p.counter(x0, y0, x1, y1, seed=6)
    p.cooktop(x0 + 0.25, g['cook'][0], x0 + 2.1, g['cook'][1])
    dashed_rect(p.cv, (x0 - 0.15, sum(g['cook']) / 2 - 2.0, x0 + 2.4, sum(g['cook']) / 2 + 2.0), fill=(120, 90, 60))   # 48 in. hood above
    tx0, ty0, tx1, ty1 = g['tbl']; p.table(tx0, ty0, tx1, ty1, seed=7)
    for cy in (ty0 + 1.0, ty0 + 3.0): p.chair(tx1 + 0.75, cy, 'W')
    dn = dining_ns(p, g['dining'][0], g['dining_cx'])
    scullery_common(p, 'TALL STORAGE')
    p.label(33.6, 24.2, 'KITCHEN', 19); p.label(24.0, 44.6, 'DINING', 19)
    p.marker(24.9, g['pantry'][1] - 1.2, 'A', 'W'); p.marker(34.2, 29.6, 'B', 'W'); p.marker(32.8, 22.4, 'C', 'S')
    p.dimline((tf, sum(g['ovens']) / 2 - 0.4), (x0, sum(g['ovens']) / 2 - 0.4), ftin(round((x0 - tf) * 12)), (0, -15))
    p.dimline((x1, y0 + 1.0), (KE, y0 + 1.0), ftin(round((KE - x1) * 12)), (0, -15))
    p.dimline((x0 + 1.0, g['run_y']), (x0 + 1.0, y0), ftin(round((y0 - g['run_y']) * 12)), (16, 0))
    p.dimline((tx1 + 1.55, ty0 + 2.0), (KE, ty0 + 2.0), ftin(round((KE - tx1 - 1.55) * 12)), (0, -15))
    p.dimline(((tx0 + tx1) / 2, ty1), ((tx0 + tx1) / 2, dn[1]), ftin(round((dn[1] - ty1) * 12)), (16, 0))
    p.dimline(((dn[0] + dn[2]) / 2, dn[3]), ((dn[0] + dn[2]) / 2, CONSOLE), ftin(round((CONSOLE - dn[3]) * 12)), (16, 0))
    return p.render(), g

def elev_s3_west(cv, ox, oy, k, g):
    L = (JAMB - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xi = lambda y: (y - KS) * 12
    p0, p1 = xi(g['pantry'][0]), xi(g['pantry'][1]); o1 = xi(g['ovens'][1]); f1 = xi(g['fridge'][1]); z1 = xi(g['freezer'][1]); n1 = xi(g['niche'][1])
    e.stone(0, 36, p0, 72, seed=51); cut_block(e, 0, 25.75, 4, 34.75); e.counter(0, p0)               # window counter, cut; splash wraps the corner
    tall_doors(e, p0, p1, n_low=2, n_up=2, seed=90)
    oven_tower(e, p1, o1, seed=93)
    tall_doors(e, o1, f1, seed=96); pull_v(e, o1 + 2.0)                       # fridge hinged north: pull on the south edge
    tall_doors(e, f1, z1, seed=99); pull_v(e, f1 + 2.0)                       # freezer hinged north: pull on the south edge
    # coffee and drinks niche: retractable doors open into the sides, stone lined, beverage fridge under the counter
    e.oak(z1, 4, n1, 132, seed=101); e.toe(z1, n1)
    e.stone(z1 + 2.5, 36, n1 - 2.5, 84, seed=95); cut_block(e, z1, z1 + 2.5, 4, 84); cut_block(e, n1 - 2.5, n1, 4, 84)        # door pockets 2-1/2 in. each side
    e.fill(z1 + 2.5, 4, n1 - 2.5, 34.75, shade(K.OAK, 0.9)); e.stainless_box(z1 + 3.5, 5, z1 + 27.5, 33); e.fill(z1 + 5.5, 8, z1 + 25.5, 30, (40, 44, 48))
    e.drawers(z1 + 27.5, n1 - 2.5, top=34.75, n=2, seed=102); e.counter(z1 + 2.5, n1 - 2.5)
    e.stainless_box((z1 + n1) / 2 - 10, 37, (z1 + n1) / 2 + 10, 54); cv.glow(e.box(z1 + 4, 74, n1 - 4, 83), blur=8, strength=0.35)
    e.doors(z1, n1, 84, 132, 2, seed=103)
    e.fill(n1, 0, L, 132, (238, 236, 232))
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    for a, b, t in ((p0, p0 + 26, 'PANTRY'), (o1, f1, 'FRIDGE'), (f1, z1, 'FRZR')): e.label((a + b) / 2, 76, t, 11, (90, 70, 50))
    e.label((z1 + n1) / 2, 64, 'COFFEE', 11, (90, 80, 70)); e.label(z1 + 15, 19, 'DRINKS', 9, (220, 220, 220))
    e.dim([0, p0, p1, o1, f1, z1, n1])
    return e

def elev_s3_island(cv, ox, oy, k, g):
    """Looking west from the east aisle: window counter cut at left, island back face, the hood, the table and its seats; the tall wall beyond."""
    x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    xs = lambda y: (y - KS) * 12
    L = (JAMB - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall((250, 249, 246))
    bb = e.box(xs(g['pantry'][0]), 0, xs(g['niche'][1]), 132); w_ = tex_oak(int(bb[2] - bb[0]), int(bb[3] - bb[1]), True, 5)
    w_ = Image.blend(w_, Image.new('RGB', w_.size, (250, 249, 246)), 0.55); cv.paste(w_, bb)                  # tall wall beyond, washed back
    cut_block(e, 0, 25.75, 0, 36)
    i0, i1 = xs(y0), xs(y1); t0, t1 = xs(ty0), xs(ty1)
    e.stone(i0, 0, i0 + 2, 36, seed=72); e.stone(i1 - 2, 0, i1, 36, seed=73)
    xs4 = [i0 + 2 + j * (i1 - i0 - 4) / 3 for j in range(4)]
    for a, b in zip(xs4, xs4[1:]): e.drawers(a, b, top=34, seed=int(a))
    e.stone(i0, 34, i1, 36, seed=77)
    cv.shadow([(e.X(t0), e.Y(28)), (e.X(t1), e.Y(28)), (e.X(t1), e.Y(27)), (e.X(t0), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    e.fill(t1 - 3.5, 0, t1 - 1.5, 28, K.BRONZE); e.stone(t0, 28, t1, 30, seed=71)
    for cy in (ty0 + 1.0, ty0 + 3.0): e.chair_back(xs(cy))                           # east seats face the cook and the oak wall
    hood(e, xs(sum(g['cook']) / 2), w=48, bottom=70)
    e.pendant_linear(t0 + 6, t1 - 6, 62, 132)
    e.ceiling_floor()
    e.label(xs(sum(g['cook']) / 2), 112, 'STONE HOOD, 48"', 11, (110, 100, 90))
    e.dim([0, 25.75, i0, i1, t1])
    return e

def elev_s3_south(cv, ox, oy, k, g):
    L = (KE - KW) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    w1 = (KE - WIN_S[0]) * 12; wm = (KE - MULL) * 12; tw = (KE - (KW + TDF)) * 12
    xr = lambda x: (KE - x) * 12
    e.stone(0, 36, L, 72, seed=51); e.window(0, w1, 72, 96, (wm,))
    d0, d1 = xr(g['dw'][1]), xr(g['dw'][0]); s0, s1 = xr(g['sinkbase'][1]), xr(g['sinkbase'][0])
    e.fill(0, 4, 1, 34.75, K.OAK)
    m = (1 + d0) / 2
    e.drawers(1, m, seed=3); e.drawers(m, d0, seed=4)
    e.toe(d0, s1); e.doors(d0, d1, 4, 33.5, 1, seed=5); e.gola(d0, s1, 34.75); e.doors(s0, s1, 4, 33.5, 2, seed=6)
    e.drawers(s1, tw, seed=7)
    e.counter(0, L); sx = (s0 + s1) / 2
    cv.line([(e.X(sx), e.Y(36)), (e.X(sx), e.Y(52)), (e.X(sx + 6), e.Y(52)), (e.X(sx + 6), e.Y(48))], fill=(70, 70, 72), width=3)
    e.oak(tw, 0, L, 132, seed=62)                                                       # pantry side panel, in front of the corner
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    e.label((s0 + sx) / 2, 22, 'SINK', 11, (60, 50, 40)); e.label((d0 + d1) / 2, 22, 'DW', 11, (60, 50, 40))
    e.dim([0, d0, d1, s1, tw, L])
    return e

# ------------------------------------------------------------------ board
def board(title, plan_im, elevs, notes, verdict, out):
    Wb, Hb = 3300, 2140                                                    # 11 x 17 landscape at 200 dpi (approx.)
    cv = Canvas(Wb, Hb, (255, 255, 255))
    cv.text((80, 70), title, 46, (40, 36, 32), serif=True)
    cv.text((80, 128), 'VILLA SHENANDOAH  |  2191 SW 23RD ST  |  KITCHEN AND DINING CONCEPT  |  12.15.26  |  RENDERED STUDY, NOT TO SCALE ON PRINT', 20, (120, 112, 104))
    # plan
    ph = 1880; pw = int(plan_im.size[0] * ph / plan_im.size[1])
    pi = plan_im.resize((pw, ph), Image.LANCZOS); cv.im.paste(pi, (80, 180)); cv.d = ImageDraw.Draw(cv.im)
    cv.rect((80, 180, 80 + pw, 180 + ph), outline=(200, 196, 190), width=2)
    # north arrow
    ax, ay = 80 + pw - 60, 230
    cv.d.polygon([(ax, ay - 30), (ax - 12, ay + 6), (ax + 12, ay + 6)], fill=(60, 60, 60)); cv.text((ax, ay + 24), 'N', 22, (60, 60, 60), True, 'mm')
    # elevations on the right
    xr = 80 + pw + 70; y = 180
    for img, cap in elevs:
        cv.text((xr, y), cap, 22, (60, 56, 50), True); y += 34
        cw = Wb - xr - 80; s = min(cw / img.size[0], 1.0)
        im2 = img.resize((int(img.size[0] * s), int(img.size[1] * s)), Image.LANCZOS); cv.im.paste(im2, (xr, y)); cv.d = ImageDraw.Draw(cv.im)
        y += im2.size[1] + 30
    # notes
    for i, n in enumerate(notes):
        cv.text((xr, y), n, 20, (50, 46, 42)); y += 30
    y += 10
    cv.text((xr, y), verdict, 21, (140, 60, 36), True)
    cv.im.save(out, quality=92)
    return out

def elev_img(fn, L, g, k=3.4, Hh=132):
    cv = Canvas(int((L + 40) * k), int((Hh + 34) * k), (255, 255, 255))
    fn(cv, 20 * k, (Hh + 10) * k, k, g); return cv.im

if __name__ == '__main__':
    res = {}
    pim, g1, _ = plan_s1(); res['s1'] = (pim, g1)
    pim, g2 = plan_s2(); res['s2'] = (pim, g2)
    pim, g3 = plan_s3(); res['s3'] = (pim, g3)
    for k_, (pim, g) in res.items(): pim.save(os.path.join(OUT, f'{k_}_plan.png'))
    LW, LS = (JAMB - KS) * 12, (KE - KW) * 12
    E = {'s1': [(elev_s1_west, LW, 'WEST WALL: OVENS, STONE WALL AND HOOD, FRIDGE'), (elev_s1_island, (g1['tbl'][3] - g1['isl'][1]) * 12, 'ISLAND AND TABLE, LOOKING EAST'), (elev_s1_south, LS, 'SOUTH WALL: WINDOW COUNTER')],
         's2': [(elev_s2_west, LW, 'WEST WALL: STONE WALL AND HOOD, OVENS AND FRIDGE AT THE DINING END'), (elev_s2_south, LS, 'LOOKING SOUTH: THE WINDOW TABLE'), (elev_s2_island, (g2['isl'][3] - KS) * 12, 'ISLAND AND WINDOW TABLE, LOOKING EAST')],
         's3': [(elev_s3_west, LW, 'WEST WALL: ONE TALL OAK WALL'), (elev_s3_island, LW, 'ISLAND COOKTOP, HOOD AND TABLE, LOOKING WEST'), (elev_s3_south, LS, 'SOUTH WALL: SINK UNDER THE WINDOW')]}
    for k_, lst in E.items():
        g = res[k_][1]
        for j, (fn, L, cap) in enumerate(lst):
            elev_img(fn, L, g).save(os.path.join(OUT, f'{k_}_e{j + 1}.png'))
    print('ok')
