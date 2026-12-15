"""HD103 kitchen and scullery drawing set (owner 12.15.26: "keep it to the layout, finishes, and then the elevations w/ dimensions").
Layout plan with the finish schedule, then every wall of the kitchen and the scullery, one or two to a sheet, each with a horizontal
and a vertical dimension string. No notes pages. Geometry and elevations come from krev_1215; sheet frame from krev_boards_1215."""
import os, sys
from PIL import Image
import krender as K
from krender import Canvas
import kconcepts_1215 as C
import krev_1215 as R
import krev_boards_1215 as B
from kboards_1214 import paste

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hd103_k3'
PDF = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUT, '261215.HD103.KitchenDrawings.pdf')
REV = sys.argv[3] if len(sys.argv) > 3 else '13'
WB, HB, INK, SOFT = B.WB, B.HB, B.INK, B.SOFT
B.TOTAL = 8
B.FOOT = f'VILLA SHENANDOAH  |  2191 SW 23RD ST  |  HD103  |  KITCHEN AND SCULLERY DRAWINGS, REV {REV}  |  12.15.26  |  CONCEPT STUDY FOR OWNER REVIEW, NOT FOR CONSTRUCTION  |  BASE PLAN: FOR ARCHITECTURE 12.11.26, DIMENSIONS SCALED, GOOD TO ABOUT 2 IN.'
ML, MR, MT, MB = 36, 14, 8, 36

def _dim(s, xs, y_px_below=26, sz=12):
    """Elev.dim for the drawing set: a label that does not fit its segment drops below the line and is never left out."""
    f = s.cv.pxs; yb = s.Y(0) + y_px_below * f; fnt = K.font(round(sz * f), False, False)
    s.cv.line([(s.X(xs[0]), yb), (s.X(xs[-1]), yb)], fill=(90, 90, 90), width=1)
    for x in xs: s.cv.line([(s.X(x), yb - 5 * f), (s.X(x), yb + 5 * f)], fill=(90, 90, 90), width=1)
    for a, b in zip(xs, xs[1:]):
        if b - a < 0.2: continue
        t = K.ftin(b - a); fits = s.cv.d.textlength(t, font=fnt) < s.X(b) - s.X(a) - 6 * f
        s.cv.text(((s.X(a) + s.X(b)) / 2, yb - 3 * f if fits else yb + 7 * f), t, sz if fits else sz - 2, (70, 70, 70), anchor='mb' if fits else 'ma')
K.Elev.dim = _dim                  # inches of margin around an elevation: vertical dims on the left, scale bar below

def el(fn, L, g, k, ys, extra=None, **kw):
    cv = Canvas(int((L + ML + MR) * k), int((132 + MT + MB) * k), (255, 255, 255)); cv.pxs = k / 3.4
    e = fn(cv, ML * k, (132 + MT) * k, k, g, **kw); R.vdim(e, ys)
    if extra: extra(e)
    return cv.im

def sheet(title, sub, n, items, gap=70):
    """items: (caption, image, k). Elevations sit side by side, centered on the sheet, each with its caption and a scale bar."""
    cv = B.page(title, sub, n)
    tw = sum(im.size[0] for _, im, _ in items) + gap * (len(items) - 1); assert tw <= WB - 180, ('sheet too wide', title, tw)
    mh = max(im.size[1] for _, im, _ in items); top, bot = 200, HB - 90; assert mh + 50 <= bot - top, ('sheet too tall', title, mh)
    x = (WB - tw) // 2; y = top + (bot - top - mh - 50) // 2
    for cap, im, k in items:
        cv.text((x + int(ML * k) - int(5 * k), y), cap, 28, INK, True); paste(cv, im, x, y + 50)
        ppf = 12 * k; B.scalebar(cv, x + im.size[0] - int(MR * k) - int(4 * ppf) - 60, y + 50 + int((132 + MT + 24) * k), ppf)
        x += im.size[0] + gap
    return cv

