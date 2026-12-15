"""HD103 kitchen hearth wall study (owner 12.15.26: "my wif is saying i need more countertop space ... around the oven"; "show me a markup of
this. im worried it looses some of my symmetry in the kitchen. we can adjust the fridge if needed").

Second pass, owner: "do i really need a seaprate freezer and fridge, do you think the oven is too close to the the wall?" Option C added.

Two HELIOS sheets: the west wall as drawn (rev 15) and options A, B and C at 1/2 in.; the plan of option C at 3/8 in. with the notes.
    python3 khearth_markup_1215.py OUTDIR OUT.pdf
Geometry is krev_1215.geom(hearth='r15' | 'A' | 'B' | 'C'). The range, island, sink, pendants and south window do not move in any option."""
import sys, os
OUT, OUTPDF = sys.argv[1], sys.argv[2]; sys.argv = [sys.argv[0], OUT, OUTPDF]
import pymupdf as fitz
from PIL import Image, ImageDraw
import build_kitchen_set as BK                      # puts the toolkit on the path
import idd_sheet
import krender as K
from krender import Canvas
import kconcepts_1215 as C
import krev_1215 as R
from build_kitchen_set import S, X0, X1, Y0, Y1, INK, GREY, RUST, gscale

idd_sheet.REVS = [('S1', BK.DATE, 'HEARTH WALL STUDY')]
RED = (196, 48, 36); KS, KW = C.KS, C.KW

def tag(cv, px, py, t, sz, col=RED, anchor='mm', fill=(255, 255, 255)):
    px_ = round(sz * getattr(cv, 'pxs', 1.0)); f = K.font(px_, True); tw = cv.d.textlength(t, font=f); h = px_ * 0.62
    x0 = px - tw / 2 if anchor[0] == 'm' else (px if anchor[0] == 'l' else px - tw)
    cv.rect((x0 - 7, py - h - 3, x0 + tw + 7, py + h + 3), fill=fill, outline=col, width=2)
    cv.text((x0 + tw / 2, py), t, sz, col, True, 'mm')

def cross(cv, box, col=RED, w=3):
    x0, y0, x1, y1 = [int(v) for v in box]
    ov = Image.new('RGB', (x1 - x0, y1 - y0), col); cv.im.paste(Image.blend(cv.im.crop((x0, y0, x1, y1)), ov, 0.22), (x0, y0)); cv.d = ImageDraw.Draw(cv.im)
    cv.rect((x0, y0, x1, y1), outline=col, width=w); cv.line([(x0, y0), (x1, y1)], fill=col, width=w); cv.line([(x0, y1), (x1, y0)], fill=col, width=w)

def bracket(e, a, b, y, t, sz):
    cv = e.cv; ya = e.Y(y)
    cv.line([(e.X(a), ya), (e.X(b), ya)], fill=RED, width=3)
    for x in (a, b): cv.line([(e.X(x), ya - 9), (e.X(x), ya + 9)], fill=RED, width=3)
    tag(cv, e.X((a + b) / 2), ya, t, sz)

