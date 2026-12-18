"""Render a sample from the editable layout.json; not a firmware emulator."""
from pathlib import Path
import json, datetime, math
from PIL import Image
P=Path(__file__).parent
layout=json.loads((P/'layout.json').read_text())
W,H=layout['canvas']['width'],layout['canvas']['height']
# Modifica los valores de ejemplo para probar dos/tres cifras, frío, etc.
SAMPLE={'heartRate':72,'temperatureC':12,'weekday':5,'day':18,'month':12,'steps':7842,'battery':87}
HOUR,MINUTE,SECOND=10,10,35
base=Image.new('RGBA',(W,H),(0,0,0,255))
def load(rel):return Image.open(P/rel).convert('RGBA')
def put(im,x,y):base.alpha_composite(im,(round(x),round(y)))
for w in sorted(layout['normal']['widgets'],key=lambda x:x.get('z',0)):
    if w.get('visible') is False:continue
    x,y=w['x'],w['y']
    if w['type']=='image':put(load(w['asset']),x,y)
    elif w['type']=='image-list':
        val=SAMPLE.get(w['source'],0); items=sorted(w['items'],key=lambda i:i['value'])
        candidates=[i for i in items if i['value']<=val]
        if w.get('fallback')=='exact':
            candidates=[i for i in items if i['value']==val]
            if not candidates:continue
        put(load((candidates[-1] if candidates else items[0])['asset']),x,y)
    elif w['type']=='number':
        val=int(SAMPLE.get(w['source'],0)); count=w['digits']; sign='-' if val<0 else ''
        chars=str(abs(val)); chars=chars.zfill(count-len(sign)) if w.get('leadingZero') else chars
        chars=sign+chars
        ds=layout['assets']['digitSets'][w['digitSet']]; glyphs=[load(ds['minus'] if c=='-' else ds['digits'][int(c)]) for c in chars]
        spacing=w.get('spacing',0); width=sum(g.width for g in glyphs)+max(0,len(glyphs)-1)*spacing
        if w.get('align')=='right':x-=width
        elif w.get('align')=='center':x-=width/2
        for i,g in enumerate(glyphs):
            put(g,x,y);x+=g.width+(spacing if i<len(glyphs)-1 else 0)
        if w.get('unitAsset'):put(load(w['unitAsset']),x,y)
    else: raise ValueError(f"Widget no implementado en la vista previa: {w['type']}")
# La lógica del dispositivo vive en script/main.lua; aquí se simulan las agujas de ETG Minimal.
for name,angle in [('hour',(HOUR%12)*30+MINUTE*.5),('minute',MINUTE*6),('second',SECOND*6)]:
    g=load('script/'+name+'.png').rotate(-angle,Image.Resampling.BICUBIC,expand=True);put(g,W//2-g.width//2,H//2-g.height//2)
g=load('script/pin.png');put(g,W//2-g.width//2,H//2-g.height//2)
base.save(P/'preview.png');print('Vista previa: preview.png')

# Preview for the alternate always-on face; no seconds hand in ETG Minimal 10.
if layout.get('aod',{}).get('enabled'):
    base=Image.new('RGBA',(W,H),(0,0,0,255))
    for w in sorted(layout['aod']['widgets'],key=lambda x:x.get('z',0)):
        if w.get('visible') is False:continue
        if w['type']!='image':raise ValueError(f"AOD preview widget not implemented: {w['type']}")
        put(load(w['asset']),w['x'],w['y'])
    for name,angle in [('hour',(HOUR%12)*30+MINUTE*.5),('minute',MINUTE*6)]:
        g=load('script-aod/'+name+'.png').rotate(-angle,Image.Resampling.BICUBIC,expand=True);put(g,W//2-g.width//2,H//2-g.height//2)
    g=load('script-aod/pin.png');put(g,W//2-g.width//2,H//2-g.height//2)
    base.save(P/'preview-aod.png');print('Vista previa AOD: preview-aod.png')
