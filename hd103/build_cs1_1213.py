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
py = TOP + 34; GAP = 34
R1 = (35.4, 14.0, 84.6, 69.65); R2 = (43.0, 20.6, 85.0, 41.0)
KK = (RIGHT - X - GAP) / ((R1[2] - R1[0]) + (R2[2] - R2[0]))                        # one scale for both floors
H1 = KK * (R1[3] - R1[1]); assert py + H1 < FR.y1 - 12, (py + H1, FR.y1)
P = 36.98; Y0 = 3474
sh.panel('cs_f1_m.png', X0PX, R1, KK, X, py, 'FIRST FLOOR: GARAGE AND POOL COURT', '')
X2 = X + KK * (R1[2] - R1[0]) + GAP; W2 = KK * (R2[2] - R2[0])
P = 37.04; Y0 = 3465
sh.panel('cs_f2_m.png', X0PX, R2, KK, X2, py, 'SECOND FLOOR: BEDROOMS 3 AND 4, LAUNDRY', '')
for ax, ay in ((X + KK * (R1[2] - R1[0]) - 16, py + 8), (X2 + W2 - 16, py + 8)):
    sh.p.draw_line(fitz.Point(ax, ay + 24), fitz.Point(ax, ay + 10), color=INK, width=1.1)
    sh.p.draw_polyline([fitz.Point(ax - 4, ay + 15), fitz.Point(ax, ay + 5), fitz.Point(ax + 4, ay + 15)], color=INK, fill=INK, width=0.7, closePath=True)
    sh.text(ax - 3, ay + 34, 'N', 8.5, INK, bold=True, raw=True)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
