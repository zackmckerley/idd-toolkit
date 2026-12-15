"""HD103 kitchen and scullery drawings on the HELIOS DEVELOPMENT sheet (owner 12.15.26: layout, finishes, elevations with dimensions,
the lighting plan, and renderings at the end; "put them on the helios development drawings sheets").
    python3 hd103/build_kitchen_set.py OUTDIR OUT.pdf [RENDER.png:CAPTION ...]
Drawings are the krev_1215 rasters placed at true scale (2 px per pt): 12 px/in. is 1 in. to the foot, 9 is 3/4 in., 6 is 1/2 in."""
import sys, os
sys.path.insert(0, '/home/claude/flrwork'); sys.path.insert(0, '/home/claude/idd-toolkit'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pymupdf as fitz
from PIL import Image, ImageDraw
import idd_std, idd_sheet
from idd_sheet import Sheet, FR, TB_X, fix_soft_hyphen
import krender as K
from krender import Canvas
import kconcepts_1215 as C
import krev_1215 as R
import krev_boards_1215 as B
import kset_1215 as KS_                                   # brings the dimension string that never drops a label

OUT = sys.argv[1]; OUTPDF = sys.argv[2]; RENDERS = [a.split(':', 1) for a in sys.argv[3:]]; DATE = '12.15.26'      # "PATH:CAPTION"; a caption ending in " | NOTE" prints NOTE under the picture
idd_std.PROJECT.update({'name': 'VILLA SHENANDOAH', 'address1': '2191 SW 23RD STREET', 'address2': 'MIAMI, FL 33145', 'no': 'HD103', 'date': DATE})
idd_sheet.PRINT_DATE = DATE; REV = os.environ.get('KREV', '17'); HEARTH = os.environ.get('KHEARTH', 'E'); idd_sheet.REVS = [(REV, DATE, 'OWNER REVIEW SET')]      # rev 16: hearth wall option E (owner 12.15.26); KHEARTH=r15 KREV=15 rebuilds rev 15; idd_sheet.remap = lambda s: s
INK = (0, 0, 0); GREY = (0.35, 0.35, 0.35); RUST = (150 / 255, 60 / 255, 40 / 255); AMB = (196 / 255, 120 / 255, 30 / 255)
X0, X1, Y0, Y1 = FR.x0 + 18, TB_X - 18, FR.y0 + 24, FR.y1 - 18

class S(Sheet):
    def frame2(self, titles, no, scale):
        self.frame(None, scale, titles, no, legend_rule=False)
        for r in self.p.search_for('A-201 AND A-202, REV 1, 10.23.26'):
            self.p.add_redact_annot(r + (-1, -1, 1, 1), fill=(1, 1, 1)); self.p.apply_redactions(images=0, graphics=0)
            self.text(r.x0, r.y1 - 2.2, 'FIRST FLOOR PLAN, 12.11.26', 9, INK, raw=True)
        for r in self.p.search_for('COORDINATED WITH'):                # this set changes FOR's plan in places, so the field names the base, not a coordination (review 12.15.26)
            self.p.add_redact_annot(r + (-1, -1, 30, 1), fill=(1, 1, 1)); self.p.apply_redactions(images=0, graphics=0)
            self.text(r.x0, r.y1 - 1.6, 'BASE PLAN', 7.0, idd_sheet.MID, spacing=0.9, raw=True)
    def image(self, im, x, y, name, q=90):
        w, h = im.size[0] / 2, im.size[1] / 2; jp = os.path.join(OUT, name + '.jpg'); im.convert('RGB').save(jp, quality=q)
        self.p.insert_image(fitz.Rect(x, y, x + w, y + h), filename=jp); return w, h

def gscale(sh, x, y, ppf, marks=(0, 1, 2, 4), sub=4, back=False):
    """Graphic scale, drawn in vector: a two-row checkered bar, the first unit subdivided, foot marks under the ticks. The ratio itself is in the title block."""
    p = sh.p; h = 2.6; L = marks[-1] * ppf
    if back: p.draw_rect(fitz.Rect(x - 12, y - 8, x + L + 16, y + 2 * h + 18), color=None, fill=(1, 1, 1))
    segs = [(marks[0] + (marks[1] - marks[0]) * i / sub, marks[0] + (marks[1] - marks[0]) * (i + 1) / sub) for i in range(sub)] + list(zip(marks[1:], marks[2:]))
    for j, (a, b) in enumerate(segs):
        top = fitz.Rect(x + a * ppf, y, x + b * ppf, y + h); bot = fitz.Rect(x + a * ppf, y + h, x + b * ppf, y + 2 * h)
        p.draw_rect(top, color=INK, fill=INK if j % 2 == 0 else (1, 1, 1), width=0.35); p.draw_rect(bot, color=INK, fill=INK if j % 2 else (1, 1, 1), width=0.35)
    p.draw_rect(fitz.Rect(x, y, x + L, y + 2 * h), color=INK, width=0.6)
    for f in marks:
        p.draw_line(fitz.Point(x + f * ppf, y + 2 * h), fitz.Point(x + f * ppf, y + 2 * h + 3), color=INK, width=0.5)
        sh.text(x + f * ppf, y + 2 * h + 11.5, f"{f}'", 7.5, INK, align='c', raw=True)

def el(fn, L, g, k, ys, ml=28, mr=8, extra=None, **kw):
    """One elevation at k px per inch with its two dimension strings and a scale bar; returns the image."""
    MT, MB = 6, 30
    cv = Canvas(int((L + ml + mr) * k), int((132 + MT + MB) * k), (255, 255, 255)); cv.pxs = k / 3.4
    e = fn(cv, ml * k, (132 + MT) * k, k, g, **kw); R.vdim(e, ys)
    if extra: extra(e)
    return cv.im

def row(sh, items, gap=18):
    """Captioned drawings side by side, centered in the drawing area."""
    tw = sum(im.size[0] / 2 for _, im, _ in items) + gap * (len(items) - 1); mh = max(im.size[1] / 2 for _, im, _ in items)
    assert tw <= X1 - X0 + 1 and mh + 26 <= Y1 - Y0, ('does not fit', [c for c, _, _ in items], tw, mh)
    x = X0 + (X1 - X0 - tw) / 2; y = Y0 + (Y1 - Y0 - mh - 26) / 2
    for cap, im, ml in items:
        sh.text(x + ml / 2, y + 12, cap, 11.5, INK, bold=True, raw=True); w, h_ = sh.image(im, x, y + 26, cap.split()[0] + '_' + str(len(cap)))
        k2 = im.size[1] / 2 / 168.0; ppf = 12 * k2                                  # pt per inch of wall, from the image height (132 + 6 + 30 in.)
        gscale(sh, x + ml / 2 + 5 * k2, y + 26 + (132 + 6 + 26) * k2, ppf); x += w + gap

def plan_image(im, ppf_px):
    cv = Canvas(im.size[0], im.size[1]); cv.im = im; cv.d = ImageDraw.Draw(im); cv.pxs = 1.9
    ax, ay = im.size[0] - 70, 78
    cv.d.polygon([(ax, ay - 40), (ax - 16, ay + 8), (ax + 16, ay + 8)], fill=(60, 60, 60)); cv.text((ax, ay + 34), 'N', 14, (60, 60, 60), True, 'mm')
    return im

def sheet_layout(doc, pim):
    sh = S(doc); sh.frame2(['KITCHEN AND SCULLERY', 'LAYOUT AND FINISHES'], 'ID-240', '3/8" = 1\'-0"')
    k = 27.0 / C.R; im = pim.resize((int(pim.size[0] * k * 2), int(pim.size[1] * k * 2)), Image.LANCZOS); im = plan_image(im, 54.0)
    y = Y0 + 26; sh.text(X0, Y0 + 12, 'PLAN', 11.5, INK, bold=True, raw=True); w, h = sh.image(im, X0, y, 'plan'); sh.p.draw_rect(fitz.Rect(X0, y, X0 + w, y + h), color=GREY, width=0.5); gscale(sh, X0 + 2, y + h + 14, 27.0, (0, 2, 4, 8), 2)
    assert y + h <= Y1 + 1, ('plan too tall', y + h)
    x = X0 + w + 44; yy = Y0 + 12; sh.text(x, yy, 'FINISHES', 11.5, RUST, bold=True, raw=True); yy += 16; sz = 44
    for code, name, where, kind in KS_.FIN:
        sw = KS_.swatch(kind, 176); sh.image(sw.resize((sz * 2, sz * 2)), x, yy, 'sw_' + code); sh.p.draw_rect(fitz.Rect(x, yy, x + sz, yy + sz), color=GREY, width=0.5)
        sh.text(x + sz + 14, yy + 17, code, 9.5, RUST, bold=True, raw=True); sh.text(x + sz + 62, yy + 17, name, 10.5, INK, bold=True, raw=True); sh.text(x + sz + 62, yy + 33, where, 9.5, INK, raw=True)
        yy += sz + 14
    yy += 18; sh.text(x, yy, 'ELEVATIONS', 11.5, RUST, bold=True, raw=True); yy += 20
    for a, b in (('A', 'Kitchen west wall, the hearth: ID-241'), ('C', 'Kitchen south wall: ID-242'), ('D', 'Kitchen east wall: ID-243'), ('B, F', 'Island and table, both sides: ID-244'),
                 ('E, G', 'Scullery south and north walls: ID-245'), ('H, J', 'Scullery east and west walls: ID-246'), ('', 'Lighting plan: ID-247'), ('', 'Renderings: ID-248 and ID-249')):
        sh.text(x, yy, a, 9.5, INK, bold=True, raw=True); sh.text(x + 40, yy, b, 9.5, INK, raw=True); yy += 15
    assert yy < Y1, ('finish column overflows', yy)

def sheet_lighting(doc, lim, g):
    sh = S(doc); sh.frame2(['KITCHEN AND SCULLERY', 'LIGHTING PLAN'], 'ID-247', '3/8" = 1\'-0"')
    k = 27.0 / C.R; im = plan_image(lim.resize((int(lim.size[0] * k * 2), int(lim.size[1] * k * 2)), Image.LANCZOS), 54.0)
    y = Y0 + 26; sh.text(X0, Y0 + 12, 'LIGHTING PLAN', 11.5, INK, bold=True, raw=True); w, h = sh.image(im, X0, y, 'lighting'); sh.p.draw_rect(fitz.Rect(X0, y, X0 + w, y + h), color=GREY, width=0.5); gscale(sh, X0 + 2, y + h + 14, 27.0, (0, 2, 4, 8), 2)
    F_ = R.lights(g); nd = len(F_['D']); ft = round(sum(abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in F_['L'])); nk = sum(1 for d in F_['D'] if d[0] < C.KE); p = sh.p
    x = X0 + w + 44; yy = Y0 + 12; sh.text(x, yy, 'LEGEND', 11.5, RUST, bold=True, raw=True); yy += 28
    def line(t, sub=''):
        nonlocal yy
        sh.text(x + 46, yy + 3.5, t, 10.5, INK, bold=True, raw=True)
        if sub: sh.text(x + 46, yy + 18, sub, 9.5, INK, raw=True)
        yy += 42
    c = fitz.Point(x + 16, yy); p.draw_circle(c, 6, color=INK, width=0.9); p.draw_line(fitz.Point(c.x - 6, c.y), fitz.Point(c.x + 6, c.y), color=INK, width=0.6); p.draw_line(fitz.Point(c.x, c.y - 6), fitz.Point(c.x, c.y + 6), color=INK, width=0.6)
    line(f'{nd} RECESSED DOWNLIGHTS', f'2 in. aperture, trimless: {nk} in the kitchen and dining, {nd - nk} in the scullery')
    p.draw_line(fitz.Point(x + 2, yy), fitz.Point(x + 32, yy), color=(0.16, 0.15, 0.14), width=4.2); p.draw_line(fitz.Point(x + 2, yy), fitz.Point(x + 32, yy), color=AMB, width=1.3)
    line('2 LINEAR PENDANTS', 'Slim bronze bars, undersides at 6\'-0": about 6 ft over the island, 3 ft 6 in. over the table')
    for r_ in (9, 6): p.draw_circle(fitz.Point(x + 16, yy), r_, color=AMB, width=1.4)
    line('1 CHANDELIER', 'Centered on the dining table')
    p.draw_line(fitz.Point(x + 2, yy), fitz.Point(x + 32, yy), color=AMB, width=2.0, dashes='[4 3] 0')
    line(f'LED STRIP, ABOUT {ft} FT IN {len(F_["L"])} RUNS', 'Under the hood panels, coffee shelves and island plinth; in the wine column; washing the two plaster walls and the scullery splash')
    yy += 6; sh.text(x, yy, 'COLOR AND CONTROL', 11.5, RUST, bold=True, raw=True); yy += 22
    for t in ('2700K, 90+ CRI, all dimmable (assumed)', 'Six dimmed zones: aisle downlights, dining downlights, pendants and chandelier,', 'hearth and shelf LED, accent LED, scullery', 'Display cabinet shelf lights are part of the cabinet, on the accent zone',
              'Scene keypads at the foyer opening and the scullery opening', 'No ceiling plan from FOR yet: positions to be coordinated with the structure'):
        sh.text(x, yy, t, 9.5, INK, raw=True); yy += 15

def sheet_render(doc, path, caption, no, title):
    caption, _, note = caption.partition(' | ')
    sh = S(doc); sh.frame2(['KITCHEN AND SCULLERY', title], no, 'NOT TO SCALE')
    im = Image.open(path).convert('RGB'); w = X1 - X0; h = w * im.size[1] / im.size[0]
    if h > Y1 - Y0 - 30: h = Y1 - Y0 - 30; w = h * im.size[0] / im.size[1]
    x = X0 + (X1 - X0 - w) / 2; y = Y0 + (Y1 - Y0 - h - 30) / 2 + 26
    jp = os.path.join(OUT, 'render_' + no.replace('.', '_') + '.jpg'); im.save(jp, quality=92); sh.p.insert_image(fitz.Rect(x, y, x + w, y + h), filename=jp)
    sh.text(x, y - 10, caption, 11.5, INK, bold=True, raw=True)
    sh.text(x, y + h + 14, 'Rendering for design review: built from these drawings, then finished with an image model. Stone, wood and leather stand in for the picked finishes; the view outside is not the site.', 8.5, INK, raw=True)
    if note: sh.text(x, y + h + 27, note, 8.5, INK, bold=True, raw=True)

def build():
    os.makedirs(OUT, exist_ok=True); g = R.geom(hearth=HEARTH); R.set_wood('smoked')
    LW, LS, LI = (C.JAMB - C.KS) * 12, (C.KE - C.KW) * 12, R.island_len(g); LSC = (R.SCUL[2] - R.SCUL[0]) * 12; LSN = (R.SC_N - C.KS) * 12
    pim, _ = R.plan(g); pim = pim.crop((0, 0, pim.size[0], pim.size[1] - 30)); lim = R.lighting_plan(g).crop((0, 0, pim.size[0], pim.size[1]))
    w = R._wx(g)
    def tower_dims(e):
        os_ = g.get('oven_stile', 0.0); uniq = lambda pts: [v for i, v in enumerate(pts) if i == 0 or v - pts[i - 1] > 0.9]
        e.dim(uniq([w['p0'], w['p1'], w['p1'] + os_, w['o1'] - os_, w['o1']]), y_px_below=58)
        if g.get('hearth', 'r15') == 'r15': e.dim([w['f0'], w['f1'], w['z1'], w['b1']], y_px_below=58)
        else:
            e.dim(uniq([w['f0'], w['f1'], w['z1']]), y_px_below=58)
            if w['b1'] - w['nb'] > 1: e.dim([w['nb'], w['b1']], y_px_below=58)
    doc = fitz.open()
    sheet_layout(doc, pim)
    for no, t2, sc, items in (
        ('ID-241', 'WEST WALL: THE HEARTH', '1" = 1\'-0"', [('A   WEST WALL, LOOKING WEST', el(R.elev_west, LW + 14, g, 12, [0, 36, 72, 84, 120, 132], extra=tower_dims), 28 * 12)]),
        ('ID-242', 'SOUTH WALL', '1" = 1\'-0"', [('C   SOUTH WALL, LOOKING SOUTH', el(R.elev_south, LS, g, 12, [0, 72, 96, 132]), 28 * 12)]),
        ('ID-243', 'EAST WALL', '1" = 1\'-0"', [('D   EAST WALL, LOOKING EAST', el(R.elev_east, LW, g, 12, [0, 36, 84, 96, 120, 132]), 28 * 12)]),
        ('ID-244', 'ISLAND AND TABLE', '1/2" = 1\'-0"', [('B   ISLAND AND TABLE, COOK\'S SIDE, LOOKING EAST', el(R.elev_island, LI, g, 6, [0, 30, 36, 72, 132], ml=30, mr=6), 30 * 6),
                                                         ('F   ISLAND AND TABLE, STOOL SIDE, LOOKING WEST', el(R.elev_hero, LI, g, 6, [0, 30, 36, 72, 120, 132], ml=30, mr=6), 30 * 6)]),
        ('ID-245', 'SCULLERY: SOUTH AND NORTH WALLS', '3/4" = 1\'-0"', [('E   SCULLERY SOUTH WALL: SINK COUNTER AND WINDOW', el(R.elev_scullery, LSC, g, 9, [0, 36, 72, 96, 132]), 28 * 9),
                                                                        ('G   SCULLERY NORTH WALL: PANTRY', el(R.elev_sc_north, LSC, g, 9, [0, 84, 120, 132]), 28 * 9)]),
        ('ID-246', 'SCULLERY: EAST AND WEST WALLS', '3/4" = 1\'-0"', [('H   SCULLERY EAST WALL: PLASTER', el(R.elev_sc_east, LSN, g, 9, [0, 36, 72, 120, 132], ml=27, mr=5), 27 * 9),
                                                                      ('J   SCULLERY WEST WALL: OPENING TO THE KITCHEN', el(R.elev_sc_west, LSN, g, 9, [0, 36, 96, 132], ml=27, mr=5), 27 * 9)])):
        sh = S(doc); sh.frame2(['KITCHEN AND SCULLERY', t2], no, sc); row(sh, items, gap=10 if no == 'ID-246' else 18)
    sheet_lighting(doc, lim, g)
    nk = ns = 0
    for path, cap in RENDERS:
        sc = 'SCULLERY' in cap.upper()
        if sc: ns += 1; no = f'ID-249.{ns}'
        else: nk += 1; no = f'ID-248.{nk}'
        sheet_render(doc, path, cap, no, 'RENDERINGS')
    fix_soft_hyphen(doc); doc.set_metadata({'title': os.path.splitext(os.path.basename(OUTPDF))[0], 'author': 'Zack McKerley', 'subject': 'Villa Shenandoah kitchen and scullery drawings'})
    doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, doc.page_count, os.path.getsize(OUTPDF))

if __name__ == '__main__':
    build()
