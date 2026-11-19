import sys, os, json
from PIL import Image, ImageDraw, ImageFont
# usage: sheet2.py out.jpg slug1 slug2 ...  (img5/<slug>/NN.img)
out=sys.argv[1]; slugs=sys.argv[2:]
TW,TH,N=170,120,12
rows=[]
for s in slugs:
    d='/mnt/files/suerte/img5/'+s
    fs=sorted(f for f in os.listdir(d) if f.endswith('.img'))[:N] if os.path.isdir(d) else []
    rows.append((s,fs))
W=170+N*(TW+4); H=len(rows)*(TH+18)+4
im=Image.new('RGB',(W,H),'white'); dr=ImageDraw.Draw(im)
try: ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
except Exception: ft=ImageFont.load_default()
y=2
for s,fs in rows:
    dr.text((4,y+TH//2),s[:22],fill='black',font=ft)
    x=170
    for f in fs:
        try:
            t=Image.open(f'/mnt/files/suerte/img5/{s}/{f}').convert('RGB'); t.thumbnail((TW,TH)); im.paste(t,(x,y))
        except Exception: pass
        dr.text((x+2,y+TH+1),f[:2],fill='red',font=ft); x+=TW+4
    y+=TH+18
im.save(out,quality=72); print(out,im.size)
