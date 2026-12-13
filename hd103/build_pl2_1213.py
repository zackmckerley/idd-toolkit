"""2191 SW 23rd St (HD103): PL-2, 8' pool, summer kitchen and outdoor dining on FOR's 12.11.26 first floor.
    python3 hd103/pool_1213.py FOR_P3.png LAYDIR ; python3 hd103/build_pl2_1213.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.13.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'POOL, KITCHEN, DINING')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'")
exec(src)
P = 36.98; Y0 = 3474; X0PX = 1459
LINE = (0.6, 0.6, 0.6)


sh = S(doc); sh.frame2(['FIRST FLOOR', 'POOL COURT, KITCHEN AND DINING'], 'PL-2', 'NOT TO SCALE')
sh.text(X, TOP, 'POOL COURT: 8\' POOL, GRILL AND SINK TOGETHER, AND WHERE A TABLE FOR 6 FITS', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'Follows PL-1: pool set at 8\' wide on the foyer axis. Drawn on FOR Architecture\'s presentation plan of 12.11.26, north up. The court is 29\'-8" between the living room and guest wing glass and 22\'-8" from the foyer wall to FOR\'s 7\'-6" line, '
            'with FOR\'s deck 2\'-6" past it. Rules used: 3\'-0" clear along glass; 4\'-0" between the pool edge and any walk, chair or counter; 4\'-0" in front of a counter; '
            'dining for 6 is a 7\'-0" table with six seats. Sizes measured off FOR\'s drawing, good to about 2". FOR to redraw.', 1560, 9.6)
R = (34.0, 42.6, 68.4, 70.3); GAP = 24
K = (RIGHT - X - 2 * GAP) / 3 / (R[2] - R[0]); ph = (R[3] - R[1]) * K; pw = K * (R[2] - R[0])
py = y + 24
names = [('pc_for.png', 'FOR AS DRAWN, TESTED WITH DINING FOR 6', ''),
         ('pk_1.png', 'A. 8\' POOL, L KITCHEN, LIVING ROOM GLASS KEPT', ''),
         ('pk_2.png', 'B. A PLUS A TABLE FOR 6 ON THE LIVING ROOM WALL', 'RECOMMENDED')]
for i, (fn, nm, tag) in enumerate(names):
    px = X + i * (pw + GAP)
    sh.panel(fn, X0PX, R, K, px, py, nm, tag)
    ax = px + pw - 16; ay = py + 6
    sh.p.draw_line(fitz.Point(ax, ay + 24), fitz.Point(ax, ay + 10), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 15), fitz.Point(ax, ay + 5), fitz.Point(ax + 4, ay + 15)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax - 3, ay + 34, 'N', 8.5, INK, bold=True, raw=True)

rows = [
    ('Pool (water)', '7\'-0" x 16\'-0", 112 SF.', '8\'-0" x 16\'-0", 128 SF (+14%), on the axis.', 'As A.'),
    ('Grill and sink', 'Split either side of the foyer doors, about 20\' apart: grill counter 7\'-11" west, sink counter 8\'-2" east.',
                       'Together, as an L in the southwest corner: FOR\'s grill counter plus a 3\'-0" sink return on the 5\'-4" of solid wall already there. About 4\' between them, 4\'-0" clear in front. The east counter stays as a dry bar with a beverage fridge, so the foyer wall stays symmetric.',
                       'As A.'),
    ('Outdoor dining', 'None: a table for 6 only fits with its chairs 9" from the pool.',
                       'None: beside the pool a table blocks the 3\'-0" walk along the living room glass.',
                       'Table for 6 (3 on a built-in bench, 3 chairs) against new solid wall, right beside the grill. Chairs 4\'-0" from the pool.'),
    ('Living room glass to the court', '14\'-0".', '14\'-0".', '5\'-7": 8\'-5" becomes wall. FOR to mirror it on the guest wing so the court stays symmetric (the guest room gains privacy).'),
    ('Chaises and walks', 'Two chaises; 10\'-10" decks.', 'Four facing the pool; walks 3\'-0" and 3\'-2" behind them along the glass; chaise feet 9" off the pool edge; 5\'-9" landing.',
                          'Four facing the pool, north of the table; 4\'-0" walk between the dining chairs and the pool.'),
]
ty = py + ph + 30; LW = 140; CW = (RIGHT - X - LW) / 3
for c, h in enumerate(('FOR', 'A', 'B')):
    sh.text(X + LW + c * CW, ty, h, 10.4, RED if h == 'B' else INK, bold=True, raw=True)
ty += 6
for lab, *cells in rows:
    sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5); ty += 13
    ends = [sh.para(X, ty, lab, LW - 8, 9.4, bold=True)]
    for c, t in enumerate(cells): ends.append(sh.para(X + LW + c * CW, ty, t, CW - 18, 9.4))
    ty = max(ends) - 6
sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5)
CW2 = (RIGHT - X - 36) / 2
e1 = sh.items(X, ty + 22, [
    '#Grill and sink: perpendicular, as an L',
    'The L uses the 5\'-4" of solid wall FOR already has beside the living room glass, so the kitchen costs no window. Side by side on the living room wall needs about 10\' of counter (grill, landing, sink, landing), which cuts 4\'-8" of glass for the kitchen alone and leaves no wall for a table. Side by side on FOR\'s 7\'-11" grill counter fits only with short landings (about 15" each side).',
    '#Recommendation: B',
    'B is the only way to put a table for 6 next to the grill without moving the pool off the axis. The bench backs onto 8\'-5" of new wall where the living room glass was; the living room keeps a 5\'-7" slider to the court and its street-side windows, and gains a wall it can furnish. Take A if the full 14\' of court glass matters more to you than eating outside.',
], CW2, 9.6)
e2 = sh.items(X + CW2 + 36, ty + 22, [
    '#For FOR to confirm',
    'Living room and guest wing court elevations with the shorter glass, mirrored; inside, what the new living room wall takes (art, console).',
    'Summer kitchen services: drain, electric grill (no gas at the site), outlets; vent clearance from the floor above and the new wall.',
    'Shade over the table (umbrella sleeve or a light canopy) without crowding the court.',
    'Pool setback from the north line, and pool safety (Florida Statutes ch. 515) for the foyer doors and sliders.',
], CW2, 9.6)
assert max(e1, e2) < FR.y1 - 10, (e1, e2, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