FIN = [('WD-1', 'WALNUT VENEER', 'Towers, hearth drawers, island, east recess', 'oak'),
       ('ST-1', 'HONED BEIGE LIMESTONE', 'Island, casual table, kitchen and scullery counters', 'stone'),
       ('PC-1', 'LIMESTONE-LOOK PORCELAIN', 'Hearth back wall, coffee recess, scullery splash', 'porc'),
       ('LQ-1', 'GREIGE MATTE LACQUER', 'Hood panels, scullery base fronts, scullery pantry', R.LACQ8),
       ('PL-1', 'LIMESTONE-TONE PLASTER', 'Kitchen south wall, scullery east wall', R.PLAS),
       ('PT-1', 'PAINT, SOFT WHITE', 'Drywall band, kitchen east wall, returns, ceilings', (246, 244, 240)),
       ('PT-2', 'PAINT MATCHED TO PL-1', 'Scullery north and west walls, scrubbable', R.SCP),
       ('MT-1', 'DARK BRONZE', 'Pulls, island plinth, linear pendants', K.BRONZE),
       ('MT-2', 'BLACK', 'Faucets, pot filler, chair and stool legs', (38, 38, 40)),
       ('GL-1', 'CLEAR GLASS, BRONZE FRAME', 'East recess display doors (lowers only), wine column', (206, 216, 218)),
       ('LT-1', 'COGNAC LEATHER, BLACK STEEL', 'Casual chairs and counter stools', R.LEATHER),
       ('FL-1', 'LIGHT OAK FLOOR', 'Kitchen, dining and scullery', 'floor')]

def swatch(kind, sz):
    if kind == 'oak': return R.tex_oak(sz, sz, True, 3)
    if kind == 'stone': return R.tex_stone(sz, sz, seed=5)
    if kind == 'porc': return R.tex_stone(sz, sz, seed=41)
    if kind == 'floor':
        R.set_wood('natural'); im = R.tex_oak(sz, sz, False, 7); R.set_wood('smoked'); return im
    return Image.new('RGB', (sz, sz), kind)

def p_layout(pim, g):
    cv = B.page('KITCHEN AND SCULLERY: LAYOUT AND FINISHES', 'PLAN  |  VIEW LETTERS A TO J POINT TO THE ELEVATIONS ON SHEETS 2 TO 8  |  FINISH SCHEDULE', 1)
    ph = HB - 190 - 100; pw = int(pim.size[0] * ph / pim.size[1])
    paste(cv, pim.resize((pw, ph), Image.LANCZOS), 90, 190); cv.rect((90, 190, 90 + pw, 190 + ph), outline=(200, 196, 190), width=2)
    ax, ay = 90 + pw - 60, 250
    cv.d.polygon([(ax, ay - 32), (ax - 13, ay + 6), (ax + 13, ay + 6)], fill=(60, 60, 60)); cv.text((ax, ay + 26), 'N', 22, (60, 60, 60), True, 'mm')
    ppf = C.R * pw / pim.size[0]; sx0 = 90 + pw - 8 * ppf - 110; sy0 = 300
    cv.rect((sx0 - 16, sy0 - 14, sx0 + 8 * ppf + 70, sy0 + 44), fill=(255, 255, 255)); B.scalebar(cv, sx0, sy0, ppf, feet=(0, 2, 4, 8))
    x = 90 + pw + 110; y = 196; sz = 124
    cv.text((x, y), 'FINISHES', 28, B.RUST, True); y += 58
    for code, name, where, kind in FIN:
        paste(cv, swatch(kind, sz), x, y); cv.rect((x, y, x + sz, y + sz), outline=(150, 142, 130), width=1)
        cv.text((x + sz + 34, y + 14), code, 22, B.RUST, True); cv.text((x + sz + 140, y + 14), name, 24, INK, True); cv.text((x + sz + 140, y + 58), where, 22, SOFT)
        y += sz + 34
    assert y < HB - 330, ('finish schedule overflows', y)
    y += 16; cv.text((x, y), 'ELEVATIONS', 28, B.RUST, True); y += 52
    for a, b in (('A', 'Kitchen west wall, the hearth (sheet 2)'), ('B', 'Island and table, cook\'s side (sheet 5)'), ('C', 'Kitchen south wall (sheet 3)'), ('D', 'Kitchen east wall (sheet 4)'),
                 ('E', 'Scullery south wall, sink (sheet 7)'), ('F', 'Island and table, stool side (sheet 6)'), ('G', 'Scullery north wall, pantry (sheet 7)'), ('H, J', 'Scullery east and west walls (sheet 8)')):
        col = 0 if a in ('A', 'B', 'C', 'D') else 1; row = ('A', 'B', 'C', 'D').index(a) if col == 0 else ('E', 'F', 'G', 'H, J').index(a)
        xx = x + col * 760; yy = y + row * 36
        cv.text((xx, yy), a, 22, INK, True); cv.text((xx + 70, yy), b, 22, SOFT)
    assert y + 4 * 36 < HB - 84
    return cv

