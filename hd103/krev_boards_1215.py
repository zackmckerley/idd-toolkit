"""HD103 kitchen revision boards (Scheme 2 developed) -> 6-page PDF for owner review. All numbers from krev_1215.metrics()."""
import os, sys
from PIL import Image, ImageDraw
import krender as K
from krender import Canvas, tex_lime, tex_steel, shade, ftin
import kconcepts_1215 as C
import krev_1215 as R
from kboards_1214 import wrap, para, bullets, head, paste

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hd103_k3'
PDF = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUT, '261215.HD103.KitchenScheme2Rev.pdf')
WB, HB = 3400, 2200
INK, SOFT, RUST = (40, 36, 32), (110, 104, 96), (150, 60, 40)
FOOT = 'VILLA SHENANDOAH  |  2191 SW 23RD ST  |  HD103  |  KITCHEN, SCHEME 2 DEVELOPED, REV 12  |  12.15.26  |  CONCEPT STUDY FOR OWNER REVIEW, NOT FOR CONSTRUCTION  |  BASE PLAN: FOR ARCHITECTURE 12.11.26, DIMENSIONS SCALED, GOOD TO ABOUT 2 IN.'
TOTAL = 7

def page(title, sub, n):
    cv = Canvas(WB, HB, (255, 255, 255))
    cv.text((90, 62), title, 54, INK, serif=True); cv.text((92, 132), sub, 24, SOFT)
    cv.line([(90, 172), (WB - 90, 172)], fill=(200, 194, 186), width=2)
    cv.line([(90, HB - 70), (WB - 90, HB - 70)], fill=(220, 214, 206), width=1)
    cv.text((90, HB - 50), FOOT, 18, SOFT); cv.text((WB - 90, HB - 50), f'{n} / {TOTAL}', 18, SOFT, anchor='ra')
    return cv

def elev(fn, L, g, k, **kw):
    cv = Canvas(int((L + 40) * k), int((132 + 34) * k), (255, 255, 255)); cv.pxs = k / 3.4
    fn(cv, 20 * k, (132 + 10) * k, k, g, **kw); return cv.im

def scalebar(cv, x, y, ppf, feet=(0, 1, 2, 4)):
    L = feet[-1] * ppf
    for i, (a, b) in enumerate(zip(feet, feet[1:])):
        cv.rect((x + a * ppf, y, x + b * ppf, y + 9), fill=(60, 56, 52) if i % 2 == 0 else (255, 255, 255), outline=(60, 56, 52))
    for f in feet: cv.text((x + f * ppf, y + 14), str(f), 19, SOFT, anchor='ma')
    cv.text((x + L + 14, y + 14), 'FT', 19, SOFT)

def placed(cv, im, x, y, k):
    paste(cv, im, x, y)
    ppf = 12 * k; scalebar(cv, x + im.size[0] - 4 * ppf - 90, y + int((142 + 17.5) * k), ppf)

def qa(cv, x, y, q, a, sz, width):
    cv.text((x, y), q, sz, INK, True); y += int(sz * 1.45)
    return para(cv, x, y, a, sz, width, SOFT) + 12

def numbers(cv, x, y, rows, w, sz=21, col=470, bold_last=False):
    for i, (a, b) in enumerate(rows):
        if i % 2 == 0: cv.rect((x - 8, y - 6, x + w, y + sz + 8), fill=(246, 243, 238))
        last = bold_last and i == len(rows) - 1
        cv.text((x, y), a, sz, INK if last else SOFT, last); cv.text((x + col, y), b, sz, INK, True); y += int(sz * 1.62)
    return y

def swatches(cv, x, y, sz=130, gap=230):
    items = [(R.tex_oak(sz, sz, True, 3), 'WALNUT-TONED WOOD', 'towers, bases, recess'),
             (R.tex_stone(sz, sz, seed=5), 'HONED BEIGE LIMESTONE', 'island, table, counters; porcelain to match on the walls'),
             (Image.new('RGB', (sz, sz), R.LACQ8), 'GREIGE MATTE LACQUER', 'hood cabinets, scullery fronts'),
             (Image.new('RGB', (sz, sz), K.BRONZE), 'DARK BRONZE', 'pulls, plinth, pendants'),
             (Image.new('RGB', (sz, sz), (38, 38, 40)), 'BLACK', 'faucets, ovens, pot filler')]
    for i, (im, a, b) in enumerate(items):
        xx = x + i * (sz + gap)
        paste(cv, im, xx, y); cv.rect((xx, y, xx + sz, y + sz), outline=(150, 142, 130), width=1)
        cv.text((xx, y + sz + 12), a, 19, INK, True); cv.text((xx, y + sz + 40), b, 18, SOFT)
    return y + sz + 72

