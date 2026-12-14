"""2191 SW 23rd St (HD103): kitchen and scullery key plan, layout B (12.14.26), drawn on FOR's 12.11.26 first floor raster.
Range wall 1A (30" fridge + 18" freezer columns, 36" induction range), island 11'-7" x 4'-0" to the kitchen edge, sink on the range CL,
8'-0" x 3'-6" stone table at 30" off the island's north end, coffee and wine bar in FOR's wine niche, scullery as FOR with a steam oven over the wall oven."""
import os
os.chdir('/home/claude/hd103_fridge')
exec(open('/home/claude/flrwork/hd103/island_study_1214.py').read().split("crop=lambda im")[0])
# ---- plan constants (ft from FOR's lot origin, scaled at 36.98 px/ft; good to about 2")
KW, KS, KE, KN = 20.80, 18.56, 35.93, 36.00        # kitchen west, south, east faces; north = kitchen edge
NICHE = (35.93, 30.62, 38.05, 35.66)               # FOR's wine niche (x0, y0, x1, y1)
SCW, SCE, SCS = 36.27, 44.95, 18.60                # scullery west, east, south faces
PANTRY = (36.27, 28.30, 44.95, 30.30)
OPEN = (20.95, 24.08)                              # scullery opening in the partition (y)
TOWER = (42.86, 23.18, 44.95, 26.15)               # FOR's wall oven tower
# ---- range wall 12.14.26 after review: 1-1/2" end panel at the jamb, 30" + 18" columns on a dual kit, range 2" south (inches from KS)
KS_ = 18.56
def _y(inch): return KS_ + inch / 12.0
R0, R1 = _y(109.0), _y(145.0); FRZ0, FRZ1, FRG1, EP1 = _y(160.5), _y(178.5), _y(208.5), _y(210.0)
SINK_CL = _y(127.0); ISL_S = 36.00 - 139.0 / 12
def west_1a(im):
    white(im,20.86,27.30,23.18,36.03)
    box(im,20.86,FRZ1,22.95,FRG1); box(im,22.95,FRZ1,23.07,FRG1,2)
    box(im,20.86,FRZ0,22.95,FRZ1); box(im,22.95,FRZ0,23.07,FRZ1,2)
    box(im,20.86,FRG1,23.07,EP1,2)                                                   # end panel
    box(im,20.86,R0,22.95,R1); box(im,22.95,R0,23.07,R1,2)
    line(im,21.90,R0,21.90,R1,2); line(im,20.86,(R0+R1)/2,22.95,(R0+R1)/2,2)
    d=ImageDraw.Draw(im)
    for cx in (21.38,22.42):
        for cy in (R0+0.75,R0+2.25):
            c=P(cx,cy); r=int(0.30*K)
            d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=BLK,width=2)
            d.line((c[0]-r,c[1],c[0]+r,c[1]),fill=BLK,width=1); d.line((c[0],c[1]-r,c[0],c[1]+r),fill=BLK,width=1)
    line(im,23.0,FRZ0,23.0,R1,2)
    line(im,23.0,R0,23.0,27.25,2); line(im,21.85,_y(106.0),21.85,27.25,dash=True)
    for x0,y0,x1,y1 in ((20.86,_y(106.0),22.86,_y(106.0)),(22.86,_y(106.0),22.86,_y(148.0)),(20.86,_y(148.0),22.86,_y(148.0))):
        line(im,x0,y0,x1,y1,dash=True)                                               # 42" x 24" hood over
    vlabel(im,21.9,(FRZ1+FRG1)/2,'FRIDGE',21); vlabel(im,21.9,(FRZ0+FRZ1)/2,'FRZR',16)
def sink_sym(im,x0,y0,x1,y1,faucet):
    """Undermount bowl to its real size: outer and inner lines, drain, faucet dot at the back."""
    box(im,x0,y0,x1,y1,2); box(im,x0+0.08,y0+0.08,x1-0.08,y1-0.08,1)
    d=ImageDraw.Draw(im); c=P((x0+x1)/2,(y0+y1)/2); r=int(0.10*K); d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=BLK,width=1)
    f=P(*faucet); r=int(0.09*K); d.ellipse((f[0]-r,f[1]-r,f[0]+r,f[1]+r),fill=BLK)
