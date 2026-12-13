"""2191 SW 23rd St (HD103): PL-1, pool court study on FOR's 12.11.26 first floor.
    python3 hd103/pool_1213.py FOR_P3.png LAYDIR ; python3 hd103/build_pl1_1213.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.13.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'POOL COURT'), ('2', DATE, 'SYMMETRIC POOL, CHAISES')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'")
exec(src)
P = 36.98; Y0 = 3474; X0PX = 1459
LINE = (0.6, 0.6, 0.6)


sh = S(doc); sh.frame2(['FIRST FLOOR', 'POOL COURT'], 'PL-1', 'NOT TO SCALE')
sh.text(X, TOP, 'POOL COURT: A BIGGER POOL WITH ROOM TO WALK, COOK AND SIT', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'Drawn on FOR Architecture\'s presentation plan of 12.11.26, north up. The court is 29\'-8" between the living room and guest wing glass and 22\'-8" from the foyer wall to FOR\'s 7\'-6" line, '
            'with FOR\'s deck 2\'-6" past it. Rules used: 3\'-0" clear along glass; 4\'-0" between the pool edge and any walk, chair or counter; 4\'-0" in front of a counter; '
            'dining for 6 is a 3\'-6" x 7\'-0" table with six chairs. Sizes measured off FOR\'s drawing, good to about 2". FOR to redraw.', 1560, 9.6)
R = (35.0, 42.6, 68.4, 70.3); GAP = 24
K = (RIGHT - X - 2 * GAP) / 3 / (R[2] - R[0]); ph = (R[3] - R[1]) * K; pw = K * (R[2] - R[0])
py = y + 24
names = [('pc_for.png', 'FOR AS DRAWN, TESTED WITH DINING FOR 6', ''),
         ('pc_3.png', 'A. 9\' POOL ON THE AXIS, CHAISES FACING IT', 'RECOMMENDED'),
         ('pc_2.png', 'B. FOR REFERENCE: WHAT OUTDOOR DINING TAKES', '')]
for i, (fn, nm, tag) in enumerate(names):
    px = X + i * (pw + GAP)
    sh.panel(fn, X0PX, R, K, px, py, nm, tag)
    ax = px + pw - 16; ay = py + 6
    sh.p.draw_line(fitz.Point(ax, ay + 24), fitz.Point(ax, ay + 10), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 15), fitz.Point(ax, ay + 5), fitz.Point(ax + 4, ay + 15)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax - 3, ay + 34, 'N', 8.5, INK, bold=True, raw=True)

rows = [
    ('Pool (water)', '7\'-0" x 16\'-0", 112 SF.', '9\'-0" x 16\'-0", 144 SF (+29%).', '10\'-0" x 16\'-0", 160 SF (+43%).'),
    ('Furniture', 'Two chaises. A dining set for 6 fits only with its chairs 9" from the pool edge: no real outdoor dining.',
                  'Four chaises facing the pool, two each side with a side table. No dining table.',
                  'Dining for 6 beside the grill; two chaises facing the pool.'),
    ('Walking around the pool', '10\'-10" of deck each side; 5\'-9" landing at the foyer doors.',
                                'Walks behind the chaises: 3\'-0" along the living room glass, 3\'-2" along the guest glass. Chaise feet stop 3" off the pool edge, so nobody walks there. 5\'-9" landing.',
                                'Main walk 4\'-7" between the dining chairs and the pool; 4\'-0" along the guest glass; 5\'-9" landing.'),
    ('Summer kitchen', 'Split: grill 7\'-11" west of the doors, sink 8\'-2" east. 4\'-0" or more in front of each.',
                       'As FOR: split and symmetric, 4\'-0" in front of each counter.',
                       'One L in the southwest corner, about 10\'-11" of counter; the east counter comes out.'),
    ('Look', 'Symmetric on the foyer doors.', 'Symmetric on the foyer doors, as FOR.', 'Pool 5\'-5" east of the axis. Not symmetric.'),
]
ty = py + ph + 30; LW = 140; CW = (RIGHT - X - LW) / 3
for c, h in enumerate(('FOR', 'A', 'B')):
    sh.text(X + LW + c * CW, ty, h, 10.4, RED if h == 'A' else INK, bold=True, raw=True)
ty += 6
for lab, *cells in rows:
    sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5); ty += 13
    ends = [sh.para(X, ty, lab, LW - 8, 9.4, bold=True)]
    for c, t in enumerate(cells): ends.append(sh.para(X + LW + c * CW, ty, t, CW - 18, 9.4))
    ty = max(ends) - 6
sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5)
CW2 = (RIGHT - X - 36) / 2
e1 = sh.items(X, ty + 22, [
    '#Recommendation: A',
    'It keeps FOR\'s symmetry, grows the pool 2\' wider, puts every chaise facing the water, and keeps the walks against the glass where nobody is next to the pool edge. 9\' is the widest pool the axis takes with the chaises turned to it: at 10\' each deck is 9\'-3" and a chaise plus a 3\' walk needs 9\'-6".',
    'What it gives up: a dining table for 6 does not fit a symmetric court at any pool size, FOR\'s 7\' pool included (it needs about 13\'-8" of deck beside the pool). Outdoor meals go to the counters, or to the dining room, about 15\' from the grill through the living room sliders (scaled). B shows the only way to fit the table: the pool moves off the axis.',
    'Length: 16\' is the most the court gives, between the 5\'-9" door landing and FOR\'s 7\'-6" line. If the code lets the pool sit 5\'-0" off the north line, where FOR put the deck edge, A grows to 9\' x 18\'-6".',
], CW2, 9.6)
e2 = sh.items(X + CW2 + 36, ty + 22, [
    '#For FOR to confirm',
    'Pool setback from the north line under Miami 21, and whether the north line is a side or a rear (the setback item still open).',
    'Pool safety (Florida Statutes ch. 515): the foyer doors, living room sliders and guest sliders all open to the pool; door alarms, self-closing latches, a barrier or a safety cover.',
    'Summer kitchen: drain, gas or electric grill (no gas at the site), outlets, and the hood or clearance under the floor above.',
    'Deck drainage and finish, and the pool equipment run to the east side.',
], CW2, 9.6)
assert max(e1, e2) < FR.y1 - 10, (e1, e2, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
