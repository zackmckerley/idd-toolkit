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
SMOKED, SMOKED_D = (132, 93, 66), (132, 98, 70)          # walnut, measured off the owner's inspiration photo (R:G:B about 1 : 0.67 : 0.45)
LEATHER, STEELK = (156, 88, 48), (36, 32, 32); K.LEGC = STEELK              # cognac leather on black steel legs, from the owner's 12.14 inspiration photo
_oak0, _stone0 = K.tex_oak, K.tex_stone
_tone = {'w': SMOKED, 'd': SMOKED_D}
def set_wood(name):
    _tone['w'], _tone['d'] = (SMOKED, SMOKED_D) if name == 'smoked' else (NATURAL, NATURAL_D); K.OAK, K.OAK_D = _tone['w'], _tone['d']
def _oak(w, h, vertical=True, seed=1, base=None):
    b = _tone['w'] if base in (None, NATURAL, SMOKED) else (_tone['d'] if base in (NATURAL_D, SMOKED_D) else base)
    return _oak0(w, h, vertical, seed, b)
SOF = 120.0                                     # top of all tall cabinets: a 1 ft drywall band above, flush, behind a 1/2 in. reveal (owner 12.15)
LIME, LIMEV, LACQ8 = (222, 205, 186), (206, 188, 168), (188, 172, 153)      # honed beige limestone and greige lacquer (owner inspiration 12.15)
def _stone(w, h, seed=3, base=LIME, vein=LIMEV, density=0.35):
    if base == K.STONE: return _stone0(w, h, seed, (240, 235, 226), (150, 132, 108), density * 1.9)      # warm white, gold-grey veining
    return _stone0(w, h, seed, base, vein, density)
K.tex_oak = C.tex_oak = _oak; K.tex_stone = C.tex_stone = _stone
tex_oak, tex_stone = _oak, _stone
set_wood('smoked')
TD = RANGE_D                                    # tower faces on the range handle line (28-1/2 in.)
CD = 25.75 / 12                                 # counter depth; the lintel face sits on this line, 2-3/4 in. behind the towers
DATUM = 66.0                                    # lintel underside, speed oven head, top of the oak wainscot
LINT = 72.0            # lintel underside: the south window sill line, 36 in. over the range (review 12.15: 66 was forehead height over the counters)
SCUL = (36.27, KS, 44.95, 28.30)                # scullery clear; pantry band 28.30 to 30.30
SC_WIN_FOR = (36.30, 43.40)                     # scullery south window as FOR drew it (scaled)
SC_WIN_C = (SCUL[0] + SCUL[2]) / 2 if 'SCUL' in dir() else 40.61      # owner 12.15: window and sink centered on the room
SC_WIN = (SC_WIN_C - 3.55, SC_WIN_C + 3.55)
LBL = (70, 60, 50)

def ls(e, base=10.0):
    """Label size so printed labels stay at 20 px or more on the 200 dpi board."""
    return max(base, 21.8 / e.cv.pxs)

def geom(dining_cy=44.0, hearth='r15'):
    """hearth: 'r15' as issued; 'A' and 'B' are the 12.15.26 wider-hearth studies (pull-out pantry and broom closet out, 45 in. of counter
    each side of the range, range unmoved): A keeps the freezer on the wall, B moves it to the scullery so the two towers match.
    'C' swaps the column pair for one 36 in. French door fridge with freezer drawers: matched 37-1/2 in. towers, the ovens framed by 3 in. stiles (so they
    stand 3-3/4 in. off the south wall), 39 in. of counter each side, and the 23-1/2 in. left at the north end is a closet behind a flush painted
    door. 'D' is C without the closet: that width goes to the fridge-side counter (58 in. against 39), as a 19 in. niche under a walnut upper,
    with the three hood panels still centered on the range. 'E' is C with a 19 in. tall walnut cabinet (pantry or brooms) at the north end in
    place of the closet: plain cabinetry (owner: "what the heck is a closet flush door. can we just put cabinetry there?")."""
    g = {}; g['hearth'] = hearth
    y = KS                                      # towers start at the south wall (owner 12.15.26)
    wide = hearth in ('A', 'B', 'C', 'D', 'E'); one = hearth in ('C', 'D', 'E'); PW = 0 if wide else 18; CW = {'A': 45, 'B': 45, 'C': 39, 'D': 39, 'E': 39}.get(hearth, 27); FZ = 0 if hearth in ('B', 'C', 'D', 'E') else 18
    CWN = 58 if hearth == 'D' else CW; g['one_unit'] = one; g['closet'] = hearth == 'C'
    OS = 3.0 if one else 0.0; FW = 36 if one else 30; g['oven_stile'] = OS      # C: 3 in. stiles each side of the 30 in. ovens
    g['pantry'] = (y + 0.75 / 12, y + (0.75 + PW) / 12); g['ovens'] = (g['pantry'][1], g['pantry'][1] + (30 + 2 * OS) / 12)
    g['sblock'] = (y, g['ovens'][1] + 0.75 / 12); y = g['sblock'][1]
    g['alcove'] = (y, y + (CW + 36 + CWN) / 12); g['hood_n'] = y + (2 * CW + 36) / 12      # the lacquer hood panels stay centered on the range
    g['baseS'] = (y, y + CW / 12); g['range'] = (g['baseS'][1], g['baseS'][1] + 3.0); g['baseN'] = (g['range'][1], g['alcove'][1])
    g['rcl'] = sum(g['range']) / 2
    y = g['alcove'][1]
    g['fridge'] = (y + 0.75 / 12, y + (0.75 + FW) / 12); g['freezer'] = (g['fridge'][1], g['fridge'][1] + FZ / 12)
    g['nblock'] = (y, g['freezer'][1] + 0.75 / 12)
    g['broom'] = (g['nblock'][1], g['nblock'][1] + 19 / 12) if hearth == 'E' else (g['nblock'][1], g['nblock'][1]) if wide else (g['nblock'][1] + 1 / 12, g['nblock'][1] + 19 / 12)      # broom closet north of the freezer, same 28-1/2 in. depth; none in A and B
    g['fin_n'] = KS + 212.5 / 12                                           # north face of the drywall return: fixed by the pier move, whatever the millwork does
    # island 4'-0" x 9'-4", centered on the range: north of the sink DW + 12 in. pull-out, south of it trash + 18 in. drawers
    x0 = KW + TD + 4.0; g['x0'], g['x1'] = x0, x0 + 4.0
    r = g['rcl']; s0 = r - 1.5
    g['sinkbase'] = (s0, s0 + 3.0); g['dw'] = (s0 + 3.0, s0 + 5.0); g['pull'] = (s0 + 5.0, s0 + 5.0 + 8 / 12)
    g['trash'] = (s0 - 15 / 12, s0); g['drawS'] = (s0 - 32 / 12, s0 - 15 / 12)
    g['isl'] = (x0, r - 52 / 12, x0 + 4.0, r + 52 / 12)          # 8'-8": 8 in. shorter, so the table can be 9 in. longer
    # south strip window (owner 12.15.26, rev 15: "seems really tight"): 10'-0" long, two 5'-0" lites, mullion on the island and pendant
    # centerline, 12 in. of plaster between it and the oven tower; FOR to confirm on the street elevation
    g['win_m'] = x0 + 2.0; g['win_w'] = KW + TD + 1.0; g['win_e'] = 2 * g['win_m'] - g['win_w']
    # casual table 4'-0" x 4'-3" at 30 in. off the island's north end, rectangular: two chairs north, two east (owner 12.15.26)
    tn = g['isl'][3]; TL = 60 / 12
    g['tbl'] = (x0, tn, x0 + 4.0, tn + TL); g['drum'] = (x0 + 2.0, tn + TL / 2, 8 / 12)
    SI = -0.3                                                               # chairs drawn pushed in: backs 6 in. off the table edge (owner 12.15 markup)
    g['seats'] = [(x0 + 1.0, tn + TL + SI, 'S'), (x0 + 3.0, tn + TL + SI, 'S'), (x0 + 4.0 + SI, tn + 1.0, 'W'), (x0 + 4.0 + SI, tn + 3.0, 'W')]; g['yn'] = tn + TL + 1.2   # east pair 12 in. back from the NE corner
    g['dining_cy'] = dining_cy; g['dining_len'] = 9.0; g['dining_cx'] = KW + 34 / 12 + 4.5
    # scullery (owner 12.15.26: east counter out): one sink run with the DW beside the sink; 13 in. deep tall storage on the east wall
    sc0, scy0, sc1, scy1 = SCUL
    g['sc_sink'] = (SC_WIN_C - 1.5, SC_WIN_C + 1.5)
    g['sc_trash'] = (g['sc_sink'][0] - 2.0, g['sc_sink'][0]); g['sc_tray'] = (sc0, g['sc_trash'][0])
    g['sc_dw'] = (g['sc_sink'][1], g['sc_sink'][1] + 2.0); g['sc_draw'] = (g['sc_sink'][1] + 2.0, sc1); g['sc_run_end'] = g['sc_dw'][1] + 0.5
    g['sc_tall_x'] = sc1 - 13 / 12; g['sc_tall'] = (KS + CD, 25.80)
    # kitchen east wall: 13 in. deep full-height oak cabinets between the scullery door and the niche (owner 12.15.26)
    g['wine'] = (NICHE[3] - 24.25 / 12, NICHE[3]); rec0 = OPEN_FOR[1] + (OPEN_FOR[0] - KS); mid = (rec0 + g['wine'][0]) / 2   # equal wall each side of the scullery door
    g['ewall'] = (rec0, mid); g['coffee'] = (mid, g['wine'][0] - 0.02); g['ewall_x'] = KE; g['pan_x'] = NICHE[2] + 4 / 12
    g['pier_new'] = (C.WIN_W[0], C.WIN_W[0] + 2.65); g['pier_old'] = (46.95, 49.60)      # owner 12.15: FOR moves the west window pier to the south end
    g['overhang'] = 1.25 if wide else 1.0; g['stools'] = [(x0 + 4.0 + 0.25, r + d_) for d_ in (-3.0, -1.0, 1.0, 3.0)]      # three counter stools on the island's east side (owner 12.15)
    g['linears'] = [(r - 3.0, r + 3.0), (tn + TL / 2 - 1.75, tn + TL / 2 + 1.75)]                   # linear pendants over the island and the table
    g['fin'] = (g['broom'][1], g['fin_n'])                 # drywall return at the north end of the west wall millwork (owner 12.15)
    g['open'] = OPEN_FOR                                                    # FOR's opening kept, 3'-0" pocket door
    return g