# ------------------------------------------------------------------ page 1: plan and answers
def p1(pim, g, m):
    cv = page('KITCHEN: SCHEME 2 DEVELOPED', 'THE HEARTH KITCHEN  |  PLAN AND YOUR 12.15 DECISIONS  |  VIEW LETTERS A TO F POINT TO THE ELEVATIONS', 1)
    ph = HB - 190 - 100; pw = int(pim.size[0] * ph / pim.size[1])
    paste(cv, pim.resize((pw, ph), Image.LANCZOS), 90, 190); cv.rect((90, 190, 90 + pw, 190 + ph), outline=(200, 196, 190), width=2)
    ax, ay = 90 + pw - 60, 250
    cv.d.polygon([(ax, ay - 32), (ax - 13, ay + 6), (ax + 13, ay + 6)], fill=(60, 60, 60)); cv.text((ax, ay + 26), 'N', 22, (60, 60, 60), True, 'mm')
    ppf = C.R * pw / pim.size[0]; sx0 = 90 + pw - 8 * ppf - 110; sy0 = 300
    cv.rect((sx0 - 16, sy0 - 14, sx0 + 8 * ppf + 70, sy0 + 44), fill=(255, 255, 255))
    scalebar(cv, sx0, sy0, ppf, feet=(0, 2, 4, 8))
    x = 90 + pw + 80; wd = WB - 90 - x; y = 196; sz = 21
    y = head(cv, x, y, 'THE IDEA')
    y = para(cv, x, y, 'One axis and one plane hold the kitchen together. Two walnut-toned towers, 10 ft tall under a 1 ft drywall band, frame the hearth: a honed limestone back wall with the range, and three greige lacquer panels above that hide the hood. '
                       'Towers, counters and cabinets sit flush, 28-1/2 in. deep, the length of the wall. The range, the island sink and the island sit on one axis, with a limestone table for four stepping down off the island and four stools along its east side. '
                       'Colors follow your inspiration image: honed beige limestone, greige lacquer, walnut, black fittings.', 23, wd) + 14
    y = head(cv, x, y, 'YOUR LATEST COMMENTS, AS DRAWN')
    y = bullets(cv, x, y, ['South wall: the wood wainscot and the stone band are off. The wall is limestone-tone plaster from floor to ceiling, washed by the LED at the window head. The scullery east wall, the one you see through the open doorway, takes the same plaster.',
                           'Hood cabinets: one level of three tall lacquer panels, lined up with the drawers and the range below (27, 36 and 27 in.), in place of eight small doors.',
                           'Six savings you picked, about $19K to $33K together (estimate): scullery fronts in matte lacquer, a flat wood face on the east side of the island, stock bronze pulls, the scullery opening left open with no door, limestone-look porcelain on the back wall and the recess, and wood shelves at the coffee bar. The wine column stays.',
                           'Drywall band: every tall cabinet now stops at 10\'-0" under 1 ft of drywall, flush with the cabinet faces behind a 1/2 in. shadow reveal: the west wall, the east recess and the scullery pantry. With the south wall and the north return, the millwork sits in a drywall frame.',
                           'Fourth stool: four counter stools on the east side of the island, 24 in. apiece.',
                           'Walls: the walls I added are now drawn the way FOR draws theirs, hatched outside walls and plain partitions. The fridge and freezer door swings are off the plan.',
                           'Lights: one slim linear pendant over the island and a matching one over the table, undersides on the 6\'-0" line. Page 7 is the lighting plan: 23 downlights now (three added where the first pass left the freezer, the broom closet and the foyer threshold dark) and a wash on the scullery plaster wall.',
                           'Colors: taken from your inspiration image. The stone is now a honed beige limestone look, not a veined slab; the wood is a walnut tone; the floor reads as light oak in the renders.',
                           'Hood: greige lacquer cabinets in place of the stone lintel. It is cheaper, by about $4K to $8K (estimate), and it removes the steel frame and the 700 to 1,100 lb of stone. You lose the stone running to the ceiling.'], sz, wd) + 2
    y = head(cv, x, y, 'EARLIER 12.15 DECISIONS, STILL DRAWN')
    y = bullets(cv, x, y, [f'Dining: Option 1. The table and the four casual seats stay, and FOR moves the 2\'-8" pier to the south end of the dining windows, so the glass centers within {m["win_off"]} in. of the table.',
                           f'East wall: one recess, {ftin(m["niche"][0])} long, with {m["wine"]} in. wine, {m["coffee"]} in. coffee and bar and {m["ewall_len"]:g} in. of cabinets; {ftin(m["open_wall"])} of plain drywall each side of the scullery door.',
                           f'Scullery: window and sink centered on the room (FOR moves the window {m["sc_win_move"]} in. east), east wall bare, the opening left open as FOR drew it.',
                           'West wall: drywall return at the north end; pot filler over the range; casual chairs pushed in, dining chairs half way in.'], sz, wd) + 2
    y = head(cv, x, y + 2, 'TRADE-OFFS')
    y = bullets(cv, x, y, [f'With the east chairs or the stools in use, about {m["seat_e_to_wall"]} in. remains behind them: you can reach the coffee and wine, but it is a squeeze to pass.',
                           'Storage is about 2,000 in. of shelf and drawer frontage (my count, estimate), right at the 2,000 guideline. The foot given to the drywall band was out of reach.',
                           'The hood cabinets start at 6\'-0", 36 in. over the range: the liner maker confirms capture at that height.',
                           f'The dining table stays {m["dining_vs_foyer"]} in. north of the foyer center, which cannot move. If FOR cannot move the pier, the fallback is the table 29 in. south, with 4\'-0" between the tables.'], sz, wd) + 2
    y = head(cv, x, y, 'KEY NUMBERS')
    L = m['legs']
    y = numbers(cv, x, y, [('Work triangle', f'{m["tri"]:.1f} ft ({L[0]:.2f} / {L[1]:.2f} / {L[2]:.2f})'),
                           ('Range aisle', f'{m["aisle"]} in. from the towers, counters and range handle'),
                           ('Island to the east side', f'{m["east_aisle"]} in. from the stone edge; about 39 in. behind an occupied stool'), ('Walkway at the south wall', ftin(m['south_pass'])),
                           ('Casual table to dining table', f'{ftin(m["tables_e2e"])} edge to edge ({m["seats_to_dining"]} in. between chairs with both in use)'),
                           ('Dining table to sofa console', f'{ftin(m["dining_e2c"])} ({m["dining_to_console"]} in. behind chairs in use)'),
                           ('Dining table ends', f'{m["dining_west"]} in. to the west windows (2 under the usual 36), {m["dining_east"]} in. to the foyer side'),
                           ('Range to scullery door', f'about {m["walk_range"]:.0f} ft (Scheme 2: about 28, to its moved opening)'),
                           ('Storage', 'about 2,000 in. of shelf and drawer frontage (my count, estimate); guideline 2,000')], wd, sz)
    assert y < HB - 80, ('page 1 overflows', y)
    return cv

