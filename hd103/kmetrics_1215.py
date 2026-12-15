"""Numbers for the concept sheets, computed from the scheme geometry so the text matches the drawings."""
import math
import kconcepts_1215 as C
KW, KS, KE, JAMB = C.KW, C.KS, C.KE, C.JAMB
CE = KW + 25.75 / 12          # counter edge, west wall
RH = KW + C.RANGE_D           # front of the range handle
def d(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
def inch(ft): return round(ft * 12)
def tri(legs):
    legs = tuple(round(x, 1) for x in legs); return legs, round(sum(legs), 1)
WIN_USABLE = KE - (KW + C.TDF)                     # window counter in front of the blind corner

def m1():
    g = C.s1_geom(); x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']; dy0, dy1 = g['dining']
    tf = KW + C.TDF
    fr = (tf, sum(g['fridge']) / 2); rg = (RH, g['rcl']); sk = (x0, g['rcl'])
    legs, total = tri((d(rg, sk), d(sk, fr), d(fr, rg)))
    clear = {'table to dining table': inch(dy0 - ty1), 'dining to sofa console': inch(C.CONSOLE - dy1),
             'behind the table seats': inch(KE - (tx1 + 1.5)), 'window counter to island': inch(y0 - g['run_y'])}
    tight = min(clear.items(), key=lambda kv: kv[1])
    return dict(g=g, legs=legs, tri=total, clear=clear, tight=tight,
        range_aisle=inch(x0 - RH), south_aisle=clear['window counter to island'], east_aisle=inch(KE - x1),
        behind_chairs=clear['behind the table seats'], to_dining=clear['table to dining table'], to_console=clear['dining to sofa console'],
        island=(inch(x1 - x0), inch(y1 - y0)), table=(inch(tx1 - tx0), inch(ty1 - ty0)),
        wall_base=WIN_USABLE + (g['baseA'][1] - g['baseA'][0]) + (g['baseB'][1] - g['baseB'][0]),
        win_usable=inch(WIN_USABLE), baseA=inch(g['baseA'][1] - g['baseA'][0]),
        dining_shift=inch(dy0 - C.FOR_DINING[0]), tall_in=inch((g['tower'][1] - g['tower'][0]) + (g['freezer'][1] - g['fridge'][0])),
        sink_on_range=inch(abs((sum(g['sinkbase']) / 2) - g['rcl'])))

def m2():
    g = C.s2_geom(); x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']
    tf = KW + g['td']
    fr = (tf, sum(g['fridge']) / 2); rg = (RH, g['rcl']); sk = (x0, g['scl'])
    legs, total = tri((d(rg, sk), d(sk, fr), d(fr, rg)))
    dy0, dy1 = g['dining_cy'] - 1.75, g['dining_cy'] + 1.75; dx0, dx1 = g['dining_cx'] - g['dining_len'] / 2, g['dining_cx'] + g['dining_len'] / 2
    clear = {'west seat back to counter': inch(tx0 - 1.55 - CE), 'table to south wall (seat, no traffic)': inch(ty0 - KS),
             'island to dining chairs': inch(dy0 - 1.42 - y1), 'dining end to the foyer side': inch(KE - dx1),
             'dining chairs to sofa console': inch(C.CONSOLE - dy1 - 1.42)}
    tight = min(clear.items(), key=lambda kv: kv[1])
    return dict(g=g, legs=legs, tri=total, clear=clear, tight=tight,
        range_aisle=inch(x0 - RH), aisle_counter=inch(x0 - CE), east_aisle=inch(KE - x1),
        chair_to_counter=clear['west seat back to counter'], table_to_counter=inch(tx0 - CE), table_to_wall=clear['table to south wall (seat, no traffic)'],
        to_dining_chairs=clear['island to dining chairs'], dining_west=inch(dx0 - KW), dining_east=clear['dining end to the foyer side'],
        to_console=clear['dining chairs to sofa console'], dining_len=g['dining_len'],
        island=(inch(x1 - x0), inch(y1 - y0)), table=(inch(tx1 - tx0), inch(ty1 - ty0)),
        wall_base=(g['baseS'][1] - g['baseS'][0]) + (g['baseN'][1] - g['baseN'][0]), baseS=inch(g['baseS'][1] - g['baseS'][0]), baseN=inch(g['baseN'][1] - g['baseN'][0]),
        open_shift=inch(g['open'][0] - C.OPEN_FOR[0]), fridge_to_island=inch(x0 - tf), tall_depth=round(g['td'] * 12, 2),
        sink_on_range=round(abs(g['scl'] - g['rcl']) * 12, 1), fridge_overlap=inch(min(y1, g['fridge'][1]) - max(y0, g['fridge'][0])),
        tall_in=inch(g['freezer'][1] - g['ovens'][0]), dw_to_oven=inch(x0 - (KW + g['td'])) - 24, baseS_in=inch(g['baseS'][1] - g['baseS'][0]),
        look=round(66.9 - (ty0 - 0.7), 0), mull_off=round(((x0 + x1) / 2 - C.MULL) * 12, 1))

def m3():
    g = C.s3_geom(); x0, y0, x1, y1 = g['isl']; tx0, ty0, tx1, ty1 = g['tbl']; dy0, dy1 = g['dining']
    tf = KW + C.TDF
    fr = (tf, sum(g['fridge']) / 2); sk = (g['sink_x'], g['run_y']); ck = (x0, sum(g['cook']) / 2)
    legs, total = tri((d(fr, sk), d(sk, ck), d(ck, fr)))
    clear = {'table to dining table': inch(dy0 - ty1), 'dining to sofa console': inch(C.CONSOLE - dy1),
             'behind the table seats': inch(KE - (tx1 + 1.55)), 'window counter to island': inch(y0 - g['run_y'])}
    tight = min(clear.items(), key=lambda kv: kv[1])
    return dict(g=g, legs=legs, tri=total, clear=clear, tight=tight,
        tall_aisle=inch(x0 - tf), south_aisle=clear['window counter to island'], east_aisle=inch(KE - x1),
        behind_chairs=clear['behind the table seats'], to_dining=clear['table to dining table'], to_console=clear['dining to sofa console'],
        island=(inch(x1 - x0), inch(y1 - y0)), table=(inch(tx1 - tx0), inch(ty1 - ty0)),
        wall_base=WIN_USABLE, win_usable=inch(WIN_USABLE), tall_in=inch(g['niche'][1] - g['pantry'][0]), niche=inch(g['niche'][1] - g['niche'][0]),
        dining_shift=inch(dy0 - C.FOR_DINING[0]))

if __name__ == '__main__':
    for f in (m1, m2, m3):
        m = f(); m.pop('g')
        print(f.__name__); [print('  ', k, v if not isinstance(v, float) else round(v, 2)) for k, v in m.items()]
