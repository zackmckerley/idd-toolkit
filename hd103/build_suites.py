"""2191 SW 23rd St (HD103): GS-2, guest suite / junior master with the closet and bath combined (hd103/suites.py).
    python3 hd103/build_suites.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")].replace("DATE = '11.25.26'", "DATE = '11.28.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', '11.25.26', 'OWNER LAYOUT, BOTH FLOORS'), ('2', DATE, 'COMMENTS TO FOR ARCHITECTURE'), ('3', DATE, 'SUITES: CLOSET AND BATH COMBINED')]")
exec(src)
sh = S(doc); sh.frame2(['SECONDARY SUITES', 'CLOSET + BATH COMBINED'], 'GS-2', 'NOT TO SCALE')
sh.text(X, TOP, 'GUEST SUITE AND JUNIOR MASTER: CLOSET AND BATH COMBINED, TWO WAYS', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'First floor guest suite, north up. The junior master directly above has the same walls and takes the same layout. Sizes are scaled from FOR Architecture\'s presentation plan, are good to about 2", and are for FOR to confirm.', 1300, 9.6) + 10
R = (67.6, 44.6, 89.4, 68.6); K = 23.0; py = y + 16
pw, ph = sh.panel('g_FINAL.png', 1115, R, K, X, py, 'AS DRAWN: CLOSET AND BATH SEPARATE')
gap = (RIGHT - X - 3 * pw) / 2; xa = X + pw + gap; xb = xa + pw + gap
sh.panel('g_SA.png', 1115, R, K, xa, py, 'A: WALK-THROUGH CLOSET, WALLS AS DRAWN')
sh.panel('g_SB.png', 1115, R, K, xb, py, 'B: DRESSING HALL, WING 3\'-0" SHORTER', 'RECOMMENDED')
yy = py + ph + 20
e0 = sh.items(X, yy, ['#For reference',
    'Bedroom 15\'-0" x 9\'-8". Walk-in closet 5\'-4" x 9\'-0". Bath 5\'-1" x 9\'-0". Entry hall 3\'-8" wide.',
    'Two doors open off the bedroom\'s south wall: closet and bath.',
    '#Bedrooms 3 and 4 (second floor)',
    'Tested, and a combined layout does not fit either one. Bedroom 4 is 10\'-5" wide and its bath 5\'-0" x 9\'-5"; a passage needs about 4\'-6" from one of them. If the foyer opening takes its closets, a reach-in about 6\'-9" long fits on the north wall beside the door, and the bedroom stays about 11\'-3" deep.',
    'Bedroom 3 already has an 11\'-0" reach-in on its north wall. Leave it.'], pw)
e1 = sh.items(xa, yy, ['#What changes',
    'Bedroom, then closet, then bath. The bath door to the bedroom closes, and a pocket door opens from the closet.',
    'The vanity moves to the north wall and grows to 4\'-0". Toilet and shower stay on their plumbing.',
    'Hanging on the west and south walls of the closet, about 9\'-0" of rod.',
    '#What it gives and costs',
    'The bedroom\'s south wall has one door, not two, with 5\'-6" of clear wall for a dresser or a television.',
    'No area is saved. Whoever is in the bath blocks nothing, but steam reaches the closet unless the pocket door is shut and the fan is sized for it.'], pw)
e2 = sh.items(xb, yy, ['#What changes',
    'The north wall moves 3\'-0" south (the area cut). The closet lines the entry hall, 2\'-0" x 6\'-2", so the hall is the dressing space: you walk past your clothes into the bedroom.',
    'The bath turns to run across the wing, 8\'-11" x 6\'-2": shower 3\'-6" x 6\'-1", vanity facing the door, toilet at the window end. Pocket door from the bedroom.',
    '#What it gives and costs',
    'Bedroom 15\'-0" x 9\'-7": the same depth as now, with the wing 3\'-0" shorter. About 50 SF out of each floor.',
    'Closet rod drops from about 9\'-0" to 6\'-2" (double-hung, about 12\'-0"). The toilet and shower move, so the drains move; the junior master bath above must stack on this one.'], pw)
assert max(e0, e1, e2) < FR.y1 - 10, (e0, e1, e2, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF)
