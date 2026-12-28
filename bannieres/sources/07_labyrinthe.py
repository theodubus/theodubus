"""7. Le labyrinthe : construit autour du nom, puis résolu par un Q-learning tabulaire entraîné ici."""
import random,numpy as np
from fontTools.pens.recordingPen import RecordingPen
from lib import *
import lib
random.seed(12); rng=np.random.default_rng(1)
C=20; GW,GH=64,16
# lettres : échantillonne Silkscreen à un pixel par case
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
import glob,io
ft=TTFont(glob.glob(lib.D+'silkscreen/files/silkscreen-latin-400-normal.woff2')[0]); ft.flavor=None; bio=io.BytesIO(); ft.save(bio); bio.seek(0)
F=ImageFont.truetype(bio,8*8); im=Image.new('L',(GW*8,GH*8),0); d=ImageDraw.Draw(im); w=d.textlength('THÉO DUBUS',font=F)
ox=round((GW*8-w)/2/8)*8; d.text((ox,11*8),'THÉO DUBUS',font=F,fill=255,anchor='ls')
a=np.array(im)[4::8,4::8]>127; print('cases de lettres',a.sum(),'lignes',np.where(a.any(1))[0])
free={(x,y) for y in range(GH) for x in range(GW) if not a[y,x]}
D4=[(1,0),(0,1),(-1,0),(0,-1)]
# composante accessible depuis le bord
comp={(0,8)}; st=[(0,8)]
while st:
    x,y=st.pop()
    for dx,dy in D4:
        n=(x+dx,y+dy)
        if n in free and n not in comp: comp.add(n); st.append(n)
S,K,G=(0,7),(33,1),(63,9)
open_=set(); vis={S}; st=[S]
while st:                                   # labyrinthe par parcours en profondeur
    c=st[-1]; o=[(c[0]+dx,c[1]+dy) for dx,dy in D4 if (c[0]+dx,c[1]+dy) in comp and (c[0]+dx,c[1]+dy) not in vis]
    if not o: st.pop(); continue
    n=random.choice(o); open_.add(frozenset((c,n))); vis.add(n); st.append(n)
for c in comp:                              # quelques boucles : plusieurs chemins possibles
    for dx,dy in D4[:2]:
        n=(c[0]+dx,c[1]+dy)
        if n in comp and random.random()<.16: open_.add(frozenset((c,n)))
ok=lambda c,n:n in comp and frozenset((c,n)) in open_
# Q-learning tabulaire : -1 par pas, +100 pour la clé puis le coffre
ids={c:i for i,c in enumerate(sorted(comp))}; inv=sorted(comp)
NX=np.array([[ids[(c[0]+dx,c[1]+dy)] if ok(c,(c[0]+dx,c[1]+dy)) else i for dx,dy in D4] for i,c in enumerate(inv)]).tolist()
Q=[[[0.0]*4 for _ in inv] for _ in (0,1)]; s0,k0,g0=ids[S],ids[K],ids[G]; first=None; lens=[]
for ep in range(700):
    s,h=s0,0; tr=[s]; eps=max(.02,.25*(1-ep/500))
    for t in range(12000):
        q=Q[h][s]
        a_=random.randrange(4) if random.random()<eps else max(range(4),key=lambda i:(q[i],random.random()))
        n=NX[s][a_]; r=-1-(9 if n==s else 0); h2=h; done=False
        if h==0 and n==k0: h2=1; r+=100
        if h==1 and n==g0: r+=100; done=True
        q[a_]+=.7*(r+(0 if done else .999*max(Q[h2][n]))-q[a_]); s,h=n,h2; tr.append(s)
        if done: break
    lens.append(len(tr))
    if ep==0: first=tr
def greedy():
    s,h=s0,0; tr=[s]
    while len(tr)<3000:
        q=Q[h][s]; n=NX[s][q.index(max(q))]; h=1 if h or n==k0 else 0; s=n; tr.append(s)
        if h and s==g0: return tr
    return None
best=greedy(); print('états',len(inv),'épisode 1 :',lens[0],'pas ; fin :',len(best) if best else None,'pas ; sauts',lens[::100])
P=lambda i:(inv[i][0]*C+C/2,inv[i][1]*C+C/2)
def path(tr):
    pts=[P(i) for i in tr]; out=[pts[0]]
    for i in range(1,len(pts)-1):
        if pts[i]==out[-1]: continue
        u=(pts[i][0]-out[-1][0],pts[i][1]-out[-1][1]); v=(pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1])
        if v==(0,0) or (u[0]*v[1]==u[1]*v[0] and u[0]*v[0]+u[1]*v[1]>0): 
            if v!=(0,0): continue
            continue
        out.append(pts[i])
    out.append(pts[-1]); return 'M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in out)
walls=[]
for c in comp:
    x,y=c
    for dx,dy,seg in ((1,0,(x+1,y,x+1,y+1)),(0,1,(x,y+1,x+1,y+1))):
        n=(x+dx,y+dy)
        if n in comp and not ok(c,n): walls.append(seg)
WL=''.join(f'M{a*C} {b*C}L{c*C} {d*C}' for a,b,c,d in walls)
INK,BL,RD,YE='#16181d','#1f4bff','#c1121f','#f2b500'; T=16
let=''.join(f'M{x*C} {y*C}h{C}v{C}h-{C}z' for y in range(GH) for x in range(GW) if a[y,x])
vc={}
for i in first: vc[i]=vc.get(i,0)+1
hm=''; L4=[[],[],[],[]]
for i,n in vc.items(): L4[min(3,int(np.log2(n)//2))].append(i)
for k,l in enumerate(L4): hm+=f'<path fill="{BL}" opacity="{[.07,.13,.2,.28][k]}" d="'+''.join(f'M{inv[i][0]*C} {inv[i][1]*C}h{C}v{C}h-{C}z' for i in l)+'"/>'
bp=path(best); kx,ky=P(k0); gx,gy=P(g0); f0,f1=.12,.72
kt=best.index(k0)/(len(best)-1); tk=f0+(f1-f0)*kt
b=f'<rect width="1280" height="320" fill="#fff"/><g>{hm}<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="1;1;.35;.35;1" keyTimes="0;.1;.2;.94;1"/></g><path d="{WL}" stroke="{INK}" stroke-width="2.4" stroke-linecap="square" opacity=".55"/><path d="{let}" fill="{INK}"/>'
an=lambda at,v,k:f'<animate attributeName="{at}" dur="{T}s" repeatCount="indefinite" values="{v}" keyTimes="{k}"/>'
b+=f'<path d="{bp}" pathLength="1" fill="none" stroke="{BL}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="1 1.1">{an("stroke-dashoffset","1.01;1.01;0;0",f"0;{f0};{f1};1")}{an("opacity","0;0;1;1;0;0",f"0;{f0};{f0+.005};.93;.97;1")}</path>'
b+=f'<g><circle cx="{kx}" cy="{ky}" r="9" fill="{YE}" stroke="{INK}" stroke-width="3"/>{an("opacity",f"1;1;0;0;1",f"0;{tk:.4f};{tk+.005:.4f};.97;1")}</g><rect x="{gx-10}" y="{gy-10}" width="20" height="20" fill="{RD}" stroke="{INK}" stroke-width="3"/>'
b+=f'<rect x="-9" y="-9" width="18" height="18" fill="{BL}" stroke="#fff" stroke-width="2.5"><animateMotion dur="{T}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;0;1;1;0;0" keyTimes="0;{f0};{f1};.969;.97;1" path="{bp}"/></rect>'
ecrire('07-labyrinthe',svg(b))
