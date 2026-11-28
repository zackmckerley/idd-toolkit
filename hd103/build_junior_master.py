"""2191 SW 23rd St (HD103): GS-3, junior master with the dressing hall, turned bath and a wardrobe wall (hd103/suites.py).
    python3 hd103/build_junior_master.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")].replace("DATE = '11.25.26'", "DATE = '11.28.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', '11.25.26', 'OWNER LAYOUT, BOTH FLOORS'), ('2', DATE, 'COMMENTS TO FOR ARCHITECTURE'), ('3', DATE, 'SUITES: CLOSET AND BATH COMBINED'), ('4', DATE, 'JUNIOR MASTER, WARDROBE WALL')]")
exec(src)
sh = S(doc); sh.frame2(['JUNIOR MASTER', 'WARDROBE WALL'], 'GS-3', 'NOT TO SCALE')
sh.text(X, TOP, 'JUNIOR MASTER: OPTION B WITH A WARDROBE WALL', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'Second floor, over the guest suite, north up. Sizes are scaled from FOR Architecture\'s presentation plan, are good to about 2", and are for FOR to confirm.', 1300, 9.6) + 10
R = (67.6, 41.0, 89.4, 68.6); K = 27.0; py = y + 16
pw, ph = sh.panel('s_follow.png', 1126, R, K, X, py, 'AS DRAWN')
xa = X + pw + 40
sh.panel('s_JM.png', 1126, R, K, xa, py, 'PROPOSED: WING 3\'-0" SHORTER', 'RECOMMENDED')
xt = xa + pw + 40; tw = RIGHT - xt
e = sh.items(xt, py + 10, ['#As drawn',
    'Bedroom 15\'-0" x 9\'-8". Walk-in closet 5\'-4" x 6\'-0", about 9\'-0" of rod. Bath 5\'-1" x 9\'-0". Air handler closet below the walk-in.',
    '#Proposed',
    'The same hall, closet and bath as the guest suite below (GS-2, option B), so the two baths stack.',
    'Wardrobe wall on the east wall: 2\'-0" deep, 9\'-6" long, floor to ceiling, in four door bays. The bedroom floor is its aisle.',
    'Closet rod: 6\'-2" in the hall plus 9\'-6" in the wardrobe, about 15\'-8". That is about 6\'-8" more than today.',
    'Bedroom 13\'-0" x 9\'-7". A king bed centres on the north wall with about 3\'-4" each side.',
    'The entry door moves 3\'-1" south to the stair hall line, as on the first floor.',
    '#What it costs',
    'The air handler loses its closet and has to move. FOR and the mechanical engineer to place it.',
    'The wardrobe covers about 9" of the northeast window. Shift that window west or shorten it.',
    'Toilet and shower drains move, as below.',
], tw, 9.6)
assert e < FR.y1 - 10 and py + ph < FR.y1 - 10, (e, py + ph, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF)
