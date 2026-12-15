"""2191 SW 23rd St (HD103): CS-1 rev 2 (12.14.26), owner's changes to the 12.11.26 concept set; adds the fridge-ready bay under the summer kitchen grill counter.
    cd LAYDIR (cs_f1_m.png, cs_f2_m.png) ; python3 hd103/build_cs1_1214.py LAYDIR OUT.pdf"""
import sys
src = open('/home/claude/flrwork/hd103/build_cs1_1213.py').read()
src = src.replace("src.replace(\"DATE = '11.25.26'\", \"DATE = '12.13.26'\").replace(\"[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]\", \"[('1', DATE, 'CHANGES FOR DD')]\")",
                  "src.replace(\"DATE = '11.25.26'\", \"DATE = '12.14.26'\").replace(\"[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]\", \"[('1', '12.13.26', 'CHANGES FOR DD'), ('2', DATE, 'SUMMER KITCHEN FRIDGE BAY')]\")")
assert "('2', DATE" in src
exec(compile(src, 'build_cs1_1213.py', 'exec'))
