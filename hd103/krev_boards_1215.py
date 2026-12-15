"""HD103 kitchen revision boards (Scheme 2 developed) -> 4-page PDF for owner review."""
import os, sys
from PIL import Image, ImageDraw
import krender as K
from krender import Canvas, tex_oak, tex_stone, tex_lime, tex_steel, shade, ftin
import kconcepts_1215 as C
import krev_1215 as R
from kboards_1214 import wrap, para, bullets, head, paste

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hd103_k3'
PDF = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUT, '261215.HD103.KitchenScheme2Rev.pdf')
WB, HB = 3400, 2200
INK, SOFT, RUST = (40, 36, 32), (110, 104, 96), (150, 60, 40)
FOOT = 'VILLA SHENANDOAH  |  2191 SW 23RD ST  |  HD103  |  KITCHEN, SCHEME 2 DEVELOPED  |  12.15.26  |  CONCEPT STUDY FOR OWNER REVIEW, NOT FOR CONSTRUCTION  |  BASE PLAN: FOR ARCHITECTURE'
TOTAL = 4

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

def qa(cv, x, y, q, a, sz, width):
    cv.text((x, y), q, sz, INK, True); y += int(sz * 1.45)
    return para(cv, x, y, a, sz, width, SOFT) + 14

def numbers(cv, x, y, rows, sz=22, col=470):
    for i, (a, b) in enumerate(rows):
        if i % 2 == 0: cv.rect((x - 8, y - 6, x + 1500, y + sz + 8), fill=(246, 243, 238))
        cv.text((x, y), a, sz, SOFT); cv.text((x + col, y), b, sz, INK, True); y += int(sz * 1.62)
    return y

