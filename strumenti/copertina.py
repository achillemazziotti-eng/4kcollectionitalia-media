"""Prepara la copertina di un titolo per la pagina link in bio.
Uso: python3 strumenti/copertina.py <immagine o URL> "<titolo esatto>" [--bianco | --pieno]
Senza opzioni: toglie lo sfondo bianco se la foto è verticale, lo lascia (bianco) se è orizzontale.
--pieno: per foto senza sfondo bianco, riempie il riquadro. Stampa i campi da incollare in index.html."""
import sys,re,io,json,unicodedata,subprocess,pathlib
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np
src,titolo=sys.argv[1:3]; op=sys.argv[3:]
dati=subprocess.run(['curl','-sfL','-m','60',src],capture_output=True,check=True).stdout if src.startswith('http') else open(src,'rb').read()
im=Image.open(io.BytesIO(dati)).convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im); im=bg.convert('RGB'); im.thumbnail((1400,1400))
pieno='--pieno' in op
if not pieno:
    im=im.crop(ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>14 else 0).getbbox())
bianco=not pieno and ('--bianco' in op or im.width/im.height>1.15)
if not pieno and not bianco:
    w,h=im.size; g=Image.new('RGB',(w+2,h+2),'white'); g.paste(im,(1,1)); ImageDraw.floodfill(g,(0,0),(255,0,255),thresh=30)
    a=np.array(g)[1:-1,1:-1]; m=~((a[...,0]==255)&(a[...,1]==0)&(a[...,2]==255))
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)); im.putalpha(al)
im.thumbnail((900,720))
k=re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFD',titolo).encode('ascii','ignore').decode().lower()).strip('-')
d=pathlib.Path(__file__).resolve().parent.parent/'cover'; im.save(d/(k+'.webp'),quality=80,method=6)
A=np.array(im.convert('RGBA')).reshape(-1,4).astype(float); A=A[A[:,3]>200][:,:3]
wt=(A.max(1)-A.min(1))*(A.mean(1)>35)+1; c=(A*wt[:,None]).sum(0)/wt.sum(); c=c*min(2.2,150/max(c.max(),1))
r=dict(titolo=titolo,img=k+'.webp',colore='#%02x%02x%02x'%tuple(int(min(255,v)) for v in c))
if pieno: r['pieno']=True
if bianco: r['bianco']=True
if im.width/im.height>1.15: r['largo']=True
print(json.dumps(r,ensure_ascii=False))