def elev(g, kind, k=6, ml=8, mr=6):
    """West wall at k px per inch with the red markup for its panel."""
    L = (C.JAMB - KS) * 12 + 14; MT, MB = 6, 30
    cv = Canvas(int((L + ml + mr) * k), int((132 + MT + MB) * k), (255, 255, 255)); cv.pxs = k / 3.4
    e = R.elev_west(cv, ml * k, (132 + MT) * k, k, g); w = R._wx(g); rc = (w['rs'] + w['re']) / 2; fn = (g['fin'][1] - KS) * 12; T = 11; s = 12
    R.dashdot(cv, (e.X(rc), e.Y(71)), (e.X(rc), e.Y(47)), fill=RED, width=2); R.dashdot(cv, (e.X(rc), e.Y(41)), (e.X(rc), e.Y(1)), fill=RED, width=2)      # broken at the porcelain label
    bracket(e, w['a0'], w['rs'], 66, f"{round(w['rs'] - w['a0'])} IN.", s); bracket(e, w['re'], w['a1'], 66, f"{round(w['a1'] - w['re'])} IN.", s)
    if kind == 'r15':
        cross(cv, e.box(w['p0'], 4, w['p1'], 120)); tag(cv, e.X((w['p0'] + w['p1']) / 2), e.Y(62), 'OUT', T)
        cross(cv, e.box(w['z1'], 4, w['b1'], 120)); tag(cv, e.X((w['z1'] + w['b1']) / 2), e.Y(62), 'OUT', T)
    else:
        st, nt = w['a0'], w['b1'] - w['a1']
        bracket(e, 0, w['a0'], 114, K.ftin(st), T); bracket(e, w['a1'], w['b1'], 114, K.ftin(nt), T)
        if kind == 'C': bracket(e, 0, w['p1'] + 3 + 1.5, 10, '3-3/4"', T - 1)
        else: tag(cv, e.X(w['a0'] / 2), e.Y(10), 'OVEN AT THE WALL', T - 2)
        if kind in ('B', 'C'):
            cv.rect(e.box(w['b1'] + 0.5, 0, fn, 120), outline=RED, width=3); tag(cv, e.X((w['b1'] + fn) / 2), e.Y(62), 'DRYWALL', T - 1); tag(cv, e.X((w['b1'] + fn) / 2), e.Y(55), 'PIER', T - 1)
    return cv.im

def plan(g, kind):
    im, _ = R.plan(g); cv = Canvas(im.size[0], im.size[1]); cv.im = im; cv.d = ImageDraw.Draw(im); P, PB = C.P, C.PB; tf = KW + R.TD; T = 26
    R.dashdot(cv, P(KW + 0.1, g['rcl']), P(C.KE - 0.2, g['rcl']), fill=RED, width=3)
    if kind == 'r15':
        cross(cv, PB(KW, g['pantry'][0], tf, g['pantry'][1])); tag(cv, P(tf + 0.25, 0)[0], P(0, sum(g['pantry']) / 2)[1], 'PULL-OUT PANTRY OUT', T, anchor='lm')
        cross(cv, PB(KW, g['freezer'][1], tf, g['broom'][1])); tag(cv, P(tf + 0.25, 0)[0], P(0, (g['freezer'][1] + g['broom'][1]) / 2)[1], 'BROOM CLOSET OUT', T, anchor='lm')
        for (a, b), d in ((g['baseS'], -0.75), (g['baseN'], 0.75)): tag(cv, P(tf + 0.25, 0)[0], P(0, (a + b) / 2 + d)[1], '27 IN.', T, anchor='lm')      # clear of the view markers
    else:
        for (a, b), d in ((g['baseS'], -0.6), (g['baseN'], 0.6)):
            cv.rect(PB(KW, a, tf, b), outline=RED, width=4); tag(cv, P(tf + 0.25, 0)[0], P(0, (a + b) / 2 + d)[1], f'{round((b - a) * 12)} IN.', T, anchor='lm')
        cv.rect(PB(KW, g['fin'][0], tf, g['fin'][1]), outline=RED, width=4); tag(cv, P(tf + 0.25, 0)[0], P(0, sum(g['fin']) / 2)[1], 'DRYWALL PIER', T, anchor='lm')
        if kind == 'B':
            fx0 = g['pan_x']; fx1 = fx0 + (R.SCUL[2] - g['pan_x']) / 4
            cv.rect(PB(fx0, R.SCUL[3], fx1, R.SC_N), fill=(255, 255, 255), outline=RED, width=4); tag(cv, P((fx0 + fx1) / 2, 0)[0], P(0, (R.SCUL[3] + R.SC_N) / 2)[1], 'FRZR', T - 4)
        if kind == 'C':
            cv.rect(PB(KW, g['fridge'][0], tf, g['fridge'][1]), outline=RED, width=4); tag(cv, P(tf + 0.25, 0)[0], P(0, sum(g['fridge']) / 2)[1], '36 IN. FRIDGE', T, anchor='lm')
            cv.rect(PB(KW, g['ovens'][0], tf, g['ovens'][1]), outline=RED, width=4); tag(cv, P(tf + 0.25, 0)[0], P(0, sum(g['ovens']) / 2 - 0.2)[1], 'OVENS FRAMED', T, anchor='lm')
    k = 27.0 / C.R; im = im.crop((0, 0, im.size[0], im.size[1] - 30)); return im.resize((int(im.size[0] * k * 2), int(im.size[1] * k * 2)), Image.LANCZOS)