# ------------------------------------------------------------------ page 2: the hero view
def p2(f_im, kf, g, m):
    cv = page('THE VIEW FROM THE FOYER SIDE', 'F  LOOKING WEST FROM THE EAST AISLE: THE ISLAND IN FRONT OF THE HEARTH', 2)
    x, y = 90, 196
    placed(cv, f_im, x, y + 10, kf)
    xr = x + f_im.size[0] + 40; wd = WB - 90 - xr
    ty = head(cv, xr, y + 6, 'WHAT SETS IT APART')
    ty = bullets(cv, xr, ty, ['One plane. Towers, counters and hood cabinets sit flush the length of the wall, between the south wall and a drywall return.',
                              'One axis. The range, the sink and the island line up, and you read it from the foyer side.',
                              'Three materials, from your inspiration image: walnut-toned wood, honed beige limestone, greige lacquer. Black only at the fittings and ovens.',
                              'An island that reads as furniture: limestone block with waterfall ends, a flat walnut-toned face behind four stools, a bronze plinth with a line of light under it.',
                              'A limestone table for four on a fluted drum, stepping down off the island.',
                              'Appliances recede. The hood is inside the lacquer cabinets, the columns sit flush in the towers, the second sink and dishwasher are in the scullery, coffee and wine are in the recess.',
                              'Two slim linear pendants, island and table, hang on the 6\'-0" line of the hood cabinets, so they do not cut the hearth.'], 21, wd)
    assert ty < HB - 84, ('page 2 overflows', ty)
    return cv

