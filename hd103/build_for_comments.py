"""2191 SW 23rd St (HD103): comment sheets for FOR Architecture. Numbers = owner changes already drawn; letters = proposed area cuts, not drawn.
    python3 hd103/build_for_comments.py LAYDIR OUT.pdf"""
import sys, os, math
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")].replace("DATE = '11.25.26'", "DATE = '11.28.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', '11.25.26', 'OWNER LAYOUT, BOTH FLOORS'), ('2', DATE, 'COMMENTS TO FOR ARCHITECTURE')]")
exec(src)
from PIL import ImageDraw, ImageFont
from idd_revise import SANS, SANS_B
RD = (200, 30, 45); BK = (25, 25, 25)

def marker(fn, x0px, out, pre=None):
    im = Image.open(os.path.join(LAY, fn)).convert('RGB')
    if pre: pre(ImageDraw.Draw(im))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    Xp = lambda x: int(x0px + x * P); Yp = lambda y: int(Y0 - y * P)
    class M: pass
    m = M()
    def dash(a, b, w=5, on=26, off=14):
        ax, ay, bx, by = Xp(a[0]), Yp(a[1]), Xp(b[0]), Yp(b[1]); L = math.hypot(bx - ax, by - ay); n = 0
        while n < L:
            k = min(n + on, L); d.line([(ax + (bx - ax) * n / L, ay + (by - ay) * n / L), (ax + (bx - ax) * k / L, ay + (by - ay) * k / L)], fill=RD + (255,), width=w); n += on + off
    def zone(x0, y0, x1, y1, fill=60):
        d.rectangle((Xp(x0), Yp(y1), Xp(x1), Yp(y0)), fill=RD + (fill,))
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))): dash(a, b)
    def solid(a, b, w=11): d.line([(Xp(a[0]), Yp(a[1])), (Xp(b[0]), Yp(b[1]))], fill=RD + (255,), width=w)
    def disc(n, x, y, col=RD):
        r = 32; cx, cy = Xp(x), Yp(y); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 255), outline=col + (255,), width=6)
        d.text((cx, cy), str(n), font=ImageFont.truetype(SANS_B, 36), fill=col + (255,), anchor='mm')
    def note(x, y, s, px=19):
        f = ImageFont.truetype(SANS_B, px)
        for i, ln in enumerate(s.split('\n')):
            yy = Yp(y) + i * int(px * 1.15); l, t, r, b = d.textbbox((Xp(x), yy), ln, font=f, anchor='mm')
            d.rectangle((l - 4, t - 3, r + 4, b + 3), fill=(255, 255, 255, 235)); d.text((Xp(x), yy), ln, font=f, fill=RD + (255,), anchor='mm')
    m.zone, m.solid, m.disc, m.note = zone, solid, disc, note
    def done():
        Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB').save(os.path.join(LAY, out))
    m.done = done
    return m

def north(sh, px, py):
    sh.p.draw_line(fitz.Point(px, py + 44), fitz.Point(px, py + 16), color=INK, width=1.2)
    sh.p.draw_polyline([fitz.Point(px - 5, py + 24), fitz.Point(px, py + 12), fitz.Point(px + 5, py + 24)], color=INK, fill=INK, width=0.8, closePath=True)
    sh.text(px, py + 56, 'N', 9, INK, bold=True, align='c', raw=True)

SUB = 'Black numbers are owner changes already drawn on this plan. Red letters are proposed and not drawn. Sizes are scaled from FOR Architecture\'s 11.24.26 presentation plan and are for FOR to confirm.'
BLK = (0.1, 0.1, 0.1)

# ---------------- first floor
m = marker('g_FINAL.png', 1115, 'g_FOR.png', pre=lambda dr: dr.rectangle((int(1115 + 77.5 * P), int(Y0 - 72.5 * P), int(1115 + 81.5 * P), int(Y0 - 67.6 * P)), fill=(255, 255, 255)))
for x0, x1 in ((20.08, 36.83), (70.79, 87.54)):
    m.zone(x0, 64.03, x1, 67.03); m.solid((x0, 64.03), (x1, 64.03))