def swatches(cv, x, y, sz=130, gap=210):
    items = [(tex_oak(sz, sz, True, 3), 'RIFT WHITE OAK', 'towers, bases, panels'),
             (tex_stone(sz, sz, seed=5), 'WARM WHITE QUARTZITE', 'hearth, lintel, island, table'),
             (tex_lime(sz, sz, (sz // 2, sz // 4), seed=11), 'PALE LIMESTONE', 'floor (assumed)'),
             (Image.new('RGB', (sz, sz), K.BRONZE), 'DARK BRONZE', 'pulls, pendants, legs'),
             (tex_steel(sz, sz), 'STAINLESS', 'range and ovens')]
    for i, (im, a, b) in enumerate(items):
        xx = x + i * (sz + gap)
        paste(cv, im, xx, y); cv.rect((xx, y, xx + sz, y + sz), outline=(150, 142, 130), width=1)
        cv.text((xx, y + sz + 12), a, 16, INK, True); cv.text((xx, y + sz + 36), b, 15, SOFT)
    return y + sz + 64

# ------------------------------------------------------------------ page 1: plan and answers
def p1(pim, g, m):
    cv = page('KITCHEN: SCHEME 2 DEVELOPED', 'THE HEARTH KITCHEN  |  PLAN, AND ANSWERS TO YOUR 12.14 COMMENTS  |  VIEW LETTERS A TO E POINT TO THE ELEVATIONS', 1)
    ph = HB - 190 - 100; pw = int(pim.size[0] * ph / pim.size[1])
    paste(cv, pim.resize((pw, ph), Image.LANCZOS), 90, 190); cv.rect((90, 190, 90 + pw, 190 + ph), outline=(200, 196, 190), width=2)
    ax, ay = 90 + pw - 60, 250
    cv.d.polygon([(ax, ay - 32), (ax - 13, ay + 6), (ax + 13, ay + 6)], fill=(60, 60, 60)); cv.text((ax, ay + 26), 'N', 22, (60, 60, 60), True, 'mm')
    x = 90 + pw + 80; wd = WB - 90 - x; y = 196; sz = 22
    y = head(cv, x, y, 'THE IDEA')
    y = para(cv, x, y, 'One symmetric wall carries the kitchen. Two oak towers to the ceiling frame a stone hearth, with the range centered under a stone lintel '
                       'that conceals the hood. The island is a stone block centered on the range, and the casual table steps down off its north end toward the dining. '
                       'The south wall stays quiet: oak panels, the stone band and the window.', 24, wd) + 18
    y = head(cv, x, y, 'YOUR COMMENTS')
    y = qa(cv, x, y, 'Table at the north end of the island?  Yes.',
           f'At the south end it closed the cook\'s side of the island: range to inside the scullery door was about 28 ft on foot. With that end open it is about '
           f'{m["walk_range"]:.0f} ft (shortest path on the plan, estimate). Two seats face south toward the cook and the hearth. The west seat, which sat in the range aisle with its back to the cook, is gone.', sz, wd)
    y = qa(cv, x, y, 'Cabinets on the south wall?  No, agreed.',
           f'It is the wall you see from the dining and living rooms. The island stops {ftin(m["south_pass"])} short of it, so the walkway joins both aisles and leads to the scullery door.', sz, wd)
    y = qa(cv, x, y, 'The utility wall.',
           f'Pantry and ovens on the south, fridge and freezer on the north, in two matching {ftin(m["block_in"])} oak towers framing a {ftin(m["alcove"])} stone hearth, '
           f'{ftin(m["base"])} of counter each side of the range. Every appliance has its landing right beside it.', sz, wd)
    y = qa(cv, x, y, 'The scullery.',
           f'An L of counter and one wall of pantry. Sink centered on the window, trash beside it, DW on the east run {m["sc_dw_to_sink"]} in. from the sink, open oak shelves over the east run. '
           f'The pantry runs the full {ftin(m["pantry_w"])} north wall again. FOR\'s opening stays, with a 3\'-0" pocket door.', sz, wd)
    y = qa(cv, x, y, 'Wine and coffee.',
           f'In the niche: a {m["wine"]} in. full-height glass wine column beside a {m["coffee"]} in. coffee and bar, with drawers, a stone counter, a stone back wall with two lit shelves and oak doors above.', sz, wd)
    y = head(cv, x, y + 4, 'WHAT IT COSTS')
    y = bullets(cv, x, y, ['The light lacquer uppers you picked on 12.14 drop out: the lintel takes the place of wall cabinets. Page 2 shows the version that keeps them.',
                           f'Two everyday casual seats. A third at the east end leaves {m["seat3_to_niche"]} in. to the coffee bar, so it is occasional.',
                           f'{ftin(m["base"])} of counter each side of the range. The island ({ftin(m["island"][0])} x {ftin(m["island"][1])}) is the main work surface; its east face, the scullery and the pantry carry the storage.',
                           f'The towers stand {m["ret"]} in. off the south wall to clear the window; the corner becomes an oak-paneled return.',
                           f'The dining table moves {m["dining_shift_win"]} in. north of the west windows\' center to keep {m["seats_to_dining"]} in. between the casual seats and the dining chairs.'], sz, wd) + 6
    y = head(cv, x, y, 'KEY NUMBERS')
    L = m['legs']
    y = numbers(cv, x, y, [('Work triangle', f'{m["tri"]:.1f} ft ({L[0]:.1f} / {L[1]:.1f} / {L[2]:.1f})'),
                           ('Range aisle, handle to island', f'{m["aisle"]} in. ({m["aisle_counter"]} at the counters)'),
                           ('Island to east wall', f'{m["east_aisle"]} in.'), ('Walkway at the south wall', f'{m["south_pass"]} in.'),
                           ('Casual seats to dining chairs', f'{m["seats_to_dining"]} in.'), ('Dining chairs to sofa console', f'{m["to_console"]} in.'),
                           ('Range to scullery door', f'about {m["walk_range"]:.0f} ft (Scheme 2 was 28)')], sz)
    y += 14; half = (wd - 60) // 2
    y1 = head(cv, x, y, 'KEPT FROM YOUR 12.14 PICKS')
    y1 = bullets(cv, x, y1, ['36 in. induction range', '30 in. fridge and 18 in. freezer columns together', 'Stone-clad hood, now the lintel',
                             'Island sink centered on the range', 'Casual table at 30 in. in the counter stone', 'Dining for 8 on its own', 'Oak on the bases and the tall wall'], sz - 1, half)
    y2 = head(cv, x + half + 60, y, 'FOR TO CONFIRM')
    y2 = bullets(cv, x + half + 60, y2, ['Hood liner and duct in the lintel; make-up air over 400 CFM', 'Ceiling height (drawn at 11\'-0")',
                                         'Pocket frame and header at the scullery opening', 'Water to the coffee bar; circuits for the range (50A) and wine column'], sz - 1, half)
    y = max(y1, y2)
    assert y < HB - 84, ('page 1 overflows', y)
    return cv

# ------------------------------------------------------------------ page 2: the hearth wall
def p2(a_im, alt_im, g, m):
    cv = page('THE HEARTH WALL', 'A  RANGE WALL, LOOKING WEST  |  RECOMMENDED, WITH THE ALTERNATE THAT KEEPS THE LACQUER UPPERS', 2)
    x, y = 90, 196
    cv.text((x, y), 'A   RECOMMENDED: STONE LINTEL', 24, INK, True); paste(cv, a_im, x, y + 40)
    xr = x + a_im.size[0] + 60; wd = WB - 90 - xr
    cv.text((xr, y), 'A   ALTERNATE: LACQUER UPPERS AND A 42 IN. HOOD', 24, INK, True); paste(cv, alt_im, xr, y + 40)
    ty = y + 40 + alt_im.size[1] + 30
    ty = head(cv, xr, ty, 'THE CHOICE')
    ty = para(cv, xr, ty, 'I recommend the lintel: two materials, one gesture, and nothing to open above the counter. From the dining room it reads as a stone hearth set in an oak wall. '
                          'The alternate keeps your 12.14 pick and adds two 24 in. wall cabinets to the ceiling, at the price of a third material on the wall and a 42 in. hood box.', 21, wd) + 18
    ty = head(cv, xr, ty, 'HOW THE LINTEL WORKS')
    ty = bullets(cv, xr, ty, ['The lintel is the hood: a stone-clad box across the full 7\'-6" hearth, its face on the tower faces, its underside 30 in. above the range with the liner and LED set in it.',
                              'Liner 42 in. minimum, blower and duct sized by the mechanical engineer. Over 400 CFM needs make-up air (FBC Residential M1503.6).',
                              'Stone book-matched on the range centerline, the same slab as the back wall, the island and the table.'], 20, wd)
    assert ty < HB - 84, ('page 2 right overflows', ty)
    by = y + 40 + a_im.size[1] + 30; cw = a_im.size[0] // 2 - 30
    y1 = head(cv, x, by, 'APPLIANCES')
    y1 = bullets(cv, x, y1, ['36 in. induction range (Wolf IR36550/S/T: 28-1/2 in. deep to the handle, 50A 240V)', '30 in. wall oven and 30 in. speed oven in the south tower',
                             '30 in. fridge and 18 in. freezer columns together, panel-ready, both hinged north (Thermador Freedom, 84 in.)',
                             '24 in. panel-ready DW at the island sink and in the scullery', '24 in. glass-door wine column in the niche'], 19, cw)
    y3 = head(cv, x + cw + 60, by, 'LAYOUT OF THE WALL')
    y3 = bullets(cv, x + cw + 60, y3, [f'{m["ret"]} in. oak-paneled return at the south corner, clear of the window.',
                                       f'South tower {ftin(m["block_in"])}: 18 in. pantry, ovens. North tower {ftin(m["block_in"])}: fridge, freezer.',
                                       f'Hearth {ftin(m["alcove"])}: {m["base"]} in. drawers, range, {m["base"]} in. drawers.',
                                       'Towers and lintel 28-1/2 in. deep, on the range handle line; counters 25-3/4 in.', 'Ceiling drawn at 11\'-0" (FOR to confirm).'], 19, cw)
    ym = max(y1, y3) + 10; ym = head(cv, x, ym, 'MATERIALS'); ym = swatches(cv, x, ym)
    assert ym < HB - 84, ('page 2 bottom overflows', ym)
    return cv

# ------------------------------------------------------------------ page 3: island, table, south wall
def p3(c_im, b_im, g, m):
    cv = page('ISLAND, TABLE AND SOUTH WALL', 'C  ISLAND AND TABLE, LOOKING EAST (EAST WALL BEYOND)  |  B  SOUTH WALL, LOOKING SOUTH FROM THE ISLAND', 3)
    x, y = 90, 196
    cv.text((x, y), 'C   ISLAND AND TABLE, LOOKING EAST', 24, INK, True); paste(cv, c_im, x, y + 40)
    xr = x + c_im.size[0] + 60
    cv.text((xr, y), 'B   SOUTH WALL, LOOKING SOUTH', 24, INK, True); paste(cv, b_im, xr, y + 40)
    assert xr + b_im.size[0] <= WB - 70, 'page 3 too wide'
    by = y + 40 + c_im.size[1] + 30; cw = (c_im.size[0] - 60) // 2
    rb = y + 40 + b_im.size[1] + 30; rw = WB - 90 - xr
    cols = [('THE ISLAND', [f'{ftin(m["island"][0])} x {ftin(m["island"][1])} stone block with waterfall ends, centered on the range.',
                            'North to south on the cook\'s side: DW, sink centered on the range, trash, drawers. Storage doors on the east face.',
                            f'{m["aisle"]} in. to the range and the towers, {m["east_aisle"]} in. to the east wall, {m["south_pass"]} in. to the south wall.']),
            ('THE TABLE', [f'{ftin(m["table"][0])} x {ftin(m["table"][1])} slab of the island stone at 30 in., tucked to the island\'s north end, two bronze legs at its north corners.',
                           'Two seats face south toward the cook and the hearth; a third pulls up at the east end.',
                           f'{m["seats_to_dining"]} in. from the seat backs to the dining chairs.']),
            ('SOUTH WALL AND LIGHT', ['Oak panels to 5\'-6", a stone band to the sill, FOR\'s strip window at 6\'-0". No cabinets.',
                                     'Linear bronze pendant over the island, drum over the table, LED under the lintel and the coffee shelves.',
                                     'Downlights on the RCP (not drawn).'])]
    yy = []
    for i, (h, items) in enumerate(cols[:2]):
        cx = x + i * (cw + 60); t = head(cv, cx, by, h); yy.append(bullets(cv, cx, t, items, 22, cw))
    t = head(cv, xr, rb, cols[2][0]); yy.append(bullets(cv, xr, t, cols[2][1], 22, rw))
    assert max(yy) < HB - 84, ('page 3 overflows', max(yy))
    return cv

# ------------------------------------------------------------------ page 4: east wall, scullery
def p4(d_im, e_im, sc_im, g, m):
    cv = page('SCULLERY, WINE AND COFFEE', 'D  EAST WALL, LOOKING EAST  |  E  SCULLERY SINK WALL, LOOKING SOUTH  |  SCULLERY PLAN', 4)
    x, y = 90, 196
    cv.text((x, y), 'D   EAST WALL: WINE, COFFEE AND BAR, SCULLERY DOOR', 24, INK, True); paste(cv, d_im, x, y + 40)
    xr = x + d_im.size[0] + 60
    cv.text((xr, y), 'E   SCULLERY, LOOKING SOUTH', 24, INK, True); paste(cv, e_im, xr, y + 40)
    xs = xr + e_im.size[0] + 50
    if xs + sc_im.size[0] > WB - 90:
        s_ = (WB - 90 - xs) / sc_im.size[0]; sc_im = sc_im.resize((int(sc_im.size[0] * s_), int(sc_im.size[1] * s_)), Image.LANCZOS)
    cv.text((xs, y), 'SCULLERY PLAN', 24, INK, True); paste(cv, sc_im, xs, y + 40); cv.rect((xs, y + 40, xs + sc_im.size[0], y + 40 + sc_im.size[1]), outline=(200, 196, 190), width=2)
    assert xs + sc_im.size[0] <= WB - 90, ('page 4 too wide', xs + sc_im.size[0])
    by = y + 40 + max(d_im.size[1], e_im.size[1], sc_im.size[1]) + 30; cw = (WB - 180 - 60) // 2
    t = head(cv, x, by, 'WINE AND COFFEE NICHE')
    y1 = bullets(cv, x, t, [f'Niche {ftin(m["niche"][0])} wide, {m["niche"][1]} in. deep, oak-lined to the ceiling.',
                            f'{m["wine"]} in. glass-door wine column, 84 in. tall, oak door above. Confirm its cutout depth against the {m["niche"][1]} in. niche.',
                            f'{m["coffee"]} in. coffee and bar: two drawers (refrigerated drawers an option), stone counter and back wall, two lit stone shelves, plumbed espresso machine. Water from the powder room wall.',
                            'Coffee on the kitchen side, wine toward the dining and the foyer.'], 22, cw)
    t = head(cv, x + cw + 60, by, 'SCULLERY')
    y2 = bullets(cv, x + cw + 60, t, [f'Sink centered on the window, 15 in. trash pull-out beside it, drawers at the door end.',
                                      f'DW on the east run {m["sc_dw_to_sink"]} in. from the sink, then drawers; open oak shelves above.',
                                      f'Full-width pantry, {ftin(m["pantry_w"])}, to the ceiling. The east run stops {m["pantry_bay_clear"]} in. short of it so every pantry door opens.',
                                      f'Clear floor {ftin(m["sc_clear"][0])} x {ftin(m["sc_clear"][1])}. FOR\'s opening kept with a 3\'-0" pocket door; FOR to confirm the pocket frame and header.'], 22, cw)
    assert max(y1, y2) < HB - 84, ('page 4 overflows', max(y1, y2))
    return cv

def scullery_crop(pim, scale=1.0):
    a = C.P(35.4, 31.0); b = C.P(45.6, 17.6)
    im = pim.crop((int(a[0]), int(a[1]), int(b[0]), int(b[1])))
    return im.resize((int(im.size[0] * scale), int(im.size[1] * scale)), Image.LANCZOS)

def build(walk_range):
    os.makedirs(OUT, exist_ok=True)
    g = R.geom(); m = R.metrics(g); m['walk_range'] = walk_range; m['to_console'] = m['dining_to_console']
    pim, _ = R.plan(g); pim = pim.crop((0, 0, pim.size[0], pim.size[1] - 30))
    LW, LS = (C.JAMB - C.KS) * 12, (C.KE - C.KW) * 12
    a_im = elev(R.elev_west, LW, g, 7.2); alt_im = elev(R.elev_west, LW, g, 5.2, uppers_alt=True)
    c_im = elev(R.elev_island, LW, g, 7.4); b_im = elev(R.elev_south, LS, g, 5.85)
    d_im = elev(R.elev_east, LW, g, 6.0); e_im = elev(R.elev_scullery, (R.SCUL[2] - R.SCUL[0]) * 12, g, 6.0)
    sc = scullery_crop(pim, 1.0); sc = sc.resize((int(sc.size[0] * d_im.size[1] / sc.size[1]), d_im.size[1]), Image.LANCZOS)
    pages = [p1(pim, g, m), p2(a_im, alt_im, g, m), p3(c_im, b_im, g, m), p4(d_im, e_im, sc, g, m)]
    ims = [c.im for c in pages]
    for i, im in enumerate(ims): im.save(os.path.join(OUT, f'rev_board_{i + 1}.png'))
    ims[0].save(PDF, save_all=True, append_images=ims[1:], resolution=200.0,
                title='261215.HD103.KitchenScheme2Rev', author='Zack McKerley', subject='Villa Shenandoah kitchen: Scheme 2 developed')
    print(PDF)
    return m

if __name__ == '__main__':
    wr = float(sys.argv[3]) if len(sys.argv) > 3 else 18.0
    build(wr)