# ------------------------------------------------------------------ plan
INKP, MIDP = (46, 44, 42), (104, 100, 96)
class LPlan(Plan):
    """Drafted plan: flat tones, two line weights, small dark labels, no textures or drop shadows."""
    def __init__(s):
        s.cv = Canvas(C.W, C.H, (255, 255, 255))
        for r in C.FLOORS: s.cv.rect(PB(*r), fill=(250, 248, 245))
        s.lw = C.base_linework(C.CLEAN); s.late = []
    def counter(s, x0, y0, x1, y1, seed=1, edge='all'): s.cv.rect(PB(x0, y0, x1, y1), fill=(240, 237, 231), outline=INKP, width=2)
    def table(s, x0, y0, x1, y1, seed=4, wood=False): s.cv.rect(PB(x0, y0, x1, y1), fill=(229, 220, 207) if wood else (240, 237, 231), outline=INKP, width=2)
    def tall(s, x0, y0, x1, y1, label='', seed=2, sz=12):
        b = PB(x0, y0, x1, y1); s.cv.rect(b, fill=(214, 203, 188), outline=INKP, width=2)
        if not label: return
        f_ = K.font(15, False)
        if (b[3] - b[1]) > (b[2] - b[0]) * 1.2:
            t = Image.new('RGBA', (int(b[3] - b[1]), int(b[2] - b[0])), (0, 0, 0, 0)); ImageDraw.Draw(t).text((t.size[0] / 2, t.size[1] / 2), label, fill=INKP, font=f_, anchor='mm')
            t = t.rotate(90, expand=True); s.cv.im.paste(t, (int(b[0]), int(b[1])), t); s.cv.d = ImageDraw.Draw(s.cv.im)
        else: s.cv.d.text(((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), label, fill=INKP, font=f_, anchor='mm')
    def chair(s, cx, cy, facing):
        w = d = 1.6; r = (cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2); s.cv.rect(PB(*r), fill=(244, 242, 238), outline=MIDP, width=1)
        bk = {'N': (r[0], r[1], r[2], r[1] + 0.2), 'S': (r[0], r[3] - 0.2, r[2], r[3]), 'E': (r[0], r[1], r[0] + 0.2, r[3]), 'W': (r[2] - 0.2, r[1], r[2], r[3])}[facing]
        s.cv.rect(PB(*bk), fill=MIDP)
    def stool(s, cx, cy, r=0.6):
        c = P(cx, cy); s.cv.d.ellipse((c[0] - r * C.R, c[1] - r * C.R, c[0] + r * C.R, c[1] + r * C.R), fill=(244, 242, 238), outline=MIDP, width=1)
    def sink(s, x0, y0, x1, y1, faucet_side='E'):
        b = PB(x0, y0, x1, y1); s.cv.rect(b, fill=(255, 255, 255), outline=INKP, width=2); s.cv.d.rounded_rectangle((b[0] + 6, b[1] + 6, b[2] - 6, b[3] - 6), radius=6, outline=MIDP, width=1)
        c = P((x0 + x1) / 2, (y0 + y1) / 2); s.cv.d.ellipse((c[0] - 3, c[1] - 3, c[0] + 3, c[1] + 3), fill=MIDP)
        fx = {'E': (x1 + 0.18, (y0 + y1) / 2), 'W': (x0 - 0.18, (y0 + y1) / 2), 'S': ((x0 + x1) / 2, y0 - 0.18), 'N': ((x0 + x1) / 2, y1 + 0.18)}[faucet_side]
        q = P(*fx); s.cv.d.ellipse((q[0] - 4, q[1] - 4, q[0] + 4, q[1] + 4), fill=INKP)
    def range36(s, x0, y0):
        s.cv.rect(PB(x0, y0 + 0.01, KW + 26.125 / 12, y0 + 2.99), fill=(255, 255, 255), outline=INKP, width=2); s.cv.rect(PB(KW + 27.0 / 12, y0 + 0.25, KW + RANGE_D, y0 + 2.75), fill=(255, 255, 255), outline=MIDP, width=1)
        for cx, cy, r in ((0.6, 0.7, 0.42), (0.6, 2.25, 0.42), (1.55, 0.75, 0.33), (1.55, 2.2, 0.36)):
            q = P(x0 + cx, y0 + cy); s.cv.d.ellipse((q[0] - r * C.R, q[1] - r * C.R, q[0] + r * C.R, q[1] + r * C.R), outline=MIDP, width=2)
    def render(s):
        lw = s.lw.copy(); d = ImageDraw.Draw(lw)
        for kind, v in s.late:
            if kind == 'open': d.rectangle(PB(*v), fill=255)
        im = C.ImageChops_multiply(s.cv.im, Image.merge('RGB', [lw] * 3)); cv = Canvas(C.W, C.H); cv.im = im; cv.d = ImageDraw.Draw(im)
        for kind, v in s.late:
            if kind == 'wall':                                                  # new walls in FOR's own graphic: hatched outside walls, plain partitions
                b = PB(*v); cv.rect(b, fill=(255, 255, 255), outline=(30, 30, 30), width=2)
                if v[0] < KW - 0.01 or v[1] < KS - 0.01:
                    if (b[3] - b[1]) > (b[2] - b[0]):
                        for yy in range(int(b[1]) + 7, int(b[3]), 7): cv.line([(b[0], yy), (b[2], yy)], fill=(60, 60, 60), width=1)
                    else:
                        for xx in range(int(b[0]) + 7, int(b[2]), 7): cv.line([(xx, b[1]), (xx, b[3])], fill=(60, 60, 60), width=1)
        for kind, v in s.late:
            if kind == 'dash': C.dashed(cv, list(v), dash=9, gap=6, fill=MIDP, width=2)
            if kind == 'mark':
                (cx, cy), letter, dd = v; r = 17
                tip = {'W': (cx - r - 13, cy), 'E': (cx + r + 13, cy), 'N': (cx, cy - r - 13), 'S': (cx, cy + r + 13)}[dd]
                base = [(cx, cy - r + 3), (cx, cy + r - 3)] if dd in 'WE' else [(cx - r + 3, cy), (cx + r - 3, cy)]
                cv.d.polygon([tip] + base, fill=INKP); cv.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255), outline=INKP, width=2); cv.text((cx, cy + 1), letter, 19, INKP, True, 'mm')
            if kind == 'text':
                q, t, sz, fill, serif = v; cv.text(q, t, sz if serif else min(sz, 16), INKP if serif else (70, 66, 62), anchor='mm', serif=serif)
            if kind == 'dim':
                a, b, t, off, sz = v; cv.line([a, b], fill=MIDP, width=1)
                for q in (a, b): cv.line([(q[0] - 6, q[1] + 6), (q[0] + 6, q[1] - 6)], fill=INKP, width=2)
                mm = ((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]); tw = cv.d.textlength(t, font=K.font(17, False))
                cv.rect((mm[0] - tw / 2 - 4, mm[1] - 11, mm[0] + tw / 2 + 4, mm[1] + 11), fill=(255, 255, 255)); cv.text(mm, t, 17, INKP, False, 'mm')
        return cv.im
def dashdot(cv, a, b, fill=(170, 120, 100), width=1):
    (xa, ya), (xb, yb) = a, b; L = math.hypot(xb - xa, yb - ya); t = 0; pat = [(18, True), (6, False), (4, True), (6, False)]; i = 0
    while t < L:
        seg, on = pat[i % 4]; t1 = min(L, t + seg)
        if on: cv.d.line([(xa + (xb - xa) * t / L, ya + (yb - ya) * t / L), (xa + (xb - xa) * t1 / L, ya + (yb - ya) * t1 / L)], fill=fill, width=width)
        t = t1; i += 1

