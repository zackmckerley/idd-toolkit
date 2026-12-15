"""HD103 kitchen revision 12.15.26 (Scheme 2 developed): symmetric hearth wall, island centered on the range with the casual
table at its north end, scullery L with a full-width pantry, wine column and coffee bar in the niche, oak wainscot around the room.

Owner 12.14.26 on Scheme 2: chairs at the north end of the island?; no cabinets on the south wall (keep the oak panels and window);
the utility wall needs symmetry; improve the scullery; wine fridge with a coffee/bar next to it in the niche;
"the kitchen needs to look architecturally significant. this is a key selling point"; keep it simple.
Kept 12.14 picks: 36 in. induction range, 30 + 18 columns together, sink centered on the range, casual table at 30 in. in the
counter stone, separate dining for 8, oak below and on the tall wall. Changed: the light lacquer uppers and the 42 in. stone-clad
hood become one stone lintel (alternate with uppers drawn).
Review 1 (12.15.26) fixes: island centered on the range; scullery DW 21 in. off the corner, trash west of the sink; lintel face on
the counter line with a reveal to the towers; one 66 in. datum (lintel, speed oven head, wainscot); east wall paneled;
broom closet in the SW corner; one plate leg under the table; views relettered (B island, C south wall).
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import krender as K
from krender import Canvas, Elev, tex_oak, tex_stone, tex_steel, shade, ftin
import kconcepts_1215 as C
from kconcepts_1215 import (KW, KS, KE, JAMB, WIN_S, MULL, RANGE_D, LEAF, CONSOLE, NICHE, OPEN_FOR, Plan, P, PB, dashed_rect,
                            dining_ew, drum, tall_doors, pull_v, cut_block, LACQ)

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hd103_k3'

# ------------------------------------------------------------------ materials (review of the market, 12.15.26)
# Blond oak with a quiet cream stone is what the comps have. Recommended: smoked rift oak one step deeper, and a veined stone book-matched on the hearth.
NATURAL, NATURAL_D = (212, 186, 150), (178, 150, 114)
SMOKED, SMOKED_D = (176, 142, 106), (150, 118, 86)
_oak0, _stone0 = K.tex_oak, K.tex_stone
_tone = {'w': SMOKED, 'd': SMOKED_D}
def set_wood(name):
    _tone['w'], _tone['d'] = (SMOKED, SMOKED_D) if name == 'smoked' else (NATURAL, NATURAL_D); K.OAK, K.OAK_D = _tone['w'], _tone['d']
def _oak(w, h, vertical=True, seed=1, base=None):
    b = _tone['w'] if base in (None, NATURAL, SMOKED) else (_tone['d'] if base in (NATURAL_D, SMOKED_D) else base)
    return _oak0(w, h, vertical, seed, b)
def _stone(w, h, seed=3, base=K.STONE, vein=K.VEIN, density=1.0):
    if base == K.STONE: return _stone0(w, h, seed, (240, 235, 226), (150, 132, 108), density * 1.9)      # warm white, gold-grey veining
    return _stone0(w, h, seed, base, vein, density)
K.tex_oak = C.tex_oak = _oak; K.tex_stone = C.tex_stone = _stone
tex_oak, tex_stone = _oak, _stone
set_wood('smoked')
TD = RANGE_D                                    # tower faces on the range handle line (28-1/2 in.)
CD = 25.75 / 12                                 # counter depth; the lintel face sits on this line, 2-3/4 in. behind the towers
DATUM = 66.0                                    # lintel underside, speed oven head, top of the oak wainscot
SCUL = (36.27, KS, 44.95, 28.30)                # scullery clear; pantry band 28.30 to 30.30
SC_WIN = (36.30, 43.40)                         # scullery south window (scaled off FOR)
SC_WIN_C = sum(SC_WIN) / 2
LBL = (70, 60, 50)

def ls(e, base=10.0):
    """Label size so printed labels stay at 20 px or more on the 200 dpi board."""
    return max(base, 21.8 / e.cv.pxs)

def geom(dining_cy=43.75):
    g = {}
    y = KS + 21 / 12                            # SW corner: 21 in. broom closet, 20 in. deep, its face on the south window's west jamb
    g['broom'] = (KS, y); g['broom_x'] = WIN_S[0]
    g['pantry'] = (y + 0.75 / 12, y + 18.75 / 12); g['ovens'] = (g['pantry'][1], g['pantry'][1] + 30 / 12)
    g['sblock'] = (y, g['ovens'][1] + 0.75 / 12); y = g['sblock'][1]
    g['alcove'] = (y, y + 90 / 12)
    g['baseS'] = (y, y + 27 / 12); g['range'] = (g['baseS'][1], g['baseS'][1] + 3.0); g['baseN'] = (g['range'][1], g['alcove'][1])
    g['rcl'] = sum(g['range']) / 2
    y = g['alcove'][1]
    g['fridge'] = (y + 0.75 / 12, y + 30.75 / 12); g['freezer'] = (g['fridge'][1], g['fridge'][1] + 18 / 12)
    g['nblock'] = (y, g['freezer'][1] + 0.75 / 12)
    # island 4'-0" x 9'-4", centered on the range: north of the sink DW + 12 in. pull-out, south of it trash + 18 in. drawers
    x0 = KW + TD + 4.0; g['x0'], g['x1'] = x0, x0 + 4.0
    r = g['rcl']; s0 = r - 1.5
    g['sinkbase'] = (s0, s0 + 3.0); g['dw'] = (s0 + 3.0, s0 + 5.0); g['pull'] = (s0 + 5.0, s0 + 6.0)
    g['trash'] = (s0 - 1.5, s0); g['drawS'] = (s0 - 3.0, s0 - 1.5)
    g['isl'] = (x0, r - 56 / 12, x0 + 4.0, r + 56 / 12)
    # casual table 4'-0" x 2'-6" at 30 in. off the island's north end; one bronze plate leg centered on its north edge
    g['tbl'] = (x0, g['isl'][3], x0 + 4.0, g['isl'][3] + 2.5)                 # D-end: 6 in. straight, then a 24 in. radius
    g['tbl_c'] = (x0 + 2.0, g['isl'][3] + 0.5); g['drum'] = (x0 + 2.0, g['isl'][3] + 14 / 12, 7 / 12)
    rr = 2.0 + 9.6 / 12
    g['seats'] = [(g['tbl_c'][0] + rr * math.cos(math.radians(a)), g['tbl_c'][1] + rr * math.sin(math.radians(a)), f) for a, f in ((145, 'E'), (90, 'S'), (35, 'W'))]
    g['dining_cy'] = dining_cy; g['dining_len'] = 9.0; g['dining_cx'] = KW + 34 / 12 + 4.5
    # scullery: tray pull-out and trash west of the sink, sink on the window, blind corner east; DW 21 in. off the corner
    sc0, scy0, sc1, scy1 = SCUL
    g['sc_sink'] = (SC_WIN_C - 1.5, SC_WIN_C + 1.5)
    g['sc_trash'] = (g['sc_sink'][0] - 15 / 12, g['sc_sink'][0]); g['sc_tray'] = (sc0, g['sc_trash'][0])
    g['sc_blind'] = (g['sc_sink'][1], sc1)
    g['sc_east_x'] = sc1 - CD; g['sc_east'] = (KS + CD, 25.80)
    g['sc_dw'] = (KS + CD + 21 / 12, KS + CD + 45 / 12); g['sc_draw'] = (g['sc_dw'][1], g['sc_east'][1])
    g['open'] = OPEN_FOR                                                    # FOR's opening kept, 3'-0" pocket door
    g['coffee'] = (NICHE[1], NICHE[1] + 36 / 12); g['wine'] = (NICHE[3] - 24.25 / 12, NICHE[3])
    return g

# ------------------------------------------------------------------ plan
def dashdot(cv, a, b, fill=(170, 120, 100), width=1):
    (xa, ya), (xb, yb) = a, b; L = math.hypot(xb - xa, yb - ya); t = 0; pat = [(18, True), (6, False), (4, True), (6, False)]; i = 0
    while t < L:
        seg, on = pat[i % 4]; t1 = min(L, t + seg)
        if on: cv.d.line([(xa + (xb - xa) * t / L, ya + (yb - ya) * t / L), (xa + (xb - xa) * t1 / L, ya + (yb - ya) * t1 / L)], fill=fill, width=width)
        t = t1; i += 1

def d_table(p, g):
    """Casual table: D-end stone slab at 30 in. on a fluted drum."""
    tx0, ty0, tx1, ty1 = g['tbl']; cx, cy = g['tbl_c']
    pts = [P(tx0, ty0 + 0.02), P(tx0, cy)] + [P(cx + 2.0 * math.cos(math.radians(a)), cy + 2.0 * math.sin(math.radians(a))) for a in range(180, -1, -6)] + [P(tx1, ty0 + 0.02)]
    p.cv.shadow(pts, off=(7, 9), blur=9, strength=0.32)
    b = [int(round(v)) for v in PB(tx0, ty0, tx1, ty1)]
    mask = Image.new('L', (b[2] - b[0], b[3] - b[1]), 0); ImageDraw.Draw(mask).polygon([(x - b[0], y - b[1]) for x, y in pts], fill=255)
    p.cv.im.paste(tex_stone(b[2] - b[0], b[3] - b[1], seed=7), (b[0], b[1]), mask); p.cv.d = ImageDraw.Draw(p.cv.im)
    p.cv.d.line(pts + [pts[0]], fill=(140, 130, 118), width=2)
    dx, dy, dr = g['drum']; c = P(dx, dy); r = dr * C.R
    C.dashed(p.cv, [(c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))) for a in range(0, 361, 12)], dash=5, gap=4, fill=(120, 108, 92))

def plan(g, show_dims=True):
    p = Plan(); tf = KW + TD; ce = KW + CD
    p.tall(KW, g['broom'][0], g['broom_x'], g['broom'][1], 'BROOM', seed=12, sz=18)
    p.tall(KW, g['pantry'][0], tf, g['pantry'][1], 'PANTRY', seed=9, sz=18)
    p.tall(KW, g['ovens'][0], tf, g['ovens'][1], 'OVENS', seed=3, sz=19)
    p.counter(KW, g['baseS'][0], ce, g['baseS'][1], seed=2); p.counter(KW, g['baseN'][0], ce, g['baseN'][1], seed=4)
    p.range36(KW + 0.05, g['range'][0])
    dashed_rect(p.cv, (KW, g['alcove'][0], ce, g['alcove'][1]), fill=(120, 90, 60))                   # stone lintel above, on the counter line
    p.tall(KW, g['fridge'][0], tf, g['fridge'][1], 'FRIDGE', seed=5, sz=19); p.tall(KW, g['freezer'][0], tf, g['freezer'][1], 'FRZR', seed=8, sz=18)
    p.swing(tf, g['fridge'][1], LEAF, 0, 90); p.swing(tf, g['freezer'][1], 17.75 / 12, 0, 90)          # both hinged north
    x0, y0, x1, y1 = g['isl']; p.counter(x0, y0, x1, y1, seed=6)
    p.sink(x0 + 0.25, g['rcl'] - 1.375, x0 + 1.75, g['rcl'] + 1.375, 'E')
    dashed_rect(p.cv, (x0, g['dw'][0], x0 + 2.0, g['dw'][1])); p.note(x0 + 1.0, sum(g['dw']) / 2, 'DW', 12)
    dashed_rect(p.cv, (x0, g['trash'][0], x0 + 2.0, g['trash'][1])); p.note(x0 + 1.0, sum(g['trash']) / 2, 'T', 12)
    for cx, cy, f in g['seats']: p.chair(cx, cy, f)
    d_table(p, g)
    dn = dining_ew(p, g['dining_cy'], g['dining_cx'], g['dining_len'])
    # range axis: range, sink, island and pendant on one line
    p.late.append(('axis', (P(KW + RANGE_D + 0.1, g['rcl']), P(KE - 0.2, g['rcl']))))
    # scullery
    sc0, scy0, sc1, scy1 = SCUL; ex = g['sc_east_x']
    p.counter(sc0, KS, sc1, KS + CD, seed=21)
    p.sink(g['sc_sink'][0] + 0.12, 18.82, g['sc_sink'][1] - 0.12, 20.30, 'S')
    dashed_rect(p.cv, (g['sc_trash'][0], KS + 0.06, g['sc_trash'][1], KS + CD - 0.06)); p.note(sum(g['sc_trash']) / 2, 19.6, 'T', 12)
    p.counter(ex, KS + CD, sc1, g['sc_east'][1], seed=22)
    dashed_rect(p.cv, (ex + 0.06, g['sc_dw'][0], sc1 - 0.06, g['sc_dw'][1])); p.note((ex + sc1) / 2, sum(g['sc_dw']) / 2, 'DW', 12)
    p.tall(sc0, scy1, sc1, 30.30, 'PANTRY', seed=25, sz=19)
    p.late_dash((KE + 0.17, g['open'][1] + 0.05), (KE + 0.17, g['open'][1] + 3.0))                  # pocket
    # niche
    p.counter(NICHE[0] + 0.05, g['coffee'][0], NICHE[2], g['coffee'][1], seed=28)
    b = PB(NICHE[0] + 0.05, g['wine'][0], NICHE[2], g['wine'][1]); p.cv.rect(b, fill=(44, 46, 50), outline=(20, 20, 20))
    p.cv.rect(PB(NICHE[0] + 0.05, g['coffee'][1], NICHE[2], g['wine'][0]), fill=K.OAK_D)
    p.label(25.3, 21.9, 'KITCHEN', 20); p.label(24.2, 47.8, 'DINING', 20); p.label(39.6, 25.2, 'SCULLERY', 18)
    p.note(37.0, sum(g['coffee']) / 2, 'COFFEE', 12, LBL); p.note(37.0, sum(g['wine']) / 2, 'WINE', 12, (255, 255, 255))
    p.note(21.95, sum(g['baseN']) / 2, 'HEARTH', 11, LBL)
    p.marker(25.6, g['rcl'] + 2.4, 'A', 'W'); p.marker(25.6, g['rcl'] - 2.6, 'B', 'E'); p.marker(32.4, 21.2, 'C', 'S')
    p.marker(33.9, 26.6, 'D', 'E'); p.marker(39.6, 23.4, 'E', 'S'); p.marker(34.3, 30.0, 'F', 'W')
    if show_dims:
        p.dimline((tf, g['rcl'] + 1.0), (x0, g['rcl'] + 1.0), ftin(round((x0 - tf) * 12)), (0, -15))
        p.dimline((x1, y0 + 1.6), (KE, y0 + 1.6), ftin(round((KE - x1) * 12)), (0, -15))
        p.dimline((x0 + 1.0, KS), (x0 + 1.0, y0), ftin(round((y0 - KS) * 12 * 2) / 2), (24, 0))
        cb = g['seats'][1][1] + 0.8; db = g['dining_cy'] - 1.75 - 0.62 - 0.8
        p.dimline((x0 + 2.0, cb), (x0 + 2.0, db), ftin(round((db - cb) * 12)), (24, 0))
        nb = g['dining_cy'] + 1.75 + 0.62 + 0.8
        p.dimline((x0 + 2.0, nb), (x0 + 2.0, CONSOLE), ftin(round((CONSOLE - nb) * 12)), (24, 0))
    im = p.render()
    cv = Canvas(im.size[0], im.size[1]); cv.im = im; cv.d = ImageDraw.Draw(im)
    for kind, v in p.late:
        if kind == 'axis': dashdot(cv, v[0], v[1], width=2)
    return cv.im, dn

# ------------------------------------------------------------------ elevation helpers
def panels(e, a, b, n, top=DATUM, seed=81):
    e.oak(a, 0, b, top, seed=seed)
    for i in range(1, n): e.reveal_v(a + i * (b - a) / n, 0, top)
    e.reveal_v(a, 0, top); e.reveal_v(b, 0, top)

def band(e, a, b, top=DATUM, seed=82):
    e.stone(a, top, b, 72, seed=seed); e.cv.line([(e.X(a), e.Y(top)), (e.X(b), e.Y(top))], fill=(150, 140, 128), width=1)

def bookmatch(e, a, b, y0, y1, seed=43):
    """Two mirrored slabs about the centre line."""
    m = (a + b) / 2
    left = tex_stone(max(2, int((m - a) * e.k)), max(2, int((y1 - y0) * e.k)), seed=seed)
    e.cv.paste(left, e.box(a, y0, m, y1)); e.cv.paste(left.transpose(Image.FLIP_LEFT_RIGHT), e.box(m, y0, b, y1))
    e.cv.line([(e.X(m), e.Y(y1)), (e.X(m), e.Y(y0))], fill=(214, 207, 196), width=1)

def lintel(e, a, b, bottom=DATUM, seed=43):
    """Full-width stone lintel (the hood), face on the counter line; reveal shadows where it meets the towers."""
    e.cv.shadow([(e.X(a), e.Y(bottom)), (e.X(b), e.Y(bottom)), (e.X(b), e.Y(bottom - 2)), (e.X(a), e.Y(bottom - 2))], off=(0, 12), blur=12, strength=0.5)
    bookmatch(e, a, b, bottom, 132, seed)
    e.fill(a, bottom, b, bottom + 0.75, (150, 140, 126))
    for x0, x1 in ((a, a + 1.0), (b - 1.0, b)): e.fill(x0, bottom, x1, 132, (176, 168, 156))          # reveal to the tower faces
    e.cv.glow(e.box(a + 4, bottom - 9, b - 4, bottom - 0.5), blur=10, strength=0.42)

def oven_tower(e, a, b, seed=93):
    """Wall oven 18 to 47, speed oven 48 to 66: the speed oven head on the 66 in. datum."""
    e.oak(a, 4, b, 132, seed=seed); e.toe(a, b)
    e.doors(a, b, 4, 18, 1, seed=seed + 1); e.oven(a + 1.5, b - 1.5, 18, 47); e.oven(a + 1.5, b - 1.5, 48, DATUM)
    e.doors(a, b, DATUM, 84, 1, seed=seed + 2); e.doors(a, b, 84, 132, 1, seed=seed + 3)
    e.label((a + b) / 2, 30.5, 'OVEN', ls(e, 11), (230, 230, 230)); e.label((a + b) / 2, 57, 'SPEED', ls(e, 11), (230, 230, 230))

def drum_leg(e, cx, r, top=28.0, seed=44):
    """Fluted stone drum under the casual table."""
    e.stone(cx - r, 0, cx + r, top, seed=seed)
    n = 7
    for i in range(n + 1):
        t = -1 + 2 * i / n; x = cx + r * math.sin(t * math.pi / 2)
        e.cv.line([(e.X(x), e.Y(0)), (e.X(x), e.Y(top))], fill=(186, 176, 160), width=1)
    e.fill(cx - r, 0, cx - r + 0.4, top, (200, 192, 178)); e.fill(cx + r - 0.8, 0, cx + r, top, (176, 166, 150))

def reeded(e, a, b, y0, y1, pitch=0.75, seed=30):
    """Reeded oak face: fine vertical flutes."""
    e.oak(a, y0, b, y1, seed=seed, outline=False)
    x = a
    while x < b:
        e.cv.line([(e.X(x), e.Y(y0)), (e.X(x), e.Y(y1))], fill=shade(K.OAK, 0.72), width=1); x += pitch

def wash(cv, box, k=0.55, col=(250, 249, 246)):
    x0, y0, x1, y1 = [int(v) for v in box]
    if x1 <= x0 or y1 <= y0: return
    reg = cv.im.crop((x0, y0, x1, y1)); cv.im.paste(Image.blend(reg, Image.new('RGB', reg.size, col), k), (x0, y0)); cv.d = ImageDraw.Draw(cv.im)

def wine_column(e, a, b, y0=4.0, y1=84.0):
    e.fill(a, 0, b, 4, (70, 62, 54)); e.fill(a, y0, b, y1, (52, 50, 48), outline=(30, 30, 30))
    e.fill(a + 1.5, y0 + 1.5, b - 1.5, y1 - 1.5, (34, 30, 30))
    yy = y0 + 4
    while yy < y1 - 6:
        e.fill(a + 2, yy, b - 2, yy + 0.6, (120, 96, 70))
        for xx in range(int(a + 3), int(b - 3), 3): e.fill(xx, yy + 0.6, xx + 2.2, yy + 3.2, (92, 30, 36))
        yy += 7.5
    e.cv.glow(e.box(a + 2, y0 + 4, b - 2, y1 - 4), color=(255, 226, 180), blur=6, strength=0.25)
    e.fill(a + 1.0, y0 + 30, a + 2.0, y0 + 62, (150, 150, 152))                                       # pull on the north edge: hinged on the coffee side

def espresso(e, cx, base=36.0):
    e.stainless_box(cx - 7, base, cx + 7, base + 16); e.fill(cx - 5, base + 3, cx + 5, base + 4.5, (40, 40, 42))
    e.fill(cx - 2, base + 4.5, cx + 2, base + 7, (230, 228, 224))

# ------------------------------------------------------------------ A: west wall (the hearth)
def elev_west(cv, ox, oy, k, g, uppers_alt=False):
    L = (JAMB - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    draw_west(e, g, L, uppers_alt)
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    west_labels(e, g, uppers_alt)
    return e

def _wx(g):
    xi = lambda y: (y - KS) * 12
    return dict(r1=xi(g['broom'][1]), p0=xi(g['pantry'][0]), p1=xi(g['pantry'][1]), o1=xi(g['ovens'][1]), a0=xi(g['alcove'][0]), a1=xi(g['alcove'][1]),
                rs=xi(g['range'][0]), re=xi(g['range'][1]), f0=xi(g['fridge'][0]), f1=xi(g['fridge'][1]), z1=xi(g['freezer'][1]), nb=xi(g['nblock'][1]))

def west_labels(e, g, uppers_alt=False):
    w = _wx(g); r1, p0, p1, a0, a1, f0, f1, z1, nb = w['r1'], w['p0'], w['p1'], w['a0'], w['a1'], w['f0'], w['f1'], w['z1'], w['nb']; rc = (w['rs'] + w['re']) / 2
    s = ls(e)
    if not uppers_alt:
        e.label(rc, 104, 'STONE LINTEL, BOOK-MATCHED, HOOD LINER CONCEALED', s, (110, 100, 90)); e.label(rc, 51, 'STONE BACK WALL', s, (120, 110, 100))
    else:
        e.label(rc, 112, 'STONE HOOD', s, (110, 100, 90)); e.label((a0 + rc - 21) / 2, 112, 'LACQUER', s, (120, 112, 100)); e.label((rc + 21 + a1) / 2, 112, 'LACQUER', s, (120, 112, 100))
    e.label(r1 / 2, 92, 'BROOM', s, LBL); e.label((p0 + p1) / 2, 92, 'PANTRY', s, LBL)
    e.label((f0 + f1) / 2, 92, 'FRIDGE', s + 1, LBL); e.label((f1 + z1) / 2, 92, 'FRZR', s, LBL)
    e.dim([0, r1, a0, w['rs'], w['re'], a1, nb])

def draw_west(e, g, L, uppers_alt=False):
    xi = lambda y: (y - KS) * 12
    r1 = xi(g['broom'][1]); p0, p1 = xi(g['pantry'][0]), xi(g['pantry'][1]); o1 = xi(g['ovens'][1]); a0, a1 = xi(g['alcove'][0]), xi(g['alcove'][1])
    rs, re_ = xi(g['range'][0]), xi(g['range'][1]); f0, f1 = xi(g['fridge'][0]), xi(g['fridge'][1]); z1 = xi(g['freezer'][1]); nb = xi(g['nblock'][1]); rc = (rs + re_) / 2
    # broom closet, set back 8-1/2 in. from the tower faces
    tall_doors(e, 0, r1, seed=88); pull_v(e, r1 - 3.0, 14, 82)
    e.cv.shadow([(e.X(r1 - 0.5), e.Y(132)), (e.X(r1), e.Y(132)), (e.X(r1), e.Y(0)), (e.X(r1 - 0.5), e.Y(0))], off=(-8, 0), blur=7, strength=0.35)
    bookmatch(e, a0, a1, 36, DATUM, seed=41)
    if uppers_alt:
        h0, h1 = rc - 21, rc + 21
        e.stone(a0, 36, a1, 54, seed=41)
        for u0, u1 in ((a0, h0), (h1, a1)):
            e.cv.shadow([(e.X(u0), e.Y(54)), (e.X(u1), e.Y(54)), (e.X(u1), e.Y(52.5)), (e.X(u0), e.Y(52.5))], off=(0, 6), blur=6, strength=0.3)
            e.doors(u0, u1, 54, 84, 1, color=LACQ); e.doors(u0, u1, 84, 132, 1, color=LACQ); e.fill(u0, 54, u1, 54.6, shade(LACQ, 0.86))
            e.cv.glow(e.box(u0 + 2, 45, u1 - 2, 53.5), blur=9, strength=0.38)
        C.hood(e, rc, w=42, bottom=DATUM)
    else:
        lintel(e, a0, a1)
    e.drawers(a0, rs, n=3, seed=5); e.counter(a0, rs); e.range36(rs); e.drawers(re_, a1, n=3, seed=6); e.counter(re_, a1)
    e.oak(r1, 0, p0, 132, seed=60); e.oak(o1, 0, a0, 132, seed=61)
    tall_doors(e, p0, p1, seed=90); pull_v(e, p1 - 3.0, 14, 82)
    oven_tower(e, p1, o1)
    tall_doors(e, f0, f1, seed=11); pull_v(e, f0 + 2.0, 14, 82)               # fridge hinged north: pull on the south edge
    tall_doors(e, f1, z1, seed=14); pull_v(e, f1 + 2.0, 14, 82)
    e.oak(a1, 0, f0, 132, seed=62); e.oak(z1, 0, nb, 132, seed=63)
    for x in (r1, a0, a1, nb): e.cv.line([(e.X(x), e.Y(0)), (e.X(x), e.Y(132))], fill=shade(K.OAK, 0.5), width=1)
    if L > nb + 1:                                                             # dining window wall beyond the north tower
        e.fill(nb, 0, L, 132, (238, 236, 232))
        if L > nb + 12: e.window(nb + 2.2, L, 6, 108)

# ------------------------------------------------------------------ F: the view from the east aisle and the foyer: island in front of the hearth
def elev_hero(cv, ox, oy, k, g):
    YN = g['seats'][1][1] + 1.0; L = (YN - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xi = lambda y: (y - KS) * 12
    draw_west(e, g, L)
    wash(cv, e.box(0, 0, L, 132), k=0.16)
    x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']; i0, i1 = xi(y0), xi(y1); t1 = xi(ty1)
    e.chair_front(xi(g['seats'][0][1]))                                             # west seat, beyond the table
    drum_leg(e, xi(g['drum'][1]), g['drum'][2] * 12)
    cv.shadow([(e.X(i1), e.Y(28)), (e.X(t1), e.Y(28)), (e.X(t1), e.Y(27)), (e.X(i1), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    e.stone(i1, 28, t1, 30, seed=71); e.fill(i1, 27.6, t1, 28, (150, 140, 128))
    e.chair_side(xi(g['seats'][1][1]), 'L')                                         # north seat, side on
    # island: stone ends and top, reeded oak face, bronze plinth with a light line under it
    cv.shadow([(e.X(i0), e.Y(36)), (e.X(i1), e.Y(36)), (e.X(i1), e.Y(0)), (e.X(i0), e.Y(0))], off=(0, 8), blur=10, strength=0.25)
    e.stone(i0, 0, i0 + 2, 36, seed=72); e.stone(i1 - 2, 0, i1, 36, seed=73)
    e.fill(i0 + 2, 0, i1 - 2, 4, K.BRONZE); cv.glow(e.box(i0 + 4, 0.2, i1 - 4, 1.4), blur=5, strength=0.5)
    reeded(e, i0 + 2, i1 - 2, 4, 33)
    n = 4; w_ = (i1 - i0 - 4) / n
    for j in range(1, n): e.reveal_v(i0 + 2 + j * w_, 4, 33)
    e.stone(i0, 33, i1, 36, seed=77); e.fill(i0, 33, i1, 33.3, (196, 188, 176))
    cx = xi(g['rcl']); cv.line([(e.X(cx), e.Y(36)), (e.X(cx), e.Y(50)), (e.X(cx - 6), e.Y(50)), (e.X(cx - 6), e.Y(46))], fill=(70, 70, 72), width=3)
    e.chair_back(xi(g['seats'][2][1]))                                              # east seat, nearest
    drum(e, (i1 + t1) / 2, bottom=62)
    e.ceiling_floor(); e.cut(0, 'L')
    e.dim([0, i0, i1, t1])
    return e

# ------------------------------------------------------------------ B: island and table, looking east (east wall beyond, washed)
def elev_island(cv, ox, oy, k, g):
    YN = g['seats'][1][1] + 1.0; L = (YN - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall((250, 249, 246))
    xn = lambda y: (YN - y) * 12
    east_wall(e, g, YN, beyond=True)
    wash(cv, e.box(0, 0, L, 132))
    x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    e.chair_front(xn(g['seats'][2][1]))                                             # east seat, beyond the table
    t0, t1 = xn(ty1), xn(ty0)
    drum_leg(e, xn(g['drum'][1]), g['drum'][2] * 12)
    cv.shadow([(e.X(t0), e.Y(28)), (e.X(t1), e.Y(28)), (e.X(t1), e.Y(27)), (e.X(t0), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    e.stone(t0, 28, t1, 30, seed=71); e.fill(t0, 27.6, t1, 28, (150, 140, 128))
    e.chair_side(xn(g['seats'][1][1]), 'R')                                         # north seat, side on
    i0, i1 = xn(y1), xn(y0)
    e.stone(i0, 0, i0 + 2, 36, seed=72); e.stone(i1 - 2, 0, i1, 36, seed=73); e.fill(i0 + 2, 0, i1 - 2, 4, K.BRONZE); cv.glow(e.box(i0 + 4, 0.2, i1 - 4, 1.4), blur=5, strength=0.5)
    q0, q1 = xn(g['pull'][1]), xn(g['pull'][0]); w0, w1 = xn(g['dw'][1]), xn(g['dw'][0]); s0, s1 = xn(g['sinkbase'][1]), xn(g['sinkbase'][0])
    r0, r1 = xn(g['trash'][1]), xn(g['trash'][0]); d0, d1 = xn(g['drawS'][1]), xn(g['drawS'][0])
    e.drawers(q0, q1, top=34, n=3, seed=79); e.doors(w0, w1, 4, 33.5, 1, seed=78); e.doors(s0, s1, 4, 33.5, 2, seed=75); e.doors(r0, r1, 4, 33.5, 1, seed=76); e.drawers(d0, d1, top=34, n=3, seed=74)
    e.gola(w0, d0, 34); e.stone(i0, 33, i1, 36, seed=77); e.fill(i0, 33, i1, 33.3, (196, 188, 176))
    e.fill(i0 + 2, 0, i1 - 2, 4, K.BRONZE); cv.glow(e.box(i0 + 4, 0.2, i1 - 4, 1.4), blur=5, strength=0.5)
    cx = (s0 + s1) / 2; cv.line([(e.X(cx), e.Y(36)), (e.X(cx), e.Y(50)), (e.X(cx + 6), e.Y(50)), (e.X(cx + 6), e.Y(46))], fill=(70, 70, 72), width=3)
    e.chair_back(xn(g['seats'][0][1]))                                              # west seat, nearest
    drum(e, (t0 + t1) / 2, bottom=62)
    e.ceiling_floor(); e.cut(L, 'R')
    s = ls(e)
    for a, b, t in ((w0, w1, 'DW'), (s0, cx, 'SINK'), (r0, r1, 'TRASH')): e.label((a + b) / 2, 22, t, s, (60, 50, 40))
    e.label(cx + 3, 116, 'RANGE AXIS: SINK AND ISLAND CENTERED', s, (170, 120, 100), anchor='lm')
    e.label(xn(sum(g['open']) / 2), 62, 'SCULLERY', s - 1, (130, 124, 116)); e.label(xn(sum(g['open']) / 2), 57, 'OPENING', s - 1, (130, 124, 116))
    C.dashed(cv, [(e.X(cx), e.Y(132)), (e.X(cx), e.Y(110))], dash=8, gap=5, fill=(170, 120, 100), width=max(1, round(cv.pxs)))
    e.dim([t0, t1, q1, w1, s1, r1, d1, i1, L])
    return e

# ------------------------------------------------------------------ C: south wall, looking south from the walkway (cut at y 23.3)
def elev_south(cv, ox, oy, k, g):
    L = (KE - KW) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xr = lambda x: (KE - x) * 12
    w1 = xr(WIN_S[0]); wm = xr(MULL)
    # oak wainscot set out from the window mullion: 3 panels to the east wall, the same module west of it
    mod = wm / 3; xs = [0, mod, 2 * mod, wm]; x = wm
    while x + mod < L: x += mod; xs.append(x)
    xs.append(L)
    e.oak(0, 0, L, DATUM, seed=81)
    for x in xs[1:-1]: e.reveal_v(x, 0, DATUM)
    band(e, 0, L); e.window(0, w1, 72, 96, (wm,))
    tl = xr(KW + TD)
    cut_block(e, tl, L, 0, 132)                                                        # oven tower, in section
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    s = ls(e)
    e.label(wm / 2, 84, 'EXISTING WINDOW, SILL 6\'-0"', s, (90, 96, 100)); e.label(mod * 1.5, 36, 'OAK', s, LBL); e.label(mod * 1.5, 31, 'WAINSCOT', s, LBL)
    e.label((xs[0] + xs[1]) / 2, 69, 'STONE BAND', s - 1, (120, 110, 100))
    e.label((tl + L) / 2, 66, 'TOWER', s, (240, 240, 240)); e.label((tl + L) / 2, 60, 'IN SECTION', s - 1, (240, 240, 240))
    e.dim([0, wm, tl, L])
    return e

# ------------------------------------------------------------------ D: east wall, looking east (niche and scullery door)
def east_wall(e, g, YN, beyond=False):
    xn = lambda y: (YN - y) * 12
    n0, n1 = xn(NICHE[3]), xn(NICHE[1]); w0, w1 = xn(g['wine'][1]), xn(g['wine'][0]); c0, c1 = xn(g['coffee'][1]), xn(g['coffee'][0])
    o0, o1 = xn(g['open'][1]), xn(g['open'][0]); jb = xn(JAMB); sw = xn(KS)
    # oak wainscot and stone band wrap from the south wall; 1 panel south of the opening, 3 between the opening and the niche
    for a, b, n in ((o1, sw, 1), (n1, o0, 3), (max(0, jb), n0, 1)):
        if b - a > 1: panels(e, a, b, n); band(e, a, b)
    # niche: oak-framed, stone-lined coffee bay, wine column
    e.oak(n0, 0, n1, 132, seed=101)
    e.cv.shadow([(e.X(n0), e.Y(132)), (e.X(n0 + 1.5), e.Y(132)), (e.X(n0 + 1.5), e.Y(0)), (e.X(n0), e.Y(0))], off=(4, 0), blur=6, strength=0.35)
    wine_column(e, w0, w1)
    e.doors(w0, w1, 84, 132, 1, seed=104); e.fill(w1, 4, c0, 132, shade(K.OAK, 0.8))
    e.drawers(c0, c1, n=2, seed=102); e.counter(c0, c1)
    e.stone(c0, 36, c1, 84, seed=95)
    for yy in (DATUM, 76):
        e.cv.shadow([(e.X(c0), e.Y(yy)), (e.X(c1), e.Y(yy)), (e.X(c1), e.Y(yy - 1)), (e.X(c0), e.Y(yy - 1))], off=(0, 5), blur=4, strength=0.3)
        e.stone(c0, yy, c1, yy + 1.5, seed=96 + int(yy)); e.fill(c0, yy, c1, yy + 0.35, (150, 140, 128)); e.cv.glow(e.box(c0 + 2, yy - 6, c1 - 2, yy - 0.5), blur=6, strength=0.35)
    espresso(e, (c0 + c1) / 2 + 4)
    e.doors(c0, c1, 84, 132, 2, seed=103)
    # scullery opening, open: the scullery beyond in light line (east run counter, DW, open shelves)
    e.cv.gradient_v(e.box(o0, 0, o1, 96), (214, 210, 204), (232, 229, 224))
    gl = (160, 154, 146)
    for yy in (36, 35, 4): e.cv.line([(e.X(o0), e.Y(yy)), (e.X(o1), e.Y(yy))], fill=gl, width=1)
    for yy in (52, 70): e.cv.line([(e.X(o0 + 1), e.Y(yy)), (e.X(o1 - 1), e.Y(yy))], fill=gl, width=2)
    for x in (o0, o1): e.fill(x - 0.5, 0, x + 0.5, 96, (150, 144, 136))
    e.fill(o0, 96, o1, 97, (150, 144, 136))
    if not beyond:
        s = ls(e)
        e.label((w0 + w1) / 2, 76, 'WINE', s, (240, 230, 220)); e.label((c0 + c1) / 2 - 2, 59, 'COFFEE, BAR', s - 1, (90, 80, 70))
        e.label((o0 + o1) / 2, 62, 'OPENING,', s - 1, (96, 90, 84)); e.label((o0 + o1) / 2, 58, 'SCULLERY BEYOND', s - 1, (96, 90, 84))
        cv = e.cv; pk0 = o0 - 37.5
        C.dashed(cv, [(e.X(pk0), e.Y(0)), (e.X(pk0), e.Y(96)), (e.X(o0), e.Y(96))], dash=10, gap=7, fill=(130, 124, 116), width=max(1, round(cv.pxs)))
        e.label((pk0 + o0) / 2, 84, 'OAK POCKET DOOR', s - 1, (130, 124, 116)); e.label((pk0 + o0) / 2, 80, 'IN THE WALL', s - 1, (130, 124, 116))
        pw_ = (o0 - n1) / 3; e.label(n1 + pw_ / 2, 40, 'OAK', s, LBL); e.label(n1 + pw_ / 2, 35, 'WAINSCOT', s, LBL)

def elev_east(cv, ox, oy, k, g):
    YN = JAMB; L = (YN - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    east_wall(e, g, YN)
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    xn = lambda y: (YN - y) * 12
    e.dim([0, xn(NICHE[3]), xn(g['wine'][0]), xn(NICHE[1]), xn(g['open'][1]), xn(g['open'][0]), L])
    return e

# ------------------------------------------------------------------ E: scullery south wall, looking south
def elev_scullery(cv, ox, oy, k, g):
    sc0, _, sc1, _ = SCUL; L = (sc1 - sc0) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xr = lambda x: (sc1 - x) * 12
    e.stone(0, 36, L, 72, seed=55); e.window(xr(SC_WIN[1]), xr(SC_WIN[0]), 72, 96)
    ce = xr(g['sc_east_x'])
    e.oak(0, 0, ce, 34.75, seed=56); e.counter(0, ce)                                   # east run end, in front
    b0, b1 = xr(g['sc_blind'][1]), xr(g['sc_blind'][0]); s0, s1 = xr(g['sc_sink'][1]), xr(g['sc_sink'][0])
    t0, t1 = xr(g['sc_trash'][1]), xr(g['sc_trash'][0]); y0, y1 = xr(g['sc_tray'][1]), xr(g['sc_tray'][0])
    e.toe(ce, L); e.fill(ce, 4, b1, 34.75, K.OAK); e.reveal_v(ce, 4, 34.75)
    e.doors(ce + 1, b1, 4, 33.5, 1, seed=60)                                               # blind corner, pull-out behind
    e.doors(s0, s1, 4, 33.5, 2, seed=58); e.doors(t0, t1, 4, 33.5, 1, seed=57); e.drawers(y0, y1, n=3, seed=59)
    e.gola(b1, t1, 34.75); e.counter(ce, L)
    sx = (s0 + s1) / 2; cv.line([(e.X(sx), e.Y(36)), (e.X(sx), e.Y(52)), (e.X(sx + 6), e.Y(52)), (e.X(sx + 6), e.Y(48))], fill=(70, 70, 72), width=3)
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    s = ls(e)
    for a, b, t in ((t0, t1, 'TRASH'), (s0, sx, 'SINK'), (ce, b1, 'CORNER')): e.label((a + b) / 2, 22, t, s, (60, 50, 40))
    e.label(ce / 2, 22, 'EAST RUN', s - 1, (60, 50, 40))
    e.dim([0, ce, b1, s1, t1, L])
    return e

def elev_img(fn, L, g, k=3.4, **kw):
    cv = Canvas(int((L + 40) * k), int((132 + 34) * k), (255, 255, 255)); cv.pxs = k / 3.4
    fn(cv, 20 * k, (132 + 10) * k, k, g, **kw); return cv.im

def island_len(g): return (g['seats'][1][1] + 1.0 - KS) * 12

# ------------------------------------------------------------------ numbers, from the geometry
def metrics(g):
    tf = KW + TD; x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    inch = lambda ft: round(ft * 12)
    rg = (KW + RANGE_D, g['rcl']); sk = (x0, g['rcl']); fr = (tf, sum(g['fridge']) / 2)
    d = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    legs_raw = (d(rg, sk), d(sk, fr), d(fr, rg))
    seat_back = g['seats'][1][1] + 0.8; din_s = g['dining_cy'] - 1.75 - 0.62 - 0.8; din_n = g['dining_cy'] + 1.75 + 0.62 + 0.8
    dx0 = g['dining_cx'] - g['dining_len'] / 2; dx1 = g['dining_cx'] + g['dining_len'] / 2
    sb = g['sc_sink'][1] - 0.12; dwy = g['sc_dw'][0]
    m = dict(legs=tuple(round(v, 2) for v in legs_raw), tri=round(sum(legs_raw), 1), aisle=inch(x0 - tf), aisle_counter=inch(x0 - (KW + CD)),
             east_aisle=inch(KE - x1), south_pass=round((y0 - KS) * 12 * 2) / 2, island=(inch(x1 - x0), inch(y1 - y0)), table=(inch(tx1 - tx0), inch(ty1 - ty0)),
             island_off_range=round(abs((y0 + y1) / 2 - g['rcl']) * 12, 2), island_past_hearth=round((g['alcove'][0] - y0) * 12, 1),
             seats_to_dining=inch(din_s - seat_back), table_to_dining_chairs=inch(din_s - ty1), dining_table_to_seats=inch((g['dining_cy'] - 1.75) - seat_back),
             dining_to_console=inch(CONSOLE - din_n), dining_west=inch(dx0 - KW), dining_east=inch(KE - dx1),
             dining_shift_win=round((g['dining_cy'] - sum(C.WIN_W) / 2) * 12), dining_vs_foyer=round((g['dining_cy'] - sum(C.FOYER) / 2) * 12),
             block_in=(g['sblock'][1] - g['sblock'][0]) * 12, alcove=inch(g['alcove'][1] - g['alcove'][0]), base=inch(g['baseS'][1] - g['baseS'][0]),
             broom=inch(g['broom'][1] - g['broom'][0]), broom_d=inch(g['broom_x'] - KW), sink_on_range=round(abs(sum(g['sinkbase']) / 2 - g['rcl']) * 12, 2),
             lintel_reveal=round((TD - CD) * 12, 2), lintel_clear=DATUM - 36, lintel_sf=round((g['alcove'][1] - g['alcove'][0]) * ((132 - DATUM) / 12 + CD), 1),
             sc_sink_off=round((sum(g['sc_sink']) / 2 - SC_WIN_C) * 12, 2), sc_clear=(inch(g['sc_east_x'] - SCUL[0]), inch(SCUL[3] - (KS + CD))),
             sc_dw_corner=inch(dwy - (KS + CD)), sc_dw_to_bowl=inch(math.hypot(g['sc_east_x'] - sb, dwy - 20.30)),
             pantry_w=inch(SCUL[2] - SCUL[0]), pantry_bay_clear=inch(SCUL[3] - g['sc_east'][1]), niche=(inch(NICHE[3] - NICHE[1]), inch(NICHE[2] - NICHE[0])),
             wine=inch(g['wine'][1] - g['wine'][0]), coffee=inch(g['coffee'][1] - g['coffee'][0]), seat_e_to_wall=inch(KE - (g['seats'][2][0] + 0.8)), seat_w_to_tower=inch(g['seats'][0][0] - 0.8 - tf), seat_arc=round(math.radians(55) * (24 + 9.6)),
             fridge_open_to_table=inch(x0 - (tf + LEAF)), tray=inch(g['sc_tray'][1] - g['sc_tray'][0]), sc_east_draw=inch(g['sc_draw'][1] - g['sc_draw'][0]),
             island_sf=round((x1 - x0) * (y1 - y0), 1), freezer_to_counter=inch(g['freezer'][0] - g['baseN'][1]))
    return m

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    g = geom(); pim, dn = plan(g); pim.save(os.path.join(OUT, 'rev_plan.png'))
    LW, LS = (JAMB - KS) * 12, (KE - KW) * 12
    elev_img(elev_west, LW, g, 5.0).save(os.path.join(OUT, 'rev_a.png'))
    elev_img(elev_west, LW, g, 3.4, uppers_alt=True).save(os.path.join(OUT, 'rev_a_alt.png'))
    elev_img(elev_island, island_len(g), g, 4.0).save(os.path.join(OUT, 'rev_b.png'))
    elev_img(elev_south, LS, g, 4.0).save(os.path.join(OUT, 'rev_c.png'))
    elev_img(elev_east, LW, g, 4.0).save(os.path.join(OUT, 'rev_d.png'))
    elev_img(elev_scullery, (SCUL[2] - SCUL[0]) * 12, g, 4.0).save(os.path.join(OUT, 'rev_e.png'))
    elev_img(elev_hero, island_len(g), g, 6.0).save(os.path.join(OUT, 'rev_f.png'))
    m = metrics(g)
    for kk, v in m.items(): print(kk, v)
    for kk in ('broom', 'sblock', 'alcove', 'range', 'nblock', 'isl', 'tbl', 'rcl', 'sc_dw', 'sc_trash'): print(kk, g[kk])
