"""2191 SW 23rd St (HD103): PL-1, pool court study on FOR's 12.11.26 first floor.
    python3 hd103/pool_1213.py FOR_P3.png LAYDIR ; python3 hd103/build_pl1_1213.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.13.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'POOL COURT')]")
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
         ('pc_1.png', '1. 10\' POOL ON THE FOYER AXIS', ''),
         ('pc_2.png', '2. 10\' POOL ON THE GUEST SIDE, DINING TERRACE', 'RECOMMENDED')]
for i, (fn, nm, tag) in enumerate(names):
    px = X + i * (pw + GAP)
    sh.panel(fn, X0PX, R, K, px, py, nm, tag)
    ax = px + pw - 16; ay = py + 6
    sh.p.draw_line(fitz.Point(ax, ay + 24), fitz.Point(ax, ay + 10), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 15), fitz.Point(ax, ay + 5), fitz.Point(ax + 4, ay + 15)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax - 3, ay + 34, 'N', 8.5, INK, bold=True, raw=True)

rows = [
    ('Pool (water)', '7\'-0" x 16\'-0", 112 SF.', '10\'-0" x 16\'-0", 160 SF (+43%).', '10\'-0" x 16\'-0", 160 SF (+43%).'),
    ('Furniture', 'Two chaises. A dining set for 6 fits only with its chairs 9" from the pool edge: no real outdoor dining.',
                  'Four chaises. No dining: a table for 6 needs about 13\'-8" of deck beside the pool and there is 9\'-3".',
                  'Dining for 6 beside the grill, two chaises on FOR\'s deck at the north end.'),
    ('Walking around the pool', '10\'-10" of deck each side; 5\'-9" landing at the foyer doors.',
                                '3\'-0" along the living room glass, 3\'-7" along the guest glass. The chaises sit 1\'-2" off the pool edge, so the walks are behind them. 5\'-9" landing.',
                                'Main walk 4\'-7" between the dining chairs and the pool; 4\'-0" along the guest glass; 3\'-5" from the living room glass to the chairs; 5\'-9" landing.'),
    ('Summer kitchen', 'Split: grill 7\'-11" west of the doors, sink 8\'-2" east. 4\'-0" or more in front of each.', 'As FOR.',
                       'One L in the southwest corner: FOR\'s 7\'-11" grill run plus a 3\'-0" sink return on the solid wall, about 10\'-11" of counter, 4\'-0" in front. The east counter comes out: it would face the pool 3\'-8" away.'),
    ('Look', 'Pool on the foyer doors\' axis.', 'Pool on the axis, symmetric, as FOR.',
             'Pool 5\'-5" east of the axis. The living room opens onto the dining terrace; the guest room looks at the water. Shorter pipe run to the pool equipment on the east side.'),
]
ty = py + ph + 30; LW = 140; CW = (RIGHT - X - LW) / 3
for c, h in enumerate(('FOR', '1', '2')):
    sh.text(X + LW + c * CW, ty, h, 10.4, RED if h == '2' else INK, bold=True, raw=True)
ty += 6
for lab, *cells in rows:
    sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5); ty += 13
    ends = [sh.para(X, ty, lab, LW - 8, 9.4, bold=True)]
    for c, t in enumerate(cells): ends.append(sh.para(X + LW + c * CW, ty, t, CW - 18, 9.4))
    ty = max(ends) - 6
sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5)
CW2 = (RIGHT - X - 36) / 2
e1 = sh.items(X, ty + 22, [
    '#Recommendation: 2',
    'It is the only layout that gets all three: a 10\' pool, a 4\'-7" walk beside it, a summer kitchen with room to work, and a dining table for 6 next to the grill. The cost is symmetry inside the court: the pool sits off the foyer axis. The front of the house does not change.',
    '1 keeps FOR\'s symmetry and the same 10\' x 16\' pool, but the decks only take chaises: no outdoor dining and a split summer kitchen.',
    'Length: 16\' is the most the court gives, between the 5\'-9" door landing and FOR\'s 7\'-6" line. If the code lets the pool sit 5\'-0" off the north line, where FOR put the deck edge, it grows to 10\' x 18\'-6". Not drawn: a pool across the back with dining in front leaves about 4\'-3" of water.',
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