m.note(28.4, 63.1, "NORTH WALL 3'-0\" SOUTH"); m.note(79.2, 63.1, "NORTH WALL 3'-0\" SOUTH")
m.zone(62.3, 18.6, 67.15, 23.7); m.zone(75.3, 47.3, 80.7, 56.4, fill=40)
for n, x, y in ((1, 82.2, 36.9), (2, 63.4, 27.6), (3, 34.6, 24.6), (4, 39.5, 27.3), (5, 22.6, 47.6), (5, 89.6, 60.4), (6, 60.3, 50.4), (7, 53.8, 65.6), (8, 73.0, 61.0), (9, 91.2, 46.5)): m.disc(n, x, y, BK)
for n, x, y in (('A', 28.4, 65.5), ('A', 79.2, 65.5), ('B', 64.8, 21.5), ('C', 78.0, 54.6)): m.disc(n, x, y)
m.done()
sh = S(doc); sh.frame2(['FIRST FLOOR', 'COMMENTS TO FOR'], 'FOR-1', 'NOT TO SCALE')
sh.text(X, TOP, 'FIRST FLOOR: OWNER COMMENTS TO FOR ARCHITECTURE', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, SUB, 1100, 9.6)
R = (17.6, 15.6, 95.4, 71.6); LW = 410
K = (RIGHT - X - LW - 24) / (R[2] - R[0]); ph = (R[3] - R[1]) * K; py = y + 22
assert py + ph < FR.y1 - 10, (py, ph, FR.y1)
pw, _ = sh.panel('g_FOR.png', 1115, R, K, X, py, 'OWNER\'S LAYOUT ON FOR\'S PLAN, 11.25.26')
north(sh, X + pw - 26, py)
yy = sh.items(X + pw + 24, py + 10, [
    '#DRAWN: PLEASE CARRY INTO YOUR PLANS',
    (1, BLK, 'Two-car garage, 19\'-0" x 20\'-0" clear (was one car).'),
    (2, BLK, 'Garage entry kept like yours, moved south: vestibule, pocket door to a mudroom with bench and lockers, mechanical and electrical room behind.'),
    (3, BLK, 'Kitchen on the south side of the west wing: 48" range, fridge and freezer on the range wall, island, breakfast counter on the street wall.'),
    (4, BLK, 'Scullery (ovens, coffee, dishwasher, sink, tall pantry) entered from the kitchen; powder room and bar at its north end, by the foyer.'),
    (5, BLK, 'Both outer walls out to the setback lines (20\'-0" west, 7\'-6" east). Wings stay 16\'-9" wide, so the court grows to about 33\'-11".'),
    (6, BLK, 'Court wall one straight line with the court doors in it; art wall recesses out. One canopy on the court axis, wing to wing, 10\'-6" deep, over a summer kitchen: built-in grill, sink, under-counter fridge and bar.'),
    (7, BLK, 'Larger pool, 10\'-0" x 18\'-0", on the axis; outdoor shower on the guest wing.'),
    (8, BLK, 'Guest suite: one closet, standard bath (no tub). Guest block and stair moved east with the wall.'),
    (9, BLK, 'Service yard on the east side.'),
    '#PROPOSED: PLEASE TEST',
    ('A', RED, 'Both wings 3\'-0" shorter at the north end, about 100 SF. Living room about 18\'-3" long inside.'),
    ('B', RED, 'Mechanical and electrical room outside the conditioned envelope, entered from the garage, about 28 SF.'),
    ('C', RED, 'With A, the guest bedroom is too shallow as drawn. Replan the suite with a reach-in closet in place of the walk-in.'),
    '#AREA UNDER AIR (ESTIMATES)',
    'FOR 11.24.26: 1,735 SF. As drawn here: about 1,870 SF. With A and B: about 1,740 SF. Target for the house: 3,450 to 3,500 SF.',
], LW - 10, 9.2)
assert yy < FR.y1 - 10, yy

