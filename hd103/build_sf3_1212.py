"""2191 SW 23rd St (HD103): SF-3, Bedroom 3 / laundry / den, three options on FOR's 12.11.26 second floor, all at 3,521 SF.
    python3 hd103/revise_sf_1212.py FOR_P4.png LAYDIR ; python3 hd103/options_sf_1212.py FOR_P4.png LAYDIR
    python3 hd103/build_sf3_1212.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.12.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'BEDROOM 3 SUITE, LAUNDRY'), ('2', DATE, 'THREE OPTIONS')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'")
exec(src)
P = 37.04; Y0 = 3465; X0PX = 1459
LINE = (0.6, 0.6, 0.6)

sh = S(doc); sh.frame2(['SECOND FLOOR', 'BEDROOM 3 OPTIONS'], 'SF-3', 'NOT TO SCALE')
sh.text(X, TOP, 'SECOND FLOOR, EAST END: THREE WAYS TO GIVE BEDROOM 3 ITS OWN BATH, ADD A LAUNDRY ROOM AND KEEP THE DEN', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'All three are drawn on FOR Architecture\'s presentation plan of 12.11.26, north up, and change only interior partitions east of '
            'Bedroom 4. None moves an exterior wall, so the second floor stays 1,720 SF under air and the house 3,521 SF (FOR\'s figures). The hall '
            'from the corridor is the same in all three. Sizes are measured off FOR\'s drawing and are good to about 2". FOR to redraw.', 1560, 9.6)
R = (55.0, 21.8, 83.3, 40.6); GAP = 30
py = y + 24
ph = (FR.y1 - 12 - py - 26 - 20) / 2; K = ph / (R[3] - R[1]); pw = K * (R[2] - R[0])
assert 2 * pw + GAP <= RIGHT - X + 0.5, (pw, K)
names = [('s_rev.png', 'A. WALK-IN CLOSET, BATH DOOR FROM THE BEDROOM', ''),
         ('opt_B.png', 'B. BIGGER DEN, REACH-IN CLOSET, COMPACT LAUNDRY', ''),
         ('opt_C.png', 'C. DRESSING HALL: BEDROOM, CLOSET, BATH', 'RECOMMENDED')]
slots = [(X, py), (X + pw + GAP, py), (X, py + ph + 26 + 20)]
for (fn, nm, tag), (px, py_) in zip(names, slots):
    sh.panel(fn, X0PX, R, K, px, py_, nm, tag)
    ax = px + (57.4 - R[0]) * K; ay = py_ + (R[3] - 40.5) * K               # north arrow in FOR's corridor, clear of the walls
    sh.p.draw_line(fitz.Point(ax, ay + 22), fitz.Point(ax, ay + 8), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 13), fitz.Point(ax, ay + 3), fitz.Point(ax + 4, ay + 13)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax + 8, ay + 17, 'N', 8.5, INK, bold=True, raw=True)
TX = X + pw + GAP; TY = slots[2][1] - 6

# comparison table
rows = [
    ('Bedroom 3', 'About 10\'-7" x 10\'-11" plus a 2\'-10" x 3\'-8" entry, about 126 SF.',
                  'About 11\'-1" x 10\'-11" plus a 2\'-4" x 3\'-8" entry, about 129 SF.',
                  'As A.'),
    ('Closet', 'Walk-in, 4\'-8" x 5\'-1", 2\'-0" pocket door. 5\'-1" of double-hung rod.',
               'Reach-in, 2\'-0" x 6\'-10" (FOR\'s closet, turned to face the bedroom), sliding doors.',
               'Dressing hall, 4\'-8" x 5\'-1", on the way to the bath. 5\'-1" of double-hung rod, 2\'-4" cased opening.'),
    ('Bath 3', 'Private. Door from the bedroom.', 'Private. Door from the bedroom.',
               'Private. Door from the dressing hall, where FOR had it.'),
    ('TV / dresser wall', 'Not on the bed\'s axis: the north wall has the bath and closet doors.', 'Not on the bed\'s axis: the bath door is on it.',
                          'North wall solid east of the dressing hall opening. Dresser and TV centered on the bed.'),
    ('Laundry', '6\'-3" x 6\'-10" (43 SF). Washer and dryer side by side, counter wall to wall with a sink, south window, about 3\'-6" clear.',
                '4\'-8" x 5\'-1" (24 SF). 24" compact stacked washer / dryer, small counter and sink, pocket door, no window (dryer vents through the roof). About 31" clear in front of the machines.',
                'As A.'),
    ('Laundry noise', 'Shares a wall with Bedroom 3.', 'Machines against the corridor wall. The laundry\'s south wall is Bedroom 3\'s north wall.', 'As A.'),
    ('Den / office', '8\'-11" x 10\'-11" (97 SF). Door off the hall.',
                     'About 120 SF: 8\'-11" x 10\'-11" plus a 3\'-5" x 6\'-10" desk nook under the south window. Door at the end of the hall, swinging into the hall.',
                     'As A.'),
    ('South window', 'New den / laundry wall lands in a pane. FOR to move a mullion.', 'No change.', 'As A.'),
]
ty = TY; LW = 92; CW = (RIGHT - TX - LW) / 3
sh.text(TX, ty, 'How they compare', 11.2, INK, bold=True, raw=True); ty += 16
for c, h in enumerate(('A', 'B', 'C')):
    sh.text(TX + LW + c * CW, ty, h, 10.2, RED if h == 'C' else INK, bold=True, raw=True)
ty += 6
for lab, *cells in rows:
    sh.p.draw_line(fitz.Point(TX, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5); ty += 12
    ends = [sh.para(TX, ty, lab, LW - 8, 9.2, bold=True)]
    for c, t in enumerate(cells): ends.append(sh.para(TX + LW + c * CW, ty, t, CW - 12, 9.2))
    ty = max(ends) - 6
sh.p.draw_line(fitz.Point(TX, ty), fitz.Point(RIGHT, ty), color=LINE, width=0.5)
ty = sh.items(TX, ty + 22, [
    '#Recommendation: C',
    'It keeps A\'s real laundry room and gives Bedroom 3 a solid wall for a dresser and TV on the bed\'s axis, with the bedroom, closet and bath in sequence (the same idea you approved for the guest suite). The cost against A is that the bath is reached through the closet. Pick B if a bigger den with a desk nook, and machines off the bedroom wall, matter more than a full laundry room and a walk-in.',
], RIGHT - TX, 9.6)
assert ty < FR.y1 - 10, (ty, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