def wrap(sh, t, size, width):
    out, line = [], ''
    for wd in t.split():
        trial = (line + ' ' + wd).strip()
        if sh_len(trial, size) <= width: line = trial
        else: out.append(line); line = wd
    return out + [line]

def sh_len(t, size): return idd_sheet.FREG.text_length(t, fontsize=size) if hasattr(idd_sheet, 'FREG') else len(t) * size * 0.5

NOTES = [
    ('WHAT I QUESTIONED AND KEPT', [
        'The range, island, sink, pendants and south window. None of them moves in any option; the range stays on the island centerline.',
        'Wall ovens in the south tower, and the fridge at the north end, nearest the table.']),
    ('WHAT SHOULD CHANGE, IN EVERY OPTION', [
        'The 18 in. pull-out pantry comes out. The scullery pantry is 6\'-7" long.',
        'The broom closet comes off this wall. It spends 20 in. of the best wall in the house on brooms, facing the dining table. Brooms go behind a scullery pantry door or in the garage wall. This reverses your call of this morning.']),
    ('THE DECISION: THE FRIDGE AND FREEZER', [
        'Option A keeps the 30 in. and 18 in. columns together. 45 in. of counter each side, but the towers are 2\'-7-1/2" and 4\'-1-1/2": not matched.',
        'Option B splits them. 45 in. each side and matched 2\'-7-1/2" towers, but the freezer is in the scullery pantry, about 24 ft from the range (walking path, estimate), and the pantry drops from four bays to three.',
        'Option C, recommended, is one 36 in. panel-ready French door fridge with two freezer drawers below. Towers match at 3\'-1-1/2", the freezer stays in the kitchen, the scullery pantry keeps four bays, and the counters are 39 in. each side.',
        'What C costs: 6 in. less counter each side than A and B; less cold storage than the pair (roughly a fifth, estimate; check the spec sheets); and every visible comp sale at $3.5MM and up had separate columns, while the $3.25MM west side record had a single unit (12.13.26 comp read). It is about $4.6K cheaper than the pair (12.13.26 comparison, estimate).',
        'French door, not a single door: an 18 in. leaf leaves 30 in. of the 4\'-0" aisle open in front of the casual table. A single 36 in. door would leave 12 in.']),
    ('THE OVENS AND THE SOUTH WALL', [
        'As issued in rev 15 the ovens are 18-3/4 in. off the south wall. No problem.',
        'Options A and B push them to 3/4 in. off the wall, which is a problem: the cabinet doors above and below cannot open past 90 degrees, their pulls hit the plaster, and you stand at the oven with the wall at your elbow. Either would need a 3 in. filler at the wall, taking the south counter to 42 in.',
        'Option C frames the ovens with 3 in. of walnut each side, so they stand 3-3/4 in. off the wall and the oven tower comes out the same width as the fridge tower.']),
    ('LOOKED AT AND NOT RECOMMENDED', [
        'Keeping both 4\'-1-1/2" towers and sliding the range 9-1/2 in. north. It gains only 9-1/2 in. a side, and the island and casual table move with the range, cutting the gap to the dining chairs from 42 in. to about 32 in.'])]

