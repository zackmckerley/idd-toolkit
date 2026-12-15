"""HD103 kitchen concepts: three whole-room schemes as rendered boards (cover + two pages per scheme) -> one PDF."""
import os, sys
from PIL import Image, ImageDraw
import krender as K
from krender import Canvas, tex_oak, tex_stone, tex_lime, tex_steel, tex_fabric, shade
import kconcepts_1215 as C
import kmetrics_1215 as M

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hd103_k2'
PDF = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUT, '261214.HD103.KitchenConcepts.pdf')
WB, HB = 3400, 2200                                   # 17 x 11 at 200 dpi
INK, SOFT, RUST = (40, 36, 32), (110, 104, 96), (150, 60, 40)
FOOT = 'VILLA SHENANDOAH  |  2191 SW 23RD ST  |  HD103  |  KITCHEN CONCEPTS  |  12.14.26  |  CONCEPT STUDY FOR OWNER REVIEW, NOT FOR CONSTRUCTION  |  BASE PLAN: FOR ARCHITECTURE'

def page(title, sub, n, total):
    cv = Canvas(WB, HB, (255, 255, 255))
    cv.text((90, 62), title, 54, INK, serif=True)
    cv.text((92, 132), sub, 24, SOFT)
    cv.line([(90, 172), (WB - 90, 172)], fill=(200, 194, 186), width=2)
    cv.line([(90, HB - 70), (WB - 90, HB - 70)], fill=(220, 214, 206), width=1)
    cv.text((90, HB - 50), FOOT, 18, SOFT)
    cv.text((WB - 90, HB - 50), f'{n} / {total}', 18, SOFT, anchor='ra')
    return cv

def wrap(cv, text, sz, width, bold=False):
    f = K.font(sz, bold); words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if cv.d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(cv, x, y, text, sz, width, fill=INK, bold=False, lead=1.42):
    for ln in wrap(cv, text, sz, width, bold):
        cv.text((x, y), ln, sz, fill, bold); y += int(sz * lead)
    return y

def bullets(cv, x, y, items, sz, width, fill=INK):
    for it in items:
        cv.d.ellipse((x + 2, y + sz * 0.42, x + 11, y + sz * 0.42 + 9), fill=(150, 120, 90))
        y = para(cv, x + 28, y, it, sz, width - 28, fill) + 8
    return y

def head(cv, x, y, t, fill=RUST):
    cv.text((x, y), t, 25, fill, True); return y + 44

def paste(cv, im, x, y):
    cv.im.paste(im, (int(x), int(y))); cv.d = ImageDraw.Draw(cv.im)

def elev(fn, L, g, k):
    cv = Canvas(int((L + 40) * k), int((132 + 34) * k), (255, 255, 255)); cv.pxs = k / 3.4
    fn(cv, 20 * k, (132 + 10) * k, k, g); return cv.im