# ------------------------------------------------------------------ page 3: the hearth wall
def p3(a_im, ka, alt_im, kalt, g, m):
    cv = page('THE HEARTH WALL', 'A  RANGE WALL, LOOKING WEST  |  LIMESTONE BACK WALL, LACQUER HOOD CABINETS', 3)
    x, y = 90, 196
    cv.text((x, y), 'A   HEARTH WALL, LOOKING WEST', 24, INK, True); placed(cv, a_im, x, y + 40, ka)
    xr = x + a_im.size[0] + 60; wd = WB - 90 - xr
    ty = y
    ty = head(cv, xr, ty, 'THE HOOD CABINETS')
    ty = bullets(cv, xr, ty, [f'Greige lacquer cabinets across the full {ftin(m["alcove"])} hearth, flush with the towers: one level of three tall panels, 6\'-0" to 10\'-0", lined up with the drawers and the range below (27, 36 and 27 in.).',
                              'The hood liner (42 in. minimum) sits in the underside, behind the center panel, with LED along the whole underside. The center panel is fixed in front of the duct; the two side panels are doors.',
                              'Why it replaced the stone lintel: about $4K to $8K less (estimate), no steel frame, no 700 to 1,100 lb of stone to hang. What it gives up: the stone running from the counter to the ceiling.',
                              'Back wall: limestone-look porcelain slab from the counter to the cabinets, with the pot filler. Real limestone stays on the counters, the island and the table.'], 19, wd) + 4
    ty = head(cv, xr, ty, 'FOR TO CONFIRM')
    ty = bullets(cv, xr, ty, ['Hood: liner with its blower serviced from below, or a remote blower; duct route and cap (the west wall faces SW 22nd Ave); make-up air: Florida exempts single-family hoods up to 800 CFM where no gravity-vent appliance is in the conditioned space (2014 HB 7147; FBC Residential M1503.6), so confirm against the liner chosen.',
                              'Fridge and freezer columns set about 4-1/2 in. forward in the 28-1/2 in. towers (Thermador installation guide).',
                              'Circuits: range (50A), wine column, espresso (with water and a drain), refrigerated drawers if chosen; 3 island receptacles (NEC 2020).',
                              f'West wall: {m["west_mill"]} in. of millwork in a wall scaled at 210 in. on a base good to about 2 in. With the 4-1/2 in. return it reaches 2 in. past FOR\'s present window jamb, so it depends on the pier move. The broom closet width is the adjuster; your CAD dimensions decide it. Ceiling drawn at 11\'-0".',
                              'East wall: the niche recess extended 4\'-2" south at its 25 in. depth, framed into the scullery and the end of the pantry. Confirm nothing structural or plumbed runs in that wall.',
                              'West dining windows (owner 12.15): the 2\'-8" pier moves from the north end to the south end, beside the broom closet, so the glass centers on the dining table. Check against the second floor windows above and the SW 22nd Ave elevation.',
                              f'Scullery window (owner 12.15): {m["sc_win_move"]} in. east, to center on the room. That leaves {ftin(m["sc_win_gap"])} of wall between it and the kitchen strip window on the street side.',
                              'Drywall band: 1 ft deep at the ceiling over every tall cabinet, flush with the faces (28-1/2 in. out on the west wall) with a 1/2 in. reveal. It can carry the hood duct.',
                              'South strip window: glass to start 9 in. further east, clear of the pantry tower; mullion re-centered. 9 in. leaves about 1/2 in. of return at the tower face; 12 in. would give 3.'], 19, wd)
    assert ty < HB - 84, ('page 3 right overflows', ty)
    by = y + 40 + a_im.size[1] + 24; cw = a_im.size[0] // 2 - 30
    y1 = head(cv, x, by, 'APPLIANCES')
    y1 = bullets(cv, x, y1, ['36 in. induction range (Wolf IR36550/S/T: 28-1/2 in. deep to the handle, 50A 240V)', '30 in. wall oven and 30 in. speed oven in the south tower, speed oven head at 5\'-6"',
                             '30 in. fridge and 18 in. freezer columns together, panel-ready, both hinged north (Thermador Freedom, 84 in.). Your 12.14 pair opened from the middle; hinging the fridge north keeps its door off the hearth counter',
                             'Hood liner, 42 in. minimum, in the lacquer cabinets', 'Wall-mounted pot filler on the back wall, 16 in. over the cooktop, on the seam line: the fabricator cores it or FOR shifts it', '24 in. panel-ready DW at the island sink and in the scullery'], 19, cw)
    y3 = head(cv, x + cw + 60, by, 'LAYOUT OF THE WALL')
    y3 = bullets(cv, x + cw + 60, y3, [f'South tower {ftin(m["block_in"])} at the corner: 18 in. pull-out pantry, ovens. North tower {ftin(m["block_in"])}: fridge, freezer.',
                                       f'{m["broom"]} in. broom closet north of the freezer, in the same plane and depth as the towers, behind a 1 in. shadow joint. Touch latch, no pull. A 4-1/2 in. drywall return closes the north end.',
                                       f'Hearth {ftin(m["alcove"])}: {m["base"]} in. drawers, range, {m["base"]} in. drawers.',
                                       'Towers, counters and hood cabinets all 28-1/2 in. deep, on the range handle line. Stock bronze bar pulls, 24 in. on the tall doors.',
                                       'Lines: 5\'-6" (speed oven head), 6\'-0" (hood cabinets, window sill), 7\'-0" (tower door split), 8\'-0" (window head, scullery door), 10\'-0" (top of every tall cabinet, drywall above).'], 19, cw)
    ym = max(y1, y3) + 8; ym = head(cv, x, ym, 'MATERIALS'); ym = swatches(cv, x, ym, sz=120, gap=240)
    assert ym < HB - 76, ('page 3 bottom overflows', ym)
    return cv

