from PIL import Image, ImageDraw, ImageFont
fb='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; fr='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=lambda s,b=False: ImageFont.truetype(fb if b else fr,s)
RED=(216,27,44); INK=(25,25,25); G=(80,80,80)
P=[('s0.png','FOR 12.11.26',None,['Separate dining table for 8.','Island 10\'-0" x 4\'-8", 5 stools.','Range drawn 48".']),
   ('sA.png','A. Table-height T (your photo 1)',None,['Island to the kitchen edge, 11\'-7" x 4\'-8",','4 stools. 7\'-0" x 3\'-6" table at 30" across','its end: 4 chairs. No chair at the east end:','that is the walk from the foyer (38").']),
   ('sB.png','B. In-line table at 30"','RECOMMENDED',['Island to the kitchen edge, 11\'-7" x 4\'-0",','drawers on both faces. 8\'-0" x 3\'-6" table','steps down to 30" off its end: 7 chairs.','63" behind the east chairs.']),
   ('sC.png','C. Same height, stone on a leg (photo 2)',None,['Island and a 7\'-0" open-leg extension at','36", one stone line 18\'-7" long: 7 stools.','Dinner is on stools. Needs at least one','stone seam and a steel frame for the leg.'])]
S=0.78; im0=Image.open('s0.png'); PW,PH=int(im0.width*S),int(im0.height*S); M=26; TOP=118; HEAD=78; NOTE=120
W=M+4*(PW+M); TABLE_Y=TOP+HEAD+PH+NOTE+10; H=TABLE_Y+380
b=Image.new('RGB',(W,H),(250,249,247)); d=ImageDraw.Draw(b)
d.text((M,24),'Island to the kitchen edge with dinner seating at its end',font=F(32,True),fill=INK)
d.text((M,70),'On FOR\'s 12.11.26 first floor with Option 1A on the range wall (30" fridge + 18" freezer, 36" induction range). Sink centered on the range in every option. Scaled from FOR\'s PDF, good to about 2".',font=F(17),fill=G)
for i,(f,t,tag,notes) in enumerate(P):
    x=M+i*(PW+M); y=TOP
    d.text((x,y),t,font=F(21,True),fill=INK)
    if tag:
        w=d.textlength(tag,font=F(14,True)); d.rectangle((x,y+32,x+w+12,y+52),fill=RED); d.text((x+6,y+34),tag,font=F(14,True),fill='white')
    im=Image.open(f).resize((PW,PH),Image.LANCZOS); b.paste(im,(x,y+HEAD))
    d.rectangle((x,y+HEAD,x+PW,y+HEAD+PH),outline=RED if tag else (200,200,200),width=3 if tag else 1)
    ny=y+HEAD+PH+12
    for n in notes: d.text((x,ny),n,font=F(15),fill=INK); ny+=22
# comparison table
cols=['','FOR 12.11.26','A. T at 30"','B. In-line at 30"','C. In-line at 36"']
rows=[('Seats at a dining height table','8','4','7','0'),
      ('Stools','5','4','0','7'),
      ('Total seats','13','8','7','7'),
      ('Island','10\'-0" x 4\'-8"','11\'-7" x 4\'-8"','11\'-7" x 4\'-0"','11\'-7" + 7\'-0" x 4\'-0"'),
      ('Open floor gained for the living room','0','7\'-4"','2\'-11"','4\'-0"'),
      ('Range aisle / sink to range','44" / 3\'-8"','48" / 4\'-0"','48" / 4\'-0"','48" / 4\'-0"'),
      ('Separate dining table still fits?','yes','no','no','no')]
cw=[520,300,300,300,330]; x0=M; y=TABLE_Y
d.text((x0,y),'Comparison (scaled, estimates)',font=F(20,True),fill=INK); y+=36
xx=x0
for c,w in zip(cols,cw): d.text((xx,y),c,font=F(16,True),fill=INK); xx+=w
y+=28; d.line((x0,y-4,x0+sum(cw),y-4),fill=(150,150,150),width=1)
for r in rows:
    xx=x0
    for c,w in zip(r,cw): d.text((xx,y),c,font=F(16),fill=INK); xx+=w
    y+=26
y+=10
d.text((x0,y),'Why B: dinner at a real table for 7, and the island reads as one 19\'-7" line from the kitchen into the dining area. Pick A if 4 seats at the table is enough and you want the most open living room.',font=F(16),fill=INK); y+=24
d.text((x0,y),'Pick C if you want the exact look of photo 2 and are fine with dinner on stools. In every option the table at the end of the island replaces FOR\'s dining table: the room is 15\'-2" wide and 15\'-0" from the kitchen edge to the console behind the sofa.',font=F(16),fill=INK)
b.save('261214.HD103.IslandDiningStudy.png'); print(b.size)