def island(im,east,stools=()):
    box(im,IW,ISL_S,east,ISL_N)
    sink_sym(im,IW+0.20,SINK_CL-1.5,IW+1.70,SINK_CL+1.5,(IW+1.88,SINK_CL))   # 36" x 18" bowl on the range CL
    s0,s1=SINK_CL-1.75,SINK_CL+1.75              # 42" sink base, 24" DW south of it, 18" trash north
    for y in (s0-2.0,s0,s1,s1+1.5): line(im,IW,y,IW+2.0,y,dash=True)
    line(im,IW+2.0,ISL_S,IW+2.0,ISL_N,dash=True)
    label(im,IW+0.95,s0-1.0,'DW',18)
    for c in stools: stool(im,*c)
SCSINK=grab(38.95,18.70,41.45,20.62)                # FOR's scullery sink, centre x 40.20
def keyplan():
    im=opt_B()
    box(im,27.25,36.0,30.75,44.0)                                                   # table outline over the chair symbols
    # scullery south run: drawers, 30" sink in a 33" base on x 39.24, dishwasher east of it, 3" filler
    white(im,36.36,18.68,42.80,20.64)
    sink_sym(im,37.74-1.17,19.00,37.74+1.17,20.40,(37.74,18.85))                  # 28" x 17" bowl, CL 7'-2-1/2" from the east wall
    for x0,y0,x1,y1 in ((39.16,18.68,39.16,20.64),(41.08,18.68,41.08,20.64),(39.16,20.64,41.08,20.64),(42.58,18.68,42.58,20.64)): line(im,x0,y0,x1,y1,dash=True)
    line(im,36.30,20.70,42.86,20.70,2)                                               # counter edge, redrawn
    hlabel(im,40.12,19.66,'DW',18); hlabel(im,41.83,19.66,'T',18)
    # pantry: three bays and a filler to x 42.86, the east run's counter runs into the corner
    white(im,36.60,28.75,42.80,29.85); white(im,42.92,28.10,44.90,30.24); line(im,42.86,28.30,42.86,30.30,2)
    line(im,43.92,28.10,43.92,30.24,dash=True)                                       # lift-up upper in the corner
    hlabel(im,39.57,29.30,'FULL-HEIGHT PANTRY',18)
    # bar in the niche: counter 24" deep, coffee tower at the south 24"
    white(im,NICHE[0]+0.06,NICHE[1]+0.06,NICHE[2]-0.06,NICHE[3]-0.06)
    white(im,NICHE[0]-0.07,NICHE[1]+0.08,NICHE[0]+0.06,NICHE[3]-0.08)                 # open the niche to the kitchen
    line(im,NICHE[0],NICHE[1]+0.08,NICHE[0],NICHE[3]-0.08,1)                          # counter edge
    line(im,NICHE[0]+2.0,NICHE[1],NICHE[0]+2.0,NICHE[3],2)                     # counter back line at 24"
    TW=25.5/12
    line(im,NICHE[0]+0.02,NICHE[1]+TW,NICHE[0]+2.0,NICHE[1]+TW,2)              # bar tower, 25-1/2" wide
    line(im,NICHE[0]+0.02,NICHE[1]+0.01,NICHE[0]+2.0,NICHE[1]+TW,1); line(im,NICHE[0]+0.02,NICHE[1]+TW,NICHE[0]+2.0,NICHE[1]+0.01,1)
    hlabel(im,36.95,34.10,'BAR',16)
    return im
if __name__=='__main__':
    kp=keyplan(); kp.crop((*P(19.6,46.8),*P(45.8,17.9))).save('/home/claude/hd103_fridge/kp_raw.png'); print('ok')