def plan(g, show_dims=True, show_marks=True):
    p = LPlan(); tf = KW + TD; ce = KW + TD                      # hearth counters and lintel flush with the towers (owner 12.15)
    has = lambda k_: g[k_][1] - g[k_][0] > 0.05
    if has('broom'): p.tall(KW, g['broom'][0], tf, g['broom'][1], 'PANTRY' if g.get('hearth') == 'E' else 'BROOM', seed=12, sz=18)
    p.wall_fill(KW, g['fin'][0], tf, g['fin'][1])
    p.wall_fill(SC_WIN_FOR[0] - 0.04, KS - 0.66, SC_WIN[0], KS); p.opening(SC_WIN_FOR[1] - 0.02, KS - 0.70, SC_WIN[1], KS + 0.02)
    p.wall_fill(KW - 0.66, g['pier_new'][0], KW, g['pier_new'][1]); p.opening(KW - 0.70, g['pier_old'][0], KW + 0.02, g['pier_old'][1])
    p.wall_fill(WIN_S[0] - 0.04, KS - 0.66, g['win_w'], KS); p.wall_fill(g['win_e'], KS - 0.66, WIN_S[1] + 0.04, KS)          # strip window shortened at both ends
    if has('pantry'): p.tall(KW, g['pantry'][0], tf, g['pantry'][1], 'PANTRY', seed=9, sz=18)
    p.tall(KW, g['ovens'][0], tf, g['ovens'][1], 'OVENS', seed=3, sz=19)
    p.counter(KW, g['baseS'][0], ce, g['baseS'][1], seed=2); p.counter(KW, g['baseN'][0], ce, g['baseN'][1], seed=4)
    p.range36(KW + 0.05, g['range'][0])
    dashed_rect(p.cv, (KW, g['alcove'][0], ce, g['hood_n']), fill=(120, 90, 60))                   # stone lintel above, on the counter line
    p.tall(KW, g['fridge'][0], tf, g['fridge'][1], 'FRIDGE', seed=5, sz=19)
    if has('freezer'): p.tall(KW, g['freezer'][0], tf, g['freezer'][1], 'FRZR', seed=8, sz=18)
    pass          # both hinged north
    x0, y0, x1, y1 = g['isl']; p.counter(x0, y0, x1, y1, seed=6)
    p.sink(x0 + 0.25, g['rcl'] - 1.375, x0 + 1.75, g['rcl'] + 1.375, 'E')
    dashed_rect(p.cv, (x0, g['dw'][0], x0 + 2.0, g['dw'][1])); p.note(x0 + 1.0, sum(g['dw']) / 2, 'DW', 12)
    dashed_rect(p.cv, (x0, g['trash'][0], x0 + 2.0, g['trash'][1])); p.note(x0 + 1.0, sum(g['trash']) / 2, 'T', 12)
    for cx, cy, f in g['seats']: p.chair(cx, cy, f)
    for sx_, sy_ in g['stools']: p.stool(sx_, sy_)
    tx0, ty0, tx1, ty1 = g['tbl']; p.table(tx0, ty0 + 0.02, tx1, ty1, seed=7)
    for a_, b_ in g['linears']: dashed_rect(p.cv, (x0 + 1.9, a_, x0 + 2.1, b_), dash=6, gap=4, fill=MIDP)      # linear pendants above, drawn after the table so both show
    C.dashed(p.cv, [P(x1 - g['overhang'], y0 + 0.17), P(x1 - g['overhang'], y1 - 0.17)], dash=7, gap=5, fill=MIDP)      # cabinet face under the stool overhang
    q = P(KW + 0.12, g['rcl']); p.cv.d.ellipse((q[0] - 4, q[1] - 4, q[0] + 4, q[1] + 4), fill=INKP); p.cv.line([q, P(KW + 0.9, g['rcl'])], fill=INKP, width=2)      # pot filler
    dx, dy, dr = g['drum']; c = P(dx, dy); rr_ = dr * C.R
    C.dashed(p.cv, [(c[0] + rr_ * math.cos(math.radians(a)), c[1] + rr_ * math.sin(math.radians(a))) for a in range(0, 361, 12)], dash=5, gap=4, fill=(120, 108, 92))
    dn = dining_ew(p, g['dining_cy'], g['dining_cx'], g['dining_len'], out=0.03)      # dining chairs drawn half way in (owner 12.15)
    # range axis: range, sink, island and pendant on one line
    p.late.append(('axis', (P(KW + RANGE_D + 0.1, g['rcl']), P(g['ewall_x'] - 0.15, g['rcl']))))
    # scullery
    sc0, scy0, sc1, scy1 = SCUL
    p.counter(sc0, KS, sc1, KS + CD, seed=21)                                                     # counter wall to wall; closed corner under the tall storage's end
    p.sink(g['sc_sink'][0] + 0.12, 18.82, g['sc_sink'][1] - 0.12, 20.30, 'S')
    dashed_rect(p.cv, (g['sc_trash'][0], KS + 0.06, g['sc_trash'][1], KS + CD - 0.06)); p.note(sum(g['sc_trash']) / 2, 19.6, 'T', 12)
    dashed_rect(p.cv, (g['sc_dw'][0], KS + 0.06, g['sc_dw'][1], KS + CD - 0.06)); p.note(sum(g['sc_dw']) / 2, 19.6, 'DW', 12)
    p.opening(KE + 0.01, g['ewall'][0], NICHE[2] + 0.02, NICHE[1] + 0.06); p.tall(KE, g['ewall'][0], NICHE[2], g['ewall'][1], 'DISPLAY', seed=27, sz=16)
    p.wall_fill(KE, g['ewall'][0] - 0.33, g['pan_x'], g['ewall'][0]); p.wall_fill(NICHE[2], g['ewall'][0] - 0.33, g['pan_x'], NICHE[1])     # recess walls
    p.tall(g['pan_x'], scy1, sc1, 30.30, 'PANTRY', seed=25, sz=19)
    # niche
    p.counter(NICHE[0] + 0.05, g['coffee'][0], NICHE[2], g['coffee'][1], seed=28)
    b = PB(NICHE[0] + 0.05, g['wine'][0], NICHE[2], g['wine'][1]); p.cv.rect(b, fill=(204, 204, 207), outline=INKP, width=2)
    p.cv.rect(PB(NICHE[0] + 0.05, g['coffee'][1], NICHE[2], g['wine'][0]), fill=K.OAK_D)
    p.label(25.3, 20.15, 'KITCHEN', 20); p.label(24.2, 47.8, 'DINING', 20); p.label(39.6, 25.2, 'SCULLERY', 18)
    p.note(37.0, sum(g['coffee']) / 2, 'COFFEE', 12, LBL); p.note(37.0, sum(g['wine']) / 2, 'WINE', 12, (255, 255, 255))
    p.note(21.95, sum(g['baseN']) / 2, 'HEARTH', 11, LBL)
    if show_marks:
        p.marker(25.6, g['rcl'] + 2.4, 'A', 'W'); p.marker(25.6, g['rcl'] - 2.6, 'B', 'E'); p.marker(33.3, 20.2, 'C', 'S')
        p.marker(33.0, 24.9, 'D', 'E'); p.marker(39.6, 23.4, 'E', 'S'); p.marker(33.0, 29.2, 'F', 'W')
        p.marker(42.4, 26.7, 'G', 'N'); p.marker(43.5, 23.3, 'H', 'E'); p.marker(37.9, 21.9, 'J', 'W')          # scullery: north, east and west walls (owner 12.15: all elevations)
    if show_dims:
        p.dimline((tf, g['rcl'] + 1.0), (x0, g['rcl'] + 1.0), ftin(round((x0 - tf) * 12)), (0, -15))
        p.dimline((x1, g['rcl'] + 1.0), (g['ewall_x'], g['rcl'] + 1.0), ftin(round((g['ewall_x'] - x1) * 12)), (0, -15))
        p.dimline((x0 + 1.0, KS), (x0 + 1.0, y0), ftin(round((y0 - KS) * 12 * 2) / 2), (24, 0))
        cb = g['tbl'][3]; db = g['dining_cy'] - 1.75                       # table edge to table edge
        p.dimline((x0 + 2.0, cb), (x0 + 2.0, db), ftin(round((db - cb) * 12)), (24, 0))
        nb = g['dining_cy'] + 1.75
        p.dimline((x0 + 2.0, nb), (x0 + 2.0, CONSOLE), ftin(round((CONSOLE - nb) * 12)), (24, 0))
    im = p.render()
    cv = Canvas(im.size[0], im.size[1]); cv.im = im; cv.d = ImageDraw.Draw(im)
    for kind, v in p.late:
        if kind == 'axis': dashdot(cv, v[0], v[1], fill=(128, 124, 118), width=1)
    for xx in (KW - 0.42, KW - 0.26): cv.line([P(xx, g['pier_old'][0]), P(xx, g['pier_old'][1])], fill=(120, 120, 120), width=2)      # glass where the pier was
    for yy in (KS - 0.42, KS - 0.26): cv.line([P(SC_WIN_FOR[1], yy), P(SC_WIN[1], yy)], fill=(120, 120, 120), width=2)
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
    e.cv.glow(e.box(a + 4, bottom - 9, b - 4, bottom - 0.5), blur=10, strength=0.42)

def oven_tower(e, a, b, seed=93, stile=0.0):
    """Rev 15 and earlier (stile 0): wall oven 18 to 47, speed oven 48 to 66. With stiles (rev 16 on): 30 in. ovens between the stiles, the stack
    raised so the speed oven head sits on the 6'-0" hood line (review 12.15.26), a 20 in. drawer below and one pair of doors above to 10'-0"."""
    e.oak(a, 4, b, 132, seed=seed); e.toe(a, b)
    if stile > 0:
        e.doors(a, b, 4, 24, 1, seed=seed + 1); e.oven(a + stile, b - stile, 24, 53); e.oven(a + stile, b - stile, 54, LINT)
        e.doors(a, b, LINT, 132, 2, seed=seed + 3)
        e.label((a + b) / 2, 36.5, 'OVEN', ls(e, 11), (230, 230, 230)); e.label((a + b) / 2, 63, 'SPEED', ls(e, 11), (230, 230, 230)); return
    e.doors(a, b, 4, 18, 1, seed=seed + 1); e.oven(a + 1.5 + stile, b - 1.5 - stile, 18, 47); e.oven(a + 1.5 + stile, b - 1.5 - stile, 48, DATUM)
    e.doors(a, b, DATUM, 84, 1, seed=seed + 2); e.doors(a, b, 84, 132, 1, seed=seed + 3)
    e.label((a + b) / 2, 30.5, 'OVEN', ls(e, 11), (230, 230, 230)); e.label((a + b) / 2, 57, 'SPEED', ls(e, 11), (230, 230, 230))

def linear(e, x0, x1, bottom=72.0):
    """Slim bronze linear pendant, underside on the 6'-0" line."""
    for px in (x0 + 5, x1 - 5): e.fill(px - 0.15, bottom + 2.5, px + 0.15, 132, K.BRONZE)
    e.fill(x0, bottom, x1, bottom + 2.5, K.BRONZE); e.cv.glow(e.box(x0 + 3, bottom - 8, x1 - 3, bottom - 0.5), blur=10, strength=0.38)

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

