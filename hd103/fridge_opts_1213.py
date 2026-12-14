from PIL import Image, ImageDraw, ImageFont
K=36.98;OX=1459;OY=3474
P=lambda x,y:(round(OX+x*K),round(OY-y*K))
LS='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
LB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
BLK=(35,35,35); TINT=(216,27,44)
base=Image.open('/home/claude/hd103_1212/for-03.png').convert('RGB')

def box(im,x0,y0,x1,y1,w=3):
    a=P(x0,y1);b=P(x1,y0); ImageDraw.Draw(im).rectangle((a[0],a[1],b[0],b[1]),outline=BLK,width=w)
def line(im,x0,y0,x1,y1,w=3,dash=False):
    d=ImageDraw.Draw(im); a=P(x0,y0); b=P(x1,y1)
    if not dash: d.line((a,b),fill=BLK,width=w); return
    import math
    L=math.hypot(b[0]-a[0],b[1]-a[1]); n=int(L//30)
    for i in range(n):
        if i%2==0:
            t0=i/n;t1=(i+1)/n
            d.line(((a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0),(a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1)),fill=BLK,width=2)
def white(im,x0,y0,x1,y1):
    a=P(x0,y1);b=P(x1,y0); ImageDraw.Draw(im).rectangle((a,b),fill='white')
def vlabel(im,x,y,text,size=30):
    f=ImageFont.truetype(LS,size); tw=int(f.getlength(text))+4; th=size+6
    t=Image.new('RGBA',(tw,th),(0,0,0,0)); ImageDraw.Draw(t).text((2,0),text,font=f,fill=BLK)
    t=t.rotate(90,expand=True); c=P(x,y); im.paste(t,(c[0]-t.width//2,c[1]-t.height//2),t)
def hlabel(im,x,y,text,size=26):
    f=ImageFont.truetype(LS,size); c=P(x,y); w=f.getlength(text)
    ImageDraw.Draw(im).text((c[0]-w/2,c[1]-size/2),text,font=f,fill=BLK)
def tint(im,rects):
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for x0,y0,x1,y1 in rects:
        a=P(x0,y1);b=P(x1,y0); d.rectangle((a,b),fill=TINT+(48,),outline=TINT+(255,),width=4)
    return Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')

FR_TOP=36.07   # FOR fridge north edge = window jamb
DX=0.70        # range shift south, option 1

# ---------- Option 1: both columns on the range wall ----------
o1=base.copy()
rng=o1.crop((*P(20.86,31.50),*P(23.18,27.30)))
white(o1,20.86,32.95,23.18,36.03); white(o1,20.86,27.30,23.18,32.95)
o1.paste(rng,P(20.86,31.50-DX))
box(o1,20.86,33.57,22.95,FR_TOP); box(o1,22.95,33.57,23.07,FR_TOP,2)
box(o1,20.86,32.05,22.95,33.53); box(o1,22.95,32.05,23.07,33.53,2)
line(o1,23.0,32.05,23.0,31.44-DX,2)            # counter front, landing
line(o1,21.85,32.05,21.85,31.44-DX,dash=True) # upper line
vlabel(o1,21.9,(FR_TOP+33.57)/2,'FRIDGE',21); vlabel(o1,21.9,(33.53+32.05)/2,'FRZR',16)
o1=tint(o1,[(20.86,32.05,23.07,FR_TOP),(20.86,27.45-DX-0.05,23.18,31.44-DX+0.04)])

# ---------- Option 2: fridge on the wall, freezer in the scullery ----------
o2=base.copy()
white(o2,20.86,32.95,23.18,36.03)
box(o2,20.86,33.57,22.95,FR_TOP); box(o2,22.95,33.57,23.07,FR_TOP,2)
line(o2,23.0,33.57,23.0,32.9,2); line(o2,21.85,33.57,21.85,32.9,dash=True)
vlabel(o2,21.9,(FR_TOP+33.57)/2,'FRIDGE',21)
line(o2,37.80,28.30,37.80,30.30)
hlabel(o2,37.05,29.30,'FRZR',16)
o2=tint(o2,[(20.86,33.57,23.07,FR_TOP),(36.30,28.30,37.80,30.30)])

crop=lambda im: im.crop((*P(19.3,37.4),*P(46.4,17.6)))
c1,c2=crop(o1),crop(o2)
# FOR original for reference
c0=crop(base)
c0.save('c0.png'); c1.save('c1.png'); c2.save('c2.png')
print(c1.size)

# ---------- Option 1, 36" induction range (Nov 30 all-electric plan) ----------
o3=base.copy()
white(o3,20.86,32.95,23.18,36.03); white(o3,20.86,27.30,23.18,32.95)
box(o3,20.86,33.57,22.95,FR_TOP); box(o3,22.95,33.57,23.07,FR_TOP,2)
box(o3,20.86,32.05,22.95,33.53); box(o3,22.95,32.05,23.07,33.53,2)
R0,R1=27.80,30.80
box(o3,20.86,R0,22.95,R1); box(o3,22.95,R0,23.07,R1,2)
line(o3,21.90,R0,21.90,R1,2); line(o3,20.86,(R0+R1)/2,22.95,(R0+R1)/2,2)
d3=ImageDraw.Draw(o3)
for cx in (21.38,22.42):
    for cy in (28.55,30.05):
        c=P(cx,cy); r=int(0.30*K)
        d3.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=BLK,width=2)
        d3.line((c[0]-r,c[1],c[0]+r,c[1]),fill=BLK,width=1); d3.line((c[0],c[1]-r,c[0],c[1]+r),fill=BLK,width=1)
line(o3,23.0,32.05,23.0,R1,2); line(o3,21.85,32.05,21.85,R1,dash=True)
line(o3,23.0,R0,23.0,27.25,2); line(o3,21.85,R0,21.85,27.25,dash=True)
vlabel(o3,21.9,(FR_TOP+33.57)/2,'FRIDGE',21); vlabel(o3,21.9,(33.53+32.05)/2,'FRZR',16)
o3=tint(o3,[(20.86,32.05,23.07,FR_TOP),(20.86,R0,23.07,R1)])
crop(o3).save('c3.png')
print('landing',round((32.05-R1)*12,1),'in; range CL',(R0+R1)/2,'vs sink CL 29.45; south counter',round((R0-20.8),2),'ft')
