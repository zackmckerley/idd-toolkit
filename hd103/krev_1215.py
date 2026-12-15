"""HD103 kitchen revision 12.15.26 (Scheme 2 developed): symmetric hearth wall, island with the casual table at its north end,
scullery as an L with a full-width pantry, wine column and coffee bar in the niche.

Owner 12.14.26 on Scheme 2: chairs at the north end of the island?; no cabinets on the south wall (keep the oak panels and window);
the utility wall needs symmetry; improve the scullery; wine fridge with a coffee/bar next to it in the niche;
"the kitchen needs to look architecturally significant. this is a key selling point"; keep it simple.
Kept 12.14 picks: 36 in. induction range, 30 + 18 columns together, stone-clad hood, sink centered on the range,
casual table at 30 in. in the counter stone, separate dining for 8, oak below and on the tall wall.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import krender as K
from krender import Canvas, Elev, tex_oak, tex_stone, tex_steel, shade, ftin
import kconcepts_1215 as C
from kconcepts_1215 import (KW, KS, KE, JAMB, WIN_S, MULL, RANGE_D, LEAF, CONSOLE, NICHE, OPEN_FOR, Plan, P, PB, dashed_rect,
                            dining_ew, drum, tall_doors, oven_tower, pull_v, cut_block, LACQ)

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hd103_k3'
TD = RANGE_D                                    # tall faces and the lintel face on the range handle line (28-1/2 in.)
CD = 25.75 / 12                                 # counter depth
SCUL = (36.27, KS, 44.95, 28.30)                # scullery clear; pantry band 28.30 to 30.30
SC_WIN = (36.30, 43.40)                         # scullery south window (scaled off FOR)
SC_WIN_C = sum(SC_WIN) / 2

def geom(dining_cy=43.4):
    g = {}
    y = KS + 21 / 12                            # 21 in. oak-paneled return in the SW corner keeps the talls off the south window
    g['ret'] = (KS, y)
    g['pantry'] = (y + 0.75 / 12, y + 18.75 / 12); g['ovens'] = (g['pantry'][1], g['pantry'][1] + 30 / 12)
    g['sblock'] = (y, g['ovens'][1] + 0.75 / 12); y = g['sblock'][1]
    g['alcove'] = (y, y + 90 / 12)
    g['baseS'] = (y, y + 27 / 12); g['range'] = (g['baseS'][1], g['baseS'][1] + 3.0); g['baseN'] = (g['range'][1], g['alcove'][1])
    g['rcl'] = sum(g['range']) / 2
    y = g['alcove'][1]
    g['fridge'] = (y + 0.75 / 12, y + 30.75 / 12); g['freezer'] = (g['fridge'][1], g['fridge'][1] + 18 / 12)
    g['nblock'] = (y, g['freezer'][1] + 0.75 / 12)
    # island: 48 in. from the tall faces and the lintel; sink centered on the range (owner 12.14.26)
    x0 = KW + TD + 4.0; g['x0'], g['x1'] = x0, x0 + 4.0
    s0 = g['rcl'] - 1.5
    g['sinkbase'] = (s0, s0 + 3.0); g['trash'] = (s0 - 1.5, s0); g['drawS'] = (s0 - 4.0, s0 - 1.5)
    g['dw'] = (g['sinkbase'][1], g['sinkbase'][1] + 2.0)
    g['isl'] = (x0, g['drawS'][0] - 2 / 12, x0 + 4.0, g['dw'][1] + 2 / 12)
    # casual table: same width as the island, steps down to 30 in. off its north end; two seats facing south, a third at the east end
    g['tbl'] = (x0, g['isl'][3], x0 + 4.0, g['isl'][3] + 3.0)
    g['seats'] = [(x0 + 1.0, g['tbl'][3] + 0.75, 'S'), (x0 + 3.0, g['tbl'][3] + 0.75, 'S')]
    g['seat3'] = (x0 + 4.0 + 0.75, (g['tbl'][1] + g['tbl'][3]) / 2, 'W')
    g['dining_cy'] = dining_cy; g['dining_len'] = 9.0; g['dining_cx'] = KW + 34 / 12 + 4.5
    # scullery: L counter, sink centered on its window, trash, corner; DW and drawers on the east run; full-width pantry
    sc0, scy0, sc1, scy1 = SCUL
    g['sc_sink'] = (SC_WIN_C - 1.5, SC_WIN_C + 1.5); g['sc_trash'] = (g['sc_sink'][1], g['sc_sink'][1] + 15 / 12)
    g['sc_east_x'] = sc1 - CD
    g['sc_dw'] = (KS + CD + 3 / 12, KS + CD + 27 / 12); g['sc_east'] = (KS + CD, 25.80)
    g['sc_draw'] = (g['sc_dw'][1], g['sc_east'][1])
    g['open'] = OPEN_FOR                                                    # FOR's opening kept, 3'-0" pocket door
    # niche: coffee bar south, wine column north
    g['coffee'] = (NICHE[1], NICHE[1] + 36 / 12); g['wine'] = (NICHE[3] - 24.25 / 12, NICHE[3])
    return g

# ------------------------------------------------------------------ plan
def plan(g, show_dims=True):
    p = Plan(); tf = KW + TD; ce = KW + CD
    # SW corner: oak panel return (drawn as a thin oak strip on the wall)
    p.cv.paste(tex_oak(int(0.07 * C.R) + 2, int((g['ret'][1] - g['ret'][0]) * C.R), True, 3), PB(KW, KS, KW + 0.07, g['ret'][1]))
    p.tall(KW, g['pantry'][0], tf, g['pantry'][1], 'PANTRY', seed=9, sz=13)
    p.tall(KW, g['ovens'][0], tf, g['ovens'][1], 'OVENS', seed=3, sz=16)
    p.counter(KW, g['baseS'][0], ce, g['baseS'][1], seed=2); p.counter(KW, g['baseN'][0], ce, g['baseN'][1], seed=4)
    p.range36(KW + 0.05, g['range'][0])
    dashed_rect(p.cv, (KW, g['alcove'][0], tf, g['alcove'][1]), fill=(120, 90, 60))                  # stone lintel hood above
    p.tall(KW, g['fridge'][0], tf, g['fridge'][1], 'FRIDGE', seed=5, sz=16); p.tall(KW, g['freezer'][0], tf, g['freezer'][1], 'FRZR', seed=8, sz=13)
    p.swing(tf, g['fridge'][1], LEAF, 0, 90); p.swing(tf, g['freezer'][1], 17.75 / 12, 0, 90)          # both hinged north
    x0, y0, x1, y1 = g['isl']; p.counter(x0, y0, x1, y1, seed=6)
    p.sink(x0 + 0.25, g['rcl'] - 1.375, x0 + 1.75, g['rcl'] + 1.375, 'E')
    dashed_rect(p.cv, (x0, g['dw'][0], x0 + 2.0, g['dw'][1])); p.note(x0 + 1.0, sum(g['dw']) / 2, 'DW', 11)
    dashed_rect(p.cv, (x0, g['trash'][0], x0 + 2.0, g['trash'][1])); p.note(x0 + 1.0, sum(g['trash']) / 2, 'T', 11)
    tx0, ty0, tx1, ty1 = g['tbl']; p.table(tx0, ty0 + 0.02, tx1, ty1, seed=7)
    for cx, cy, f in g['seats']: p.chair(cx, cy, f)
    sx, sy, _ = g['seat3']; dashed_rect(p.cv, (sx - 0.8, sy - 0.8, sx + 0.8, sy + 0.8), fill=(140, 120, 96))
    dn = dining_ew(p, g['dining_cy'], g['dining_cx'], g['dining_len'])
    # scullery
    sc0, scy0, sc1, scy1 = SCUL; ex = g['sc_east_x']
    p.counter(sc0, KS, sc1, KS + CD, seed=21)
    p.sink(g['sc_sink'][0] + 0.12, 18.82, g['sc_sink'][1] - 0.12, 20.30, 'S')
    dashed_rect(p.cv, (g['sc_trash'][0], KS + 0.06, g['sc_trash'][1], KS + CD - 0.06)); p.note(sum(g['sc_trash']) / 2, 19.6, 'T', 11)
    p.counter(ex, KS + CD, sc1, g['sc_east'][1], seed=22)
    dashed_rect(p.cv, (ex + 0.06, g['sc_dw'][0], sc1 - 0.06, g['sc_dw'][1])); p.note((ex + sc1) / 2, sum(g['sc_dw']) / 2, 'DW', 11)
    p.tall(sc0, scy1, sc1, 30.30, 'PANTRY', seed=25, sz=17)
    p.late_dash((KE + 0.17, g['open'][1] + 0.05), (KE + 0.17, g['open'][1] + 3.0))                  # pocket
    # niche
    p.counter(NICHE[0] + 0.05, g['coffee'][0], NICHE[2], g['coffee'][1], seed=28)
    b = PB(NICHE[0] + 0.05, g['wine'][0], NICHE[2], g['wine'][1]); p.cv.rect(b, fill=(44, 46, 50), outline=(20, 20, 20))
    p.cv.rect(PB(NICHE[0] + 0.05, g['coffee'][1], NICHE[2], g['wine'][0]), fill=K.OAK_D)
    p.label(33.55, 29.2, 'KITCHEN', 19); p.label(24.2, 47.6, 'DINING', 19); p.label(39.6, 24.6, 'SCULLERY', 17)
    p.note(37.0, sum(g['coffee']) / 2, 'COFFEE', 10, (70, 60, 50)); p.note(37.0, sum(g['wine']) / 2, 'WINE', 10, (255, 255, 255))
    p.note(21.95, sum(g['baseN']) / 2, 'HEARTH', 9, (70, 60, 50))
    p.marker(25.6, g['rcl'] + 2.2, 'A', 'W'); p.marker(32.2, 21.0, 'B', 'S'); p.marker(25.6, sum(g['sinkbase']) / 2 - 3.0, 'C', 'E')
    p.marker(33.9, 27.6, 'D', 'E'); p.marker(39.6, 22.8, 'E', 'S')
    if show_dims:
        p.dimline((tf, g['rcl'] + 0.55), (x0, g['rcl'] + 0.55), ftin(round((x0 - tf) * 12)), (0, -15))
        p.dimline((x1, y0 + 2.3), (KE, y0 + 2.3), ftin(round((KE - x1) * 12)), (0, -15))
        p.dimline((x0 + 1.0, KS), (x0 + 1.0, y0), ftin(round((y0 - KS) * 12)), (22, 0))
        cb = g['seats'][0][1] + 0.8; db = g['dining_cy'] - 1.75 - 0.62 - 0.8
        p.dimline((x0 + 2.0, cb), (x0 + 2.0, db), ftin(round((db - cb) * 12)), (24, 0))
        nb = g['dining_cy'] + 1.75 + 0.62 + 0.8
        p.dimline((x0 + 2.0, nb), (x0 + 2.0, CONSOLE), ftin(round((CONSOLE - nb) * 12)), (24, 0))
    return p.render(), dn

# ------------------------------------------------------------------ elevation helpers
def panel_wall(e, a, b, top=66.0, module=30.0, seed=81):
    """Oak wall panels from the floor to `top`, vertical reveals on a module, stone band to 72 above."""
    e.oak(a, 0, b, top, seed=seed)
    n = max(1, round((b - a) / module))
    for i in range(1, n): e.reveal_v(a + i * (b - a) / n, 0, top)
    e.stone(a, top, b, 72, seed=seed + 1); e.cv.line([(e.X(a), e.Y(top)), (e.X(b), e.Y(top))], fill=(150, 140, 128), width=1)

def lintel(e, a, b, bottom=66.0, seed=43, seam=True):
    """Full-width stone lintel: the hood. Shadow under it, LED line, book-match seam on the centre."""
    e.cv.shadow([(e.X(a), e.Y(bottom)), (e.X(b), e.Y(bottom)), (e.X(b), e.Y(bottom - 2)), (e.X(a), e.Y(bottom - 2))], off=(0, 12), blur=12, strength=0.5)
    e.stone(a, bottom, b, 132, seed=seed)
    if seam:
        m = (a + b) / 2; tw = (b - a) / 2
        left = tex_stone(int(tw * e.k), int((132 - bottom) * e.k), seed=seed)
        e.cv.paste(left, e.box(a, bottom, m, 132)); e.cv.paste(left.transpose(Image.FLIP_LEFT_RIGHT), e.box(m, bottom, b, 132))
        e.cv.line([(e.X(m), e.Y(132)), (e.X(m), e.Y(bottom))], fill=(214, 207, 196), width=1)
    e.fill(a, bottom, b, bottom + 0.75, (150, 140, 126))
    e.cv.glow(e.box(a + 4, bottom - 9, b - 4, bottom - 0.5), blur=10, strength=0.42)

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
    e.fill(a + 1.0, y0 + 30, a + 2.0, y0 + 62, (150, 150, 152))

def espresso(e, cx, base=36.0):
    e.stainless_box(cx - 7, base, cx + 7, base + 16); e.fill(cx - 5, base + 3, cx + 5, base + 4.5, (40, 40, 42))
    e.fill(cx - 2, base + 4.5, cx + 2, base + 7, (230, 228, 224))

# ------------------------------------------------------------------ A: west wall (the hearth)
def elev_west(cv, ox, oy, k, g, uppers_alt=False):
    L = (JAMB - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xi = lambda y: (y - KS) * 12
    r1 = xi(g['ret'][1]); p0, p1 = xi(g['pantry'][0]), xi(g['pantry'][1]); o1 = xi(g['ovens'][1]); a0, a1 = xi(g['alcove'][0]), xi(g['alcove'][1])
    rs, re_ = xi(g['range'][0]), xi(g['range'][1]); f0, f1 = xi(g['fridge'][0]), xi(g['fridge'][1]); z1 = xi(g['freezer'][1]); nb = xi(g['nblock'][1]); rc = (rs + re_) / 2
    panel_wall(e, 0, r1, module=r1)
    # alcove: stone back wall, bases, range; lintel or hood with uppers
    e.stone(a0, 36, a1, 66, seed=41)
    if uppers_alt:
        h0, h1 = rc - 21, rc + 21
        e.stone(a0, 36, a1, 54, seed=41)
        for u0, u1 in ((a0, h0), (h1, a1)):
            e.cv.shadow([(e.X(u0), e.Y(54)), (e.X(u1), e.Y(54)), (e.X(u1), e.Y(52.5)), (e.X(u0), e.Y(52.5))], off=(0, 6), blur=6, strength=0.3)
            e.doors(u0, u1, 54, 96, 1, color=LACQ); e.doors(u0, u1, 96, 132, 1, color=LACQ); e.fill(u0, 54, u1, 54.6, shade(LACQ, 0.86))
            e.cv.glow(e.box(u0 + 2, 45, u1 - 2, 53.5), blur=9, strength=0.38)
        C.hood(e, rc, w=42, bottom=66)
    else:
        lintel(e, a0, a1)
    e.drawers(a0, rs, n=3, seed=5); e.counter(a0, rs); e.range36(rs); e.drawers(re_, a1, n=3, seed=6); e.counter(re_, a1)
    # towers
    e.oak(r1, 0, p0, 132, seed=60); e.oak(o1, 0, a0, 132, seed=61)
    tall_doors(e, p0, p1, seed=90); pull_v(e, p1 - 3.0)
    oven_tower(e, p1, o1, seed=93)
    tall_doors(e, f0, f1, seed=11); pull_v(e, f0 + 2.0)                       # fridge hinged north: pull on the south edge
    tall_doors(e, f1, z1, seed=14); pull_v(e, f1 + 2.0)
    e.oak(a1, 0, f0, 132, seed=62); e.oak(z1, 0, nb, 132, seed=63)
    for x in (r1, a0, a1, nb): e.cv.line([(e.X(x), e.Y(0)), (e.X(x), e.Y(132))], fill=shade(K.OAK, 0.5), width=1)
    e.fill(nb, 0, L, 132, (238, 236, 232))
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    if not uppers_alt:
        e.label(rc, 104, 'STONE LINTEL, HOOD LINER CONCEALED', 11, (110, 100, 90)); e.label(rc, 52, 'STONE BACK WALL', 10, (120, 110, 100))
    else:
        e.label(rc, 112, 'STONE HOOD', 11, (110, 100, 90)); e.label((a0 + rc - 21) / 2, 112, 'LACQUER', 9, (120, 112, 100)); e.label((rc + 21 + a1) / 2, 112, 'LACQUER', 9, (120, 112, 100))
    e.label((p0 + p1) / 2, 76, 'PANTRY', 9, (90, 70, 50)); e.label((f0 + f1) / 2, 60, 'FRIDGE', 12, (90, 70, 50)); e.label((f1 + z1) / 2, 60, 'FRZR', 10, (90, 70, 50))
    e.dim([0, r1, a0, rs, re_, a1, nb])
    return e

# ------------------------------------------------------------------ B: south wall, looking south from the island's north end
def elev_south(cv, ox, oy, k, g):
    L = (KE - KW) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xr = lambda x: (KE - x) * 12
    w1 = xr(WIN_S[0]); wm = xr(MULL)
    panel_wall(e, 0, L, module=L / 6, seed=81)
    e.window(0, w1, 72, 96, (wm,))
    # west wall in section at the cut: base and counter, the alcove, the lintel; the oven tower's side beyond
    tl = xr(KW + TD); cl = xr(KW + CD)
    e.oak(tl, 0, L, 132, seed=64)                                                     # oven tower's north side, beyond
    cut_block(e, cl, L, 0, 36); cut_block(e, tl, L, 66, 132)
    # island seen end-on: stone waterfall end
    i0, i1 = xr(g['x1']), xr(g['x0'])
    cv.shadow([(e.X(i0), e.Y(36)), (e.X(i1), e.Y(36)), (e.X(i1), e.Y(0)), (e.X(i0), e.Y(0))], off=(6, 0), blur=8, strength=0.3)
    e.stone(i0, 0, i1, 36, seed=72); e.cv.line([(e.X(i0), e.Y(34)), (e.X(i1), e.Y(34))], fill=(200, 192, 180), width=1)
    cx = (i0 + i1) / 2
    cv.line([(e.X(cx), e.Y(132)), (e.X(cx), e.Y(70))], fill=(90, 80, 70), width=1); e.fill(cx - 2, 66, cx + 2, 70, K.BRONZE)
    e.cv.glow(e.box(cx - 10, 58, cx + 10, 65.5), blur=10, strength=0.3)
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    e.label(w1 / 2, 84, 'EXISTING STRIP WINDOW, SILL 6\'-0"', 10, (90, 96, 100)); e.label(L / 12, 40, 'OAK PANELS', 10, (90, 70, 50))
    e.label(cx, 18, 'ISLAND END', 10, (110, 100, 90)); e.label((tl + L) / 2, 51, 'HEARTH', 9, (70, 56, 40))
    e.dim([0, i0, i1, tl, L])
    return e

# ------------------------------------------------------------------ C: island and table, looking east (east wall beyond, washed)
def elev_island(cv, ox, oy, k, g):
    YN = JAMB; L = (YN - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall((250, 249, 246))
    xn = lambda y: (YN - y) * 12
    # beyond: the east wall with the niche and the scullery opening
    east_wall(e, g, YN, beyond=True)
    wash(cv, e.box(0, 0, L, 132))
    x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    sx, sy, _ = g['seat3']; e.chair_front(xn(sy))                                   # occasional east seat, beyond the table
    t0, t1 = xn(ty1), xn(ty0)
    cv.shadow([(e.X(t0), e.Y(28)), (e.X(t1), e.Y(28)), (e.X(t1), e.Y(27)), (e.X(t0), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    e.fill(t0 + 1.5, 0, t0 + 3.5, 28, K.BRONZE); e.stone(t0, 28, t1, 30, seed=71); e.fill(t0, 27.6, t1, 28, (150, 140, 128))
    e.chair_side(xn(g['seats'][0][1]) - 1, 'R')
    i0, i1 = xn(y1), xn(y0)
    e.stone(i0, 0, i0 + 2, 36, seed=72); e.stone(i1 - 2, 0, i1, 36, seed=73); e.toe(i0 + 2, i1 - 2)
    w0, w1 = xn(g['dw'][1]), xn(g['dw'][0]); s0, s1 = xn(g['sinkbase'][1]), xn(g['sinkbase'][0]); r0, r1 = xn(g['trash'][1]), xn(g['trash'][0]); d0, d1 = xn(g['drawS'][1]), xn(g['drawS'][0])
    e.doors(w0, w1, 4, 33.5, 1, seed=78); e.doors(s0, s1, 4, 33.5, 2, seed=75); e.doors(r0, r1, 4, 33.5, 1, seed=76); e.drawers(d0, d1, top=34, n=3, seed=74)
    e.gola(i0 + 2, d0, 34); e.stone(i0, 34, i1, 36, seed=77)
    cx = (s0 + s1) / 2; cv.line([(e.X(cx), e.Y(36)), (e.X(cx), e.Y(50)), (e.X(cx + 6), e.Y(50)), (e.X(cx + 6), e.Y(46))], fill=(70, 70, 72), width=3)
    e.pendant_linear(i0 + 12, i1 - 12, 68, 132); drum(e, (t0 + t1) / 2, bottom=62)
    e.ceiling_floor(); e.cut(L, 'R')
    for a, b, t in ((w0, w1, 'DW'), (s0, cx, 'SINK'), (r0, r1, 'TRASH')): e.label((a + b) / 2, 22, t, 10, (60, 50, 40))
    e.dim([0, t0, i0, i0 + 2, w1, s1, r1, d1, i1, L])
    return e

# ------------------------------------------------------------------ D: east wall, looking east (niche and scullery door)
def east_wall(e, g, YN, beyond=False):
    xn = lambda y: (YN - y) * 12
    n0, n1 = xn(NICHE[3]), xn(NICHE[1]); w0, w1 = xn(g['wine'][1]), xn(g['wine'][0]); c0, c1 = xn(g['coffee'][1]), xn(g['coffee'][0])
    o0, o1 = xn(g['open'][1]), xn(g['open'][0])
    # niche: oak-lined recess to the ceiling
    e.oak(n0, 0, n1, 132, seed=101)
    e.cv.shadow([(e.X(n0), e.Y(132)), (e.X(n0 + 1.5), e.Y(132)), (e.X(n0 + 1.5), e.Y(0)), (e.X(n0), e.Y(0))], off=(4, 0), blur=6, strength=0.35)
    wine_column(e, w0, w1)
    e.doors(w0, w1, 84, 132, 1, seed=104); e.fill(w1, 4, c0, 132, shade(K.OAK, 0.8))
    e.drawers(c0, c1, n=2, seed=102); e.counter(c0, c1)
    e.stone(c0, 36, c1, 84, seed=95)
    for yy in (54, 68):
        e.cv.shadow([(e.X(c0), e.Y(yy)), (e.X(c1), e.Y(yy)), (e.X(c1), e.Y(yy - 1)), (e.X(c0), e.Y(yy - 1))], off=(0, 5), blur=4, strength=0.3)
        e.stone(c0, yy, c1, yy + 1.5, seed=96 + yy); e.fill(c0, yy, c1, yy + 0.35, (150, 140, 128)); e.cv.glow(e.box(c0 + 2, yy - 6, c1 - 2, yy - 0.5), blur=6, strength=0.35)
    espresso(e, (c0 + c1) / 2 + 4)
    e.doors(c0, c1, 84, 132, 2, seed=103)
    # scullery opening with the pocket door open into the wall
    e.fill(o0, 0, o1, 96, (214, 210, 204))
    e.fill(o0, 34.75, o1, 36, (200, 196, 190)); e.fill(o0 + 6, 54, o1 - 6, 55, (190, 186, 180)); e.fill(o0 + 6, 70, o1 - 6, 71, (190, 186, 180))
    for x in (o0, o1): e.fill(x - 0.5, 0, x + 0.5, 96, (150, 144, 136))
    e.fill(o0, 96, o1, 97, (150, 144, 136))
    if not beyond:
        e.label((w0 + w1) / 2, 100, 'WINE', 10, (90, 70, 50)); e.label((c0 + c1) / 2, 78, 'COFFEE AND BAR', 9, (90, 80, 70))
        e.label((o0 + o1) / 2, 48, 'SCULLERY', 10, (110, 104, 96)); e.label((o0 + o1) / 2, 104, 'POCKET DOOR', 9, (110, 104, 96))
        cv = e.cv; pk0 = o0 - 37.5
        C.dashed(cv, [(e.X(pk0), e.Y(0)), (e.X(pk0), e.Y(96)), (e.X(o0), e.Y(96))], dash=10, gap=7, fill=(130, 124, 116), width=max(1, round(cv.pxs)))
        e.label((pk0 + o0) / 2, 60, 'DOOR IN POCKET', 9, (130, 124, 116))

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
    e.oak(0, 0, ce, 34.75, seed=56); e.counter(0, ce)                                   # east run end panel, in front
    t0, t1 = xr(g['sc_trash'][1]), xr(g['sc_trash'][0]); s0, s1 = xr(g['sc_sink'][1]), xr(g['sc_sink'][0])
    e.toe(ce, L); e.fill(ce, 4, t0, 34.75, K.OAK); e.reveal_v(ce, 4, 34.75)
    e.doors(t0, t1, 4, 33.5, 1, seed=57); e.doors(s0, s1, 4, 33.5, 2, seed=58); e.drawers(s1, L, n=3, seed=59)
    e.gola(t0, s1, 34.75); e.counter(ce, L)
    sx = (s0 + s1) / 2; cv.line([(e.X(sx), e.Y(36)), (e.X(sx), e.Y(52)), (e.X(sx + 6), e.Y(52)), (e.X(sx + 6), e.Y(48))], fill=(70, 70, 72), width=3)
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    for a, b, t in ((t0, t1, 'TRASH'), (s0, sx, 'SINK')): e.label((a + b) / 2, 22, t, 10, (60, 50, 40))
    e.label(ce / 2, 22, 'EAST RUN', 9, (60, 50, 40))
    e.dim([0, ce, t0, t1, s1, L])
    return e

def elev_img(fn, L, g, k=3.4, **kw):
    cv = Canvas(int((L + 40) * k), int((132 + 34) * k), (255, 255, 255)); cv.pxs = k / 3.4
    fn(cv, 20 * k, (132 + 10) * k, k, g, **kw); return cv.im

# ------------------------------------------------------------------ numbers, from the geometry
def metrics(g):
    tf = KW + TD; x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    inch = lambda ft: round(ft * 12)
    rg = (KW + RANGE_D, g['rcl']); sk = (x0, g['rcl']); fr = (tf, sum(g['fridge']) / 2)
    d = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    legs = tuple(round(v, 1) for v in (d(rg, sk), d(sk, fr), d(fr, rg)))
    seat_back = g['seats'][0][1] + 0.8; din_s = g['dining_cy'] - 1.75 - 0.62 - 0.8; din_n = g['dining_cy'] + 1.75 + 0.62 + 0.8
    dx0 = g['dining_cx'] - g['dining_len'] / 2; dx1 = g['dining_cx'] + g['dining_len'] / 2
    m = dict(legs=legs, tri=round(sum(legs), 1), aisle=inch(x0 - tf), aisle_counter=inch(x0 - (KW + CD)), east_aisle=inch(KE - x1),
             south_pass=inch(y0 - KS), island=(inch(x1 - x0), inch(y1 - y0)), table=(inch(tx1 - tx0), inch(ty1 - ty0)),
             seats_to_dining=inch(din_s - seat_back), dining_to_console=inch(CONSOLE - din_n), dining_west=inch(dx0 - KW), dining_east=inch(KE - dx1),
             dining_shift_win=round((g['dining_cy'] - sum(C.WIN_W) / 2) * 12), table_to_niche=inch(KE - x1),
             block=inch(g['sblock'][1] - g['sblock'][0]), nblock=inch(g['nblock'][1] - g['nblock'][0]), alcove=inch(g['alcove'][1] - g['alcove'][0]),
             base=inch(g['baseS'][1] - g['baseS'][0]), ret=inch(g['ret'][1] - g['ret'][0]),
             sink_on_range=round(abs(sum(g['sinkbase']) / 2 - g['rcl']) * 12, 2),
             win_clear=round((C.WIN_S[0] - KW) * 12, 1), tall_depth=round(TD * 12, 2),
             sc_sink_off=round((sum(g['sc_sink']) / 2 - SC_WIN_C) * 12, 2), sc_clear=(inch(g['sc_east_x'] - SCUL[0]), inch(SCUL[3] - (KS + CD))),
             sc_dw_to_sink=inch(g['sc_east_x'] - g['sc_sink'][1]), pantry_w=inch(SCUL[2] - SCUL[0]),
             pantry_bay_clear=inch(SCUL[3] - g['sc_east'][1]), niche=(inch(NICHE[3] - NICHE[1]), inch(NICHE[2] - NICHE[0])),
             wine=inch(g['wine'][1] - g['wine'][0]), coffee=inch(g['coffee'][1] - g['coffee'][0]),
             fridge_landing=inch(g['baseN'][1] - g['baseN'][0]), oven_landing=inch(g['baseS'][1] - g['baseS'][0]),
             seat3_to_niche=inch(KE - (g['seat3'][0] + 0.8)), block_in=(g['sblock'][1] - g['sblock'][0]) * 12)
    return m

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    g = geom(); pim, dn = plan(g); pim.save(os.path.join(OUT, 'rev_plan.png'))
    LW, LS = (JAMB - KS) * 12, (KE - KW) * 12
    elev_img(elev_west, LW, g, 5.0).save(os.path.join(OUT, 'rev_a.png'))
    elev_img(elev_west, LW, g, 3.4, uppers_alt=True).save(os.path.join(OUT, 'rev_a_alt.png'))
    elev_img(elev_south, LS, g, 4.0).save(os.path.join(OUT, 'rev_b.png'))
    elev_img(elev_island, LW, g, 4.0).save(os.path.join(OUT, 'rev_c.png'))
    elev_img(elev_east, LW, g, 4.0).save(os.path.join(OUT, 'rev_d.png'))
    elev_img(elev_scullery, (SCUL[2] - SCUL[0]) * 12, g, 4.0).save(os.path.join(OUT, 'rev_e.png'))
    m = metrics(g)
    for kk, v in m.items(): print(kk, v)
    for kk in ('ret', 'sblock', 'alcove', 'range', 'nblock', 'isl', 'tbl', 'rcl'): print(kk, g[kk])