def display_cabinet(e, a, b, y0=4.0, y1=84.0):
    """Lower pair as a showcase: wood-lined interior, five lit glass shelves, two clear glass doors in slim bronze frames. Uppers stay solid."""
    FRM = (86, 68, 52); m = (a + b) / 2
    e.oak(a, y0, b, y1, seed=131, outline=False); wash(e.cv, e.box(a, y0, b, y1), k=0.34, col=(40, 28, 20))                    # interior in the cabinet wood, in shade
    ys = [y0 + 1.5 + i * (y1 - y0 - 3) / 5 for i in range(1, 5)]
    for yy in ys:
        e.cv.glow(e.box(a + 3, yy - 7, b - 3, yy - 0.4), color=(255, 222, 170), blur=7, strength=0.42)
        e.fill(a + 1.6, yy, b - 1.6, yy + 0.5, (196, 208, 208))
    e.cv.glow(e.box(a + 3, y1 - 9, b - 3, y1 - 2), color=(255, 222, 170), blur=7, strength=0.42)
    cols = [(226, 216, 198), (60, 54, 50), (150, 110, 76), (198, 186, 168), (112, 96, 84)]
    kinds = ['vb', 'bk', 'kv', 'vb', 'bv']                                                                                  # one object per door per shelf, centered on the door (owner 12.15: "center the pots here")
    for bi, base in enumerate([y0 + 1.6] + [yy + 0.5 for yy in ys]):
        for di, cx in enumerate(((a + m) / 2, (m + b) / 2)):
            kind = kinds[bi][di]; c_ = cols[(bi * 2 + di) % len(cols)]
            if kind == 'v': w_, h_ = 4.0 + (bi % 2) * 0.8, 7.5 + ((bi + di) % 3) * 1.2; e.cv.d.rounded_rectangle([round(v) for v in e.box(cx - w_ / 2, base, cx + w_ / 2, base + h_)], radius=int(e.k * 1.3), fill=c_)
            elif kind == 'b': w_, h_ = 8.0, 3.0; e.cv.d.pieslice([round(e.X(cx - w_ / 2)), round(e.Y(base + 2 * h_)), round(e.X(cx + w_ / 2)), round(e.Y(base))], 0, 180, fill=c_)
            else:
                h_ = 0
                for t_i, t_ in enumerate((1.4, 1.2, 1.0)): w_ = 9.0 - t_i * 0.9; e.fill(cx - w_ / 2, base + h_, cx + w_ / 2, base + h_ + t_, cols[(bi + t_i + di) % len(cols)]); h_ += t_
    wash(e.cv, e.box(a, y0, b, y1), k=0.10, col=(206, 216, 220))                                                            # the glass
    for u0, u1 in ((a, m), (m, b)):
        for bx in ((u0, y0, u0 + 1.25, y1), (u1 - 1.25, y0, u1, y1), (u0, y0, u1, y0 + 1.25), (u0, y1 - 1.25, u1, y1)): e.fill(*bx, FRM)
        e.cv.rect([round(v) for v in e.box(u0, y0, u1, y1)], outline=(48, 38, 30), width=1)
    pull_v(e, m - 2.2, 30, 54); pull_v(e, m + 1.2, 30, 54)

def espresso(e, cx, base=36.0):
    e.stainless_box(cx - 7, base, cx + 7, base + 16); e.fill(cx - 5, base + 3, cx + 5, base + 4.5, (40, 40, 42))
    e.fill(cx - 2, base + 4.5, cx + 2, base + 7, (230, 228, 224))

# ------------------------------------------------------------------ A: west wall (the hearth)
REVC = (58, 50, 44)                              # 1/2 in. shadow reveal wherever millwork meets drywall
def wall_bg(e, x0, y0, x1, y1):
    """Repaint a region as plain wall: the drywall band and returns are the wall itself, not a separate box (owner 12.15)."""
    b = [int(round(v)) for v in e.box(x0, y0, x1, y1)]
    if getattr(e, 'bg', None) is not None: e.cv.im.paste(e.bg.crop(b), (b[0], b[1]))
    else: e.fill(x0, y0, x1, y1, (246, 244, 240))

def toe_wood(e, a, b, seed=77):
    """Recessed toe kick in the cabinet wood, in shadow, running unbroken under panels and fillers."""
    if b - a < 0.5: return
    e.oak(a, 0, b, 4, seed=seed, outline=False); wash(e.cv, e.box(a, 0, b, 4), k=0.46, col=(46, 34, 26))
    e.cv.line([(e.X(a), e.Y(4)), (e.X(b), e.Y(4))], fill=(58, 44, 34), width=1)

def toe_lacq(e, a, b):
    e.fill(a, 0, b, 4, shade(LACQ8, 0.62)); e.cv.line([(e.X(a), e.Y(4)), (e.X(b), e.Y(4))], fill=shade(LACQ8, 0.45), width=1)

def elev_west(cv, ox, oy, k, g, uppers_alt=False):
    L = (JAMB - KS) * 12 + 14; e = Elev(cv, ox, oy, k, L, 132); e.wall(); e.bg = cv.im.copy()                # 14 in. of the dining window wall beyond: the north end is open
    draw_west(e, g, L, uppers_alt)
    e.ceiling_floor(); e.cut(0, 'L')
    west_labels(e, g, uppers_alt)
    return e

def _wx(g):
    xi = lambda y: (y - KS) * 12
    return dict(p0=xi(g['pantry'][0]), p1=xi(g['pantry'][1]), o1=xi(g['ovens'][1]), a0=xi(g['alcove'][0]), a1=xi(g['alcove'][1]), rs=xi(g['range'][0]), re=xi(g['range'][1]),
                f0=xi(g['fridge'][0]), f1=xi(g['fridge'][1]), z1=xi(g['freezer'][1]), nb=xi(g['nblock'][1]), b1=xi(g['broom'][1]))

def west_labels(e, g, uppers_alt=False):
    w = _wx(g); p0, p1, a0, a1, f0, f1, z1, nb, b1 = w['p0'], w['p1'], w['a0'], w['a1'], w['f0'], w['f1'], w['z1'], w['nb'], w['b1']; rc = (w['rs'] + w['re']) / 2
    s = ls(e)
    if not uppers_alt:
        if g.get('one_unit'): e.label(rc, 108, 'LACQUER', s, (110, 100, 90)); e.label(rc, 102, 'HOOD LINER', s, (110, 100, 90)); e.label(rc, 96, 'CONCEALED', s, (110, 100, 90))      # three short lines: nothing crosses a door joint
        else: e.label(rc, 108, 'LACQUER CABINETS', s, (110, 100, 90)); e.label(rc, 102, 'HOOD LINER CONCEALED', s, (110, 100, 90))
        e.label(rc, 126, 'DRYWALL BAND, 10\'-0" TO THE CEILING', s - 1, (120, 114, 106)); e.label(rc - 22, 44, 'LIMESTONE-LOOK PORCELAIN', s - 1, (120, 110, 100)); e.label(rc + 21, 56, 'POT FILLER', s - 1, (90, 84, 78))
    else:
        e.label(rc, 112, 'STONE HOOD', s, (110, 100, 90)); e.label((a0 + rc - 21) / 2, 112, 'LACQUER', s, (120, 112, 100)); e.label((rc + 21 + a1) / 2, 112, 'LACQUER', s, (120, 112, 100))
    if p1 - p0 > 1: e.label((p0 + p1) / 2, 92, 'PANTRY', s, (244, 238, 230))
    if b1 - z1 > 1: e.label((nb + b1) / 2 if g.get('hearth') == 'E' else (z1 + b1) / 2, 92, 'PANTRY' if g.get('hearth') == 'E' else 'BROOM', s, (244, 238, 230))
    e.label(f0 + (f1 - f0) / 4 if g.get('one_unit') else (f0 + f1) / 2, 100 if g.get('one_unit') else 92, 'FRIDGE', s - 1 if g.get('one_unit') else s, (244, 238, 230))      # on one leaf of the French door, clear of the joint
    if g.get('one_unit'): e.label((f0 + f1) / 2, 24, 'FREEZER', s, (244, 238, 230))
    if g.get('closet'): e.label(b1 + 12, 68, 'CLOSET', s - 2, (120, 114, 106)); e.label(b1 + 12, 62, 'FLUSH', s - 2, (120, 114, 106)); e.label(b1 + 12, 57, 'DOOR', s - 2, (120, 114, 106))
    hn = (g['hood_n'] - KS) * 12
    if z1 - f1 > 1: e.label((f1 + z1) / 2, 92, 'FRZR', s, (244, 238, 230))
    e.dim([0, a0, w['rs'], w['re']] + ([hn] if a1 - hn > 1 else []) + [a1, b1, (g['fin'][1] - KS) * 12])

