"""HD103 dining table axis: owner review markup, three panels (as drawn, option 1, option 2) on the kitchen rev 4 plan."""
import os, sys
from PIL import Image, ImageDraw
import krender as K
from krender import Canvas, ftin
import kconcepts_1215 as C
import krev_1215 as R
import krev_boards_1215 as B
from kboards_1214 import para, bullets, head, paste

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hd103_k3'
PDF = os.path.join(OUT, '261215.HD103.DiningAxisMarkup.pdf')
RED, BLUE, INK, SOFT = (196, 48, 36), (36, 92, 156), (40, 36, 32), (110, 104, 96)
KW, KE = C.KW, C.KE
WIN = (36.25, 46.85); PIER = (46.95, 49.60); FOY = C.FOYER
WC, FC = sum(WIN) / 2, sum(FOY) / 2

def cvof(im):
    cv = Canvas(im.size[0], im.size[1]); cv.im = im; cv.d = ImageDraw.Draw(im); return cv

def tag(cv, x, y, t, col, anchor='lm', sz=30):
    p = C.P(x, y); w = int(len(t) * sz * 0.66) + 20
    x0 = p[0] - 8 if anchor[0] == 'l' else (p[0] - w + 8 if anchor[0] == 'r' else p[0] - w / 2)
    cv.rect((x0, p[1] - sz * 0.72, x0 + w, p[1] + sz * 0.72), fill=(255, 255, 255), outline=col)
    cv.text(p, t, sz, col, True, anchor)

def axis(cv, y, x0, x1, col, w=4): R.dashdot(cv, C.P(x0, y), C.P(x1, y), fill=col, width=w)

def offset(cv, x, y0, y1, col):
    a, b = C.P(x, y0), C.P(x, y1); cv.line([a, b], fill=col, width=4)
    for p in (a, b): cv.line([(p[0] - 14, p[1]), (p[0] + 14, p[1])], fill=col, width=4)
    tag(cv, x + 0.35, (y0 + y1) / 2, f'{round(abs(y1 - y0) * 12)} IN.', col, 'lm', 32)

def block(cv, x0, y0, x1, y1, col, solid=True):
    b = C.PB(x0, y0, x1, y1)
    if solid:
        ov = Image.new('RGB', (int(b[2] - b[0]), int(b[3] - b[1])), col); cv.im.paste(Image.blend(cv.im.crop([int(v) for v in b]).resize(ov.size), ov, 0.72), (int(b[0]), int(b[1]))); cv.d = ImageDraw.Draw(cv.im)
    cv.rect(b, outline=col, width=5)

def option3_geom(): return R.geom(dining_cy=WC)          # table on the window center, all four casual seats kept

def panel(g, kind):
    im, _ = R.plan(g); cv = cvof(im); T = g['dining_cy']
    axis(cv, T, KW + 0.1, KE - 0.1, RED); tag(cv, 30.6, T + 0.6, 'TABLE AXIS', RED, 'mm')
    axis(cv, FC, 32.3, KE + 1.3, BLUE); tag(cv, 34.6, FC - 0.7, 'FOYER CENTER', BLUE, 'mm', 28)
    if kind == 'opt1':
        nw = (WIN[0] + (PIER[1] - PIER[0]), PIER[1]); nc = sum(nw) / 2
        block(cv, KW - 0.66, WIN[0], KW + 0.02, nw[0], RED); tag(cv, KW + 0.2, (WIN[0] + nw[0]) / 2, 'NEW PIER', RED, 'lm')
        block(cv, KW - 0.66, PIER[0], KW + 0.02, PIER[1], RED, solid=False); tag(cv, KW + 0.2, sum(PIER) / 2, 'PIER OUT, GLASS', RED, 'lm')
        axis(cv, nc, KW - 0.6, 24.6, BLUE); tag(cv, 23.6, nc - 0.7, 'NEW WINDOW CENTER', BLUE, 'mm', 28)
    else:
        if abs(T - WC) > 0.05: axis(cv, WC, KW - 0.6, 24.6, BLUE)
        tag(cv, 23.0, WC - 0.7, 'WINDOW CENTER', BLUE, 'mm', 28)
    if kind != 'opt1' and abs(T - WC) > 0.05: offset(cv, 24.2, WC, T, RED)
    offset(cv, 33.6, FC, T, RED)
    if kind == 'opt2':
        tx0, ty0, tx1, ty1 = g['tbl']; tag(cv, tx1 + 2.6, ty1 + 0.6, 'FOUR SEATS KEPT', RED, 'mm')
    top = int(C.P(KW, 27.6)[1]); return cv.im.crop((0, 0, im.size[0], top))

