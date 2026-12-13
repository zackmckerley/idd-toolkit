"""2191 SW 23rd St (HD103): GM-1, garage and mudroom study on FOR's 12.11.26 first floor.
    python3 hd103/garage_1213.py FOR_P3.png LAYDIR ; python3 hd103/build_gm1_1213.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.13.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'GARAGE AND MUDROOM')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'")
exec(src)
P = 36.98; Y0 = 3474; X0PX = 1459
LINE = (0.6, 0.6, 0.6)

sh = S(doc); sh.frame2(['FIRST FLOOR', 'GARAGE AND MUDROOM'], 'GM-1', 'NOT TO SCALE')
sh.text(X, TOP, 'GARAGE AND MUDROOM: WILL TWO CARS FIT, AND HOW TO MAKE THE MUDROOM BETTER', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'Drawn on FOR Architecture\'s presentation plan of 12.11.26, north up, SW 23rd St at the bottom. Each plan is tested with two full-size SUVs '
            '(6\'-8" x 17\'-0" body, Range Rover or Escalade class). Sizes are measured off FOR\'s drawing and are good to about 2". FOR to redraw.', 1560, 9.6)
R = (55.5, 16.6, 85.0, 45.0); GAP = 24
K = (RIGHT - X - 2 * GAP) / 3 / (R[2] - R[0]); ph = (R[3] - R[1]) * K; pw = K * (R[2] - R[0])
py = y + 24
names = [('gm_for.png', 'FOR AS DRAWN, TESTED WITH TWO SUVs', ''),
         ('gm_B.png', 'B. MUDROOM RE-PLANNED IN FOR\'S WALLS', ''),
         ('gm_A.png', 'A. GARAGE TAKES THE PASSAGE', 'RECOMMENDED')]
for i, (fn, nm, tag) in enumerate(names):
    px = X + i * (pw + GAP)
    sh.panel(fn, X0PX, R, K, px, py, nm, tag)
    ax = px + (79.0 - R[0]) * K; ay = py + (R[3] - 44.8) * K                   # north arrow in the guest wing's corner, off the drawing's walls
    ax = px + pw - 16; ay = py + 6
    sh.p.draw_line(fitz.Point(ax, ay + 24), fitz.Point(ax, ay + 10), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 15), fitz.Point(ax, ay + 5), fitz.Point(ax + 4, ay + 15)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax - 3, ay + 34, 'N', 8.5, INK, bold=True, raw=True)

rows = [
    ('Garage, clear', '19\'-4" x 20\'-0". 16\'-0" door.', '19\'-4" x 20\'-0". 18\'-0" door, centered.', '24\'-4" x 20\'-0", 22\'-4" to the locker wall. 18\'-0" door: FOR\'s east jamb kept, 2\'-0" wider to the west.'),
    ('Two full-size SUVs', 'Through the 16\' door, 6" inside each jamb: 2\'-2" at the walls, only 1\'-8" between. The closet bifolds swing into the left space.',
                           'With careful parking: 1\'-9" at the left driver\'s door and the east wall, 2\'-6" between.',
                           'Comfortable: 3\'-2" at the left driver\'s door, 3\'-8" between, 2\'-2" east.'),
    ('Mudroom', 'Cubbies in a 4\'-4" passage. No bench, no closed storage.',
                'Lockers with a bench, 4\'-6" long and 16" deep, north of the house door\'s swing. 3\'-0" aisle. FOR\'s pivot door to the hall.',
                'Lockers with a bench, 7\'-6" long, and shelves on the garage\'s west wall. A 4\'-8" x 1\'-0" drop-zone bench in the hall, west of the house door (hall 3\'-3" there).'),
    ('Water heater, panel', 'One heat pump water heater and the panel in a closet that opens into the garage.',
                            'One heat pump water heater (not your two) and the panel in a sealed closet off the mudroom, panel at the door. Heater ducted to the garage in steel ducts.',
                            'Two heat pump water heaters and the panel on the garage wall, as you planned. Bollard or curb at the heaters.'),
    ('Door into the house', 'Garage west wall, into the passage.', 'FOR\'s opening, 2\'-10" leaf.',
                            'Garage north wall into the hall. 2\'-10", 20-minute, self-closing; open, it leaves 1\'-5" of hall.'),
    ('Under air', '3,521 SF (FOR).', '3,521 SF.', 'About 3,415 to 3,450 SF: 70 to 105 SF of passage becomes garage, depending on whether FOR counted the closet (estimate, FOR to recompute).'),
    ('Exterior', 'As drawn.', 'Garage door 18\'-0" (1\'-0" wider each side).', 'Garage door 18\'-0" (2\'-0" wider to the west). Nothing else.'),
]
ty = py + ph + 30; LW = 130; CW = (RIGHT - X - LW) / 3
for c, h in enumerate(('FOR', 'B', 'A')):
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
    '#Recommendation: A with the 18\'-0" door',
    'The garage door is what limits two SUVs: through FOR\'s 16\'-0" door they arrive only 1\'-8" apart, whatever the garage width. A with an 18\'-0" door gives 3\'-8" between the cars, frees the left driver\'s side, puts both water heaters and the panel in the garage where you planned them, and takes the house to about 3,415 to 3,450 SF. The cost: the mudroom becomes a locker wall in the garage plus a bench in the hall, not a conditioned room, and the garage door gets 2\'-0" wider.',
    'B keeps a conditioned mudroom, but the garage stays at its minimum width, it has one water heater, the area stays at 3,521 SF, and it still needs the 18\'-0" door.',
    'Not drawn: FOR\'s 7\'-6" east setback line is 4\'-4" east of the garage wall, so the garage could also widen east. That breaks the symmetry of the front about the entry.',
], CW2, 9.6)
e2 = sh.items(X + CW2 + 36, ty + 22, [
    '#For FOR to confirm',
    'Floor heights: one step down into the garage at the house door, landing on the hall side. In A the step is in front of the left car\'s nose: add a wheel stop.',
    'Fire separation: Type X board on the garage walls and on the ceiling under the bedrooms; 20-minute self-closing door.',
    'Water heaters: maker\'s clearances and air volume, drain pans, T&P and condensate drains.',
    'Overhead door 18\'-0" wide and 8\'-0" tall for full-size SUVs; header and piers to the structural engineer (wind zone).',
    'The new garage corner where the hall meets the foyer.',
], CW2, 9.6)
assert max(e1, e2) < FR.y1 - 10, (e1, e2, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