def draw_west(e, g, L, uppers_alt=False):
    w = _wx(g); p0, p1, o1, a0, a1, f0, f1, z1, nb, b1 = w['p0'], w['p1'], w['o1'], w['a0'], w['a1'], w['f0'], w['f1'], w['z1'], w['nb'], w['b1']
    rs, re_ = w['rs'], w['re']; rc = (rs + re_) / 2; r1 = 0; hn = (g['hood_n'] - KS) * 12; one = g.get('one_unit', False)
    e.stone(a0, 36, a1, LINT, seed=41)                                          # limestone back wall; greige lacquer cabinets above conceal the hood liner (owner 12.15)
    ns = 2 if rs - a0 > 40 else 1                                              # drawer banks split in two once a side passes 40 in.
    nu = 2 if rs - a0 > 30 else 1                                              # lacquer side cabinets: a pair of doors once a side passes 30 in. (a 39 in. leaf is too wide to hinge)
    e.doors(a0, rs, LINT, SOF, nu, color=LACQ8); e.doors(rs, re_, LINT, SOF, 1, color=LACQ8); e.doors(re_, hn, LINT, SOF, nu, color=LACQ8);      # one level, three panels on the drawer and range lines e.fill(a0, LINT, a1, LINT + 0.6, shade(LACQ8, 0.8))
    if a1 - hn > 1: e.oak(hn, LINT, a1, SOF, seed=64); e.doors(hn, a1, LINT, SOF, 1, seed=65)      # D: walnut upper over the counter niche, part of the fridge tower
    e.cv.shadow([(e.X(a0), e.Y(LINT)), (e.X(a1), e.Y(LINT)), (e.X(a1), e.Y(LINT - 1.5)), (e.X(a0), e.Y(LINT - 1.5))], off=(0, 8), blur=8, strength=0.35)
    e.cv.glow(e.box(a0 + 4, LINT - 9, a1 - 4, LINT - 0.5), blur=10, strength=0.42)
    hw = (rs - a0) / ns
    for j in range(ns): e.drawers(a0 + j * hw, a0 + (j + 1) * hw, n=3, seed=5 + 2 * j)
    e.counter(a0, rs); e.range36(rs)
    for j in range(ns): e.drawers(re_ + j * hw, re_ + (j + 1) * hw, n=3, seed=6 + 2 * j)
    if a1 - hn > 1: e.drawers(hn, a1, n=3, seed=12)
    e.counter(re_, a1)
    pz = 52.0; e.cv.d.ellipse((e.X(rc) - 1.4 * e.k, e.Y(pz) - 1.4 * e.k, e.X(rc) + 1.4 * e.k, e.Y(pz) + 1.4 * e.k), fill=(70, 70, 72))
    e.cv.line([(e.X(rc), e.Y(pz)), (e.X(rc + 10), e.Y(pz)), (e.X(rc + 10), e.Y(pz - 2.5))], fill=(70, 70, 72), width=max(2, int(e.k * 0.45)))
    e.oak(r1, 0, p0, 132, seed=60); e.oak(o1, 0, a0, 132, seed=61)
    if p1 - p0 > 1: tall_doors(e, p0, p1, seed=90); pull_v(e, p1 - 3.0, 30, 54)
    oven_tower(e, p1, o1, stile=g.get('oven_stile', 0.0))
    if one:                                                                    # one 36 in. unit: French door fridge over two freezer drawers
        tall_doors(e, f0, f1, n_low=2, n_up=2, low=(34, 84), seed=11); e.doors(f0, f1, 4, 19, 1, seed=15); e.doors(f0, f1, 19, 34, 1, seed=16)      # French door: an 18 in. leaf leaves 30 in. of the 48 in. aisle
        fm = (f0 + f1) / 2; pull_v(e, fm - 3.0, 44, 68); pull_v(e, fm + 2.0, 44, 68)
        for yy in (16.5, 31.5): e.fill(f0 + 9, yy, f1 - 9, yy + 1, (92, 78, 62))
    else: tall_doors(e, f0, f1, seed=11); pull_v(e, f0 + 2.0, 30, 54)               # fridge hinged north: pull on the south edge
    if z1 - f1 > 1: tall_doors(e, f1, z1, seed=14); pull_v(e, f1 + 2.0, 30, 54)
    e.oak(a1, 0, f0, 132, seed=62)
    if g.get('hearth') == 'E': e.oak(z1, 0, nb, 132, seed=63); tall_doors(e, nb, b1, seed=88); pull_v(e, nb + 2.0, 30, 54)      # E: tall walnut cabinet north of the fridge
    elif b1 - z1 > 0.5: e.oak(z1, 0, b1, 132, seed=63) if g.get('hearth', 'r15') != 'r15' else tall_doors(e, z1, b1, seed=88)                                              # broom closet: one more door in the same run, same 1/8 in. joints (owner 12.15: no separator)   # shadow joint, touch latch   # broom closet, in the tower plane
    for x in (a0, a1): e.cv.line([(e.X(x), e.Y(0)), (e.X(x), e.Y(SOF))], fill=shade(K.OAK, 0.5), width=1)
    toe_wood(e, r1, rs); toe_wood(e, re_, b1)
    fn = (g['fin'][1] - KS) * 12
    if L > b1 + 1:                                                             # dining window wall beyond
        e.fill(fn, 0, L, 132, (236, 234, 230))                                 # the dining window wall, beyond
        WJ = (g['pier_new'][1] - KS) * 12
        if L > WJ + 10: e.window(WJ, L, 6, 108)
    wall_bg(e, r1, SOF, min(fn, L), 132); wall_bg(e, b1 + 0.5, 0, min(fn, L), SOF)                       # band and return: one drywall surface, the wall itself
    e.fill(r1, SOF - 0.5, min(b1 + 0.5, L), SOF, REVC); e.fill(b1, 0, min(b1 + 0.5, L), SOF, REVC)        # 1/2 in. shadow reveal, top and north end
    if L > fn: e.cv.line([(e.X(fn), e.Y(0)), (e.X(fn), e.Y(132))], fill=(150, 146, 140), width=1)       # outside corner of the return
    if g.get('closet'):                                                        # C: flush painted door in the drywall, 18 in. leaf, head on the cabinet line
        d0, d1 = b1 + 3.0, b1 + 21.0; lw_ = max(1, round(e.k * 0.22))
        for a_, b_ in (((d0, 0.5), (d0, SOF)), ((d1, 0.5), (d1, SOF)), ((d0, SOF), (d1, SOF))): e.cv.line([(e.X(a_[0]), e.Y(a_[1])), (e.X(b_[0]), e.Y(b_[1]))], fill=(150, 145, 138), width=lw_)