def build():
    os.makedirs(OUT, exist_ok=True)
    g = R.geom(); R.set_wood('smoked')
    LW, LS, LI = (C.JAMB - C.KS) * 12, (C.KE - C.KW) * 12, R.island_len(g); LSC = (R.SCUL[2] - R.SCUL[0]) * 12; LSN = (R.SC_N - C.KS) * 12
    pim, _ = R.plan(g); pim = pim.crop((0, 0, pim.size[0], pim.size[1] - 30))
    kk, ks, kn = 10.2, 10.2, 8.2
    w = R._wx(g)
    def tower_dims(e):                                                          # second string: what is inside each tower
        e.dim([w['p0'], w['p1'], w['o1']], y_px_below=58); e.dim([w['f0'], w['f1'], w['z1'], w['b1']], y_px_below=58)
    a_im = el(R.elev_west, LW + 14, g, kk, [0, 36, 72, 84, 120, 132], extra=tower_dims)
    c_im = el(R.elev_south, LS, g, kk, [0, 72, 96, 132]); d_im = el(R.elev_east, LW, g, kk, [0, 36, 84, 96, 120, 132])
    b_im = el(R.elev_island, LI, g, kk, [0, 30, 36, 72, 132]); f_im = el(R.elev_hero, LI, g, kk, [0, 30, 36, 72, 120, 132])
    e_im = el(R.elev_scullery, LSC, g, ks, [0, 36, 72, 96, 132]); g_im = el(R.elev_sc_north, LSC, g, ks, [0, 84, 120, 132])
    h_im = el(R.elev_sc_east, LSN, g, kn, [0, 36, 72, 120, 132]); j_im = el(R.elev_sc_west, LSN, g, kn, [0, 36, 96, 132])
    pages = [p_layout(pim, g),
             sheet('KITCHEN WEST WALL: THE HEARTH', 'A  LOOKING WEST', 2, [('A   WEST WALL: OVEN TOWER, HEARTH, FRIDGE AND FREEZER TOWER, BROOM CLOSET', a_im, kk)]),
             sheet('KITCHEN SOUTH WALL', 'C  LOOKING SOUTH', 3, [('C   SOUTH WALL: PLASTER AND FOR\'S STRIP WINDOW', c_im, kk)]),
             sheet('KITCHEN EAST WALL', 'D  LOOKING EAST', 4, [('D   EAST WALL: WINE, COFFEE AND BAR, RECESSED CABINETS, SCULLERY OPENING', d_im, kk)]),
             sheet('ISLAND AND TABLE, COOK\'S SIDE', 'B  LOOKING EAST, EAST WALL BEYOND', 5, [('B   ISLAND AND TABLE, LOOKING EAST', b_im, kk)]),
             sheet('ISLAND AND TABLE, STOOL SIDE', 'F  LOOKING WEST, HEARTH WALL BEYOND', 6, [('F   ISLAND AND TABLE, LOOKING WEST', f_im, kk)]),
             sheet('SCULLERY: SOUTH AND NORTH WALLS', 'E  LOOKING SOUTH  |  G  LOOKING NORTH', 7, [('E   SOUTH WALL: SINK COUNTER AND WINDOW', e_im, ks), ('G   NORTH WALL: PANTRY', g_im, ks)]),
             sheet('SCULLERY: EAST AND WEST WALLS', 'H  LOOKING EAST  |  J  LOOKING WEST', 8, [('H   EAST WALL: PLASTER', h_im, kn), ('J   WEST WALL: OPENING TO THE KITCHEN', j_im, kn)])]
    ims = [c.im for c in pages]
    for i, im in enumerate(ims): im.save(os.path.join(OUT, f'set_{i + 1}.png'))
    ims[0].save(PDF, save_all=True, append_images=ims[1:], resolution=200.0,
                title=os.path.splitext(os.path.basename(PDF))[0], author='Zack McKerley', subject='Villa Shenandoah kitchen and scullery drawings')
    print(PDF)

if __name__ == '__main__':
    build()
