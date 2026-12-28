"""12. L'image cachée : le nom est écrit dans le bit de poids faible du bleu, puis relu depuis le PNG."""
import numpy as np,io,base64,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
from lib import *
import lib
W,H=320,80; rng=np.random.default_rng(7); Z=4
def ridge(base,amp,rough,seed):
    r=np.random.default_rng(seed); x=np.linspace(0,1,W*Z); y=np.zeros(W*Z)
    for o in range(1,8): y+=np.sin(2*np.pi*(x*o*rough+r.random()))*amp/o**1.15
    return base+y
yy=np.arange(H*Z)[:,None]/(H*Z); xx=np.arange(W*Z)[None,:]/(W*Z)
def lerp(t,c): 
    t=np.clip(t,0,1); xs=np.linspace(0,1,len(c)); return np.stack([np.interp(t,xs,[k[i] for k in c]) for i in range(3)],-1)
im=lerp(np.repeat(yy/.72,W*Z,1),[(46,58,110),(122,88,148),(226,120,120),(252,180,120),(255,222,160)])
d=np.hypot((xx-.73)*4,(yy-.5)); im+= (np.exp(-(d/.34)**2)*70)[...,None]*np.array([1,.8,.45]); im[d<.085]=(255,244,214)
for base,amp,ro,c,s in ((.56,.05,1.6,(150,104,150),1),(.66,.055,2.1,(104,78,130),2),(.77,.05,2.6,(62,56,104),3),(.9,.045,3.3,(30,32,68),4)):
    m=yy>ridge(base,amp,ro,s)[None,:]; im[m]=np.array(c)+0*im[m]
im=np.array(Image.fromarray(np.clip(im,0,255).astype('uint8')).resize((W,H),Image.LANCZOS),float)+rng.normal(0,1.1,(H,W,3)); im=np.clip(im,2,253).astype('uint8')
ft=TTFont(glob.glob(lib.D+'archivo-black/files/archivo-black-latin-400-normal.woff2')[0]); ft.flavor=None; bio=io.BytesIO(); ft.save(bio); bio.seek(0); F=ImageFont.truetype(bio,46)
t=Image.new('L',(W,H),0); ImageDraw.Draw(t).text((W/2,57),'Théo Dubus',font=F,fill=255,anchor='ms'); mk=np.array(t)>127; halo=np.array(t.filter(ImageFilter.MaxFilter(7)))>127
bl=im[...,2]; bl[:]=np.where(mk,bl|1,np.where(halo,bl&254,bl))                 # le nom entre dans le bit de poids faible du bleu
def png(a,**k): o=io.BytesIO(); Image.fromarray(a).save(o,'PNG',optimize=True,**k); return o.getvalue()
A=png(im); pass
back=np.array(Image.open(io.BytesIO(A)).convert('RGB'))[...,2]&1                    # extraction depuis le PNG relu
assert (back[mk]==1).all() and (back[halo&~mk]==0).all(); print('extrait du PNG :',back.mean().round(3),'octets',len(A))
pal=np.array([[18,22,46],[255,205,130]],'uint8'); B=png(pal[back]); e=lambda z:base64.b64encode(z).decode(); T=15
import math
T=20; RL=122; k=''
for i in range(0,61):
    u=i/60; x=640-530*math.cos(2*math.pi*u); y=158+18*math.sin(2*math.pi*u*3)+(14 if u<.5 else -14)*math.sin(2*math.pi*u)*0
    k+=f'{100*u:.2f}%{{transform:translate({x:.0f}px,{y:.0f}px)}}'
css=f'.w{{animation:w {T}s linear infinite}}@keyframes w{{{k}}}'
r=RL*math.sqrt(.5)
b=f'<image width="1280" height="320" preserveAspectRatio="none" href="data:image/png;base64,{e(A)}"/><clipPath id="c"><circle class="w" r="{RL}"/></clipPath><g clip-path="url(#c)"><image width="1280" height="320" preserveAspectRatio="none" style="image-rendering:pixelated" href="data:image/png;base64,{e(B)}"/></g>'
b+=f'<g class="w" fill="none" stroke-linecap="round"><path d="M{r+8:.0f} {r+8:.0f}l74 74" stroke="#1a1730" stroke-width="30"/><path d="M{r+14:.0f} {r+14:.0f}l68 68" stroke="#8c4a2f" stroke-width="20"/><circle r="{RL+4}" stroke="#1a1730" stroke-width="17"/><circle r="{RL+4}" stroke="#e9c46a" stroke-width="9"/><path d="M{-RL*.78:.0f} {-RL*.3:.0f}A{RL*.84:.0f} {RL*.84:.0f} 0 0 1 {-RL*.25:.0f} {-RL*.8:.0f}" stroke="#fff" stroke-opacity=".75" stroke-width="8"/></g>'
ecrire('12-loupe',svg(b,css))