def build():
    B.FOOT = 'VILLA SHENANDOAH  |  2191 SW 23RD ST  |  HD103  |  DINING TABLE AXIS, MARKUP ON KITCHEN REV 4  |  12.15.26  |  CONCEPT STUDY FOR OWNER REVIEW, NOT FOR CONSTRUCTION  |  BASE PLAN: FOR ARCHITECTURE 12.11.26, DIMENSIONS SCALED, GOOD TO ABOUT 2 IN.'
    B.TOTAL = 1
    cv = B.page('DINING TABLE: HOW TO PUT IT ON AN AXIS', 'AS DRAWN, AND TWO WAYS TO FIX IT, REV 2  |  RED IS THE TABLE AND WHAT CHANGES, BLUE IS FOR\'S WINDOW AND FOYER CENTERS', 1)
    g1 = R.geom(); g2 = option3_geom(); m1 = R.metrics(g1)
    pw = 1040; x = 90; y = 200
    nwc = (WIN[0] + (PIER[1] - PIER[0]) + PIER[1]) / 2
    e1 = round((g1['dining_cy'] - 1.75 - g1['tbl'][3]) * 12); e2 = round((g2['dining_cy'] - 1.75 - g2['tbl'][3]) * 12); con2 = round((C.CONSOLE - (g2['dining_cy'] + 1.75 + 0.83)) * 12)
    cols = [('AS DRAWN (REV 4)', panel(g1, 'now'),
             [f'The table sits {round((g1["dining_cy"] - WC) * 12)} in. north of the west window center and {round((g1["dining_cy"] - FC) * 12)} in. north of the foyer center.',
              f'The two tables are {ftin(e1)} apart edge to edge: I had sized that for both sets of chairs fully out with 42 in. to walk between.',
              'FOR\'s own window and foyer centers are 21 in. apart, so no table position hits both.']),
            ('OPTION 1: THE WINDOWS FOLLOW THE TABLE', panel(g1, 'opt1'),
             [f'FOR moves the 2\'-8" pier from the north end of the dining windows to the south end, beside the kitchen wall. The glass centers within {round(abs(nwc - g1["dining_cy"]) * 12)} in. of the table.',
              'Four casual seats and every clearance stay as drawn. The broom closet gets a solid pier to end against.',
              f'Costs: an exterior change on SW 22nd Ave, to check against the second floor windows. The table is still {round((g1["dining_cy"] - FC) * 12)} in. off the foyer center, so from the foyer you look down the walkway between the two tables.']),
            ('OPTION 3: THE TABLE MOVES TO THE WINDOWS, FOUR SEATS KEPT (RECOMMENDED)', panel(g2, 'opt2'),
             [f'The dining table moves {round((g1["dining_cy"] - WC) * 12)} in. south onto the window center. All four casual seats stay. No change to the building or the windows.',
              f'The tables end up {ftin(e2)} apart edge to edge. With chairs as you find them (casual pushed in, dining half way in) that is about {e2 - 6 - 10} in. to walk through.',
              f'Cost: with both tables full, the chair backs are about {e2 - 19 - 17} in. apart and nobody passes between; the way round is the 57 in. east aisle. The table is {round((WC - FC) * 12)} in. from the foyer center and {ftin(con2)} from the sofa console.'])]
    ph = 0
    for i, (t, im, items) in enumerate(cols):
        cx = x + i * (pw + 50); cv.text((cx, y), t, 24, INK, True)
        im = im.resize((pw, int(im.size[1] * pw / im.size[0])), Image.LANCZOS); ph = im.size[1]
        paste(cv, im, cx, y + 40); cv.rect((cx, y + 40, cx + pw, y + 40 + ph), outline=(200, 196, 190), width=2)
        bullets(cv, cx, y + 40 + ph + 24, items, 21, pw)
    yy = y + 40 + ph + 330; wd = B.WB - 180
    yy = head(cv, x, yy, 'WHAT I GOT WRONG EARLIER')
    yy = para(cv, x, yy, 'I told you FOR could move the foyer opening north to meet the table. It cannot: the foyer\'s north wall is the south wall of the pool court, and the foyer doors sit on the pool axis you chose on 12.13. '
                         'The foyer center is fixed, so the choice is between the windows and the seats.', 21, wd) + 10
    yy = head(cv, x, yy, 'CHANGING THE SHAPE OF THE BUILDING')
    yy = para(cv, x, yy, 'I would not. The one shape change that fixes this is pushing the kitchen and scullery south wall about 2\'-5" toward the street: roughly 58 SF more (estimate) against your 1,700 SF first floor target, '
                         'a front setback check, and a second floor wall above it to follow. Option 3 gets the same result inside the walls you have.', 21, wd) + 10
    yy = head(cv, x, yy, 'MY RECOMMENDATION')
    yy = para(cv, x, yy, 'Option 3. You were right that the chairs do not need to be drawn fully out: measured the way the room is used, the table reaches the window center with all four casual seats. '
                         'The table, the pendant and the windows share one line, the table is in view from the foyer, and nothing changes outside. If the tight gap bothers you when both tables are full, every inch the table stays north buys an inch. '
                         'Option 1 is the way to keep the full 42 in. and still line up, if FOR can move the pier.', 21, wd)
    assert yy < B.HB - 84, ('overflow', yy)
    cv.im.save(os.path.join(OUT, 'dining_markup.png'))
    cv.im.save(PDF, resolution=200.0, title='261215.HD103.DiningAxisMarkup', author='Zack McKerley', subject='Villa Shenandoah dining table axis markup')
    print(PDF)

if __name__ == '__main__': build()