# ------------------------------------------------------------------ F: the view from the east aisle and the foyer: island in front of the hearth
def elev_hero(cv, ox, oy, k, g):
    YN = g['yn']; L = (YN - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall(); e.bg = cv.im.copy()
    xi = lambda y: (y - KS) * 12
    draw_west(e, g, L)
    wash(cv, e.box(0, 0, L, 132), k=0.16)
    x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']; i0, i1 = xi(y0), xi(y1); t1 = xi(ty1)
    drum_leg(e, xi(g['drum'][1]), g['drum'][2] * 12)
    cv.shadow([(e.X(i1), e.Y(28)), (e.X(t1), e.Y(28)), (e.X(t1), e.Y(27)), (e.X(i1), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    e.stone(i1, 28, t1, 30, seed=71); e.fill(i1, 27.6, t1, 28, (150, 140, 128))
    e.chair_side(xi(g['seats'][1][1]), 'L', color=LEATHER)                                         # north seat, side on
    # island: stone ends and top, reeded oak face, bronze plinth with a light line under it
    cv.shadow([(e.X(i0), e.Y(36)), (e.X(i1), e.Y(36)), (e.X(i1), e.Y(0)), (e.X(i0), e.Y(0))], off=(0, 8), blur=10, strength=0.25)
    e.stone(i0, 0, i0 + 2, 36, seed=72); e.stone(i1 - 2, 0, i1, 36, seed=73)
    e.fill(i0 + 2, 0, i1 - 2, 4, K.BRONZE); cv.glow(e.box(i0 + 4, 0.2, i1 - 4, 1.4), blur=5, strength=0.5)
    e.oak(i0 + 2, 4, i1 - 2, 33, seed=30)                                                 # flat wood face behind the stools (owner 12.15 savings)
    n = 4; w_ = (i1 - i0 - 4) / n
    for j in range(1, n): e.reveal_v(i0 + 2 + j * w_, 4, 33)
    e.stone(i0, 33, i1, 36, seed=77); e.fill(i0, 33, i1, 33.3, (196, 188, 176))
    cx = xi(g['rcl']); cv.line([(e.X(cx), e.Y(36)), (e.X(cx), e.Y(50)), (e.X(cx - 6), e.Y(50)), (e.X(cx - 6), e.Y(46))], fill=(70, 70, 72), width=3)
    for sx_, sy_, _f in g['seats'][2:]: e.chair_back(xi(sy_), color=LEATHER)                         # two east seats, nearest
    for sx_, sy_ in g['stools']:                                                      # three counter stools at the overhang
        c_ = xi(sy_); e.fill(c_ - 7.5, 24, c_ + 7.5, 26.5, shade(LEATHER, 0.85)); e.fill(c_ - 7.5, 26.5, c_ + 7.5, 31, LEATHER)
        for lx in (c_ - 7, c_ + 6.2): e.fill(lx, 0, lx + 0.8, 24, STEELK)
        e.fill(c_ - 7, 8, c_ + 7, 8.7, STEELK)
    linear(e, (i0 + i1) / 2 - 36, (i0 + i1) / 2 + 36); linear(e, (i1 + t1) / 2 - 21, (i1 + t1) / 2 + 21)
    e.ceiling_floor(); e.cut(0, 'L')
    e.dim([0, i0, i1, t1])
    return e

# ------------------------------------------------------------------ B: island and table, looking east (east wall beyond, washed)
def elev_island(cv, ox, oy, k, g):
    YN = g['yn']; L = (YN - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall((250, 249, 246)); e.bg = cv.im.copy()
    xn = lambda y: (YN - y) * 12
    east_wall(e, g, YN, beyond=True)
    wash(cv, e.box(0, 0, L, 132))
    x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    for sx_, sy_, _f in g['seats'][2:]: e.chair_front(xn(sy_), color=LEATHER)                        # two east seats, beyond the table
    t0, t1 = xn(ty1), xn(ty0)
    drum_leg(e, xn(g['drum'][1]), g['drum'][2] * 12)
    cv.shadow([(e.X(t0), e.Y(28)), (e.X(t1), e.Y(28)), (e.X(t1), e.Y(27)), (e.X(t0), e.Y(27))], off=(0, 6), blur=5, strength=0.3)
    e.stone(t0, 28, t1, 30, seed=71); e.fill(t0, 27.6, t1, 28, (150, 140, 128))
    e.chair_side(xn(g['seats'][1][1]), 'R', color=LEATHER)                                         # north seat, side on
    i0, i1 = xn(y1), xn(y0)
    e.stone(i0, 0, i0 + 2, 36, seed=72); e.stone(i1 - 2, 0, i1, 36, seed=73); e.fill(i0 + 2, 0, i1 - 2, 4, K.BRONZE); cv.glow(e.box(i0 + 4, 0.2, i1 - 4, 1.4), blur=5, strength=0.5)
    q0, q1 = xn(g['pull'][1]), xn(g['pull'][0]); w0, w1 = xn(g['dw'][1]), xn(g['dw'][0]); s0, s1 = xn(g['sinkbase'][1]), xn(g['sinkbase'][0])
    r0, r1 = xn(g['trash'][1]), xn(g['trash'][0]); d0, d1 = xn(g['drawS'][1]), xn(g['drawS'][0])
    e.doors(q0, q1, 4, 33.5, 1, seed=79); e.doors(w0, w1, 4, 33.5, 1, seed=78); e.doors(s0, s1, 4, 33.5, 2, seed=75); e.doors(r0, r1, 4, 33.5, 1, seed=76); e.drawers(d0, d1, top=34, n=3, seed=74)
    e.gola(q0, d0, 34); e.stone(i0, 33, i1, 36, seed=77); e.fill(i0, 33, i1, 33.3, (196, 188, 176))
    e.fill(i0 + 2, 0, i1 - 2, 4, K.BRONZE); cv.glow(e.box(i0 + 4, 0.2, i1 - 4, 1.4), blur=5, strength=0.5)
    cx = (s0 + s1) / 2; cv.line([(e.X(cx), e.Y(36)), (e.X(cx), e.Y(50)), (e.X(cx + 6), e.Y(50)), (e.X(cx + 6), e.Y(46))], fill=(70, 70, 72), width=3)
    linear(e, (i0 + i1) / 2 - 36, (i0 + i1) / 2 + 36); linear(e, (t0 + t1) / 2 - 21, (t0 + t1) / 2 + 21)
    e.ceiling_floor(); e.cut(L, 'R')
    s = ls(e)
    for a, b, t in ((w0, w1, 'DW'), (s0, cx, 'SINK'), (r0, r1, 'TRASH')): e.label((a + b) / 2, 22, t, s, (60, 50, 40))
    e.label(cx + 3, 116, 'RANGE AXIS', s, (170, 120, 100), anchor='lm')
    e.label(xn(sum(g['open']) / 2), 62, 'SCULLERY', s - 1, (130, 124, 116)); e.label(xn(sum(g['open']) / 2), 57, 'OPENING', s - 1, (130, 124, 116))
    C.dashed(cv, [(e.X(cx), e.Y(132)), (e.X(cx), e.Y(110))], dash=8, gap=5, fill=(170, 120, 100), width=max(1, round(cv.pxs)))
    e.dim([t0, t1, q1, w1, s1, r1, d1, i1, L])
    return e

# ------------------------------------------------------------------ C: south wall, looking south from the walkway (cut at y 23.3)
def elev_south(cv, ox, oy, k, g):
    L = (KE - KW) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall()
    xr = lambda x: (KE - x) * 12
    w0 = xr(g['win_e']); w1 = xr(g['win_w']); wm = xr(g['win_m'])                                # 10'-0" window, mullion on the island centerline
    # oak wainscot set out from the window mullion: 3 panels to the east wall, the same module west of it
    mod = wm / 3; xs = [0, mod, 2 * mod, wm]; x = wm
    while x + mod < L: x += mod; xs.append(x)
    xs.append(L)
    e.fill(0, 0, L, 132, (229, 220, 205))                                        # limestone-tone plaster, floor to ceiling (owner 12.15): no wainscot, no band
    e.window(w0, w1, 72, 96, (wm,))
    tl = xr(KW + TD)
    cut_block(e, tl, L, 0, 132)                                                        # oven tower, in section
    e.cv.line([(e.X(tl), e.Y(SOF)), (e.X(L), e.Y(SOF))], fill=(120, 116, 110), width=max(1, round(e.k * 0.2)))      # cabinet top at 10'-0", drywall band above
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    s = ls(e)
    e.label((w0 + wm) / 2, 84, 'WINDOW, SILL 6\'-0"', s, (90, 96, 100)); e.label((wm + w1) / 2, 84, 'MULLION ON ISLAND CENTERLINE', s - 1, (90, 96, 100)); e.label(mod * 1.5, 36, 'LIMESTONE-TONE', s, LBL); e.label(mod * 1.5, 31, 'PLASTER', s, LBL)
    e.label((xs[0] + xs[1]) / 2, 69, '', s - 1, (120, 110, 100))
    e.label((tl + L) / 2, 66, 'TOWER', s, (240, 240, 240)); e.label((tl + L) / 2, 60, 'IN SECTION', s - 1, (240, 240, 240))
    e.dim([0, w0, wm, w1, tl, L])
    return e

# ------------------------------------------------------------------ D: east wall, looking east (niche and scullery door)
def east_wall(e, g, YN, beyond=False):
    xn = lambda y: (YN - y) * 12
    n0, n1 = xn(NICHE[3]), xn(g['coffee'][0]); w0, w1 = xn(g['wine'][1]), xn(g['wine'][0]); c0, c1 = xn(g['coffee'][1]), xn(g['coffee'][0])
    o0, o1 = xn(g['open'][1]), xn(g['open'][0]); jb = xn(JAMB); sw = xn(KS)
    # oak wainscot and stone band wrap from the south wall; 1 panel south of the opening, 3 between the opening and the niche
    rec = xn(g['ewall'][0])
    # oak cabinets recessed flush with the wall, continuing the niche; the wall is left open from there to the scullery door
    c_a, c_b = n1, rec; cw_ = (c_b - c_a) / 2
    for j in range(2):
        tall_doors(e, c_a + j * cw_, c_a + (j + 1) * cw_, seed=110 + j)
    display_cabinet(e, c_a, c_b)
    # niche: oak-framed, stone-lined coffee bay, wine column
    e.oak(n0, 0, n1, 132, seed=101)
    e.cv.shadow([(e.X(n0), e.Y(132)), (e.X(n0 + 1.5), e.Y(132)), (e.X(n0 + 1.5), e.Y(0)), (e.X(n0), e.Y(0))], off=(4, 0), blur=6, strength=0.35)
    wine_column(e, w0, w1)
    e.doors(w0, w1, 84, 132, 1, seed=104); e.fill(w1, 4, c0, 132, shade(K.OAK, 0.8))
    e.drawers(c0, c1, n=2, seed=102); e.counter(c0, c1)
    e.stone(c0, 36, c1, 84, seed=95)
    for yy in (DATUM, 76):
        e.cv.shadow([(e.X(c0), e.Y(yy)), (e.X(c1), e.Y(yy)), (e.X(c1), e.Y(yy - 1)), (e.X(c0), e.Y(yy - 1))], off=(0, 5), blur=4, strength=0.3)
        e.oak(c0, yy, c1, yy + 1.5, seed=97); e.fill(c0, yy, c1, yy + 0.35, (150, 140, 128)); e.cv.glow(e.box(c0 + 2, yy - 6, c1 - 2, yy - 0.5), blur=6, strength=0.35)
    espresso(e, (c0 + c1) / 2 + 4)
    e.doors(c0, c1, 84, 132, 2, seed=103)
    toe_wood(e, n0, rec)
    wall_bg(e, n0 - 0.5, SOF, rec + 0.5, 132)                                                             # the wall above the recess is the wall
    e.fill(n0 - 0.5, SOF - 0.5, rec + 0.5, SOF, REVC); e.fill(n0 - 0.5, 0, n0, SOF, REVC); e.fill(rec, 0, rec + 0.5, SOF, REVC)      # 1/2 in. shadow reveal on three sides
    # scullery opening, open: the scullery beyond in light line (east run counter, DW, open shelves)
    e.cv.gradient_v(e.box(o0, 0, o1, 96), (214, 210, 204), (232, 229, 224))
    gl = (160, 154, 146)
    for x in (o0, o1): e.fill(x - 0.5, 0, x + 0.5, 96, (150, 144, 136))
    e.fill(o0, 96, o1, 97, (150, 144, 136))
    if not beyond:
        s = ls(e)
        e.label((w0 + w1) / 2, 76, 'WINE', s, (240, 230, 220)); e.label((c0 + c1) / 2 - 2, 59, 'COFFEE, BAR', s - 1, (90, 80, 70))
        e.label((o0 + o1) / 2, 62, 'OPENING,', s - 1, (96, 90, 84)); e.label((o0 + o1) / 2, 58, 'SCULLERY BEYOND', s - 1, (96, 90, 84))
        e.label(c_a + cw_ / 2, 106, 'DISPLAY', s - 1, (244, 238, 230)); e.label(c_a + cw_ / 2, 101, 'GLASS BELOW', s - 1, (244, 238, 230)); e.label((rec + o0) / 2, 104, 'DRYWALL', s - 1, (120, 112, 104)); e.label((o1 + sw) / 2, 104, 'DRYWALL', s - 1, (120, 112, 104))

def elev_east(cv, ox, oy, k, g):
    YN = JAMB; L = (YN - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall(); e.bg = cv.im.copy()
    east_wall(e, g, YN)
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    xn = lambda y: (YN - y) * 12
    e.dim([0, xn(NICHE[3]), xn(g['wine'][0]), xn(g['coffee'][0]), xn(g['ewall'][0]), xn(g['open'][1]), xn(g['open'][0]), L])
    return e

# ------------------------------------------------------------------ E: scullery south wall, looking south
def elev_scullery(cv, ox, oy, k, g):
    sc0, _, sc1, _ = SCUL; L = (sc1 - sc0) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall(SCP)
    xr = lambda x: (sc1 - x) * 12
    e.stone(0, 36, L, 72, seed=55); e.window(xr(SC_WIN[1]), xr(SC_WIN[0]), 72, 96)
    tl = xr(g['sc_tall_x']); f1 = xr(g['sc_run_end']); d0, d1 = xr(g['sc_dw'][1]), xr(g['sc_dw'][0]); s0, s1 = xr(g['sc_sink'][1]), xr(g['sc_sink'][0])
    t0, t1 = xr(g['sc_trash'][1]), xr(g['sc_trash'][0]); y0, y1 = xr(g['sc_tray'][1]), xr(g['sc_tray'][0])
    toe_lacq(e, 0, L); e.doors(0, d0, 4, 33.5, 1, color=LACQ8)
    e.doors(d0, d1, 4, 33.5, 1, color=LACQ8); e.doors(s0, s1, 4, 33.5, 2, color=LACQ8); e.doors(t0, t1, 4, 33.5, 1, color=LACQ8); e.doors(y0, y1, 4, 33.5, 1, color=LACQ8)
    e.gola(0, y1, 34.75); e.counter(0, L)
    sx = (s0 + s1) / 2; cv.line([(e.X(sx), e.Y(36)), (e.X(sx), e.Y(52)), (e.X(sx + 6), e.Y(52)), (e.X(sx + 6), e.Y(48))], fill=(70, 70, 72), width=3)
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    s = ls(e)
    for a, b, t in ((d0, d1, 'DW'), (s0, sx, 'SINK'), (t0, t1, 'TRASH')): e.label((a + b) / 2, 22, t, s, (60, 50, 40))
    e.label(L * 0.24, 58, 'PORCELAIN SPLASH', s - 1, (120, 110, 100))
    e.dim([0, d0, d1, s1, t1, L])
    return e

# ------------------------------------------------------------------ G, H, J: the other three scullery walls (owner 12.15: "you missed some in the scullery")
PLAS = (231, 220, 203)                          # limestone-tone plaster
SCP = (236, 230, 219)                           # scullery paint, color-matched to the plaster
SC_N = 30.30                                    # back of the pantry (north wall face)

def sc_band(e, a, b):
    e.fill(a, SOF, b, 132, SCP); e.fill(a, SOF - 0.5, b, SOF, REVC)

def counter_section(e, a, b, wall):
    """The scullery sink counter cut in section: 24 in. carcass, lacquer front, toe set back, stone top 25-3/4 in. deep, splash to 6'-0" on the wall."""
    sg = 1 if wall == 'R' else -1; w = b if wall == 'R' else a
    def bx(d0, d1, y0, y1, col, outline=None):
        xa, xb = w - sg * d0, w - sg * d1; e.fill(min(xa, xb), y0, max(xa, xb), y1, col, outline=outline)
    bx(0, 21, 0, 4, shade(LACQ8, 0.62)); bx(0, 24, 4, 34.75, (196, 192, 186), (120, 116, 110)); bx(24, 24.75, 4, 34.75, LACQ8, (120, 116, 110))
    bx(0, 0.75, 36, 72, LIME, (150, 140, 128)); bx(0, 25.75, 34.75, 36, LIME, (120, 112, 100))

def elev_sc_north(cv, ox, oy, k, g):
    sc0, _, sc1, _ = SCUL; L = (sc1 - sc0) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall(SCP)
    px = (g['pan_x'] - sc0) * 12; n = 4; w = (L - px) / n
    toe_lacq(e, px, L); e.doors(px, L, 4, 84, n, color=LACQ8); e.doors(px, L, 84, SOF, n, color=LACQ8)
    for j in range(n): pull_v(e, px + j * w + (w - 3.0 if j % 2 == 0 else 2.0), 30, 54)             # two pairs, pulls at the meeting edges
    sc_band(e, px, L)
    e.cv.shadow([(e.X(px), e.Y(132)), (e.X(px + 1.5), e.Y(132)), (e.X(px + 1.5), e.Y(0)), (e.X(px), e.Y(0))], off=(5, 0), blur=6, strength=0.35)
    e.fill(0, 0, px, 132, SCP); e.cv.line([(e.X(px), e.Y(0)), (e.X(px), e.Y(132))], fill=(110, 104, 96), width=2)      # back of the kitchen recess, 26 in. in front of the pantry
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    s = ls(e)
    e.label(px + 1.5 * w, 104, 'PANTRY', s, (110, 100, 90)); e.label(px + 1.5 * w, 98, 'LACQUER', s - 1, (110, 100, 90)); e.label((px + L) / 2, 126, 'DRYWALL BAND', s - 1, (120, 114, 106))
    e.label(px / 2, 70, 'PAINTED', s - 1, (120, 112, 104)); e.label(px / 2, 65, 'DRYWALL', s - 1, (120, 112, 104)); e.label(px / 2, 56, 'BACK OF', s - 1, (140, 132, 124)); e.label(px / 2, 51, 'RECESS', s - 1, (140, 132, 124))
    e.dim([0, px] + [px + j * w for j in range(1, n + 1)])
    return e

def elev_sc_east(cv, ox, oy, k, g):
    L = (SC_N - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall(PLAS)
    xn = lambda y: (SC_N - y) * 12; pf = xn(SCUL[3]); cf = xn(KS + CD)
    e.cv.glow(e.box(pf + 4, 119, L - 4, 129), blur=9, strength=0.5); e.fill(pf - 8, 132, L + 8, 141, (255, 255, 255))      # LED wash from a ceiling slot; nothing above the ceiling line
    cut_block(e, 0, pf, 0, SOF); cut_block(e, 0, pf, SOF, 132)
    counter_section(e, cf, L, 'R')
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    s = ls(e); mid = (pf + cf) / 2
    e.label(mid, 68, 'LIMESTONE-TONE PLASTER', s, LBL); e.label(mid, 62, 'FLOOR TO CEILING', s - 1, LBL); e.label(mid, 114, 'LED WASH FROM A CEILING SLOT', s - 1, (140, 120, 90))
    e.label(pf / 2, 66, 'PANTRY', s - 1, (90, 86, 80)); e.label(pf / 2, 61, 'IN SECTION', s - 1, (90, 86, 80)); e.label(pf / 2, 126, 'BAND', s - 1, (90, 86, 80))
    e.label((cf + L) / 2 - 1, 20, 'COUNTER', s - 1, (90, 86, 80)); e.label((cf + L) / 2 - 1, 15, 'IN SECTION', s - 1, (90, 86, 80))
    e.dim([0, pf, cf, L])
    return e

def elev_sc_west(cv, ox, oy, k, g):
    L = (SC_N - KS) * 12; e = Elev(cv, ox, oy, k, L, 132); e.wall(SCP)
    xi = lambda y: (y - KS) * 12; cf = xi(KS + CD); o0, o1 = xi(g['open'][0]), xi(g['open'][1]); rb = xi(g['ewall'][0] - 0.33); pf = xi(SCUL[3])
    e.cv.gradient_v(e.box(o0, 0, o1, 96), (214, 210, 204), (232, 229, 224))                             # FOR's opening, no door: the kitchen beyond
    for x in (o0, o1): e.fill(x - 0.5, 0, x + 0.5, 96, (150, 144, 136))
    e.fill(o0, 96, o1, 97, (150, 144, 136))
    e.cv.shadow([(e.X(rb - 1.5), e.Y(132)), (e.X(rb), e.Y(132)), (e.X(rb), e.Y(0)), (e.X(rb - 1.5), e.Y(0))], off=(-5, 0), blur=6, strength=0.35)
    e.fill(rb, 0, pf, 132, SCP); e.cv.line([(e.X(rb), e.Y(0)), (e.X(rb), e.Y(132))], fill=(110, 104, 96), width=2)      # back of the kitchen recess, 25 in. into the room
    cut_block(e, pf, L, 0, SOF); cut_block(e, pf, L, SOF, 132)
    counter_section(e, 0, cf, 'L')
    e.ceiling_floor(); e.cut(0, 'L'); e.cut(L, 'R')
    s = ls(e)
    e.label((o0 + o1) / 2, 62, 'OPENING,', s - 1, (96, 90, 84)); e.label((o0 + o1) / 2, 57, 'KITCHEN BEYOND', s - 1, (96, 90, 84))
    e.label((o1 + rb) / 2, 110, 'PAINTED', s - 1, (120, 112, 104)); e.label((o1 + rb) / 2, 105, 'DRYWALL', s - 1, (120, 112, 104))
    e.label((rb + pf) / 2, 70, 'BACK OF', s - 1, (120, 112, 104)); e.label((rb + pf) / 2, 65, 'RECESS', s - 1, (120, 112, 104))
    e.label((pf + L) / 2, 66, 'PANTRY', s - 1, (90, 86, 80)); e.label((pf + L) / 2, 61, 'IN SECTION', s - 1, (90, 86, 80)); e.label((pf + L) / 2, 126, 'BAND', s - 1, (90, 86, 80))
    e.label(cf / 2 + 1, 20, 'COUNTER', s - 1, (90, 86, 80)); e.label(cf / 2 + 1, 15, 'IN SECTION', s - 1, (90, 86, 80))
    e.dim([0, o0, o1, rb, pf, L])
    return e

def vdim(e, ys, off=22, sz=12):
    """Vertical dimension string outside the left end of an elevation: floor to ceiling, one tick per height."""
    f = e.cv.pxs; xb = e.X(0) - 5 * e.k - off * f
    e.cv.line([(xb, e.Y(ys[0])), (xb, e.Y(ys[-1]))], fill=(90, 90, 90), width=1)
    for y in ys: e.cv.line([(xb - 5 * f, e.Y(y)), (xb + 5 * f, e.Y(y))], fill=(90, 90, 90), width=1)
    for a, b in zip(ys, ys[1:]):
        if e.Y(a) - e.Y(b) > 16 * f: e.cv.text((xb - 8 * f, (e.Y(a) + e.Y(b)) / 2), ftin(b - a), sz, (70, 70, 70), anchor='rm')

def elev_img(fn, L, g, k=3.4, **kw):
    cv = Canvas(int((L + 40) * k), int((132 + 34) * k), (255, 255, 255)); cv.pxs = k / 3.4
    fn(cv, 20 * k, (132 + 10) * k, k, g, **kw); return cv.im

def island_len(g): return (g['yn'] - KS) * 12

# ------------------------------------------------------------------ lighting plan (proposal)
def lights(g):
    tf = KW + TD; x0, y0, x1, y1 = g['isl']; cx, cy = g['dining_cx'], g['dining_cy']; ys = (20.6, 23.6, 26.435, 29.3, 32.3, 35.0, 37.85)                # both aisle rows run the full length: freezer, broom closet and the foyer threshold are lit (audit 12.15)
    dxw = cx - (tf + 2.0)                                                                  # dining pair sits on the west aisle line
    D = [(tf + 2.0, y) for y in ys] + [(x1 + 2.4, y) for y in ys] + [(cx + sx, cy + sy) for sx in (-dxw, dxw) for sy in (-3.3, 3.3)]
    sc = (SCUL[0] + SCUL[2]) / 2; pc = (g['pan_x'] + SCUL[2]) / 2                 # scullery: three over the counter edge (light on the work, not behind you), two washing the pantry
    D += [(sc + d_, KS + CD - 0.3) for d_ in (-2.6, 0.0, 2.6)] + [(pc - 1.65, SCUL[3] - 2.0), (pc + 1.65, SCUL[3] - 2.0)]
    L = [((KW + TD - 0.15, g['alcove'][0] + 0.3), (KW + TD - 0.15, g['alcove'][1] - 0.3)), ((x0 + 0.3, y0 + 0.4), (x0 + 0.3, y1 - 0.4)), ((x1 - 1.2, y0 + 0.4), (x1 - 1.2, y1 - 0.4)),
         ((NICHE[2] - 0.3, g['coffee'][0] + 0.2), (NICHE[2] - 0.3, g['coffee'][1] - 0.2)), ((NICHE[2] - 0.3, g['wine'][0] + 0.2), (NICHE[2] - 0.3, g['wine'][1] - 0.2)),
         ((KW + TD + 0.2, KS + 0.25), (KE - 0.2, KS + 0.25)), ((SCUL[0] + 0.3, KS + 0.25), (SCUL[2] - 0.3, KS + 0.25)),
         ((SCUL[2] - 0.25, KS + CD + 0.2), (SCUL[2] - 0.25, SCUL[3] - 0.2))]                # scullery east plaster wall: ceiling slot wash, the wall seen through the doorway
    return dict(D=D, L=L, P=[((x0 + 2.0, a_), (x0 + 2.0, b_)) for a_, b_ in g['linears']], C=(cx, cy))

def lighting_plan(g):
    im, _ = plan(g, show_dims=False, show_marks=False); cv = Canvas(im.size[0], im.size[1]); cv.im = im; cv.d = ImageDraw.Draw(im); F_ = lights(g); AMB = (196, 120, 30)
    for a, b in F_['L']: C.dashed(cv, [P(*a), P(*b)], dash=7, gap=5, fill=AMB, width=4)
    for a, b in F_['P']: cv.line([P(*a), P(*b)], fill=(40, 38, 36), width=9); cv.line([P(*a), P(*b)], fill=AMB, width=3)
    q = P(*F_['C'])
    for r_ in (30, 20): cv.d.ellipse((q[0] - r_, q[1] - r_, q[0] + r_, q[1] + r_), outline=AMB, width=4)      # chandelier over the dining table
    for x_, y_ in F_['D']:
        q = P(x_, y_); cv.d.ellipse((q[0] - 9, q[1] - 9, q[0] + 9, q[1] + 9), fill=(255, 255, 255), outline=(30, 30, 30), width=2); cv.line([(q[0] - 9, q[1]), (q[0] + 9, q[1])], fill=(30, 30, 30), width=1); cv.line([(q[0], q[1] - 9), (q[0], q[1] + 9)], fill=(30, 30, 30), width=1)
    return cv.im

# ------------------------------------------------------------------ numbers, from the geometry
def metrics(g):
    tf = KW + TD; x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    inch = lambda ft: round(ft * 12)
    rg = (KW + RANGE_D, g['rcl']); sk = (x0, g['rcl']); fr = (tf, sum(g['fridge']) / 2)
    d = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    legs_raw = (d(rg, sk), d(sk, fr), d(fr, rg))
    seat_back = ty1 + 0.75 + 0.8; din_s = g['dining_cy'] - 1.75 - 0.62 - 0.8; din_n = g['dining_cy'] + 1.75 + 0.62 + 0.8
    dx0 = g['dining_cx'] - g['dining_len'] / 2; dx1 = g['dining_cx'] + g['dining_len'] / 2
    m = dict(legs=tuple(round(v, 2) for v in legs_raw), tri=round(sum(legs_raw), 1), aisle=inch(x0 - tf), aisle_counter=inch(x0 - (KW + TD)),
             east_aisle=inch(KE - x1), south_pass=round((y0 - KS) * 12 * 2) / 2, island=(inch(x1 - x0), inch(y1 - y0)), table=(inch(tx1 - tx0), inch(ty1 - ty0)),
             island_off_range=round(abs((y0 + y1) / 2 - g['rcl']) * 12, 2), island_past_hearth=round((g['alcove'][0] - y0) * 12, 1),
             seats_to_dining=inch(din_s - seat_back), table_to_dining_chairs=inch(din_s - ty1), dining_table_to_seats=inch((g['dining_cy'] - 1.75) - seat_back),
             dining_to_console=inch(CONSOLE - din_n), dining_west=inch(dx0 - KW), dining_east=inch(KE - dx1),
             dining_shift_win=round((g['dining_cy'] - sum(C.WIN_W) / 2) * 12), dining_vs_foyer=round((g['dining_cy'] - sum(C.FOYER) / 2) * 12),
             block_in=(g['sblock'][1] - g['sblock'][0]) * 12, alcove=inch(g['alcove'][1] - g['alcove'][0]), base=inch(g['baseS'][1] - g['baseS'][0]),
             broom=inch(g['broom'][1] - g['broom'][0]), sink_on_range=round(abs(sum(g['sinkbase']) / 2 - g['rcl']) * 12, 2),
             lintel_reveal=0, lintel_clear=LINT - 36, lintel_sf=round((g['alcove'][1] - g['alcove'][0]) * ((132 - LINT) / 12 + TD), 1),
             sc_sink_off=round((sum(g['sc_sink']) / 2 - SC_WIN_C) * 12, 2), sc_clear=(inch(SCUL[2] - SCUL[0]), inch(SCUL[3] - (KS + CD))),
             sc_counter=inch(SCUL[2] - SCUL[0]), sc_tall_len=inch(g['sc_tall'][1] - g['sc_tall'][0]), sc_drawers=inch(g['sc_tray'][1] - g['sc_tray'][0]),
             pantry_w=inch(SCUL[2] - g['pan_x']), pantry_lost=inch(g['pan_x'] - SCUL[0]), open_wall=round((g['ewall'][0] - OPEN_FOR[1]) * 96) / 8, sc_draw=inch(g['sc_draw'][1] - g['sc_draw'][0]), pantry_bay_clear=inch(SCUL[3] - g['sc_tall'][1]),
             ewall_len=round((g['ewall'][1] - g['ewall'][0]) * 96) / 8, ewall_aisle=inch(g['ewall_x'] - x1), win_short=round((g['win_w'] - WIN_S[0]) * 12), niche=(round((NICHE[3] - g['ewall'][0]) * 24) / 2, inch(NICHE[2] - NICHE[0])), door4=round((g['ewall'][1] - g['ewall'][0]) * 12) / 2, rec_ext=inch(NICHE[1] - g['ewall'][0]), wall_s=round((OPEN_FOR[0] - KS) * 24) / 2, axis_off=round(abs(g['ewall'][0] - g['rcl']) * 12, 1),
             wine=inch(g['wine'][1] - g['wine'][0]), coffee=inch(g['coffee'][1] - g['coffee'][0]), seat_e_to_wall=inch(KE - (x1 + 0.75 + 0.8)), seat_n=inch((tx1 - tx0) / 2), seat_e=24, sc_trash=inch(g['sc_trash'][1] - g['sc_trash'][0]), sc_win_move=round((SC_WIN[0] - SC_WIN_FOR[0]) * 12), sc_win_gap=round((SC_WIN[0] - KE) * 24) / 2, tables_e2e=inch((g['dining_cy'] - 1.75) - ty1), dining_e2c=inch(CONSOLE - (g['dining_cy'] + 1.75)), win_off=round(abs(g['dining_cy'] - (g['pier_new'][1] + g['pier_old'][1]) / 2) * 12), west_mill=inch(g['broom'][1] - KS), broom_to_jamb=inch(JAMB + 2.1 / 12 - g['broom'][1]), north_longer=inch(g['broom'][1] - g['nblock'][1]),
             fridge_open_to_table=inch(x0 - (tf + LEAF)), tray=inch(g['sc_tray'][1] - g['sc_tray'][0]),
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
    for kk in ('broom', 'sblock', 'alcove', 'range', 'nblock', 'isl', 'tbl', 'rcl', 'sc_dw', 'sc_trash', 'ewall'): print(kk, g[kk])