# ---------------- second floor
m = marker('s_follow.png', 1126, 's_FOR.png', pre=lambda dr: dr.rectangle((int(1126 + 88.3 * P), int(Y0 - 65.6 * P), int(1126 + 92.5 * P), int(Y0 - 62.2 * P)), fill=(255, 255, 255)))
m.zone(23.10, 21.79, 87.54, 23.79); m.solid((23.10, 23.79), (87.54, 23.79))
m.note(56.0, 24.9, "SOUTH WALL 2'-0\" NORTH. FRONT LEDGE 6'-0\" (NOW 4'-0\")")
m.zone(48.4, 36.4, 59.2, 43.2, fill=40); m.note(56.2, 37.9, "OPEN TO\nFOYER BELOW")
m.zone(70.79, 64.03, 87.54, 67.03); m.solid((70.79, 64.03), (87.54, 64.03)); m.note(79.2, 63.1, "NORTH WALL 3'-0\" SOUTH")
m.zone(23.1, 63.6, 36.6, 66.6, fill=40); m.note(29.8, 62.7, "TERRACE 3'-0\" SHORTER")
m.zone(75.3, 50.4, 80.7, 56.4, fill=40)
for n, x, y in ((1, 33.6, 30.6), (2, 68.3, 28.4), (3, 77.2, 31.6), (4, 43.2, 44.2), (5, 33.2, 49.4)): m.disc(n, x, y, BK)
for n, x, y in (('S', 40.5, 22.8), ('S', 78.0, 22.8), ('V', 53.8, 41.6), ('A', 79.2, 65.5), ('A', 29.8, 65.1), ('C', 78.0, 53.2), ('D', 64.7, 39.9)): m.disc(n, x, y)
m.done()
sh = S(doc); sh.frame2(['SECOND FLOOR', 'COMMENTS TO FOR'], 'FOR-2', 'NOT TO SCALE')
sh.text(X, TOP, 'SECOND FLOOR: OWNER COMMENTS TO FOR ARCHITECTURE', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, SUB, 1100, 9.6)
R = (17.6, 14.6, 91.0, 69.0)
K = (RIGHT - X - LW - 24) / (R[2] - R[0]); ph = (R[3] - R[1]) * K; py = y + 22
assert py + ph < FR.y1 - 10, (py, ph, FR.y1)
pw, _ = sh.panel('s_FOR.png', 1126, R, K, X, py, 'OWNER\'S LAYOUT ON FOR\'S PLAN, 11.25.26 (WEST WALL FOLLOWS THE FIRST FLOOR)')
north(sh, X + pw - 26, py)
yy = sh.items(X + pw + 24, py + 10, [
    '#DRAWN: PLEASE CARRY INTO YOUR PLANS',
    (1, BLK, 'Master bath reworked: wet room with tub and shower, separate WC, double vanity, dressing room with wider closets.'),
    (2, BLK, 'Laundry upstairs, between baths 3 and 4.'),
    (3, BLK, 'East end extended over the two-car garage; east wall on the 7\'-6" setback line. Walk-in closet by the stair removed.'),
    (4, BLK, 'West wall follows the first floor 2\'-2" west to the setback line, so no wall overhangs or steps back.'),
    (5, BLK, 'Terrace over the living room trimmed to the narrower wing; furniture refitted.'),
    '#PROPOSED: PLEASE TEST',
    ('S', RED, 'South wall 2\'-0" north along the whole front, about 129 SF. The front planter ledge goes from 4\'-0" to 6\'-0". Master bath and baths 3 and 4 need replanning.'),
    ('V', RED, 'Floor open over the foyer, about 10\'-10" x 6\'-10", about 74 SF: a two-storey entry with the stair hall as a gallery. Bedroom 4\'s closets move into the bedroom.'),
    ('A', RED, 'Junior master wing 3\'-0" shorter with the first floor, about 50 SF. Terrace over the living room 3\'-0" shorter.'),
    ('C', RED, 'With A, replan the junior master with a reach-in closet in place of the walk-in.'),
    ('D', RED, 'Den enclosed with a glazed partition and door so it works as a private office.'),
    '#FOR FOR TO CONFIRM',
    'The second floor north wall stands 2\'-6" proud of the court wall below since the recesses came out; it needs a beam and reads as the canopy edge.',
    '#AREA UNDER AIR (ESTIMATES)',
    'FOR 11.24.26: 1,706 SF. As drawn here: about 1,990 SF. With S, V and A: about 1,735 SF. House: about 3,475 SF against a 3,450 to 3,500 SF target.',
], LW - 10, 9.2)
assert yy < FR.y1 - 10, yy
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF)