# ------------------------------------------------------------------ page 4: island, table, south wall
def p4(b_im, kb, c_im, kc, g, m):
    cv = page('ISLAND, TABLE AND SOUTH WALL', 'B  ISLAND AND TABLE, LOOKING EAST (EAST WALL BEYOND)  |  C  SOUTH WALL, LOOKING SOUTH FROM THE WALKWAY', 4)
    x, y = 90, 196
    cv.text((x, y), 'B   ISLAND AND TABLE, LOOKING EAST', 24, INK, True); placed(cv, b_im, x, y + 40, kb)
    xr = x + b_im.size[0] + 60
    cv.text((xr, y), 'C   SOUTH WALL, LOOKING SOUTH', 24, INK, True); placed(cv, c_im, xr, y + 40, kc)
    assert xr + c_im.size[0] <= WB - 70, 'page 4 too wide'
    by = y + 40 + b_im.size[1] + 24; cw = (b_im.size[0] - 60) // 2
    rb = y + 40 + c_im.size[1] + 24; rw = WB - 90 - xr
    cols = [('THE ISLAND', [f'{ftin(m["island"][0])} x {ftin(m["island"][1])} stone block with waterfall ends and a 3 in. mitered top, centered on the range and running {m["island_past_hearth"]:.0f} in. past the hearth at each end.',
                            'Cook\'s side, north to south: 8 in. pull-out, DW, sink on the range axis, 15 in. trash, 17 in. drawers. East side: a 12 in. overhang with three counter stools, 30 in. apiece, facing the hearth; a flat wood face sits behind them (view F).',
                            'Recessed bronze plinth with an LED line under it, so the block floats. Open, the DW door sits in the path from the range to the fridge.',
                            f'{m["aisle"]} in. to the range and the towers, {m["east_aisle"]} in. to the east wall, {ftin(m["south_pass"])} to the south wall. Three receptacles in the island (NEC 2020).']),
            ('THE TABLE', [f'{ftin(m["table"][0])} x {ftin(m["table"][1])} slab of the island stone at 30 in., on a 16 in. fluted stone drum and a steel subframe bolted through the island end.',
                           f'Two chairs on the north side and two on the east, {m["seat_n"]} in. each, drawn pushed in. The east pair sits 12 in. back from the corner so knees do not meet under it. No chairs on the west side: that is the fridge aisle.',
                           f'{m["seat_e_to_wall"]} in. from the east chair backs to the coffee and wine niche with the chairs in use. {m["seats_to_dining"]} in. from the north chair backs to the dining chairs ({m["table_to_dining_chairs"]} in. from the table edge).',
                           f'With the fridge door open, {m["fridge_open_to_table"]} in. remains to the table.']),
            ('SOUTH WALL AND LIGHT', ['Limestone-tone plaster, floor to ceiling, with FOR\'s strip window at 6\'-0" and an LED wash from its head. No wood, no cabinets.',
                                     'FOR\'s strip window ends 9 in. further east, clear of the pantry tower, with its mullion re-centered: two equal lites.',
                                     'Two slim linear pendants, one over the island and one over the table. LED under the hood cabinets, the plinth and the coffee shelves. Page 7 has the lighting plan.',
                                     'Downlights to be laid out on a ceiling plan (not in this set).'])]
    yy = []
    for i, (h, items) in enumerate(cols[:2]):
        cx = x + i * (cw + 60); t = head(cv, cx, by, h); yy.append(bullets(cv, cx, t, items, 21, cw))
    t = head(cv, xr, rb, cols[2][0]); yy.append(bullets(cv, xr, t, cols[2][1], 21, rw))
    assert max(yy) < HB - 84, ('page 4 overflows', max(yy))
    return cv

