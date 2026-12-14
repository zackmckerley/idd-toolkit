"""2191 SW 23rd St (HD103): CS-1, owner's changes to the 12.11.26 concept set, one sheet on FOR's 12.11.26 first floor.
    python3 hd103/combined_1213.py GM_A3.png FOR_P4.png LAYDIR ; python3 hd103/build_cs1_1213.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.13.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'CHANGES FOR DD')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'")
exec(src)
P = 36.98; Y0 = 3474; X0PX = 1459
LINE = (0.6, 0.6, 0.6)


sh = S(doc); sh.frame2(['FIRST AND SECOND FLOOR', 'CHANGES FOR DESIGN DEVELOPMENT'], 'CS-1', 'NOT TO SCALE')
sh.text(X, TOP, 'OWNER\'S CHANGES TO THE 12.11.26 CONCEPT SET, TO BE CARRIED INTO DESIGN DEVELOPMENT', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'Marked on FOR Architecture\'s presentation plans of 12.11.26, north up, SW 23rd St at the bottom. Numbers on the plans match the lists. '
            'These show intent, not design: FOR to design and redraw. Sizes are measured off FOR\'s drawing and are good to about 2".', 1560, 9.6)
py = y + 24; GAP = 30
R1 = (33.0, 14.0, 86.0, 71.0); H1 = 770; K1 = H1 / (R1[3] - R1[1]); W1 = K1 * (R1[2] - R1[0])
P = 36.98; Y0 = 3474
sh.panel('cs_f1_m.png', X0PX, R1, K1, X, py, 'FIRST FLOOR: GARAGE AND POOL COURT', '')
R2 = (43.0, 20.6, 85.0, 41.0); X2 = X + W1 + GAP; W2 = RIGHT - X2; K2 = W2 / (R2[2] - R2[0]); H2 = K2 * (R2[3] - R2[1])
P = 37.04; Y0 = 3465
sh.panel('cs_f2_m.png', X0PX, R2, K2, X2, py, 'SECOND FLOOR: BEDROOMS 3 AND 4, LAUNDRY', '')
for ax, ay in ((X + W1 - 16, py + 8), (X2 + W2 - 16, py + 8)):
    sh.p.draw_line(fitz.Point(ax, ay + 24), fitz.Point(ax, ay + 10), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 15), fitz.Point(ax, ay + 5), fitz.Point(ax + 4, ay + 15)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax - 3, ay + 34, 'N', 8.5, INK, bold=True, raw=True)
CWH = (W2 - 24) / 2
e2 = sh.items(X2, py + H2 + 28, [
    '#First floor',
    '1. Garage (scenario 3 on GM-2): takes the mud passage, 24\'-4" x 20\'-0" clear; 18\'-0" door with FOR\'s east jamb kept; house door in the north wall to the hall. West wall as one built-in run: two water heaters behind louvered doors, open panel bay, lockers over a bench, tall storage. Insulated door, porcelain or epoxy floor, dehumidifier or ductless split, wheel stops. Two SUVs: 3\'-0" / 3\'-8" / 2\'-2".',
    '2. Summer kitchen: grill and sink as an L in the southwest corner, FOR\'s grill counter plus a 3\'-0" sink return on the solid wall. 4\'-0" clear in front. Electric grill. Living room keeps all 14\' of glass.',
    '3. Pool 8\'-0" x 16\'-0" on the foyer axis; four chaises facing it; 3\'-0" and 3\'-2" walks along the glass; 5\'-9" landing at the foyer doors.',
    '4. FOR\'s counter on the guest side is removed.',
], CWH, 9.2)
e1 = sh.items(X2 + CWH + 24, py + H2 + 28, [
    '#Second floor',
    '5. Bedroom 3 (layout C on SF-3): queen bed centred on the Bath 3 wall, facing straight out the south windows, 18" nightstands, about 4\'-0" from the foot of the bed to the window wall. East window kept. No TV wall: the view is the focus. Room 10\'-7" x 10\'-11" plus the 3\'-8" entry strip.',
    '6. Dressing hall: 2\'-4" pocket door moved to the west corner, sliding east into the wall behind the bed. Rods double-hung across the north wall (about 9\'-0" of hanging), 3\'-0" aisle to the Bath 3 door.',
    '7. Bath 3: 2\'-4" pocket door from the dressing hall.',
    '8. Laundry 6\'-3" x 6\'-10": washer and dryer side by side under a 4\'-9" counter on the east wall, sink counter on the south wall, 3\'-6" clear in front of the machines.',
    '9. Bedroom 4: the reach-in becomes a walk-in, 6\'-0" x 4\'-8", with a 2\'-6" door swinging in clear of the rods and about 8\'-6" of rod (was 6\'-0"). The bedroom goes from 10\'-5" x 14\'-2" to 10\'-5" x 11\'-8"; bed and TV dresser move 1\'-0" south onto the new centre line.',
], CWH, 9.2)
e3 = sh.items(X, py + H1 + 28, [
    '#For FOR to confirm',
    'South elevation: the laundry wall meets the ribbon window mid-pane; split the window at that wall (laundry and Bedroom 3 each get their own).',
    'Bedroom 3 pockets: both walls framed for pockets with no pipes or wiring; the dressing pocket is about 1" tight for a 2\'-4" kit (shift the Bath 3 wall 1" east if needed: the toilet stays more than 15" from the vanity); rod ends on a side panel, not the pocket wall; sound insulation behind the headboard.',
    'Garage: fire separation and 20-minute self-closing door, the step at the house door, water heater air and drains, the 18\' header.',
    'Summer kitchen drain, outlets and grill clearance under the floor above. Pool setback from the north line and pool safety at the doors.',
], W1, 9.2)
assert max(e1, e2, e3) < FR.y1 - 10, (e1, e2, e3, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
