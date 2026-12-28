"""1. L'arbre de recherche : trois recherches alpha-bêta sur des valeurs tirées au hasard."""
import random
from lib import *
BR=[4,3,3,2]; X=[600,784,940,1070,1166]; T=33; K=3; SEEDS=[26,3,34]
BG,CR,MID,LOW='#a8381f','#fff3e2','#efab8c','#c0573b'
class N: pass
def tree(seed):
    random.seed(seed)
    def build(d,base):
        n=N(); n.d=d; n.k=[]; n.vis=False
        if d==len(BR): n.v=base+random.randint(-40,40); return n
        n.k=[build(d+1,-(base+random.randint(-25,25))) for _ in range(BR[d])]; return n
    def ab(n,a,b):
        n.vis=True
        if not n.k: return n.v
        best=-10**9
        for c in n.k:
            v=-ab(c,-b,-a)
            if v>best: best=v; n.best=c
            a=max(a,v)
            if a>=b: break
        return best
    root=build(0,0); ab(root,-10**9,10**9); lv=[]
    def walk(n):
        if not n.k: lv.append(n)
        for c in n.k: walk(c)
    walk(root)
    for i,l in enumerate(lv): l.y=26+268*i/(len(lv)-1)
    def pos(n):
        for c in n.k: pos(c)
        if n.k: n.y=sum(c.y for c in n.k)/len(n.k)
        n.x=X[n.d]
    pos(root); pv=[root]
    while pv[-1].k: pv.append(pv[-1].best)
    def e(p,c):
        m=(p.x+c.x)/2; return f'M{p.x:.0f} {p.y:.1f}C{m:.0f} {p.y:.1f} {m:.0f} {c.y:.1f} {c.x:.0f} {c.y:.1f}'
    seen=[[] for _ in BR]; cut=[]
    def col(n):
        for c in n.k:
            (seen[n.d] if c.vis else cut).append(e(n,c))
            col(c)
    col(root); pvp=f'M{root.x} {root.y:.1f}'+''.join(e(a,b)[e(a,b).index('C'):] for a,b in zip(pv,pv[1:]))
    return seen,cut,pvp,pv[-1].y
css=''; pc=lambda t:f'{100*t/T:.2f}%'
b=f'<rect width="1280" height="320" fill="{BG}"/><g fill="none" stroke-linecap="round">'
TT=T/K
def kf(name,prop,off,on,j,s,d,extra='',ease='ease-out'):
    """off -> on entre s et s+d ; remis à off juste avant le tour de l'arbre j, quand il est invisible"""
    global css; t0=j*TT
    if j==0: f=f'0%,{pc(s)}{{{prop}:{off}}}{pc(s+d)},{pc(T-.5)}{{{prop}:{on}}}{pc(T-.49)},100%{{{prop}:{off}}}'
    else: f=f'0%,{pc(t0-.5)}{{{prop}:{on}}}{pc(t0-.49)},{pc(t0+s)}{{{prop}:{off}}}{pc(t0+s+d)},100%{{{prop}:{on}}}'
    css+=f'@keyframes {name}{{{f}}}.{name}{{{extra}animation:{name} {T}s {ease} -2.6s infinite}}'
DA='stroke-dasharray:1 1.1;'; H1,H2=1.5,2.5           # l'ancien arbre reste jusqu'à ce que le nouveau soit complet
for j,s in enumerate(SEEDS):
    seen,cut,pvp,ky=tree(s); t0=j*TT
    if j<K-1: f=(f'0%,{pc(t0-.02)}{{opacity:0}}' if j else '')+f'{pc(t0)},{pc(t0+TT+H1)}{{opacity:1}}{pc(t0+TT+H2)},100%{{opacity:0}}'
    else: f=f'0%,{pc(H1)}{{opacity:1}}{pc(H2)},{pc(t0-.02)}{{opacity:0}}{pc(t0)},100%{{opacity:1}}'
    css+=f'@keyframes G{j}{{{f}}}.G{j}{{{"opacity:0;" if j else ""}animation:G{j} {T}s linear -2.6s infinite}}'
    b+=f'<g class="G{j}">'
    kf(f'c{j}','opacity','0','1',j,1.7,.7)
    b+=f'<path class="c{j}" d="{"".join(cut)}" stroke="{LOW}" stroke-width="1.6"/>'
    for i,es in enumerate(seen):
        kf(f'e{j}{i}','stroke-dashoffset','1','0',j,.05+i*.4,.7,DA)
        b+=f'<g stroke="{MID}" stroke-width="{[3,2.4,1.9,1.5][i]}">'+''.join(f'<path class="e{j}{i}" pathLength="1" d="{p}"/>' for p in es)+'</g>'
    kf(f'p{j}','stroke-dashoffset','1','0',j,3.0,3.6,DA,'cubic-bezier(.5,0,.35,1)'); kf(f'k{j}','opacity','0','1',j,6.4,.4)
    kn,_=text('♞',1180,ky+19,56,'noto-sans-symbols-2',400,'symbols')
    b+=f'<path class="p{j}" pathLength="1" d="{pvp}" stroke="{CR}" stroke-width="6"/><path class="k{j}" d="{kn}" fill="{CR}"/></g>'
name,_=text('Théo Dubus',60,134,98,'zilla-slab',700); sub,_=text(tr('IA · data science','AI · data science'),64,212,36,'zilla-slab',500)
b+=f'<path d="M64 160H600" stroke="{CR}" stroke-width="6"/></g><path d="{name}{sub}" fill="{CR}"/>'
ecrire('01-arbre',svg(b,css))
