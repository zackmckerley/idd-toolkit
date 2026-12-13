"""2191 SW 23rd St (HD103): GM-2, three ways to build plan A on FOR's 12.11.26 first floor.
    python3 hd103/garage_1213.py FOR_P3.png LAYDIR ; python3 hd103/build_gm2_1213.py LAYDIR OUT.pdf (needs garage_elev_1213.py output in LAYDIR)"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.13.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'GARAGE, PLAN A SCENARIOS')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'")
exec(src)
P = 36.98; Y0 = 3474; X0PX = 1459
LINE = (0.6, 0.6, 0.6)


sh = S(doc); sh.frame2(['FIRST FLOOR', 'GARAGE, PLAN A SCENARIOS'], 'GM-2', 'NOT TO SCALE')
sh.text(X, TOP, 'PLAN A, THE GARAGE TAKES THE PASSAGE: THREE WAYS TO BUILD IT', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'Follows GM-1, where you picked A. All three keep A\'s walls: garage 24\'-4" x 20\'-0" clear, house door in the north wall, drop-zone bench in the hall, '
            'about 3,415 to 3,450 SF under air (estimate). They differ in the garage door and in how the west wall is built. Tested with two full-size SUVs (6\'-8" x 17\'-0"). '
            'Sizes measured off FOR\'s drawing, good to about 2". FOR to redraw.', 1560, 9.6)
R = (55.5, 16.6, 85.0, 42.6); GAP = 24
K = (RIGHT - X - 2 * GAP) / 3 / (R[2] - R[0]); ph = (R[3] - R[1]) * K; pw = K * (R[2] - R[0])
py = y + 24
names = [('gm_A.png', '1. ONE 18\'-0" DOOR, OPEN WALL', ''),
         ('gm_A2.png', '2. TWO 9\'-0" DOORS, OPEN WALL', ''),
         ('gm_A3.png', '3. ONE 18\'-0" DOOR, FINISHED GARAGE', 'RECOMMENDED')]
for i, (fn, nm, tag) in enumerate(names):
    px = X + i * (pw + GAP)
    sh.panel(fn, X0PX, R, K, px, py, nm, tag)
    ax = px + pw - 16; ay = py + 6
    sh.p.draw_line(fitz.Point(ax, ay + 24), fitz.Point(ax, ay + 10), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 15), fitz.Point(ax, ay + 5), fitz.Point(ax + 4, ay + 15)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax - 3, ay + 34, 'N', 8.5, INK, bold=True, raw=True)

rows = [
    ('Garage door', 'One 18\'-0" x 8\'-0" door. FOR\'s east jamb kept, 2\'-0" wider to the west.',
                    'Two 9\'-0" x 8\'-0" doors either side of a 1\'-4" stucco pier. West jamb 3\'-4" west of FOR\'s.', 'As 1.'),
    ('Two full-size SUVs', '3\'-2" at the left driver\'s door, 3\'-8" between, 2\'-2" east. One opening 4\'-8" wider than the two cars: no pier to clip, and a car parked off center still leaves room for the other.',
                           '2\'-6" / 3\'-8" / 2\'-10". Each car threads its own 9\' door with 1\'-2" each side, mirrors folded (about 9" with them out, estimate), past a pier.',
                           '3\'-0" at the left driver\'s door (the built-in face), 3\'-8" between, 2\'-2" east. Same door as 1.'),
    ('West wall', 'Open: the two water heaters and the panel exposed, lockers with a bench (7\'-6"), open shelves.', 'As 1.',
                  'One built-in run, 2\'-2" deep and about 19\'-8" long: the two heaters behind louvered doors, an open panel bay 2\'-9" wide kept clear, lockers over a bench, tall storage. Nothing mechanical in view.'),
    ('Garage finish', 'Standard: Type X drywall painted, sealed slab, standard door.', 'As 1.',
                      'Insulated door, porcelain or epoxy floor, ceiling dehumidifier or ductless split, LED lighting, two wheel stops.'),
    ('Front of the house', 'One wood door, as FOR drew it, 2\'-0" wider. Keeps the single wood panel that matches the slats above.',
                           'Two doors and a pier. Reads more traditional and busier against FOR\'s slab-and-slat front.', 'As 1.'),
    ('Structure and drive', 'One 18\' header under the bedrooms. Driveway 2\'-0" wider; the front walk\'s last stepping stone gives way.',
                            'Two 9\' headers on a pier: a lighter beam. Driveway 3\'-4" wider; the walk loses its last stone.', 'As 1.'),
    ('Cost against 1', 'Base.', 'About the same: a second door and opener against lighter headers (estimate).',
                       'About $25K to $45K more: built-in wall $15K to $25K, floor, door, dehumidifier and lighting $10K to $20K (estimates, GC to price).'),
]
ty = py + ph + 30; LW = 130; CW = (RIGHT - X - LW) / 3
for c, h in enumerate(('1', '2', '3')):
    sh.text(X + LW + c * CW, ty, h, 10.4, RED if h == '3' else INK, bold=True, raw=True)
ty += 6
for lab, *cells in rows:
    sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5); ty += 13
    ends = [sh.para(X, ty, lab, LW - 8, 9.4, bold=True)]
    for c, t in enumerate(cells): ends.append(sh.para(X + LW + c * CW, ty, t, CW - 18, 9.4))
    ty = max(ends) - 6
sh.p.draw_line(fitz.Point(X, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5)

# FOR's front render, edited to show the doors
ey = ty + 30; EW = 318; EG = 14
caps = [('el_for.png', 'FOR, 12.11.26: 16\'-0" DOOR'), ('el_18.png', 'SCENARIOS 1 AND 3: ONE 18\'-0" DOOR'), ('el_2x9.png', 'SCENARIO 2: TWO 9\'-0" DOORS')]
for i, (fn, cap) in enumerate(caps):
    im = Image.open(os.path.join(LAY, fn)); eh = EW * im.height / im.width
    ex = X + i * (EW + EG)
    jp = os.path.join(LAY, fn.replace('.png', '_e.jpg')); im.convert('RGB').save(jp, quality=88)
    sh.text(ex, ey - 6, cap, 9.4, RED if i == 1 else INK, bold=True, raw=True)
    sh.p.insert_image(fitz.Rect(ex, ey, ex + EW, ey + eh), filename=jp)
    sh.p.draw_rect(fitz.Rect(ex, ey, ex + EW, ey + eh), color=(0.55, 0.55, 0.55), width=0.5)
e0 = sh.para(X, ey + eh + 14, 'FOR\'s render with the door edited to the plan widths (photo edit, indicative). FOR\'s east jamb is kept in every case.', 3 * EW + 2 * EG, 8.6)
NX = X + 3 * (EW + EG) + 22; NW_ = RIGHT - NX
e1 = sh.items(NX, ey - 6, [
    '#Recommendation: 3',
    'The 18\' door is what makes two SUVs easy, and the single wood door suits FOR\'s front better than two doors and a pier. The built-in wall and finish turn the garage into the mudroom you are giving up: lockers, storage and the mechanical gear behind doors, a finished floor and dry air. Buyers walk through it every day and see it on the first tour.',
    'Take 2 only if you prefer the look of two doors: it parks well but asks more of the driver, and the front gets busier.',
], NW_, 9.4)
e2 = sh.items(NX, e1 + 6, [
    '#For FOR to confirm',
    'Panel bay: 30" wide and 36" deep clear in front of the panel, no lockable door (NEC 110.26).',
    'Heaters behind louvered doors: maker\'s air volume and service clearance; pans, T&P and condensate drains.',
    'Dehumidifier or ductless split in the garage: effect on the area count and the fire separation.',
    'Door: 18\'-0" x 8\'-0", flush wood look, impact rated with a Miami-Dade approval; header to the structural engineer.',
    'Driveway and front walk widened to suit; wheel stops at the house door step.',
], NW_, 9.4)
assert max(e0, e1, e2) < FR.y1 - 10, (e0, e1, e2, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