# ------------------------------------------------------------------ page 5: east wall, scullery
def p5(d_im, kd, e_im, ke, sc_im, g, m):
    cv = page('EAST WALL, SCULLERY, WINE AND COFFEE', 'D  EAST WALL, LOOKING EAST  |  E  SCULLERY SINK WALL, LOOKING SOUTH  |  SCULLERY PLAN', 5)
    x, y = 90, 196
    cv.text((x, y), 'D   EAST WALL: WINE, COFFEE AND BAR, RECESSED CABINETS, SCULLERY DOOR', 24, INK, True); placed(cv, d_im, x, y + 40, kd)
    xr = x + d_im.size[0] + 60
    cv.text((xr, y), 'E   SCULLERY, LOOKING SOUTH', 24, INK, True); placed(cv, e_im, xr, y + 40, ke)
    xs = xr + e_im.size[0] + 50
    if xs + sc_im.size[0] > WB - 90:
        s_ = (WB - 90 - xs) / sc_im.size[0]; sc_im = sc_im.resize((int(sc_im.size[0] * s_), int(sc_im.size[1] * s_)), Image.LANCZOS)
    cv.text((xs, y), 'SCULLERY PLAN', 24, INK, True); paste(cv, sc_im, xs, y + 40); cv.rect((xs, y + 40, xs + sc_im.size[0], y + 40 + sc_im.size[1]), outline=(200, 196, 190), width=2)
    assert xs + sc_im.size[0] <= WB - 90, ('page 5 too wide', xs + sc_im.size[0])
    by = y + 40 + max(d_im.size[1], e_im.size[1], sc_im.size[1]) + 24; cw = (WB - 180 - 60) // 2
    t = head(cv, x, by, 'EAST WALL AND NICHE')
    y1 = bullets(cv, x, t, [f'One recess, {ftin(m["niche"][0])} long and 25 in. deep, framed in wood to 10\'-0" under the drywall band: {m["wine"]} in. wine column, {m["coffee"]} in. coffee and bar, {m["ewall_len"]:g} in. of cabinets.',
                            f'Four equal wood doors, {m["door4"]:g} in. each, across the coffee uppers and the cabinets; the wine column keeps its 24 in. door.',
                            f'{ftin(m["open_wall"])} of plain drywall each side of the scullery door, floor to ceiling, so the recess reads built in on both sides. The recess ends within 1/2 in. of the range axis.',
                            f'{m["wine"]} in. glass-door wine column, 84 in. tall, hinged on the coffee side, wood door above. Confirm its cutout depth against the {m["niche"][1]} in. niche.',
                            f'{m["coffee"]} in. coffee and bar: two drawers (refrigerated drawers an option), stone counter, porcelain back wall, two lit wood shelves (the lower on the 5\'-6" line), plumbed espresso machine. Water from the powder room wall.'], 21, cw)
    t = head(cv, x + cw + 60, by, 'SCULLERY')
    y2 = bullets(cv, x + cw + 60, t, [f'Counter {ftin(m["sc_counter"])}, wall to wall, symmetric about the sink: {m["tray"]} in. tray pull-out, {m["sc_trash"]} in. trash and recycling, 36 in. sink, 24 in. DW, {m["sc_draw"]} in. pull-out.',
                                      f'Window and sink centered on the room: the window moves {m["sc_win_move"]} in. east of where FOR has it.',
                                      'East wall bare, in the same limestone-tone plaster as the kitchen south wall: it is the wall you see through the open doorway.',
                                      f'Pantry {ftin(m["pantry_w"])} along the north wall, to 10\'-0" under the same drywall band. The kitchen recess takes {m["pantry_lost"]} in. off its west end.',
                                      f'Clear floor {ftin(m["sc_clear"][0])} x {ftin(m["sc_clear"][1])}, less a 25 x 26 in. corner at the recess.'], 21, cw)
    assert max(y1, y2) < HB - 84, ('page 5 overflows', max(y1, y2))
    return cv

# ------------------------------------------------------------------ page 6: market, wood tone, cost
BUDGET = [('Cabinetry, lacquer hood panels and scullery', '$75K to $96K', 'about 90 LF of fronts (talls counted twice), wood in the kitchen and lacquer in the scullery, local custom shop'),
          ('Stone and porcelain, fabricated and set', '$14K to $24K', 'limestone on the island, table and counters; limestone-look porcelain on the back wall and the recess'),
          ('Hood liner, blower, duct', '$5K to $9K', ''),
          ('Appliances', '$52K to $62K', 'columns $16.2K (12.13 prices); wine column $9.5K as priced at 18 in., more at the 24 in. drawn; range, ovens, DWs, espresso'),
          ('Table base, bronze plinth, stock pulls, LED, two linear pendants', '$7K to $11K', ''),
          ('Plumbing fixtures, framing, plaster, appliance install', '$14K to $24K', 'sinks, faucets, pot filler, disposers; recess and band framing; plaster on two walls. Stools, furniture, downlights, chandelier not included'),
          ('Kitchen and scullery, total', '$167K to $226K', 'about 5 to 7 percent of a $3.4MM sale')]
SAVE = ['Taken on 12.15: lacquer scullery fronts, flat island face, stock pulls, no scullery door, porcelain on the walls, wood coffee shelves. About $19K to $33K (estimate).',
        'Still available: wine column out, drawers and shelves in its place, about $10K less. Kept, because both $3.5MM to $4.0MM east Shenandoah comps have one.',
        'Do not save on the island, the table or the towers.']
FINDS = ['The best kitchens treat appliances as part of the building: flush columns, ovens set in the wall units, one stone wrapping the island and the hood surround, bronze channels (AIA, Arclinea).',
         'Stone islands are cut so the veins run from the top down the sides and read as one block (Wallpaper, Henge).',
         'Vincent Van Duysen\'s kitchens for Dada pair walnut-toned wood with heavily veined stone and set a dining surface off the island (Azure).',
         'Designers surveyed for 2026 want hidden sculleries, drinks stations and statement stone, and call these overdone: light oak with Taj Mahal counters, oversized hood boxes, fully fluted cabinets, gloss lacquer, handle-free minimalism (Homes & Gardens). Here the hood reads as wall, the reeding is on one island face only, and the towers have pulls.',
         'Your 12.13 comp photos: every sale at $3.5MM and up with kitchen photos has panel-ready fridge and freezer columns; the two at $3.5MM to $4.0MM add a wine column. This kitchen has both.']
