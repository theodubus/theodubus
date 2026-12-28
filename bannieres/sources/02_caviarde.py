"""2. Le texte caviardé. Les barres ne cachent aucun texte : il n'est jamais écrit."""
import random
from lib import *
random.seed(4); PAPER,INK,RED='#fdfdfb','#141414','#c8281e'
F,FS='courier-prime',31; cw=text('m',0,0,FS,F,400)[1]; L,Rr=52,1228
bars=[];out=''
def row(y,parts,h=29):
    """parts : chaînes visibles, ou entiers = longueurs de mots supprimés"""
    global out
    vis=sum(text(p,0,0,FS,F,700)[1] for p in parts if isinstance(p,str)); G=17
    k=(Rr-L-vis-G*(len(parts)-1))/sum(p for p in parts if not isinstance(p,str)); x=L
    for p in parts:
        if isinstance(p,str):
            d,w=text(p,x,y+23,FS,F,700); out+=f'<path d="{d}" fill="{INK}"/>'
        else: w=p*k; bars.append((x,y,w,h))
        x+=w+G
row(28,[7,3,tr('ingénieur IA','AI engineer'),9,2,11,5,8,4])
name,w=text('Théo Dubus',0,0,104,F,700); nx=378
n1,w1=text('Théo',nx,150,104,F,700); n2,w2=text('Dubus',nx+w1+38,150,104,F,700); name=n1+n2; w=w1+38+w2
for y,xs in ((83,((52,160),(176,358))),(125,((52,248),(264,358)))): bars.extend((a,y,b-a,29) for a,b in xs)
e=nx+w+20
for y,xs in ((83,((e,e+92),(e+108,1228))),(125,((e,e+150),(e+166,1228)))): bars.extend((a,y,b-a,29) for a,b in xs)
row(181,[4,9,tr('le reste est confidentiel,','the rest is classified,'),6,12,3,7])
row(223,[7,5,11,tr('ou juste en dessous','or right below'),4,9,3,10,6])
row(265,[3,8,12,2,6,9,4,10,7])
bars.sort(key=lambda b:(round(b[1]),b[0]))
T=13
css=f'.b{{transform-box:fill-box;animation:s {T}s cubic-bezier(.3,0,.1,1) infinite both}}@keyframes s{{0%{{transform:scaleX(0);transform-origin:0 50%}}1.8%,74%{{transform:none;transform-origin:0 50%}}74.01%{{transform:none;transform-origin:100% 50%}}76%,100%{{transform:scaleX(0);transform-origin:100% 50%}}}}.t{{transform-box:fill-box;transform-origin:50% 50%;animation:t {T}s linear infinite}}@keyframes t{{0%,26%{{opacity:0;transform:scale(1.7)}}28%,73%{{opacity:1;transform:none}}75%,100%{{opacity:0;transform:none}}}}'
b=f'<rect width="1280" height="320" fill="{PAPER}"/>{out}<path d="{name}" fill="{INK}"/><g fill="{INK}">'
for i,(x,y,w_,h) in enumerate(bars): b+=f'<rect class="b" x="{x:.1f}" y="{y:.1f}" width="{w_:.1f}" height="{h}" style="animation-delay:{.1+i*.065:.2f}s"/>'
st,sw=text(tr('AUDIT : 0 OCCURRENCE','AUDIT: 0 MATCHES'),0,0,25,F,700)
b+=f'</g><g transform="translate(884 268) rotate(-5)"><g class="t"><rect x="-20" y="-32" width="{sw+40:.0f}" height="50" fill="{PAPER}" stroke="{RED}" stroke-width="4"/><path d="{st}" fill="{RED}"/></g></g>'
ecrire('02-caviarde',svg(b,css,tr('Théo Dubus, ingénieur IA : le reste est confidentiel, ou juste en dessous','Théo Dubus, AI engineer: the rest is classified, or right below')))
