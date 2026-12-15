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
FOOT = 'VILLA SHENANDOAH  |  2191 SW 23RD ST  |  HD103  |  KITCHEN, SCHEME 2 DEVELOPED  |  12.15.26  |  CONCEPT STUDY FOR OWNER REVIEW, NOT FOR CONSTRUCTION  |  BASE PLAN: FOR ARCHITECTURE 12.11.26, DIMENSIONS SCALED, GOOD TO ABOUT 2 IN.'
TOTAL = 6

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
    items = [(R.tex_oak(sz, sz, True, 3), 'SMOKED RIFT OAK', 'towers, bases, wainscot'),
             (R.tex_stone(sz, sz, seed=5), 'VEINED WARM WHITE STONE', 'hearth, lintel, island, table'),
             (tex_lime(sz, sz, (sz // 2, sz // 4), seed=11), 'PALE LIMESTONE', 'floor (assumed)'),
             (Image.new('RGB', (sz, sz), K.BRONZE), 'DARK BRONZE', 'pulls, plinth, drum pendant'),
             (tex_steel(sz, sz), 'STAINLESS', 'range and ovens')]
    for i, (im, a, b) in enumerate(items):
        xx = x + i * (sz + gap)
        paste(cv, im, xx, y); cv.rect((xx, y, xx + sz, y + sz), outline=(150, 142, 130), width=1)
        cv.text((xx, y + sz + 12), a, 19, INK, True); cv.text((xx, y + sz + 40), b, 18, SOFT)
    return y + sz + 72

# ------------------------------------------------------------------ page 1: plan and answers
def p1(pim, g, m):
    cv = page('KITCHEN: SCHEME 2 DEVELOPED', 'THE HEARTH KITCHEN  |  PLAN, AND ANSWERS TO YOUR 12.14 COMMENTS  |  VIEW LETTERS A TO F POINT TO THE ELEVATIONS', 1)
    ph = HB - 190 - 100; pw = int(pim.size[0] * ph / pim.size[1])
    paste(cv, pim.resize((pw, ph), Image.LANCZOS), 90, 190); cv.rect((90, 190, 90 + pw, 190 + ph), outline=(200, 196, 190), width=2)
    ax, ay = 90 + pw - 60, 250
    cv.d.polygon([(ax, ay - 32), (ax - 13, ay + 6), (ax + 13, ay + 6)], fill=(60, 60, 60)); cv.text((ax, ay + 26), 'N', 22, (60, 60, 60), True, 'mm')
    ppf = C.R * pw / pim.size[0]; sx0 = 90 + pw - 8 * ppf - 110; sy0 = 300
    cv.rect((sx0 - 16, sy0 - 14, sx0 + 8 * ppf + 70, sy0 + 44), fill=(255, 255, 255))
    scalebar(cv, sx0, sy0, ppf, feet=(0, 2, 4, 8))
    x = 90 + pw + 80; wd = WB - 90 - x; y = 196; sz = 21
    y = head(cv, x, y, 'THE IDEA')
    y = para(cv, x, y, 'One axis and one line hold the kitchen together. Two smoked oak towers to the ceiling frame a stone hearth: one veined stone, book-matched from the counter to the ceiling, '
                       'with the range under a stone lintel that conceals the hood. The range, the lintel seam, the island sink and the island sit on one axis. An oak wainscot runs around the south and east walls at 5\'-6", '
                       'the height of the lintel\'s underside and the speed oven\'s head. A round-ended stone table steps down off the island toward the dining.', 23, wd) + 14
    y = head(cv, x, y, 'YOUR COMMENTS')
    y = qa(cv, x, y, 'Table at the north end of the island?  Yes.',
           f'At the south end it closed the cook\'s side of the island: range to inside the scullery door was about 28 ft on foot. With that end open it is about '
           f'{m["walk_range"]:.0f} ft (shortest path on the plan, estimate). The table now has a round end, so three people sit around the curve facing the cook, {m["seat_arc"]} in. apiece. '
           'The seat that sat in the range aisle with its back to the cook is gone.', sz, wd)
    y = qa(cv, x, y, 'Cabinets on the south wall?  No, agreed.',
           f'It is the wall you see from the dining and living rooms. The island stops {ftin(m["south_pass"])} short of it, so the walkway joins both aisles and leads to the scullery door. '
           'The oak wainscot continues onto the east wall, around the scullery door and the niche.', sz, wd)
    y = qa(cv, x, y, 'The utility wall.',
           f'Pantry and ovens on the south, fridge and freezer on the north, in two matching {ftin(m["block_in"])} oak towers framing a {ftin(m["alcove"])} stone hearth '
           f'with {ftin(m["base"])} of counter each side of the range. The range, ovens and fridge each have that counter beside them; the freezer shares the fridge\'s. '
           f'A {m["broom"]} in. broom closet fills the corner by the window.', sz, wd)
    y = qa(cv, x, y, 'The scullery.',
           f'Sink centered on the window, trash and a tray pull-out between it and the door, a blind corner, then the DW {m["sc_dw_corner"]} in. off the corner on the east run '
           f'(about {m["sc_dw_to_bowl"]} in. from the sink bowl), drawers and open oak shelves above. The pantry runs the full {ftin(m["pantry_w"])} north wall again. '
           'FOR\'s opening stays, with a 3\'-0" oak pocket door.', sz, wd)
    y = qa(cv, x, y, 'Wine and coffee.',
           f'In the niche: a {m["wine"]} in. full-height glass wine column beside a {m["coffee"]} in. coffee and bar, with drawers, a stone counter, a stone back wall with two lit shelves and oak doors above.', sz, wd)
    y = head(cv, x, y + 2, 'TRADE-OFFS')
    y = bullets(cv, x, y, ['The light lacquer uppers and the 42 in. stone-clad hood you picked on 12.14 become one stone lintel on a steel frame. Page 3 shows the version that keeps the uppers and the hood.',
                           'The oak is drawn smoked, one step darker than natural rift oak (page 6 shows both). Same oak, different finish, no cost change.',
                           'Everyday dishes and glasses go in the 27 in. drawers south of the range, diagonal from the island DW and clear of its open door; cutlery in the 12 in. pull-out beside the DW.',
                           f'With three at the table, the west seat leaves {m["seat_w_to_tower"]} in. to the freezer tower and the east seat {m["seat_e_to_wall"]} in. to the wine column, about {m["seat_e_to_wall"] - 24} in. with its door open. Two seats leave both aisles clear.',
                           f'The dining sits {m["dining_shift_win"]} in. north of the west windows\' center and about 4 ft north of the foyer opening\'s center, to keep {m["seats_to_dining"]} in. between the casual and dining chairs. '
                           'On 11.25 you were open to shifting the foyer wall to center the dining; that is now about a 4 ft move for FOR to study.'], sz, wd) + 2
    y = head(cv, x, y, 'KEY NUMBERS')
    L = m['legs']
    y = numbers(cv, x, y, [('Work triangle', f'{m["tri"]:.1f} ft ({L[0]:.2f} / {L[1]:.2f} / {L[2]:.2f})'),
                           ('Range aisle, handle to island', f'{m["aisle"]} in. ({m["aisle_counter"]} at the counters)'),
                           ('Island to east wall', f'{m["east_aisle"]} in.'), ('Walkway at the south wall', ftin(m['south_pass'])),
                           ('Casual chairs to dining chairs', f'{m["seats_to_dining"]} in. ({m["table_to_dining_chairs"]} from the table edge)'),
                           ('Dining chairs to sofa console', f'{m["dining_to_console"]} in.'),
                           ('Dining table ends', f'{m["dining_west"]} in. to the west windows (2 under the usual 36), {m["dining_east"]} in. to the foyer side'),
                           ('Range to scullery door', f'about {m["walk_range"]:.0f} ft (Scheme 2: about 28, to its moved opening)')], wd, sz)
    y += 8; y = head(cv, x, y, 'KEPT FROM YOUR 12.14 PICKS')
    y = para(cv, x, y, '36 in. induction range. 30 in. fridge and 18 in. freezer columns together. Island sink centered on the range. Casual table at 30 in. in the counter stone. '
                       'Dining for 8 on its own. Oak on the bases and the tall wall.', sz, wd)
    assert y < HB - 80, ('page 1 overflows', y)
    return cv

# ------------------------------------------------------------------ page 2: the hero view
def p2(f_im, kf, g, m):
    cv = page('THE VIEW FROM THE FOYER SIDE', 'F  LOOKING WEST FROM THE EAST AISLE: THE ISLAND IN FRONT OF THE HEARTH  |  THIS IS THE VIEW A BUYER SEES FIRST', 2)
    x, y = 90, 196
    placed(cv, f_im, x, y + 10, kf)
    xr = x + f_im.size[0] + 40; wd = WB - 90 - xr
    ty = head(cv, xr, y + 6, 'WHAT SETS IT APART')
    ty = bullets(cv, xr, ty, [f'One stone, book-matched, from the counter to the ceiling: {ftin(m["alcove"])} wide and 8\'-0" tall, framed in oak. A 42 in. hood shows a strip of it; this shows all of it.',
                              'One axis. The range, the seam in the stone, the sink and the island line up, and you read it from the foyer side.',
                              'A warmer, deeper wood. Designers surveyed for 2026 call light oak with cream stone overdone; a walnut-toned wood with a veined stone is the pairing Vincent Van Duysen uses for Dada.',
                              'An island that reads as furniture: reeded oak between stone ends, on a recessed bronze plinth with a line of light under it.',
                              'A round-ended stone table on a fluted stone drum, three seats facing the cook.',
                              'Nothing on display. The hood is inside the lintel, the columns and ovens are flush in the towers, the cleanup is in the scullery, coffee and wine are in the niche.',
                              'One line at 5\'-6" around the room, and no pendant over the island: the hearth stays in view. One bronze drum hangs over the table.'], 21, wd)
    assert ty < HB - 84, ('page 2 overflows', ty)
    return cv

# ------------------------------------------------------------------ page 3: the hearth wall
def p3(a_im, ka, alt_im, kalt, g, m):
    cv = page('THE HEARTH WALL', 'A  RANGE WALL, LOOKING WEST  |  RECOMMENDED, WITH THE ALTERNATE THAT KEEPS THE LACQUER UPPERS AND THE HOOD', 3)
    x, y = 90, 196
    cv.text((x, y), 'A   RECOMMENDED: STONE LINTEL', 24, INK, True); placed(cv, a_im, x, y + 40, ka)
    xr = x + a_im.size[0] + 60; wd = WB - 90 - xr
    cv.text((xr, y), 'A   ALTERNATE: LACQUER UPPERS AND A 42 IN. STONE HOOD', 24, INK, True); placed(cv, alt_im, xr, y + 40, kalt)
    ty = y + 40 + alt_im.size[1] + 24
    ty = head(cv, xr, ty, 'THE CHOICE')
    ty = para(cv, xr, ty, 'I recommend the lintel: two materials, one gesture, and nothing to open above the counter. '
                          'The alternate keeps your 12.14 picks, light lacquer uppers and a 42 in. stone-clad hood: two 24 in. wall cabinets to the ceiling, a third material on the wall, and a hood box.', 20, wd) + 12
    ty = head(cv, xr, ty, 'HOW THE LINTEL WORKS')
    ty = bullets(cv, xr, ty, [f'A stone-clad box on a steel frame across the full {ftin(m["alcove"])} hearth. Its face sits on the counter line, 2-3/4 in. behind the towers, so it shows a reveal at each tower and does not overhang the counters.',
                              f'Its underside is 5\'-6", {m["lintel_clear"]:.0f} in. above the range, the same line as the speed oven\'s head and the top of the wainscot. The liner (42 in. minimum) and LED sit in the underside, the liner\'s front within 3 in. of the face.',
                              'Four slabs: two book-matched on the lintel, two on the back wall, seams on the range centerline. Same stone as the island and table.',
                              'The underside covers both 27 in. counters at 30 in., the same headroom as at the range. Raising it to 6\'-0" (36 in. over the range, on the window sill line) gives more; the liner maker would need to confirm capture at that height.'], 19, wd) + 4
    ty = head(cv, xr, ty, 'FOR TO CONFIRM')
    ty = bullets(cv, xr, ty, ['Lintel: steel frame anchored to the west wall or the structure above. About 700 to 1,100 lb in 2 to 3 cm stone (estimate); lighter in 12 mm porcelain slab (7 to 9 lb/SF) or honeycomb-backed stone (about 3 to 4 lb/SF).',
                              'Hood: liner with its blower serviced from below, or a remote blower; duct route and cap (the west wall faces SW 22nd Ave); make-up air over 400 CFM (FBC Residential M1503.6).',
                              'Fridge and freezer columns set about 4-1/2 in. forward in the 28-1/2 in. towers (Thermador installation guide).',
                              'Circuits: range (50A), wine column, espresso (with water and a drain), refrigerated drawers if chosen; 3 island receptacles (NEC 2020).',
                              'Heavy-duty frame for the pocket door (drawn 8\'-0") in the 4 in. partition; wainscot on the pocket wall glued, no fasteners into the pocket.',
                              'Ceiling height (drawn at 11\'-0"), and the north tower\'s end panel at the dining window jamb, 2 in. away.'], 19, wd)
    assert ty < HB - 84, ('page 3 right overflows', ty)
    by = y + 40 + a_im.size[1] + 24; cw = a_im.size[0] // 2 - 30
    y1 = head(cv, x, by, 'APPLIANCES')
    y1 = bullets(cv, x, y1, ['36 in. induction range (Wolf IR36550/S/T: 28-1/2 in. deep to the handle, 50A 240V)', '30 in. wall oven and 30 in. speed oven in the south tower, speed oven head at 5\'-6"',
                             '30 in. fridge and 18 in. freezer columns together, panel-ready, both hinged north (Thermador Freedom, 84 in.)',
                             'Hood liner, 42 in. minimum, in the lintel', '24 in. panel-ready DW at the island sink and in the scullery'], 19, cw)
    y3 = head(cv, x + cw + 60, by, 'LAYOUT OF THE WALL')
    y3 = bullets(cv, x + cw + 60, y3, [f'{m["broom"]} in. broom closet, {m["broom_d"]} in. deep, in the corner: its face on the window jamb, set back from the towers.',
                                       f'South tower {ftin(m["block_in"])}: 18 in. pantry, ovens. North tower {ftin(m["block_in"])}: fridge, freezer.',
                                       f'Hearth {ftin(m["alcove"])}: {m["base"]} in. drawers, range, {m["base"]} in. drawers.',
                                       'Towers 28-1/2 in. deep, on the range handle line; counters and lintel face 25-3/4 in. Full-height bronze edge pulls.',
                                       'Lines: 5\'-6" (lintel, speed oven, wainscot), 7\'-0" (tower door split), 8\'-0" (window head, scullery door).'], 19, cw)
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
                            'Cook\'s side, north to south: 12 in. pull-out, DW, sink on the range axis, trash, 18 in. drawers. East face: reeded oak doors (view F).',
                            'Recessed bronze plinth with an LED line under it, so the block floats. Open, the DW door sits in the path from the range to the fridge.',
                            f'{m["aisle"]} in. to the range and the towers, {m["east_aisle"]} in. to the east wall, {ftin(m["south_pass"])} to the south wall. Three receptacles in the island (NEC 2020).']),
            ('THE TABLE', [f'{ftin(m["table"][0])} wide, {ftin(m["table"][1])} long, round-ended slab of the island stone at 30 in., on a 14 in. fluted stone drum and a steel subframe bolted through the island end.',
                           f'Three seats around the curve, {m["seat_arc"]} in. apiece, facing the cook and the hearth. With three seated: {m["seat_w_to_tower"]} in. to the freezer tower, {m["seat_e_to_wall"]} in. to the wine column.',
                           f'{m["seats_to_dining"]} in. from the north seat back to the dining chairs ({m["table_to_dining_chairs"]} in. from the table edge). With the fridge door open, {m["fridge_open_to_table"]} in. remains to the island.']),
            ('SOUTH WALL AND LIGHT', ['Oak wainscot to 5\'-6", joints set out from the window mullion, a stone band to the sill, FOR\'s strip window at 6\'-0". No cabinets.',
                                     'The wainscot and band continue onto the east wall (page 5).',
                                     'No pendant over the island. One bronze drum over the table; LED under the lintel, the plinth and the coffee shelves.',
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
    cv.text((x, y), 'D   EAST WALL: WINE, COFFEE AND BAR, SCULLERY DOOR', 24, INK, True); placed(cv, d_im, x, y + 40, kd)
    xr = x + d_im.size[0] + 60
    cv.text((xr, y), 'E   SCULLERY, LOOKING SOUTH', 24, INK, True); placed(cv, e_im, xr, y + 40, ke)
    xs = xr + e_im.size[0] + 50
    if xs + sc_im.size[0] > WB - 90:
        s_ = (WB - 90 - xs) / sc_im.size[0]; sc_im = sc_im.resize((int(sc_im.size[0] * s_), int(sc_im.size[1] * s_)), Image.LANCZOS)
    cv.text((xs, y), 'SCULLERY PLAN', 24, INK, True); paste(cv, sc_im, xs, y + 40); cv.rect((xs, y + 40, xs + sc_im.size[0], y + 40 + sc_im.size[1]), outline=(200, 196, 190), width=2)
    assert xs + sc_im.size[0] <= WB - 90, ('page 5 too wide', xs + sc_im.size[0])
    by = y + 40 + max(d_im.size[1], e_im.size[1], sc_im.size[1]) + 24; cw = (WB - 180 - 60) // 2
    t = head(cv, x, by, 'EAST WALL AND NICHE')
    y1 = bullets(cv, x, t, ['Oak wainscot and stone band carried from the south wall: one panel south of the scullery door, three between the door and the niche.',
                            'Scullery opening kept open, with a 3\'-0" oak pocket door sliding north into the wall.',
                            f'Niche {ftin(m["niche"][0])} wide, {m["niche"][1]} in. deep, oak-framed to the ceiling.',
                            f'{m["wine"]} in. glass-door wine column, 84 in. tall, hinged on the coffee side, oak door above. Confirm its cutout depth against the {m["niche"][1]} in. niche.',
                            f'{m["coffee"]} in. coffee and bar: two drawers (refrigerated drawers an option), stone counter and back wall, two lit stone shelves (the lower on the 5\'-6" line), plumbed espresso machine. Water from the powder room wall.'], 21, cw)
    t = head(cv, x + cw + 60, by, 'SCULLERY')
    y2 = bullets(cv, x + cw + 60, t, [f'Sink centered on the window. A 15 in. trash pull-out and a {m["tray"]} in. tray pull-out between the sink and the door; keep the top drawer at the door shallow.',
                                      f'Blind corner east of the sink. DW on the east run {m["sc_dw_corner"]} in. off the corner, about {m["sc_dw_to_bowl"]} in. from the sink bowl, then {m["sc_east_draw"]} in. drawers; open oak shelves above.',
                                      f'Full-width pantry, {ftin(m["pantry_w"])}, to the ceiling. The east run stops {m["pantry_bay_clear"]} in. short of it so every pantry door opens.',
                                      f'Clear floor {ftin(m["sc_clear"][0])} x {ftin(m["sc_clear"][1])}.'], 21, cw)
    assert max(y1, y2) < HB - 84, ('page 5 overflows', max(y1, y2))
    return cv

# ------------------------------------------------------------------ page 6: market, wood tone, cost
BUDGET = [('Cabinetry and wainscot', '$95K to $125K', 'about 85 LF of fronts (talls counted twice) at $1,000 to $1,300, plus about 125 SF of wainscot'),
          ('Stone, fabricated and set', '$25K to $40K', 'about 245 SF at $100 to $160: island, table, counters, hearth, lintel, niche, scullery'),
          ('Lintel frame, liner, blower, duct, make-up air', '$8K to $14K', 'custom hoods run $5K to $15K; make-up air $2K to $10K'),
          ('Appliances', '$52K to $62K', 'columns $16.2K and wine column about $9.5K (12.13 dealer prices); range, two ovens, two DWs, espresso'),
          ('Table drum, bronze plinth and pulls, LED, drum pendant', '$8K to $14K', ''),
          ('Kitchen and scullery, total', '$190K to $255K', 'about 5.5 to 7.5 percent of a $3.4MM sale')]
SAVE = ['Lintel and back wall in 12 mm book-matched porcelain slab in place of stone: about $3K to $6K less, and a third to a half lighter.',
        'Scullery fronts in matte lacquer in place of oak veneer: about $8K to $12K less. Nobody photographs the scullery.',
        'Wine column out, drawers and shelves in its place: about $9.5K less. The two $3.5MM to $4.0MM east Shenandoah comps both have one.',
        'Do not save on the hearth stone, the island or the towers: they are the photograph.']
FINDS = ['The best kitchens treat appliances as part of the building: flush columns, ovens set in the wall units, one stone wrapping the island and the hood surround, bronze channels (AIA, Arclinea).',
         'Stone islands are cut so the veins run from the top down the sides and read as one block (Wallpaper, Henge).',
         'Vincent Van Duysen\'s kitchens for Dada pair walnut-toned wood with heavily veined stone and set a dining surface off the island (Azure).',
         'Designers surveyed for 2026 want hidden sculleries, drinks stations and statement stone, and call these overdone: light oak with Taj Mahal counters, oversized hood boxes, fully fluted cabinets, gloss lacquer, handle-free minimalism (Homes & Gardens). Here the hood reads as wall, the reeding is on one island face only, and the towers have pulls.',
         'Your 12.13 comp photos: every sale at $3.5MM and up has panel-ready fridge and freezer columns; the two at $3.5MM to $4.0MM add a wine column. This kitchen has both.']
SOURCES = ['homesandgardens.com/kitchens/kitchen-trends-2026', 'homesandgardens.com/kitchens/kitchen-trends-designers-say-already-feel-overdone-in-2026',
           'aia.org/article/integration-and-expression-appliances-architecture-not-separate-objects', 'wallpaper.com/w-bespoke/henge-kitchens', 'azuremagazine.com/article/vincent-van-duysen-kitchen',
           'homeguide.com/costs/high-end-kitchen-remodel-cost', 'blockrenovation.com/guides/high-end-kitchen-remodel-budgeting-luxury-costs', 'fixr.com/costs/quartzite-countertop-installation',
           'slabwise.com/guides/porcelain-countertop-installation-cost']

def p6(nat_im, smk_im, g, m):
    cv = page('MARKET, WOOD TONE AND COST', 'WHAT THE BEST KITCHENS DO  |  SMOKED OR NATURAL OAK  |  BUDGET ESTIMATE AND WHERE TO SAVE', 6)
    x, y = 90, 196
    cv.text((x, y), 'RECOMMENDED: SMOKED RIFT OAK', 24, INK, True); paste(cv, smk_im, x, y + 40)
    x2 = x + smk_im.size[0] + 40
    cv.text((x2, y), 'ALTERNATE: NATURAL RIFT OAK', 24, INK, True); paste(cv, nat_im, x2, y + 40)
    xr = x2 + nat_im.size[0] + 50; wd = WB - 90 - xr
    ty = head(cv, xr, y, 'WHAT THE RESEARCH SAYS')
    ty = bullets(cv, xr, ty, FINDS, 20, wd)
    by = y + 40 + smk_im.size[1] + 10
    assert ty < by + 400, ('page 6 right column long', ty)
    lw = x2 + nat_im.size[0] - x
    t = head(cv, x, by, 'BUDGET ESTIMATE, KITCHEN AND SCULLERY')
    t = para(cv, x, t, 'No kitchen budget is on file, so this is my estimate from published cost ranges and the 12.13 appliance prices, not a bid. It excludes electrical and plumbing rough-in, flooring and design fees. Tell me your number and I will fit the design to it.', 20, lw, SOFT) + 10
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

def scullery_crop(pim):
    a = C.P(35.4, 31.0); b = C.P(45.6, 17.6)
    return pim.crop((int(a[0]), int(a[1]), int(b[0]), int(b[1])))

def build(walk_range):
    os.makedirs(OUT, exist_ok=True)
    g = R.geom(); m = R.metrics(g); m['walk_range'] = walk_range
    LW, LS, LI = (C.JAMB - C.KS) * 12, (C.KE - C.KW) * 12, R.island_len(g)
    R.set_wood('natural'); nat_im = elev(R.elev_hero, LI, g, 4.4)
    R.set_wood('smoked'); smk_im = elev(R.elev_hero, LI, g, 4.4)
    pim, _ = R.plan(g); pim = pim.crop((0, 0, pim.size[0], pim.size[1] - 30))
    ka, kalt, kb, kc, kd, ke, kf = 7.2, 5.2, 7.0, 5.85, 6.0, 6.0, 9.4
    a_im = elev(R.elev_west, LW, g, ka); alt_im = elev(R.elev_west, LW, g, kalt, uppers_alt=True)
    b_im = elev(R.elev_island, LI, g, kb); c_im = elev(R.elev_south, LS, g, kc)
    d_im = elev(R.elev_east, LW, g, kd); e_im = elev(R.elev_scullery, (R.SCUL[2] - R.SCUL[0]) * 12, g, ke)
    f_im = elev(R.elev_hero, LI, g, kf)
    sc = scullery_crop(pim); sc = sc.resize((int(sc.size[0] * d_im.size[1] / sc.size[1]), d_im.size[1]), Image.LANCZOS)
    pages = [p1(pim, g, m), p2(f_im, kf, g, m), p3(a_im, ka, alt_im, kalt, g, m), p4(b_im, kb, c_im, kc, g, m), p5(d_im, kd, e_im, ke, sc, g, m), p6(nat_im, smk_im, g, m)]
    ims = [c.im for c in pages]
    for i, im in enumerate(ims): im.save(os.path.join(OUT, f'rev_board_{i + 1}.png'))
    ims[0].save(PDF, save_all=True, append_images=ims[1:], resolution=200.0,
                title='261215.HD103.KitchenScheme2Rev', author='Zack McKerley', subject='Villa Shenandoah kitchen: Scheme 2 developed')
    print(PDF)
    return m

if __name__ == '__main__':
    wr = float(sys.argv[3]) if len(sys.argv) > 3 else 16.8
    build(wr)