SOURCES = ['homesandgardens.com/kitchens/kitchen-trends-2026', 'homesandgardens.com/kitchens/kitchen-trends-designers-say-already-feel-overdone-in-2026',
           'aia.org/article/integration-and-expression-appliances-architecture-not-separate-objects', 'wallpaper.com/w-bespoke/henge-kitchens', 'azuremagazine.com/article/vincent-van-duysen-kitchen',
           'homeguide.com/costs/high-end-kitchen-remodel-cost', 'blockrenovation.com/guides/high-end-kitchen-remodel-budgeting-luxury-costs', 'fixr.com/costs/quartzite-countertop-installation',
           'slabwise.com/guides/porcelain-countertop-installation-cost']

def p6(nat_im, smk_im, g, m):
    cv = page('MARKET, WOOD TONE AND COST', 'WHAT THE BEST KITCHENS DO  |  WALNUT TONE OR LIGHTER OAK  |  BUDGET ESTIMATE AND WHERE TO SAVE', 6)
    x, y = 90, 196
    cv.text((x, y), 'WALNUT TONE, FROM YOUR INSPIRATION IMAGE', 24, INK, True); paste(cv, smk_im, x, y + 40)
    x2 = x + smk_im.size[0] + 40
    cv.text((x2, y), 'ALTERNATE: LIGHTER OAK', 24, INK, True); paste(cv, nat_im, x2, y + 40)
    xr = x2 + nat_im.size[0] + 50; wd = WB - 90 - xr
    ty = head(cv, xr, y, 'WHAT THE RESEARCH SAYS')
    ty = bullets(cv, xr, ty, FINDS, 20, wd)
    by = y + 40 + smk_im.size[1] + 10
    assert ty < by + 400, ('page 6 right column long', ty)
    lw = x2 + nat_im.size[0] - x
    t = head(cv, x, by, 'BUDGET ESTIMATE, KITCHEN AND SCULLERY')
    t = para(cv, x, t, 'No kitchen budget is on file, so this is my estimate from published cost ranges and the 12.13 appliance prices, not a bid. It excludes electrical and plumbing rough-in, lighting other than the two pendants, flooring and design fees. Tell me your number and I will fit the design to it.', 20, lw, SOFT) + 10
    for i, (a, b, c) in enumerate(BUDGET):
        last = i == len(BUDGET) - 1
        if i % 2 == 0: cv.rect((x - 8, t - 6, x + lw, t + 30), fill=(246, 243, 238))
        cv.text((x, t), a, 21, INK, last); cv.text((x + 640, t), b, 21, INK, True); cv.text((x + 900, t), c, 19, SOFT); t += 37
    t += 14; t = head(cv, x, t, 'WHERE TO SAVE, IN ORDER')
    t = bullets(cv, x, t, SAVE, 20, lw)
    ty = max(ty + 16, by); ty = head(cv, xr, ty, 'SOURCES')
    for s_ in SOURCES: cv.text((xr, ty), s_, 17, SOFT); ty += 27
    assert max(t, ty) < HB - 80, ('page 6 overflows', t, ty)
    return cv