def swatches(cv, x, y, sz=190):
    items = [(tex_oak(sz, sz, True, 3), 'RIFT WHITE OAK', 'flush slab, vertical grain, matte'),
             (tex_stone(sz, sz, seed=5), 'WARM WHITE QUARTZITE', 'counters, splash, hood, honed'),
             (tex_lime(sz, sz, (sz // 2, sz // 4), seed=11), 'PALE LIMESTONE', 'floor (assumed)'),
             (Image.new('RGB', (sz, sz), K.BRONZE), 'DARK BRONZE', 'pendants, table legs, pulls'),
             (tex_steel(sz, sz), 'STAINLESS', 'oven and range fronts')]
    for i, (im, a, b) in enumerate(items):
        xx = x + i * (sz + 240)
        paste(cv, im, xx, y); cv.rect((xx, y, xx + sz, y + sz), outline=(150, 142, 130), width=1)
        cv.text((xx, y + sz + 14), a, 17, INK, True); cv.text((xx, y + sz + 40), b, 16, SOFT)

# ------------------------------------------------------------------ scheme text, numbers from kmetrics
def fi(n): return K.ftin(n)

def legs_s(m): return ' / '.join(f'{x:.1f}' for x in m['legs'])
RANGE_SPEC = '36 in. induction range (Wolf IR36550/S/T: 35-7/8 W, 28-1/2 D to the tubular handle, 50A 240V)'

def text_s1(m):
    return dict(
        name='SCHEME 1: TALL ENDS', tag='',
        idea='The ovens and the fridge and freezer stand at the two ends of the west wall like bookends. Between them, the range under a stone-clad hood with light lacquer uppers either side. '
             'The sink is on the island, centered on the range, and the casual table steps down off the island\'s north end toward the dining.',
        works=[f'Range centered on the range wall with {m["baseA"]} in. of counter each side and light lacquer uppers to the hood.',
               f'Island {m["island"][0]} x {m["island"][1]} in., north to south: DW, sink centered on the range, trash. The DW sits at the dining end, so clearing does not pass the cook.',
               f'Window counter {fi(m["win_usable"])} usable under the south strip window; its west 26 in. is a blind corner behind the oven tower.',
               'Oven tower at the south end; 30 in. fridge and 18 in. freezer columns together at the north end, both hinged north. Each has 32 in. of landing beside it.',
               f'Casual table {m["table"][0]} x {m["table"][1]} in. at 30 in., centered on the island, two seats on the east side facing the range wall.',
               f'Dining for 8 on FOR\'s 3\'-4" x 8\'-2" table, 4 a side, no end chairs (FOR drew 10), centered on the island, {m["dining_shift"]} in. north of FOR\'s position: {m["to_dining"]} in. from the casual table, {m["to_console"]} in. from the sofa console.'],
        costs=['Two casual seats only: the west side of the table is the fridge door swing.',
               f'Island, casual table and dining run as one line down the room, {m["to_dining"]} in. between the two tables.',
               f'The walk from the foyer to the kitchen passes behind the table seats: {m["behind_chairs"]} in., about 30 in. when someone stands at the bar (estimate).',
               'The oven tower stands in front of the first 6 in. of the south window and leaves a blind corner in the window counter.'],
        nums=[('Work triangle', f'{m["tri"]:.1f} ft ({legs_s(m)})'),
              ('Range aisle, at the handle', f'{m["range_aisle"]} in.'), ('Window counter to island', f'{m["south_aisle"]} in.'),
              ('Island to scullery wall', f'{m["east_aisle"]} in.'), ('Behind the table seats', f'{m["behind_chairs"]} in.'),
              ('Casual table to dining table', f'{m["to_dining"]} in.'), ('Dining to sofa console', f'{m["to_console"]} in.'),
              ('Base run on walls', f'{m["wall_base"]:.1f} ft, blind corner excluded'), ('Tall unit frontage', f'{m["tall_in"]} in.')],
        pick='Pick this if you want the most counter, no wall changes and the dining close to where FOR drew it.',
        kept=['Every wall, door and window, and the scullery opening with FOR\'s door.'],
        changed=['Kitchen cabinetry, island and casual table drawn from scratch.', f'Dining {m["dining_shift"]} in. north, seated 4 a side.',
                 'FOR\'s wall oven in the scullery becomes tall storage; the ovens move to the kitchen.'],
        caps=['A  WEST WALL, LOOKING WEST', 'B  ISLAND AND TABLE, LOOKING EAST', 'C  SOUTH WALL, LOOKING SOUTH'],
        appl=[RANGE_SPEC, '30 in. wall oven and 30 in. speed oven in one tower',
              '30 in. fridge and 18 in. freezer columns together, panel-ready, 84 in. tall (Thermador Freedom)', '24 in. panel-ready dishwasher at the island sink'],
        light=['LED under the lacquer uppers and the window wall ledge', 'Linear bronze pendants over the island and the table', 'Recessed downlights on the RCP (not drawn)'])

def text_s2(m):
    return dict(
        name='SCHEME 2: WINDOW TABLE', tag='RECOMMENDED',
        idea='The island runs down the middle of the kitchen, and the casual table steps down off its south end under the street window. '
             'The fridge, freezer, ovens, dishwasher and dish drawers all sit toward the dining end, so drinks and clearing never pass the range. The dining turns east-west, centered on the west windows.',
        works=[f'Three casual seats (south end, east, west) at a {m["table"][0]} x {m["table"][1]} in. stone table at 30 in. The top cantilevers off the island on a steel plate, with two legs at the window end. The south seat looks up the great room, about {m["look"]:.0f} ft.',
               f'Island {m["island"][0]} x {m["island"][1]} in., south to north: sink centered on the range, trash, DW, dish drawers, with storage on its east face.',
               f'30 in. fridge and 18 in. freezer columns together at the north end of the range wall, then the ovens, in 28-1/2 in. deep tall units: their faces sit on the range handle line, {m["fridge_to_island"]} in. from the island. The fridge is fully across from the island, its landing.',
               f'Range wall: {m["baseS_in"]} in. of drawers south of the range under light lacquer uppers, the range under a stone-clad hood, {m["baseN"]} in. of landing between the range and the ovens.',
               f'Dining for 8, 9\'-0" x 3\'-6", 4 a side at 27 in., east-west and centered on the west window group: {m["dining_west"]} in. to the west glass, {m["dining_east"]} in. to the foyer side, {m["to_console"]} in. from the north chairs to the sofa console.',
               f'Scullery opening moves {m["open_shift"]} in. north with a 3\'-0" pocket door, beside the island and clear of the table seats. FOR\'s opening becomes wall. Groceries come straight down the {m["east_aisle"]} in. east aisle to it.',
               'Below the south window, oak paneling to 66 in. and a stone band, so the table end reads as its own place.'],
        costs=['The cook\'s side of the island is open only at its north end: range to inside the scullery door is about 28 ft on foot, against 15 to 16 ft in Schemes 1 and 3 (estimates, shortest path on the plan). Nobody walks through the cooking aisle, but pantry and scullery trips are long; the uppers and the drawers south of the range keep everyday things at hand.',
               f'With the DW open, {m["dw_to_oven"]} in. remains to the oven tower: the only way in or out of the cook\'s side while it is open.',
               f'Least base run: {m["wall_base"]:.1f} ft on the west wall. The uppers, the island\'s east face, the scullery and the pantry carry the rest.',
               'One wall change: the scullery opening moves. FOR to confirm the partition takes a pocket frame, and the header.',
               f'The west seat backs onto the range\'s south landing: {m["chair_to_counter"]} in. from the chair back to the counter ({m["table_to_counter"]} in. from the table edge).',
               'The south strip window sill is at 6 ft: the table gets daylight, not a view out.'],
        nums=[('Work triangle', f'{m["tri"]:.1f} ft ({legs_s(m)})'),
              ('Range aisle, at the handle', f'{m["range_aisle"]} in. ({m["aisle_counter"]} at the counters)'), ('Tall faces to island', f'{m["fridge_to_island"]} in.'),
              ('Island to scullery wall', f'{m["east_aisle"]} in.'), ('West seat back to counter', f'{m["chair_to_counter"]} in.'),
              ('Table to south wall', f'{m["table_to_wall"]} in. (seat side, no traffic)'), ('Island to dining chairs', f'{m["to_dining_chairs"]} in.'),
              ('Base run on walls', f'{m["wall_base"]:.1f} ft'), ('Tall unit frontage', f'{m["tall_in"]} in.')],
        pick='Pick this for three casual seats in their own place at the window, and a dining that stands on its own.',
        kept=['Every exterior wall and window, the powder room, the bar niche and the pantry wall.'],
        changed=[f'Scullery opening {m["open_shift"]} in. north with a pocket door; FOR\'s opening closed.', 'Dining turned east-west on the west windows.',
                 'Kitchen cabinetry, island and window table drawn from scratch. FOR\'s wall oven in the scullery becomes tall storage.'],
        caps=['A  WEST WALL, LOOKING WEST', 'B  THE WINDOW TABLE, LOOKING SOUTH', 'C  ISLAND AND TABLE, LOOKING EAST'],
        appl=[RANGE_SPEC, '30 in. wall oven and 30 in. speed oven in one tower',
              '30 in. fridge and 18 in. freezer columns together (Thermador Freedom), in 28-1/2 in. deep tall units', '24 in. panel-ready dishwasher at the island sink'],
        light=['LED under the lacquer uppers', 'Linear bronze pendant over the island, bronze drum over the window table', 'Recessed downlights on the RCP (not drawn)'])

def text_s3(m):
    return dict(
        name='SCHEME 3: ONE OAK WALL', tag='',
        idea='The whole west wall becomes one oak wall to the ceiling: pantry, ovens, fridge and freezer, and a coffee and drinks niche at the dining end. '
             'The cooktop moves to the island under a stone hood, and the sink sits under the street window.',
        works=[f'Tall wall 15\'-3" ({m["tall_in"]} in.): 52 in. pantry, wall oven and speed oven, 30 in. fridge and 18 in. freezer columns together, both hinged north, {m["niche"]} in. coffee and drinks niche with a beverage fridge behind retractable doors.',
               f'Island {m["island"][0]} x {m["island"][1]} in. with a 36 in. induction cooktop centered, 24 in. of landing each side, drawers on the back face. The fridge and ovens have the island {m["tall_aisle"]} in. across as their landing.',
               f'Window counter {fi(m["win_usable"])} usable, sink centered on the west pane, DW east of it.',
               f'Casual table {m["table"][0]} x {m["table"][1]} in. at 30 in. off the island\'s north end, two seats on the east side facing the cook and the oak wall.',
               'Coffee and drinks sit at the dining end, so guests stay out of the cook\'s aisle. No uppers: the oak wall replaces them.',
               f'Dining for 8 on FOR\'s table, 4 a side, centered on the island, {m["dining_shift"]} in. north of FOR\'s position: {m["to_dining"]} in. from the casual table, {m["to_console"]} in. from the sofa console.'],
        costs=['Island hood: a 48 in. stone hood hung from the structure above, with a duct through the floor above and make-up air. FOR and the structural engineer to confirm.',
               'The fridge sits behind the cook: a trip to it walks the 48 in. aisle behind the cooktop.',
               f'Fridge to sink is {m["legs"][0]:.1f} ft, at NKBA\'s 9 ft limit. The DW is at the window sink, the far end of the kitchen from the dining.',
               f'The walk from the foyer to the kitchen passes behind the table seats: {m["behind_chairs"]} in., about 26 in. when someone stands at the bar (estimate).',
               'The pantry stands in front of the first 6 in. of the south window and leaves a blind corner in the window counter. Two casual seats only.'],
        nums=[('Work triangle', f'{m["tri"]:.1f} ft ({legs_s(m)})'),
              ('Tall wall to island', f'{m["tall_aisle"]} in.'), ('Window counter to island', f'{m["south_aisle"]} in.'),
              ('Island to scullery wall', f'{m["east_aisle"]} in.'), ('Behind the table seats', f'{m["behind_chairs"]} in.'),
              ('Casual table to dining table', f'{m["to_dining"]} in.'), ('Dining to sofa console', f'{m["to_console"]} in.'),
              ('Base run on walls', f'{m["wall_base"]:.1f} ft, blind corner excluded'), ('Tall unit frontage', f'{m["tall_in"]} in. (pantry 52, appliances 87, niche {m["niche"]})')],
        pick='Pick this if storage and one calm oak wall matter more than the casual table, and you accept the island hood.',
        kept=['Every wall, door and window, and the scullery opening with FOR\'s door.'],
        changed=['Kitchen drawn from scratch around one tall wall; the island cooktop needs a hood duct, structure and make-up air.', f'Dining {m["dining_shift"]} in. north, seated 4 a side.',
                 'FOR\'s wall oven in the scullery becomes tall storage.'],
        caps=['A  WEST WALL, LOOKING WEST', 'B  ISLAND, HOOD AND TABLE, LOOKING WEST', 'C  SOUTH WALL, LOOKING SOUTH'],
        appl=['36 in. induction cooktop in the island; 48 in. stone hood with a liner and remote blower', '30 in. wall oven and 30 in. speed oven in the oak wall',
              '30 in. fridge and 18 in. freezer columns, panel-ready, 84 in. tall (Thermador Freedom)', 'Plumbed coffee machine and 24 in. beverage fridge in the niche', '24 in. panel-ready dishwasher at the window sink'],
        light=['LED in the coffee niche', 'Linear bronze pendant over the table; the hood carries task lights', 'Recessed downlights on the RCP (not drawn)'])

# ------------------------------------------------------------------ pages
def plan_page(n, total, plan_im, t):
    cv = page(t['name'], 'KITCHEN AND DINING CONCEPT  |  PLAN', n, total)
    ph = HB - 190 - 110; pw = int(plan_im.size[0] * ph / plan_im.size[1])
    paste(cv, plan_im.resize((pw, ph), Image.LANCZOS), 90, 190); cv.rect((90, 190, 90 + pw, 190 + ph), outline=(200, 196, 190), width=2)
    ax, ay = 90 + pw - 60, 250
    cv.d.polygon([(ax, ay - 32), (ax - 13, ay + 6), (ax + 13, ay + 6)], fill=(60, 60, 60)); cv.text((ax, ay + 26), 'N', 22, (60, 60, 60), True, 'mm')
    x = 90 + pw + 80; wd = WB - 90 - x; y = 200
    if t['tag']:
        tw = cv.d.textlength(t['tag'], font=K.font(24, True)); cv.rect((x, y, x + tw + 36, y + 46), fill=RUST); cv.text((x + 18, y + 10), t['tag'], 24, (255, 255, 255), True); y += 70
    y = head(cv, x, y, 'THE IDEA'); y = para(cv, x, y, t['idea'], 27, wd) + 24
    y = head(cv, x, y, 'HOW IT WORKS'); y = bullets(cv, x, y, t['works'], 24, wd) + 16
    y = head(cv, x, y, 'WHAT IT COSTS'); y = bullets(cv, x, y, t['costs'], 24, wd) + 16
    y = head(cv, x, y, 'KEY NUMBERS')
    for a, b in t['nums']:
        cv.text((x, y), a, 23, SOFT); cv.text((x + 440, y), b, 23, INK, True); y += 37
    y += 16; y = head(cv, x, y, 'FROM FOR\'S PLAN')
    y = bullets(cv, x, y, ['Kept: ' + k for k in t['kept']] + ['Changed: ' + c for c in t['changed']], 24, wd) + 16
    y += 8; y = para(cv, x, y, t['pick'], 26, wd, RUST, True)
    assert y < HB - 90, ('plan page text overflows', t['name'], y)
    return cv

def elev_page(n, total, ims, t):
    cv = page(t['name'], 'KITCHEN AND DINING CONCEPT  |  RENDERED ELEVATIONS (VIEW LETTERS ON THE PLAN)', n, total)
    top, b1, b2 = ims
    x, y = 90, 196
    cv.text((x, y), t['caps'][0], 24, INK, True); paste(cv, top, x, y + 40)
    xr = x + top.size[0] + 50
    cv.text((xr, y), t['caps'][1], 24, INK, True); paste(cv, b1, xr, y + 40)
    y2 = y + 40 + b1.size[1] + 22
    cv.text((xr, y2), t['caps'][2], 24, INK, True); paste(cv, b2, xr, y2 + 40)
    assert y2 + 40 + b2.size[1] < HB - 74, ('elevations overflow', t['name'], y2 + 40 + b2.size[1])
    assert xr + max(b1.size[0], b2.size[0]) <= WB - 70, ('elevations too wide', t['name'])
    # under A: appliances and light side by side, then materials
    ty = y + 40 + top.size[1] + 26; wd = top.size[0] // 2 - 30
    y1 = head(cv, x, ty, 'APPLIANCES'); y1 = bullets(cv, x, y1, t['appl'], 21, wd)
    y3 = head(cv, x + wd + 60, ty, 'LIGHT'); y3 = bullets(cv, x + wd + 60, y3, t['light'], 21, wd)
    ym = max(y1, y3) + 12; ym = head(cv, x, ym, 'MATERIALS'); swatches(cv, x, ym, sz=130)
    assert ym + 130 + 64 < HB - 74, ('text under A overflows', t['name'], ym)
    return cv

def cover(n, total, plans, texts, metrics):
    cv = page('KITCHEN AND DINING: THREE SCHEMES', 'VILLA SHENANDOAH  |  WHOLE-ROOM SCHEMES DRAWN FROM SCRATCH ON FOR\'S GREAT ROOM  |  CASUAL TABLE FOR 2 TO 3, DINING FOR 8', n, total)
    lx, gap = 470, 60; tw = (WB - 90 - lx - 2 * gap) // 3; th = int(plans[0].size[1] * tw / plans[0].size[0])
    cx = [90] + [lx + i * (tw + gap) for i in range(3)]
    for i, (pim, t) in enumerate(zip(plans, texts)):
        x = cx[i + 1]
        paste(cv, pim.resize((tw, th), Image.LANCZOS), x, 200); cv.rect((x, 200, x + tw, 200 + th), outline=(200, 196, 190), width=2)
        cv.text((x, 200 + th + 18), t['name'], 26, INK, True)
        if t['tag']:
            ww = cv.d.textlength(t['tag'], font=K.font(20, True)); cv.rect((x + tw - ww - 28, 200 + th + 14, x + tw, 200 + th + 50), fill=RUST); cv.text((x + tw - ww - 14, 200 + th + 21), t['tag'], 20, (255, 255, 255), True)
    m1, m2, m3 = metrics
    y = head(cv, 90, 206, 'SAME IN ALL THREE')
    same = ['As picked 12.14: oak base and tall units, light lacquer uppers where a wall takes them (Schemes 1 and 2), stone-clad hood, 36 in. induction, 30 in. fridge and 18 in. freezer columns together.',
            'Scullery re-planned: 24 in. landing at the west end of the sink run, DW, sink under the window, trash on the east run, tall storage where FOR had the wall oven, pantry wall.',
            'Coffee and bar niche and powder room as FOR drew. West windows and the south strip window stay (head at 8\'-0" recommended).',
            'A hood over 400 CFM needs make-up air (FBC Residential M1503.6). FOR drew 10 at the dining; all three seat 8.',
            'View letters A, B, C on each plan point to that scheme\'s elevations.']
    for t_ in same: y = para(cv, 90, y, t_, 19, lx - 90 - 30, SOFT) + 12
    assert y < 200 + th, ('cover left column overflows', y)
    tl = lambda m: f'{m["tight"][1]} in., {m["tight"][0]}'
    rows = [('Casual seats', '2, island north end, toward the dining', '3, island south end, at the window', '2, island north end, toward the dining'),
            ('Dining for 8', f'north-south, 4 a side, {m1["dining_shift"]} in. north of FOR', 'east-west, centered on the west windows', f'north-south, 4 a side, {m3["dining_shift"]} in. north of FOR'),
            ('Island', f'{m1["island"][0]} x {m1["island"][1]} in.: sink on the range, DW', f'{m2["island"][0]} x {m2["island"][1]} in.: sink on the range, DW, dishes', f'{m3["island"][0]} x {m3["island"][1]} in.: cooktop'),
            ('Cooking', 'range, stone-clad hood, lacquer uppers', 'range, stone-clad hood, lacquer uppers', 'island cooktop, 48 in. hung stone hood'),
            ('Fridge, freezer, ovens', 'fridge and freezer north, ovens south', 'all together at the dining end', 'mid-wall, behind the cook'),
            ('Work triangle', f'{m1["tri"]:.1f} ft', f'{m2["tri"]:.1f} ft', f'{m3["tri"]:.1f} ft, fridge to sink {m3["legs"][0]:.1f} ft'),
            ('Tightest clearance', tl(m1), tl(m2), tl(m3)),
            ('Base run / tall', f'{m1["wall_base"]:.1f} ft / {m1["tall_in"]} in.', f'{m2["wall_base"]:.1f} ft / {m2["tall_in"]} in. + uppers', f'{m3["wall_base"]:.1f} ft / {m3["tall_in"]} in.'),
            ('Range to scullery door', 'about 16 ft (estimate)', 'about 28 ft, cook\'s side closed (estimate)', 'about 15 ft from the cooktop (estimate)'),
            ('Beyond furniture', 'nothing', f'scullery opening {m2["open_shift"]} in. north, pocket door', 'hood structure, duct, make-up air')]
    y = 200 + th + 76
    for r_i, r in enumerate(rows):
        if r_i % 2 == 0: cv.rect((90, y - 8, WB - 90, y + 34), fill=(246, 243, 238))
        cv.text((cx[0] + 10, y), r[0], 20, SOFT, True)
        for j in range(3): cv.text((cx[j + 1], y), r[j + 1], 20, INK, j == 1)
        y += 44
    y += 18
    y = para(cv, 90, y, 'RECOMMENDED: SCHEME 2. It is the only scheme with three casual seats, and it splits the room into two places: the island with its window table, and a dining that stands on its own. '
                        'The fridge, freezer, ovens, DW and dish drawers sit at the dining end, so drinks and clearing never pass the range. Its cost is the cook\'s side, open only at the north end: scullery trips are about 12 ft longer each way. '
                        'Pick Scheme 1 for the most counter with no wall changes. Pick Scheme 3 for the most storage and one oak wall, if you accept the island hood.', 22, WB - 180, RUST, True)
    assert y < HB - 80, ('cover overflows', y)
    return cv

def build():
    p1, g1, _ = C.plan_s1(); p2, g2 = C.plan_s2(); p3, g3 = C.plan_s3()
    p1, p2, p3 = [im.crop((0, 0, im.size[0], im.size[1] - 30)) for im in (p1, p2, p3)]
    m1, m2, m3 = M.m1(), M.m2(), M.m3()
    t1, t2, t3 = text_s1(m1), text_s2(m2), text_s3(m3)
    LW, LS = (C.JAMB - C.KS) * 12, (C.KE - C.KW) * 12
    kt = 7.4; colw = WB - 90 - 90 - int((LW + 40) * kt) - 50
    kb = lambda L: min(5.3, colw / (L + 40))
    L1i, L2i = (g1['tbl'][3] - g1['isl'][1]) * 12, (g2['isl'][3] - C.KS) * 12
    E = {1: (elev(C.elev_s1_west, LW, g1, kt), elev(C.elev_s1_island, L1i, g1, kb(L1i)), elev(C.elev_s1_south, LS, g1, kb(LS))),
         2: (elev(C.elev_s2_west, LW, g2, kt), elev(C.elev_s2_south, LS, g2, kb(LS)), elev(C.elev_s2_island, L2i, g2, kb(L2i))),
         3: (elev(C.elev_s3_west, LW, g3, kt), elev(C.elev_s3_island, LW, g3, kb(LW)), elev(C.elev_s3_south, LS, g3, kb(LS)))}
    total = 7; pages = [cover(1, total, (p1, p2, p3), (t1, t2, t3), (m1, m2, m3))]
    for i, (pim, t) in enumerate(((p1, t1), (p2, t2), (p3, t3))):
        pages.append(plan_page(2 + 2 * i, total, pim, t)); pages.append(elev_page(3 + 2 * i, total, E[i + 1], t))
    ims = [c.im for c in pages]
    for i, im in enumerate(ims): im.save(os.path.join(OUT, f'board_{i + 1}.png'))
    ims[0].save(PDF, save_all=True, append_images=ims[1:], resolution=200.0,
                title='261214.HD103.KitchenConcepts', author='Zack McKerley', subject='Villa Shenandoah kitchen and dining: three schemes')
    print(PDF)

if __name__ == '__main__':
    build()