def notes(sh, x, y, width):
    for head, items in NOTES:
        sh.text(x, y, head, 10.5, RUST, bold=True, raw=True); y += 17
        for it in items:
            lines = wrap(sh, it, 9.8, width - 14); sh.p.draw_circle(fitz.Point(x + 3, y - 3.2), 1.3, color=INK, fill=INK)
            for ln in lines: sh.text(x + 14, y, ln, 9.8, INK, raw=True); y += 13.6
            y += 4
        y += 10
    return y

def build():
    os.makedirs(OUT, exist_ok=True); R.set_wood('smoked'); G = {h: R.geom(hearth=h) for h in ('r15', 'A', 'B', 'C')}
    doc = fitz.open()
    # sheet 1: elevations
    sh = S(doc); sh.frame2(['HEARTH WALL STUDY', 'WEST WALL OPTIONS'], 'SK-241.1', '1/2" = 1\'-0"')
    ims = {h: elev(G[h], h) for h in G}; w, h_ = ims['r15'].size[0] / 2, ims['r15'].size[1] / 2; gap = 26; cw = (X1 - X0 - gap) / 2
    assert w <= cw and 2 * (h_ + 26) + 14 <= Y1 - Y0, ('elevations do not fit', w, cw, h_)
    ya = Y0; yb = Y0 + h_ + 26 + 14; xb = X0 + cw + gap
    cells = (('r15', X0, ya, 'AS DRAWN, REV 15: 27 IN. OF COUNTER EACH SIDE OF THE RANGE'), ('C', xb, ya, 'OPTION C, RECOMMENDED: ONE 36 IN. FRENCH DOOR FRIDGE AND FREEZER, MATCHED TOWERS, 39 IN. EACH SIDE'),
             ('A', X0, yb, 'OPTION A: 45 IN. EACH SIDE, COLUMNS STAY TOGETHER, TOWERS NOT MATCHED'), ('B', xb, yb, 'OPTION B: 45 IN. EACH SIDE, MATCHED TOWERS, FREEZER TO THE SCULLERY'))
    for hk, x, y, cap in cells:
        sh.text(x + 4, y + 12, cap, 11, INK, bold=True, raw=True); sh.image(ims[hk], x, y + 22, 'hearth_' + hk); gscale(sh, x + 30, y + 22 + (132 + 6 + 22) * 3.0, 36.0)
    # sheet 2: the plan of option C, with the notes
    sh = S(doc); sh.frame2(['HEARTH WALL STUDY', 'PLAN, OPTION C'], 'SK-241.2', '3/8" = 1\'-0"')
    pc = plan(G['C'], 'C'); pw, ph = pc.size[0] / 2, pc.size[1] / 2
    assert ph + 44 <= Y1 - Y0, ('plan does not fit', pw, ph)
    x = X0; y = Y0 + 26
    sh.text(x, Y0 + 12, 'OPTION C, RECOMMENDED', 11, INK, bold=True, raw=True); sh.image(BK.plan_image(pc, 54.0), x, y, 'plan_C'); sh.p.draw_rect(fitz.Rect(x, y, x + pw, y + ph), color=GREY, width=0.5)
    gscale(sh, x + pw - 8 * 27 - 70, y + 52, 27.0, (0, 2, 4, 8), 2, back=True)
    sh.text(x, y + ph + 16, 'Red line: the range and island centerline, which does not move.', 9.5, INK, raw=True)
    yy = notes(sh, x + pw + 44, Y0 + 12, X1 - (x + pw + 44) - 10); assert yy < Y1, ('notes overflow', yy)
    idd_sheet.fix_soft_hyphen(doc); doc.set_metadata({'title': os.path.splitext(os.path.basename(OUTPDF))[0], 'author': 'Zack McKerley', 'subject': 'Villa Shenandoah kitchen hearth wall study'})
    doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, doc.page_count, os.path.getsize(OUTPDF))

if __name__ == '__main__':
    build()
