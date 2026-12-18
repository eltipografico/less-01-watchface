from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,json,os
P=Path(__file__).parent
A=P/'assets'; L=P/'script'; A.mkdir(exist_ok=True);L.mkdir(exist_ok=True)
W,H=336,480; C=(168,240); R=145; S=4
WHITE=(248,248,248,255); GRAY=(179,179,179,255); YELLOW=(255,214,21,255); BLACK=(0,0,0,255)
FONT=os.environ.get("INTER_FONT", str(P/"fonts/Inter-Regular.ttf"))
def canvas(w,h,fill=(0,0,0,0)):
    im=Image.new('RGBA',(w*S,h*S),fill);return im,ImageDraw.Draw(im)
def save(im,path):
    im.resize((im.width//S,im.height//S),Image.Resampling.LANCZOS).save(path)
def font(sz):return ImageFont.truetype(FONT,sz*S)
def text(d,x,y,s,sz,color=WHITE,anchor='mm'):
    d.text((round(x*S),round(y*S)),s,font=font(sz),fill=color,anchor=anchor)
def ln(d,pts,fill,width):d.line([(round(x*S),round(y*S)) for x,y in pts],fill=fill,width=max(1,round(width*S)))
def ellipse(d,b,fill=None,outline=None,width=1):d.ellipse(tuple(round(v*S) for v in b),fill=fill,outline=outline,width=round(width*S))
def box(d,b,fill=None,outline=None,width=1,r=0):d.rounded_rectangle(tuple(round(v*S) for v in b),radius=round(r*S),fill=fill,outline=outline,width=round(width*S))
def polar(deg,r):return (C[0]+math.sin(math.radians(deg))*r,C[1]-math.cos(math.radians(deg))*r)
im,d=canvas(W,H,BLACK)
for i in range(60):
    major=i%5==0
    ln(d,[polar(i*6,R-(15 if major else 8)),polar(i*6,R)],WHITE if major else GRAY,3 if major else 1.15)
for i in range(1,13):
    x,y=polar(i*30,110);text(d,x,y,str(i),27)
# No dividers; leave the top 33px notification region clear.
# Heart outline, traced as sampled parametric curve.
pts=[]
for j in range(101):
    t=2*math.pi*j/100
    x=16*math.sin(t)**3; y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
    pts.append((46+x*.83,62-y*.83))
ln(d,pts,YELLOW,2.1)
# BPM is a dynamic number suffix; it moves with the digit count.
# Outdoor temperature, with a minimalist thermometer pictogram in the new upper-right slot.
box(d,(286,49,294,70),outline=YELLOW,width=1.8,r=4)
ellipse(d,(282,65,298,81),fill=BLACK,outline=YELLOW,width=1.8)
ln(d,[(290,58),(290,72)],YELLOW,2.4)
ellipse(d,(286.5,69.5,293.5,76.5),fill=YELLOW)

# Footprints, subtle original pictogram.
for cx,cy in [(41,433),(57,423)]:
    small,sd=canvas(16,28);ellipse(sd,(3,1,13,16),WHITE);ellipse(sd,(4.5,19,11.5,26),WHITE)
    small=small.rotate(-20 if cx==41 else -18,Image.Resampling.BICUBIC,expand=False)
    im.alpha_composite(small,(round((cx-8)*S),round((cy-14)*S)))
# Battery icon (outline, not fill level: precise % is dynamic).
box(d,(274,420,301,437),outline=WHITE,width=1.6,r=2);box(d,(302,425,305,432),fill=WHITE,r=.5)
# Fill is dynamic; battery outline identifies the metric.
save(im,A/'dial.png')

def glyphs(name,chars,w,h,sz,color):
    sub=A/name;sub.mkdir(exist_ok=True)
    for key,s in chars.items():
        g,gd=canvas(w,h);text(gd,w/2,h/2,s,sz,color);save(g,sub/(str(key)+'.png'))
glyphs('digits',{**{i:str(i) for i in range(10)},'minus':'–'},15,30,25,WHITE)
glyphs('week',{i:s for i,s in enumerate(['Dom','Lun','Mar','Mié','Jue','Vie','Sáb'])},42,26,19,WHITE)
glyphs('month',{i+1:s for i,s in enumerate(['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic'])},39,26,19,YELLOW)
glyphs('symbols',{'percent':'%'},20,30,22,WHITE)
glyphs('date_digits',{**{i:str(i) for i in range(10)},'minus':'–'},13,26,20,WHITE)
glyphs('units',{'degree-c':'°C'},33,30,23,WHITE)
g,gd=canvas(38,30);text(gd,3,18,'bpm',15,GRAY,'lm');save(g,A/'units/bpm.png')
# Eleven fill levels for the outlined battery icon.
(A/'battery').mkdir(exist_ok=True)
for v in range(0,101,10):
    b,bd=canvas(21,12)
    if v:box(bd,(0,0,max(1,20*v/100),11),fill=WHITE,r=.5)
    save(b,A/'battery'/f'{v}.png')
# Symmetric image canvases: LVGL default center rotation pivot.
for name,length,tail,width,color in [('hour',84,5,8,WHITE),('minute',122,5,5.5,WHITE),('second',141,22,2.5,YELLOW)]:
    iw,ih=(16,2*(length+3)); g,gd=canvas(iw,ih);x=iw/2;y=ih/2
    box(gd,(x-width/2,y-length,x+width/2,y+tail),fill=color,r=0)
    save(g,L/(name+'.png'))
g,gd=canvas(24,24);ellipse(gd,(4,4,20,20),YELLOW);save(g,L/'pin.png')

print("Recursos PNG regenerados; layout.json y manifest.json se conservan.")
