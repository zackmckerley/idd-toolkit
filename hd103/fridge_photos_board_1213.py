from PIL import Image, ImageDraw, ImageFont
T='/root/.claude/projects/-home-claude/3ff1cfe2-af62-592e-acf8-b7fac09ce726/tool-results/'
fb='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; fr='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=lambda s,b=True: ImageFont.truetype(fb if b else fr,s)
RED=(216,27,44)
panels=[
 dict(f='mcp-remote-devices-blob-1797213682839-x0mvez.jpg',crop=(250,18,800,540),
      boxes=[((540,150,600,445),'FRIDGE 30"'),((601,150,640,430),'WINE 18"'),((641,150,712,420),'FREEZER 30"')],
      title='A.  Fridge + wine + freezer columns, panel-ready', cost='About $29.3K installed (est.)',
      comp='Shown: 1344 SW 16 St, sold $4.0MM (Liebherr). Priced as 30" fridge + 18" wine + 18" freezer.'),
 dict(f='mcp-remote-devices-blob-1797214030820-n5d4mg.jpg',crop=(0,18,800,535),
      boxes=[((12,148,158,420),'FRIDGE + FREEZER COLUMNS')],
      title='B.  Fridge + freezer columns, panel-ready', cost='About $19.8K installed (est.)',
      comp='Shown: 2324 SW 26 St, sold $2.75MM. Priced as 30" fridge + 18" freezer.'),
 dict(f='mcp-remote-devices-blob-1797213567894-me4vs1.png',crop=(0,0,420,350),
      boxes=[((50,140,188,350),'ONE 36" UNIT')],
      title='C.  Single 36" panel-ready French door', cost='About $15.2K installed (est.)',
      comp='Shown: 1844 SW 24 Ter, asking $2.9987MM'),
 dict(f='mcp-remote-devices-blob-1797213487526-bimky0.jpg',crop=(0,12,400,278),
      boxes=[((285,38,400,278),'36" STAINLESS')],
      title='D.  36" stainless counter-depth, freestanding', cost='About $3.9K installed (est.)',
      comp='Shown: 2175 SW 25 St, sold $2.79MM'),
]
PW,PH=900,560; HEAD=96; M=24
W=M+2*(PW+M); H=110+2*(PH+HEAD+M)+50
board=Image.new('RGB',(W,H),(250,249,247)); d=ImageDraw.Draw(board)
d.text((M,28),'Refrigeration options for 2191 SW 23rd St',font=F(34),fill=(20,20,20))
d.text((M,72),'Real kitchens from the comp set. Red outline = the refrigeration. Costs include appliance, panels, pulls, install and electrical.',font=F(18,False),fill=(70,70,70))
for i,p in enumerate(panels):
    im=Image.open(T+p['f']).convert('RGB'); dd=ImageDraw.Draw(im)
    for (x0,y0,x1,y1),lab in p['boxes']:
        dd.rectangle((x0,y0,x1,y1),outline=RED,width=3)
    im=im.crop(p['crop'])
    s=min(PW/im.width,PH/im.height); im2=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    cx=M+(i%2)*(PW+M); cy=110+(i//2)*(PH+HEAD+M)
    d.text((cx,cy+4),p['title'],font=F(24),fill=(20,20,20))
    d.text((cx,cy+36),p['cost'],font=F(20),fill=RED)
    d.text((cx,cy+64),p['comp'],font=F(17,False),fill=(90,90,90))
    ox=cx+(PW-im2.width)//2; oy=cy+HEAD
    d.rectangle((cx,oy,cx+PW,oy+PH),fill=(235,233,228))
    board.paste(im2,(ox,oy))
    nb=len(p['boxes'])
    for k,((x0,y0,x1,y1),lab) in enumerate(p['boxes']):
        lx=ox+int((x0-p['crop'][0])*s); ly=oy+int((y0-p['crop'][1])*s)
        tw=d.textlength(lab,font=F(16))
        ly=max(oy+4,ly-26-26*(nb-1-k))
        d.line((lx+2,ly+22,lx+2,oy+int((y0-p['crop'][1])*s)),fill=RED,width=3)
        d.rectangle((lx,ly,lx+tw+10,ly+22),fill=RED); d.text((lx+5,ly+2),lab,font=F(16),fill='white')
d.text((M,H-40),'Widths are estimates read from photos. Listing photos: MLS via Redfin, Zillow, Compass. For internal review only.',font=F(15,False),fill=(110,110,110))
board.save('261213.HD103.FridgeOptions.png'); print(board.size)
