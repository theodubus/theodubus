"""9. La soupe de lettres : chaque pâte fait un nombre entier de tours, le nom se reforme donc seul."""
import math,random
from lib import *
random.seed(5); INK,POT,RIM,SOUP,PA,PS='#1f1d26','#3a3844','#57546480'[:7],'#e2572b','#ffeec6','#8c2f14'; T=18; A0,A1=5.6,12.2; ST=38
css=''; pc=lambda t:f'{100*t/T:.2f}%'; ez=lambda u:u*u*u*(u*(6*u-15)+10)
def swirl(n,r,ph,B,turns,spin,A=480):
    global css; k=''
    P=lambda a:(640+A*r*math.cos(a),160+B*r*math.sin(a)); x,y=P(ph); home=f'transform:translate({x:.1f}px,{y:.1f}px)'
    k=f'0%,{pc(A0)}{{{home} rotate(0deg)}}'
    for i in range(1,ST):
        e=ez(i/ST); x,y=P(ph+2*math.pi*turns*e); k+=f'{pc(A0+(A1-A0)*i/ST)}{{transform:translate({x:.0f}px,{y:.0f}px) rotate({360*spin*e:.0f}deg)}}'
    k+=f'{pc(A1)},100%{{{home} rotate({360*spin}deg)}}'
    css+=f'@keyframes {n}{{{k}}}.{n}{{animation:{n} {T}s linear infinite}}'
def pasta(ch,size,sw):
    d,w=text(ch,0,size*.35,size,'fredoka',700,anchor='m'); return f'<path d="{d}" fill="{PA}" stroke="{PS}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke"/>'
soup=''; m=0
# légumes et lettres en trop
def far(): 
    a=random.uniform(0,2*math.pi); r=random.uniform(.55,1.02); return r,a
pl=[]
for _ in range(6000):
    if len(pl)>=32: break
    r,a=far(); x,y=480*r*math.cos(a),104*r*math.sin(a)
    if abs(y)<72 and abs(x)<440 or x>330 and abs(y)<74: continue
    if any((x-u)**2+(y-v)**2*1.5<42**2 for u,v,_,_ in pl): continue
    pl.append((x,y,r,a))
al=list('PATESCRMLIK'); 
for i,(x,y,r,a) in enumerate(pl):
    n=f'v{i}'; swirl(n,r,a,104,2,random.choice((-1,1)))
    if i<len(al): g=pasta(al[i],42,5)
    elif i%3==0: g=f'<circle r="11" fill="#86b94a" stroke="{INK}" stroke-width="2.5"/><path d="M-5-4a7 7 0 0 1 5-3" fill="none" stroke="#d4eaa4" stroke-width="2.5" stroke-linecap="round"/>'
    elif i%3==1: g=f'<circle r="15" fill="#ffab3d" stroke="{INK}" stroke-width="2.5"/><path d="M0-8v16M-8 0H8" stroke="#e07a14" stroke-width="2.5" stroke-linecap="round"/>'
    else: g=f'<path d="M0 13C-13 5-11-9 0-14 11-9 13 5 0 13z" fill="#3f7d3a" stroke="{INK}" stroke-width="2.5"/><path d="M0 9V-9" stroke="#a6d36a" stroke-width="2"/>'
    soup+=f'<g class="{n}"><g class="fl" style="animation-delay:-{random.uniform(0,4):.1f}s">{g}</g></g>'
S=138; nm='Théo Dubus'; tot=text(nm,0,0,S,'fredoka',700)[1]; x=640-tot/2; cap=S*.35
for i,ch in enumerate(nm):
    w=text(ch,0,0,S,'fredoka',700)[1] if ch!=' ' else tot-sum(text(c,0,0,S,'fredoka',700)[1] for c in nm if c!=' ')
    if ch!=' ':
        dx=x+w/2-640; r=abs(dx)/480; n=f'n{i}'
        swirl(n,r,0 if dx>=0 else math.pi,80,2 if r>.42 else 3,1 if i%2 else -1)
        soup+=f'<g class="{n}"><g class="fl" style="animation-delay:-{i*.5:.1f}s">{pasta(ch,S,11)}</g></g>'
    x+=w
