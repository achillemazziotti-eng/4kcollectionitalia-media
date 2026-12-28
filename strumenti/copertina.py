"""Prepara la foto di un titolo per la pagina link in bio.
Uso: python3 strumenti/copertina.py <immagine o URL> "<titolo esatto>" [--pieno] [--campo '#rrggbb'] [--soglia N]
Toglie lo sfondo bianco, crea cover/<titolo>.webp e cover/dorso-<titolo>.webp e stampa i campi da
incollare in TITOLI. Guardare sempre il risultato prima di pubblicare.
--pieno   foto senza sfondo bianco: la usa intera
--campo   sceglie a mano il colore dello sfondo (utile se è uguale a quello dei film vicini)
--soglia  quanto deve essere chiaro lo sfondo per essere tolto (default 205; 150-170 se è grigio)
Richiede: pip install pillow numpy scipy"""
import sys,re,io,json,argparse,unicodedata,subprocess,pathlib,colorsys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
p=argparse.ArgumentParser(); p.add_argument('src'); p.add_argument('titolo'); p.add_argument('--pieno',action='store_true'); p.add_argument('--campo'); p.add_argument('--soglia',type=int,default=205); o=p.parse_args()
if o.campo and not re.fullmatch('#[0-9a-fA-F]{6}',o.campo): sys.exit('--campo deve essere tipo #2ba6de')
dati=subprocess.run(['curl','-sfL','-m','60',o.src],capture_output=True,check=True).stdout if o.src.startswith('http') else open(o.src,'rb').read()
im=Image.open(io.BytesIO(dati)).convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im); im=bg.convert('RGB'); im.thumbnail((1500,1500),Image.LANCZOS)
def lum(c):
    c=[(v/12.92 if v<=.03928 else ((v+.055)/1.055)**2.4) for v in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
if not o.pieno:
    a=np.array(im).astype(float); mn=a.min(2); sat=a.max(2)-mn; grigio=o.soglia<200
    lab,_=nd.label((mn>o.soglia)&(sat<(26 if grigio else 14))); e=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]); B=np.isin(lab,e[e>0])
    B=nd.binary_dilation(B)&(sat<60)&(mn>90)|B; al=np.ones(mn.shape); rgb=a.copy()
    if grigio: al=nd.gaussian_filter(np.where(nd.binary_dilation(B),0,1).astype(float),.8)
    else:
        al[B]=1-mn[B]/255; aa=np.maximum(al,.004)[...,None]; rgb=np.clip((a-255*(1-aa))/aa,0,255); rgb[~B]=a[~B]
    L,k=nd.label(al>.08)
    if k>1: ar=nd.sum(np.ones(al.shape),L,range(1,k+1)); al=np.where(np.isin(L,1+np.where(ar<al.size*.0016)[0]),0,al)
    ys,xs=np.where(nd.binary_opening(al>.35,iterations=2))
    if not len(xs): sys.exit('Non trovo il prodotto: riprova con --pieno o --soglia')
    im=Image.fromarray(np.dstack([rgb,al*255]).astype('uint8'),'RGBA').crop((max(0,xs.min()-4),max(0,ys.min()-4),xs.max()+5,ys.max()+5))
im.thumbnail((960,760),Image.LANCZOS)
f=re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFD',o.titolo).encode('ascii','ignore').decode().lower()).strip('-')+'.webp'
d=pathlib.Path(__file__).resolve().parent.parent/'cover'; im.save(d/f,quality=82,method=6)
# colore dominante
P=np.array(im.convert('RGBA')); A=P.reshape(-1,4).astype(float); A=A[A[:,3]>220][:,:3]/255
mx=A.max(1); S=mx-A.min(1); q=np.where(S==0,1,S); r,g,b=A.T
H=np.where(mx==r,((g-b)/q)%6,np.where(mx==g,(b-r)/q+2,(r-g)/q+4))/6; w=S*S*(mx>.2)
hi,_=np.histogram(H,36,(0,1),weights=w); hs=hi+np.roll(hi,1)+np.roll(hi,-1); c0=(int(hs.argmax())+.5)/36; dl=((H-c0+.5)%1)-.5; sel=np.abs(dl)<.05
h=(c0+(np.average(dl[sel],weights=w[sel]+1e-9) if sel.any() else 0))%1; viv=S.mean()>.09; s,l=(.84,.5) if viv else (.14,.62)
if o.campo: c=[v/255 for v in bytes.fromhex(o.campo[1:])]
else:
    while .17<lum(colorsys.hls_to_rgb(h,l,s))<.27: l+=-.01 if lum(colorsys.hls_to_rgb(h,l,s))<.21 else .01
    c=colorsys.hls_to_rgb(h,l,s)
# striscia per il dorso, presa dove la foto è piena e colorata
W,Hh=im.size; piena=P[...,3]>230; sw=max(8,int(Hh*(.2 if W/Hh<1.15 else .16))); G=P[...,:3].astype(float); sg=(G.max(2)-G.min(2))*piena
x=max(range(0,max(1,W-sw),max(1,W//40)),key=lambda x:piena[:,x:x+sw].mean()*3+sg[:,x:x+sw].mean()/90)
rg=np.where(piena[:,x:x+sw].mean(1)>.7)[0]; y0,y1=(int(rg.min()),int(rg.max())+1) if len(rg)>20 else (0,Hh); x1=x+sw
if y1-y0<Hh*.6: x1=int(x+max(8,(y1-y0)/4.6))
y0+=int((y1-y0)*.17); y1=min(y1,int(y0+(x1-x)*2.11)); st=Image.new('RGB',(x1-x,y1-y0),tuple(int(v*110) for v in c)); cr=im.convert('RGBA').crop((x,y0,x1,y1)); st.paste(cr,(0,0),cr); st.resize((92,194),Image.LANCZOS).save(d/('dorso-'+f),quality=68,method=6)
out=dict(titolo=o.titolo,img=f,campo='#%02x%02x%02x'%tuple(round(v*255) for v in c),rap=round(W/Hh,2))
if lum(c)<.2: out['chiaro']=True
if o.pieno: out['pieno']=True
print(json.dumps(out,ensure_ascii=False))