def p7(lim, g, m):
    cv = page('LIGHTING PLAN, FIRST PASS', 'KITCHEN, SCULLERY AND DINING  |  A PROPOSAL TO MARK UP  |  NO CEILING PLAN FROM FOR YET, SO POSITIONS ARE TO BE COORDINATED WITH THE STRUCTURE', 7)
    ph = HB - 190 - 100; pw = int(lim.size[0] * ph / lim.size[1]); paste(cv, lim.resize((pw, ph), Image.LANCZOS), 90, 190); cv.rect((90, 190, 90 + pw, 190 + ph), outline=(200, 196, 190), width=2)
    x = 90 + pw + 80; wd = WB - 90 - x; y = 196; F_ = R.lights(g); nd = len(F_['D']); ft = sum(abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in F_['L'])
    y = head(cv, x, y, 'WHAT IS ON THE PLAN')
    y = numbers(cv, x, y, [('Circle with a cross', f'{nd} recessed downlights, 2 in. aperture, trimless'), ('Heavy line', '2 linear pendants: about 6 ft over the island, 3 ft 6 in. over the table'),
                           ('Dashed amber line', f'about {round(ft)} ft of LED strip in {len(F_["L"])} runs'), ('Double amber ring', '1 chandelier, centered on the dining table')], wd, 21, col=330) + 10
    y = head(cv, x, y, 'FOUR LAYERS')
    y = bullets(cv, x, y, ['General: two rows of seven, centered in the west and east aisles, about 3 ft apart, running from the south wall to the foyer opening, and four around the dining table. None over the island or the table, where the pendants do the work. Scullery: three over the counter edge so the light lands on the sink and not behind you, and two in front of the pantry.',
                           'Added in this revision: one downlight in front of the freezer and broom closet, a pair at the foyer threshold, and the wall wash in the scullery. The first pass left those three spots dark.',
                           'Task: LED under the hood cabinets along the whole hearth, and under the two coffee shelves.',
                           'Accent: LED under the island plinth on both long sides, inside the wine column, a wash down the south plaster wall and the scullery stone from a slot at the window head, and a ceiling slot washing the scullery east plaster wall, the wall you see through the doorway.',
                           'Decorative: the two linear pendants, slim bronze, undersides at 6\'-0", on the island centerline (your pick), and a chandelier over the dining table (your pick).'], 21, wd) + 6
    y = head(cv, x, y, 'COLOR AND CONTROL')
    y = bullets(cv, x, y, ['2700K throughout, 90+ CRI, all dimmable (assumed: tell me if you want 3000K).',
                           'Six dimmed zones: aisle downlights, dining downlights, pendants, hearth and shelf LED, accent LED (plinth, wine, wall wash), scullery.',
                           'One scene keypad at the foyer opening and one at the scullery door.'], 21, wd) + 6
    y = head(cv, x, y, 'OPEN FOR YOU')
    y = bullets(cv, x, y, ['Chandelier: for a 9 ft table, about 5 ft long if linear or 36 in. if round, underside 30 to 34 in. over the table. Style is yours to pick.',
                           '2700K or 3000K.',
                           'Whether to wash the east drywall for art.',
                           'Pendant output: the two bars are the only light over the island sink and the table, so the fixture you pick needs to put about 400 lumens per foot downward (estimate). A purely decorative bar would need two small downlights added at the sink.'], 21, wd) + 6
    y = head(cv, x, y, 'LIMITS')
    y = para(cv, x, y, 'This is a layout to react to, not an electrical drawing. Counts and lengths come from the plan; fixture selections, circuiting and joist coordination are still to do. Downlights are not in the kitchen budget on page 6.', 21, wd)
    assert y < HB - 84, ('page 7 overflows', y)
    return cv

def scullery_crop(pim):
    a = C.P(35.93, 31.0); b = C.P(45.6, 17.6)
    return pim.crop((int(a[0]), int(a[1]), int(b[0]), int(b[1])))

def build(walk_range):
    os.makedirs(OUT, exist_ok=True)
    g = R.geom(); m = R.metrics(g); m['walk_range'] = walk_range
    LW, LS, LI = (C.JAMB - C.KS) * 12, (C.KE - C.KW) * 12, R.island_len(g)
    R.set_wood('natural'); nat_im = elev(R.elev_hero, LI, g, 4.4)
    R.set_wood('smoked'); smk_im = elev(R.elev_hero, LI, g, 4.4)
    pim, _ = R.plan(g); pim = pim.crop((0, 0, pim.size[0], pim.size[1] - 30))
    ka, kalt, kb, kc, kd, ke, kf = 7.6, 5.2, 7.0, 5.85, 6.0, 6.0, 9.4
    a_im = elev(R.elev_west, LW, g, ka); alt_im = elev(R.elev_west, LW, g, kalt, uppers_alt=True)
    b_im = elev(R.elev_island, LI, g, kb); c_im = elev(R.elev_south, LS, g, kc)
    d_im = elev(R.elev_east, LW, g, kd); e_im = elev(R.elev_scullery, (R.SCUL[2] - R.SCUL[0]) * 12, g, ke)
    f_im = elev(R.elev_hero, LI, g, kf)
    sc = scullery_crop(pim); sc = sc.resize((int(sc.size[0] * d_im.size[1] / sc.size[1]), d_im.size[1]), Image.LANCZOS)
    pages = [p1(pim, g, m), p2(f_im, kf, g, m), p3(a_im, ka, alt_im, kalt, g, m), p4(b_im, kb, c_im, kc, g, m), p5(d_im, kd, e_im, ke, sc, g, m), p6(nat_im, smk_im, g, m), p7(R.lighting_plan(g).crop((0, 0, pim.size[0], pim.size[1])), g, m)]
    ims = [c.im for c in pages]
    for i, im in enumerate(ims): im.save(os.path.join(OUT, f'rev_board_{i + 1}.png'))
    ims[0].save(PDF, save_all=True, append_images=ims[1:], resolution=200.0,
                title=os.path.splitext(os.path.basename(PDF))[0], author='Zack McKerley', subject='Villa Shenandoah kitchen: Scheme 2 developed')
    print(PDF)
    return m

if __name__ == '__main__':
    wr = float(sys.argv[3]) if len(sys.argv) > 3 else 16.8
    build(wr)
