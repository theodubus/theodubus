"""10. Le nuage de points : dessine le k-means trouvé par 10_chercher_depart.py."""
import random,math
from lib import *
import lib,glob,io
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
BG,GR,INK='#f3f1ec','#9a98a0','#25232d'; T=22; R=3.9
import json,importlib
P,G=importlib.import_module('10_chercher_depart').points()
_,n,kind,seed,wr,CS,AS=json.load(open(DONNEES+'kmeans.json'))[0]; H=list(zip(CS,AS)); print('itérations',n,kind,seed,wr); assert len(AS[0])==len(P)
DT,T0=.52,8.2; tk=lambda i:T0+.5+i*DT; print('fini à',tk(n-1))
fin=sorted(range(9),key=lambda k:(H[-1][0][k][1]>180,H[-1][0][k][0])); COL=['#d1495b','#00798c','#edae49','#6a4c93','#3066be','#2e933c','#f26430','#b5179e','#7a8b2a']; col={k:COL[i] for i,k in enumerate(fin)}
r=random.Random(9); S=[(r.uniform(16,1264),r.uniform(14,306)) for _ in P]; V=[r.randrange(3) for _ in P]
css=''; pc=lambda t:f'{100*t/T:.2f}%'; OFF=4.4
def cell(C,k):
    poly=[(0,0),(1280,0),(1280,320),(0,320)]; x0,y0=C[k]
    for j in range(9):
        if j==k: continue
        x1,y1=C[j]; a,b,c=2*(x1-x0),2*(y1-y0),x1*x1+y1*y1-x0*x0-y0*y0; o=[]
        for i in range(len(poly)):
            p,q=poly[i],poly[(i+1)%len(poly)]; f=lambda z:a*z[0]+b*z[1]-c; u,v=f(p),f(q)
            if u<=0: o.append(p)
            if u*v<0: s=u/(u-v); o.append((p[0]+(q[0]-p[0])*s,p[1]+(q[1]-p[1])*s))
        poly=o
        if not poly: return ''
    return 'M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in poly)+'z'
b=f'<rect width="1280" height="320" fill="{BG}"/>'
for i,(C,A) in enumerate(H):
    last=i==n-1; a=tk(i); z=tk(i+1)
    f=f'0%,{pc(OFF)}{{opacity:1}}{pc(OFF+.5)},{pc(a)}{{opacity:0}}{pc(a+.14)},100%{{opacity:1}}' if last else f'0%,{pc(a)}{{opacity:0}}{pc(a+.14)},{pc(z)}{{opacity:1}}{pc(z+.14)},100%{{opacity:0}}'
    css+=f'@keyframes r{i}{{{f}}}.r{i}{{{"" if last else "opacity:0;"}animation:r{i} {T}s linear infinite}}'
    b+=f'<g class="r{i}" stroke="{INK}" stroke-opacity=".35" stroke-width="1.6">'+''.join(f'<path d="{cell(C,k)}" fill="{col[k]}" fill-opacity=".17"/>' for k in range(9))+'</g>'
for v in range(3):
    css+=f'.q{v}{{animation:q{v} {T}s linear infinite}}@keyframes q{v}{{0%,{pc(4.8)}{{transform:none;animation-timing-function:cubic-bezier(.5,0,.3,1)}}{pc(6.1)},{pc(6.2+.15*v)}{{transform:translate(var(--x),var(--y));animation-timing-function:cubic-bezier(.5,0,.2,1)}}{pc(7.7+.15*v)},100%{{transform:none}}}}'
grp={}
for j in range(len(P)): grp.setdefault(tuple(A[j] for _,A in H),[]).append(j)
print('groupes de couleur',len(grp))
for g,(seq,js) in enumerate(grp.items()):
    k=f'0%,{pc(OFF)}{{fill:{col[seq[-1]]}}}{pc(OFF+.5)},{pc(tk(0))}{{fill:{GR}}}'; prev=None
    for i,s in enumerate(seq):
        if s==prev: continue
        if prev is not None: k+=f'{pc(tk(i))}{{fill:{col[prev]}}}'
        k+=f'{pc(tk(i)+.14)}{{fill:{col[s]}}}'; prev=s
    css+=f'@keyframes g{g}{{{k}}}.g{g}{{fill:{col[seq[-1]]};animation:g{g} {T}s linear infinite}}'
    b+=f'<g class="g{g}">'+''.join(f'<circle class="q{V[j]}" cx="{P[j][0]:.0f}" cy="{P[j][1]:.0f}" r="{R}" style="--x:{S[j][0]-P[j][0]:.0f}px;--y:{S[j][1]-P[j][1]:.0f}px"/>' for j in js)+'</g>'
for k in range(9):
    f=lambda C:f'transform:translate({C[k][0]:.0f}px,{C[k][1]:.0f}px)'; E='animation-timing-function:cubic-bezier(.4,0,.2,1)'
    s=f'0%,{pc(OFF)}{{{f(H[-1][0])};opacity:1}}{pc(OFF+.4)}{{{f(H[-1][0])};opacity:0}}{pc(OFF+.5)},{pc(T0)}{{{f(H[0][0])};opacity:0}}{pc(T0+.3)}{{{f(H[0][0])};opacity:1}}'
    for i in range(1,n): s+=f'{pc(tk(i)-DT*.62)}{{{f(H[i-1][0])};opacity:1;{E}}}{pc(tk(i)-.02)}{{{f(H[i][0])};opacity:1}}'
    css+=f'@keyframes c{k}{{{s}100%{{{f(H[-1][0])};opacity:1}}}}.c{k}{{animation:c{k} {T}s linear infinite}}'
    b+=f'<g class="c{k}"><path d="M-12 0H12M0-12V12" stroke="{BG}" stroke-width="10" stroke-linecap="round"/><path d="M-12 0H12M0-12V12" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>'
ecrire('10-nuage',svg(b,css))