css+='.fl{animation:fl 2.2s ease-in-out infinite alternate}@keyframes fl{from{transform:rotate(-2.5deg)}to{transform:rotate(2.5deg) translateY(2px)}}.ri{animation:ri 9s linear infinite}@keyframes ri{to{stroke-dashoffset:-600}}'
# la cuillère
RX,RY=452,2                                         # au repos, posée à droite, le bout dans la soupe
def sp(u):
    e=ez(u); a=2*math.pi*2*e; w=math.sin(math.pi*min(1,max(0,u)))**.6; return 640+(RX-(RX-300)*w)*math.cos(a),160+(RY+54*w)*math.sin(a)
k=f'0%,{pc(A0-.3)}{{transform:translate({sp(0)[0]:.0f}px,{sp(0)[1]:.0f}px)}}'
for i in range(1,48): k+=f'{pc(A0-.3+(A1-A0+.3)*i/48)}{{transform:translate({sp(i/48)[0]:.0f}px,{sp(i/48)[1]:.0f}px)}}'
k+=f'{pc(A1)},100%{{transform:translate({sp(1)[0]:.0f}px,{sp(1)[1]:.0f}px)}}'; css+=f'@keyframes sp{{{k}}}.sp{{animation:sp {T}s linear infinite}}'
# sous la surface : le cuilleron, teinté par la soupe ; au-dessus : le manche, qui sort d'un rond dans l'eau
under=f'<g class="sp"><ellipse rx="52" ry="33" transform="rotate(-38)" fill="#b8431f"/><ellipse rx="38" ry="21" transform="rotate(-38)" fill="#a63817"/><path d="M20 -17L58 -50" stroke="#b8431f" stroke-width="21" stroke-linecap="round"/></g>'
over=f'<g class="sp"><path d="M54 -46L330 -292" stroke="{INK}" stroke-width="27"/><path d="M53 -45L330 -292" stroke="#c98b4b" stroke-width="20"/><ellipse cx="54" cy="-45" rx="25" ry="11" fill="{SOUP}"/><path d="M30 -43a25 11 0 0 0 49 0" fill="none" stroke="#ffb48a" stroke-width="4" stroke-linecap="round"/><path class="rp" d="M14 -42a41 18 0 0 0 81 0" fill="none" stroke="#f58a55" stroke-width="3.5" stroke-linecap="round"/></g>'
css+='.rp{animation:rp 1.5s ease-in-out infinite alternate}@keyframes rp{from{opacity:.9}to{opacity:.25}}'
cloth=''.join(f'<path d="M{x} 0v320" />' for x in range(20,1290,80))+''.join(f'<path d="M0 {y}h1280"/>' for y in range(20,330,80))
b=f'<rect width="1280" height="320" fill="#f4efe4"/><g stroke="#3f8f93" stroke-width="40" opacity=".34">{cloth}</g>'
b+=f'<g fill="{POT}" stroke="{INK}" stroke-width="4"><path d="M160 106H52a30 30 0 0 0-30 30v48a30 30 0 0 0 30 30h108M1120 106h108a30 30 0 0 1 30 30v48a30 30 0 0 1-30 30h-108" fill="none" stroke-width="30"/><path d="M160 106H52a30 30 0 0 0-30 30v48a30 30 0 0 0 30 30h108M1120 106h108a30 30 0 0 1 30 30v48a30 30 0 0 1-30 30h-108" fill="none" stroke="{POT}" stroke-width="22"/><ellipse cx="640" cy="160" rx="574" ry="153"/></g><ellipse cx="640" cy="160" rx="556" ry="140" fill="#24222b"/><ellipse cx="640" cy="163" rx="548" ry="132" fill="{SOUP}"/>'
b+=f'<clipPath id="s"><ellipse cx="640" cy="163" rx="548" ry="132"/></clipPath><g clip-path="url(#s)"><g fill="none" stroke="#f58a55" stroke-width="5" stroke-linecap="round" opacity=".75">'+''.join(f'<ellipse class="ri" cx="640" cy="163" rx="{rx}" ry="{ry}" stroke-dasharray="{da}"/>' for rx,ry,da in ((520,118,'160 440'),(400,84,'90 210'),(250,50,'120 180')))+f'</g>{under}{soup}</g>{over}'
ecrire('09-soupe',svg(b,css))
