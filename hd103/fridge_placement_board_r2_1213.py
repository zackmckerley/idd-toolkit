from PIL import Image, ImageDraw, ImageFont
fb='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; fr='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=lambda s,b=False: ImageFont.truetype(fb if b else fr,s)
RED=(216,27,44)
P=[('c0.png','FOR 12.11.26 (today)',None,[
     'One 36" fridge/freezer unit at the north end of the range wall.',
     '1\'-7" of counter between it and the 48" range.',
     'Range centered on the island sink.']),
   ('c3.png','Option 1A: both columns, 36" induction range','RECOMMENDED',[
     '30" fridge + 18" freezer start at FOR\'s window jamb.',
     'Range is the 36" induction you planned in November',
     '(all-electric house). FOR drew 48".',
     'Landing 15". Range stays centered on the island sink',
     '(about 2" off). Counter south of range: 7\'-0".',
     'Nothing else moves.']),
   ('c1.png','Option 1B: both columns, FOR\'s 48" range',None,[
     '30" fridge + 18" freezer side by side, starting at the',
     'same window jamb as FOR\'s unit (4\'-0" total).',
     'Range slides about 8-1/2" south to keep 15" of landing.',
     'Counter south of the range: 5\'-11" (was 6\'-8").',
     'Shift the island sink the same 8-1/2" to stay centered.',
     'Keeps the rule you set in November: fridge and freezer',
     'together on the range wall.']),
   ('c2.png','Option 2: freezer in the scullery',None,[
     '30" fridge column where FOR has the 36" unit.',
     'Landing grows to 2\'-1". Range and island do not move.',
     '18" freezer column at the west end of the scullery',
     'pantry. Pantry run drops from 8\'-7" to 7\'-1".',
     'Cost: freezer is about 25\' from the fridge, through',
     'the scullery opening (est.).'])]
S=0.9; PW=int(1002*S); PH=int(732*S); M=30; TOP=120; NOTE=230
W=M+2*(PW+M); H=TOP+2*(60+PH+NOTE)+20
b=Image.new('RGB',(W,H),(250,249,247)); d=ImageDraw.Draw(b)
d.text((M,26),'Where option B fits: 30" fridge + 18" freezer columns',font=F(32,True),fill=(20,20,20))
d.text((M,72),'Drawn on FOR\'s 12.11.26 first floor plan. Red = what changes. Dimensions scaled from FOR\'s PDF, good to about 2".',font=F(18),fill=(70,70,70))
for i,(f,t,tag,notes) in enumerate(P):
    x=M+(i%2)*(PW+M); y=TOP+(i//2)*(60+PH+NOTE)
    d.text((x,y),t,font=F(22,True),fill=(20,20,20))
    if tag:
        w=d.textlength(tag,font=F(15,True)); d.rectangle((x,y+32,x+w+12,y+54),fill=RED); d.text((x+6,y+34),tag,font=F(15,True),fill='white')
    im=Image.open(f).resize((PW,PH),Image.LANCZOS); b.paste(im,(x,y+60))
    d.rectangle((x,y+60,x+PW,y+60+PH),outline=(200,200,200),width=1)
    ny=y+60+PH+16
    for n in notes:
        d.text((x,ny),n,font=F(17),fill=(40,40,40)); ny+=26
b.save('261213.HD103.FridgeFreezerPlacementR2.png'); print(b.size)
