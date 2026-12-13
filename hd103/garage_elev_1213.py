"""2191 SW 23rd St (HD103): FOR's front render (presentation 12.11.26, page 7) edited to show the garage door options of plan A.
    pdftoppm -r 200 -png -f 7 -l 7 PRESENTATION.pdf p7  ->  python3 hd103/garage_elev_1213.py p7-07.png OUTDIR
Writes el_for.png (FOR's 16' door), el_18.png (one 18'-0" door), el_2x9.png (two 9'-0" doors, 1'-4" pier).
Indicative photo edits, not a re-render. FOR's east jamb is kept in every option, as on the plans.
Door in FOR's render at 200 dpi: x 2220 to 2842, y 1399 to 1755, so 38.9 px per foot across the door."""
import sys, os
from PIL import Image

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
base = Image.open(SRC).convert('RGB')
L, R, T, B = 2220, 2842, 1393, 1757          # door, with a few rows of the head reveal and the sill
S = 622 / 16.0                               # px per foot, from the door itself
CROP = (1350, 1050, 3000, 1757)              # entry and garage block

def save(im, name):
    im.crop(CROP).save(os.path.join(OUT, name))

save(base, 'el_for.png')

# one 18'-0" door: same east jamb, 2'-0" wider to the west; the door face is stretched 12.5%
im = base.copy()
w18 = round(18 * S)
door = base.crop((L, T, R, B)).resize((w18, B - T), Image.LANCZOS)
im.paste(door, (R - w18, T))
save(im, 'el_18.png')

# two 9'-0" doors either side of a 1'-4" pier: each leaf is a 9' piece of FOR's door at its own scale
im = base.copy()
w9, wp = round(9 * S), round(1.33 * S)
d2 = R - w9; p0 = d2 - wp; d1 = p0 - w9
im.paste(base.crop((L, T, L + w9, B)), (d1, T))                         # west leaf: the west 9' of FOR's door
# east leaf is FOR's east 9' as it stands
im.paste(base.crop((2030, T, 2030 + wp, B)), (p0, T))                    # pier in stucco from the same rows
im.paste(base.crop((R, T, R + 11, B)), (p0, T))                          # lit jamb return on the west leaf's east side
im.paste(base.crop((L - 4, T, L + 6, B)), (d2 - 4, T))                   # shadowed jamb edge on the east leaf's west side
save(im, 'el_2x9.png')
print('saved', OUT)
