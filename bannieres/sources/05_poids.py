"""5. Les poids du réseau : 256 cartes de 64 poids, choisies par 05_choisir_cartes.py."""
import numpy as np,io,base64
from PIL import Image
from lib import *
Z=np.load(DONNEES+'cartes.npz'); top=[(i,s,p) for i,(_,s,p) in enumerate(Z['cartes'])]; POIDS=Z['poids'].astype(float)
rng=np.random.default_rng(5)
A=np.array([(0,'#7fd0c4'),(.28,'#2b6f73'),(.5,'#26323a'),(.72,'#b8401f'),(1,'#ffcf9a')],dtype=object)
xs=np.array([a[0] for a in A],float); cs=np.array([[int(a[1][i:i+2],16) for i in (1,3,5)] for a in A],float)
def tile(t):
    n,s,p=t; m=POIDS[n].copy()
    if p==0: m[0]=m[7]=m[1:7].mean()
    m-=np.median(m); m/=np.percentile(abs(m),94)+1e-6; m=np.clip(m,-1,1)*.5+.5
    return np.stack([np.interp(m,xs,cs[:,k]) for k in range(3)],-1)
F=[]
perm=rng.permutation(len(top)); bgc=np.array([0x14,0x1b,0x1f])
for f in range(4):
    im=np.zeros((40,160,3))+bgc
    for i in range(64): r,c=divmod(i,16); im[r*10+1:r*10+9,c*10+1:c*10+9]=tile(top[perm[(f*64+i)%len(top)]])
    o=io.BytesIO(); Image.fromarray(im.astype('uint8')).quantize(64,dither=Image.Dither.NONE).save(o,'PNG',optimize=True); F.append(base64.b64encode(o.getvalue()).decode())
print('cartes',len(top))
BG,CR='#141b1f','#fbeedd'; T=16; S=16
g=''.join(f'<image id="f{i}" width="1280" height="320" preserveAspectRatio="none" style="image-rendering:pixelated" href="data:image/png;base64,{d}"/>' for i,d in enumerate(F))
cl=''.join(f'<clipPath id="c{i}"><path d="M{i*80} 0h80v320h-80z"/></clipPath>' for i in range(S))
body=f'<defs>{g}{cl}</defs><rect width="1280" height="320" fill="{BG}"/>'
for i in range(S):
    body+=f'<g clip-path="url(#c{i})"><use href="#f0"/>'+''.join(f'<use href="#f{k}" class="w{k}" style="animation-delay:{i*.09:.2f}s"/>' for k in (1,2,3))+'</g>'
css=f'.w1,.w2,.w3{{opacity:0;animation-duration:{T}s;animation-iteration-count:infinite;animation-timing-function:linear;animation-fill-mode:both}}'
for k in (1,2,3):
    a=25*k; css+=f'.w{k}{{animation-name:w{k}}}@keyframes w{k}{{0%,{a-3}%{{opacity:0}}{a}%,{min(a+22,97)}%{{opacity:1}}{min(a+25,100)}%{",100%" if a+25<100 else ""}{{opacity:0}}}}'
nm,w=text('Théo Dubus',52,168,104,'zilla-slab',700); s,_=text(tr('IA · data science','AI · data science'),56,216,35,'zilla-slab',500)
body+=f'<path d="M0 80H640V240H0z" fill="{BG}"/><path d="{nm}{s}" fill="{CR}"/>'; print('nom',w)
ecrire('05-poids',svg(body,css))
