"""2191 SW 23rd St (HD103): island to the kitchen edge with dinner seating at its end. Three options on FOR's 12.11.26 first floor.
All drawn with Option 1A on the range wall (30" fridge + 18" freezer, 36" induction range, CL 29.30) and the sink centered on the range."""
import math
from PIL import Image, ImageDraw, ImageFont
K=36.98;OX=1459;OY=3474
P=lambda x,y:(round(OX+x*K),round(OY-y*K))
LS='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
BLK=(35,35,35); GRY=(120,120,120)
src=open('/home/claude/flrwork/hd103/fridge_opts_1213.py').read(); src=src[:src.index('crop=lambda')]
exec(src)                                   # base, helpers, FR_TOP
base0=base
# ---- west wall 1A (as option o3, untinted)
def west_1a(im):
    white(im,20.86,32.95,23.18,36.03); white(im,20.86,27.30,23.18,32.95)
    box(im,20.86,33.57,22.95,FR_TOP); box(im,22.95,33.57,23.07,FR_TOP,2)
    box(im,20.86,32.05,22.95,33.53); box(im,22.95,32.05,23.07,33.53,2)
    R0,R1=27.80,30.80
    box(im,20.86,R0,22.95,R1); box(im,22.95,R0,23.07,R1,2)
    line(im,21.90,R0,21.90,R1,2); line(im,20.86,(R0+R1)/2,22.95,(R0+R1)/2,2)
    d=ImageDraw.Draw(im)
    for cx in (21.38,22.42):
        for cy in (28.55,30.05):
            c=P(cx,cy); r=int(0.30*K)
            d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=BLK,width=2)
            d.line((c[0]-r,c[1],c[0]+r,c[1]),fill=BLK,width=1); d.line((c[0],c[1]-r,c[0],c[1]+r),fill=BLK,width=1)
    line(im,23.0,32.05,23.0,R1,2); line(im,21.85,32.05,21.85,R1,dash=True)
    line(im,23.0,R0,23.0,27.25,2); line(im,21.85,R0,21.85,27.25,dash=True)
    vlabel(im,21.9,(FR_TOP+33.57)/2,'FRIDGE',21); vlabel(im,21.9,(33.53+32.05)/2,'FRZR',16)
# ---- symbols copied from FOR's own drawing
def grab(x0,y0,x1,y1): return base0.crop((*P(x0,y1),*P(x1,y0)))
SINK=grab(26.70,28.25,28.60,30.62)                 # FOR's island sink with faucet, centre y 29.39
CH_W=grab(25.45,38.90,26.74,40.62)                 # side chair, west of the table, facing east
CH_E=grab(30.13,38.90,31.45,40.62)                 # side chair, east of the table, facing west
CH_N=grab(27.60,46.96,29.30,48.25)                 # end chair, north end, facing south
CH_S=grab(27.60,37.40,29.30,38.70)                 # end chair, south end, facing north
def paste(im,patch,x0,y1): im.paste(patch,P(x0,y1))
def chair(im,kind,cx,cy):
    p={'W':CH_W,'E':CH_E,'N':CH_N,'S':CH_S}[kind]; w=p.width/K; h=p.height/K
    paste(im,p,cx-w/2,cy+h/2)
def stool(im,cx,cy,r=0.62):
    d=ImageDraw.Draw(im); c=P(cx,cy); R=int(r*K)
    d.ellipse((c[0]-R,c[1]-R,c[0]+R,c[1]+R),outline=GRY,width=2)
def clear_for(im):
    white(im,26.55,24.10,32.45,34.50)              # FOR island and stools
    white(im,25.30,37.20,31.60,48.40)              # FOR dining table and chairs
def label(im,x,y,t,s=20): hlabel(im,x,y,t,s)

ISL_S=24.40; ISL_N=36.00; IW=27.00; SINK_CL=29.30
def island(im,east,stools=()):
    paste(im,SINK,IW+0.05,SINK_CL+1.27)          # FOR's sink, its centre on the range CL
    box(im,IW,ISL_S,east,ISL_N)
    for y in (25.80,27.80,30.80,32.30): line(im,IW,y,IW+2.0,y,dash=True)
    line(im,IW+2.0,ISL_S,IW+2.0,ISL_N,dash=True)
    label(im,IW+0.95,26.80,'DW',18)
    for c in stools: stool(im,*c)

def opt_A():          # image 1: a table-height T across the island's end
    im=base0.copy(); west_1a(im); clear_for(im)
    E=IW+4.67; island(im,E,[(E-0.15,y) for y in (26.4,29.0,31.6,34.2)])
    line(im,E-1.0,ISL_S,E-1.0,ISL_N,dash=True)               # 12" overhang
    box(im,25.83,36.0,32.83,39.5)                           # 7'-0" x 3'-6" table, 30" high
    for x in (27.08,29.33,31.58): chair(im,'N',x,40.25)
    chair(im,'W',25.20,37.75)
    label(im,29.33,37.75,'TABLE 30" H',17)
    return im
def opt_B():          # in-line table at 30", the island's continuation
    im=base0.copy(); west_1a(im); clear_for(im)
    E=IW+4.0; island(im,E)
    line(im,IW+2.0,ISL_S,IW+2.0,ISL_N,dash=True)
    box(im,27.25,36.0,30.75,44.0)                           # 8'-0" x 3'-6" table, 30" high
    for y in (37.35,40.0,42.65): chair(im,'W',26.62,y); chair(im,'E',31.38,y)
    chair(im,'N',29.0,44.70)
    label(im,29.0,40.0,'TABLE 30" H',17)
    return im
def opt_C():          # image 2: the stone runs on at counter height on a leg
    im=base0.copy(); west_1a(im); clear_for(im)
    E=IW+4.0; island(im,E)
    box(im,IW,ISL_N,E,43.0)                                 # 7'-0" extension, same 36" top
    line(im,IW,ISL_N,E,ISL_N,dash=True)                     # cabinets stop here; open below
    d=ImageDraw.Draw(im)
    for x,y in ((IW+0.1,42.9),(E-0.1,42.9)):
        a=P(x-0.12,y+0.1); b=P(x+0.12,y-0.12); d.rectangle((a,b),fill=BLK)          # legs
    for y in (37.4,39.6,41.8): stool(im,IW-0.55,y); stool(im,E+0.55,y)
    stool(im,(IW+E)/2,43.65)
    label(im,29.0,39.6,'COUNTER 36" H',17)
    return im

crop=lambda im: im.crop((*P(19.6,53.3),*P(37.4,17.9)))
crop(base0).save('s0.png'); crop(opt_A()).save('sA.png'); crop(opt_B()).save('sB.png'); crop(opt_C()).save('sC.png')
print(Image.open('sB.png').size)
