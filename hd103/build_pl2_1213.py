"""2191 SW 23rd St (HD103): PL-2, 8' pool, summer kitchen and outdoor dining on FOR's 12.11.26 first floor.
    python3 hd103/pool_1213.py FOR_P3.png LAYDIR ; python3 hd103/build_pl2_1213.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.13.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'POOL, KITCHEN, DINING'), ('2', DATE, 'DINING ON GUEST WING')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'")
exec(src)
P = 36.98; Y0 = 3474; X0PX = 1459
LINE = (0.6, 0.6, 0.6)


sh = S(doc); sh.frame2(['FIRST FLOOR', 'POOL COURT, KITCHEN AND DINING'], 'PL-2', 'NOT TO SCALE')
sh.text(X, TOP, 'POOL COURT: 8\' POOL, GRILL AND SINK TOGETHER, AND A TABLE FOR 6 THAT KEEPS THE LIVING ROOM VIEW', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'Follows PL-1: pool set at 8\' wide on the foyer axis. Drawn on FOR Architecture\'s presentation plan of 12.11.26, north up. The court is 29\'-8" between the living room and guest wing glass and 22\'-8" from the foyer wall to FOR\'s 7\'-6" line, '
            'with FOR\'s deck 2\'-6" past it. Rules used: 3\'-0" clear along glass; 4\'-0" between the pool edge and any walk, chair or counter; 4\'-0" in front of a counter; '
            'dining for 6 is a 7\'-0" table with six seats. Sizes measured off FOR\'s drawing, good to about 2". FOR to redraw.', 1560, 9.6)
R = (34.0, 42.6, 68.4, 70.3); GAP = 24
K = (RIGHT - X - 2 * GAP) / 3 / (R[2] - R[0]); ph = (R[3] - R[1]) * K; pw = K * (R[2] - R[0])
py = y + 24
names = [('pk_1.png', 'A. L KITCHEN, NO TABLE', ''),
         ('pk_2.png', 'B. TABLE ON THE LIVING ROOM WALL', ''),
         ('pk_3.png', 'C. KITCHEN AND TABLE ON THE GUEST WING', 'RECOMMENDED')]
for i, (fn, nm, tag) in enumerate(names):
    px = X + i * (pw + GAP)
    sh.panel(fn, X0PX, R, K, px, py, nm, tag)
    ax = px + pw - 16; ay = py + 6
    sh.p.draw_line(fitz.Point(ax, ay + 24), fitz.Point(ax, ay + 10), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 15), fitz.Point(ax, ay + 5), fitz.Point(ax + 4, ay + 15)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax - 3, ay + 34, 'N', 8.5, INK, bold=True, raw=True)

rows = [
    ('Pool (water)', '8\'-0" x 16\'-0", 128 SF (+14% over FOR\'s 7\'), on the foyer axis. Four chaises facing it.', 'As A.', 'As A.'),
    ('Grill and sink', 'L in the southwest corner: FOR\'s grill counter plus a 3\'-0" sink return on solid wall already there; about 4\' apart, 4\'-0" clear in front. FOR\'s east counter becomes a dry bar.',
                       'As A.', 'L in the southeast corner: FOR\'s sink counter plus a 3\'-0" grill return on the guest wing\'s solid wall. FOR\'s west counter becomes the dry bar.'),
    ('Outdoor dining', 'None.', 'Table for 6 (bench and three chairs) beside the grill, on 8\'-5" of new living room wall. Chairs 4\'-0" from the pool.',
                       'Table for 6 (bench and three chairs) beside the grill, on 8\'-5" of new guest wing wall. Chairs 4\'-3" from the pool.'),
    ('Court glass', 'Living room 14\'-0"; guest room 14\'-0".', 'Living room 5\'-7": the view to the pool is mostly gone.',
                    'Living room 14\'-0", kept. Guest room 5\'-7", which gives it privacy from the court. The two court walls no longer match.'),
    ('Carry from the house kitchen', 'About 28\' through the living room sliders (scaled).', 'As A.', 'About 38\' through the foyer doors (scaled).'),
]
ty = py + ph + 30; LW = 140; CW = (RIGHT - X - LW) / 3
for c, h in enumerate(('A', 'B', 'C')):
    sh.text(X + LW + c * CW, ty, h, 10.4, RED if h == 'C' else INK, bold=True, raw=True)
ty += 6
for lab, *cells in rows:
    sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5); ty += 13
    ends = [sh.para(X, ty, lab, LW - 8, 9.4, bold=True)]
    for c, t in enumerate(cells): ends.append(sh.para(X + LW + c * CW, ty, t, CW - 18, 9.4))
    ty = max(ends) - 6
sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5)
CW2 = (RIGHT - X - 36) / 2
e1 = sh.items(X, ty + 22, [
    '#Recommendation: C',
    'It keeps all 14\' of living room glass, so the best room in the house still looks straight at the pool, and the view now lands on the table and the kitchen across the water. Dinner sits next to the grill and sink, and the guest room trades 8\'-5" of glass onto a busy court for privacy. The costs: about 10\' more carry from the house kitchen, and the guest wing\'s court wall no longer matches the living room\'s.',
    'Grill and sink stay perpendicular in every case: the L uses solid wall FOR already drew, so the kitchen itself costs no glass.',
], CW2, 9.6)
e2 = sh.items(X + CW2 + 36, ty + 22, [
    '#For FOR to confirm',
    'Guest room court wall with 5\'-7" of glass: the elevation, and the bed and closet layout behind it.',
    'Summer kitchen services: drain, electric grill (no gas at the site), outlets; grill clearance from the floor above and the new wall.',
    'Shade over the table (umbrella sleeve or a light canopy).',
    'Pool setback from the north line, and pool safety (Florida Statutes ch. 515) for the foyer doors and sliders.',
], CW2, 9.6)
assert max(e1, e2) < FR.y1 - 10, (e1, e2, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
