"""6. Le livre : douze pages, trois cahiers, une couverture, puis l'effeuillage."""
import random
from lib import *
BG,PG,INK,RED,DR='#f2b632','#fffdf6','#22201c','#c8321f','#8f1f12'; T=20; W,H=88,132; Y0=94; BW,BH=180,270; Z=BW/W
L=['','T','H','É','O','','D','U','B','U','S','']; pc=lambda t:f'{100*t/T:.2f}%'
E1='animation-timing-function:cubic-bezier(.5,0,.2,1)'
css='rect,path{vector-effect:non-scaling-stroke}'; b=f'<rect width="1280" height="320" fill="{BG}"/>'
IN='animation-timing-function:cubic-bezier(.47,0,.745,.715)'; OUT='animation-timing-function:cubic-bezier(.39,.575,.565,1)'
def anim(n,steps):                 # steps : (temps, déclaration)
    global css; css+=f'@keyframes {n}{{'+''.join(f'{pc(t)}{{{d}'+('' if 'timing' in d else ';'+E1)+'}' for t,d in steps)+f'}}.{n}{{animation:{n} {T}s infinite}}'
def fade(n,on): anim(n,[(0,f'opacity:{on[0]}')]+[(t,f'opacity:{o}') for t,o in on[1:]]+[(T,f'opacity:{on[0]}')])
page=lambda x,s,num,w,h,fs,nf:(f'<rect x="{x}" y="0" width="{w}" height="{h}" fill="{PG}" stroke="{INK}" stroke-width="2.5"/>'
  +(f'<path d="{text(s,x+w/2,h*.65,fs,"alegreya",700,anchor="m")[0]}" fill="{INK}"/>' if s else '')
  +f'<path d="{text(str(num),x+w/2,h-h*.08,nf,"alegreya",400,anchor="m")[0]}" fill="{RED}"/>')
S0=550; TY=(320-BH)/2
# --- le nom, de part et d'autre du livre
for n_,x_,t_ in (('Théo',255,7.35),('Dubus',1040,6.65)):
    fade('n'+n_,[0,(t_,0),(t_+.6,1),(16.4,1),(16.8,0)]); b+=f'<path class="n{n_}" d="{text(n_,x_,196,120,"alegreya",700,anchor="m")[0]}" fill="{INK}"/>'
# --- le livre
css+=f'.sp{{transform:translate({S0}px,{TY}px)}}'
X_=lambda x,y=0:f'transform:translate({x}px,{TY+y}px)'
anim('sp',[(0,X_(S0)),(9.2,X_(S0)),(10,X_(640)),(14.6,X_(640)),(15.4,X_(730)),(T,X_(730))])
cov=lambda x,f:f'<rect x="{x}" y="-9" width="{BW+9}" height="{BH+18}" rx="3" fill="{f}" stroke="{INK}" stroke-width="2.5"/>'
R0,R1,Lz,Lo='transform:scaleX(1) skewY(0deg)','transform:scaleX(0) skewY(-5deg)','transform:scaleX(0) skewY(5deg)','transform:scaleX(1) skewY(0deg)'
def right(n,t,d=.27,back=18): anim(n,[(0,R0),(t,R0+';'+IN),(t+d,R1),(back,R1),(back+.01,R0),(T,R0)])
def left(n,t,d=.27,back=18): anim(n,[(0,Lz),(t+d,Lz+';'+OUT),(t+2*d,Lo),(back,Lo),(back+.01,Lz),(T,Lz)])
fade('bk',[0,(8.62,0),(8.63,1),(16.4,1),(16.8,0)])
# la couverture ouverte arrive par le bas, puis le livre se recentre en se fermant
CM=[(0,X_(640,345)),(5.4,X_(640,345)+';animation-timing-function:cubic-bezier(.15,.75,.25,1)'),(6.3,X_(640)),(7.9,X_(640)),(8.6,X_(S0)),(8.7,X_(S0)),(8.71,X_(640,345)),(T,X_(640,345))]
anim('cm',CM); anim('cn',CM)
anim('c1l',[(0,R0),(7.9,R0+';'+IN),(8.25,'transform:scaleX(0) skewY(5deg)'),(18,'transform:scaleX(0) skewY(5deg)'),(18.01,R0),(T,R0)])
b+=f'<g class="cm">{cov(0,DR)}<path d="M0 -9V{BH+9}" stroke="{INK}" stroke-width="5"/><g class="c1l">{cov(-BW-9,DR)}</g></g>'
bk=''; right('rc',14.6,.4); bk+=f'<g class="rc">{cov(0,DR)}</g>'
left('lc',9.3,.4); bk+=f'<g class="lc">{cov(-BW-9,DR)}</g>'
# --- l'effeuillage : 27 feuilles souples, plusieurs en l'air à la fois
import math
NF=27; F0,FD,LD=10.2,3.75,.6; KS=10; LIFT=24
u=lambda i:i/(NF-1); st=[F0+FD*(u(i)-.012*math.sin(2*math.pi*u(i))) for i in range(NF)]     # régulier : chaque lettre a son temps
th=lambda k:math.pi*(lambda z:.45*z+.55*z*z*(3-2*z))(k/KS)
def pts(a):                                        # courbe du haut de la page : reliure, contrôle, bord libre
    x,y=BW*math.cos(a),-LIFT*math.sin(a); c=min(a+.75*math.sin(a),math.pi); return (0,0),(.56*BW*math.cos(c),-1.5*LIFT*.56*math.sin(c)),(x,y)
def leaf(a):
    _,(cx,cy),(x,y)=pts(a); return f'M0 0Q{cx:.0f} {cy:.0f} {x:.0f} {y:.0f}V{y+BH:.0f}Q{cx:.0f} {cy+BH:.0f} 0 {BH}z'
def at(a,s):
    _,c,p=pts(a); return tuple(2*(1-s)*s*c[k]+s*s*p[k] for k in (0,1))
def part(a,s0,s1,dy):                              # morceau de cette même courbe, décalé vers le bas : reste dans la page
    _,c,p=pts(a); mid=tuple(((1-s0)*s1+(1-s1)*s0)*c[k]+s0*s1*p[k] for k in (0,1)); u,v=at(a,s0),at(a,s1)
    return f'M{u[0]:.1f} {u[1]+dy:.1f}Q{mid[0]:.1f} {mid[1]+dy:.1f} {v[0]:.1f} {v[1]+dy:.1f}'
def lines(a,m): return ''.join(part(a,.15,(.87 if (r+m)%4!=3 else .55),48+24*r) for r in range(8))
qt=lambda t:f'{t/T:.4f}'
sm=lambda at,v,k,x='':f'<animate attributeName="{at}" dur="{T}s" repeatCount="indefinite" values="{v}" keyTimes="{k}" {x}/>'
tm=lambda i:st[i]+LD*next(k for k in range(KS+1) if th(k)>=math.pi/2)/KS
def lf(i,side):
    ks=[k for k in range(KS+1) if (th(k)<=math.pi/2+1e-6 if side=='r' else th(k)>=math.pi/2-1e-6)]
    v=[leaf(th(k)) for k in ks]; t=[qt(st[i]+LD*k/KS) for k in ks]
    V,K=";".join([v[0],*v,v[-1]]),";".join(["0",*t,"1"])
    vis=sm('opacity','1;0;0' if side=='r' else '0;1;1',f'0;{qt(tm(i))};1','calcMode="discrete"')
    if side=='r':
        ce=[at(th(k),.5) for k in ks]; sx=[max((at(th(k),.75)[0]-at(th(k),.25)[0])/(BW/2),.001) for k in ks]
        mv=";".join(f'{x:.1f} {y:.1f}' for x,y in [ce[0],*ce,ce[-1]]); ss=";".join(f'{z:.3f} 1' for z in [sx[0],*sx,sx[-1]])
        q=f'dur="{T}s" repeatCount="indefinite" keyTimes="{K}"'
        inner=f'<g><animateTransform attributeName="transform" type="translate" {q} values="{mv}"/><g><animateTransform attributeName="transform" type="scale" {q} values="{ss}"/><use href="#g{i//3}"/></g></g>'
    else:
        inner=''
    return f'<g>{vis}<path d="{v[0]}" fill="{(PG,"#f4ecd9")[i%2]}" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round">{sm("d",V,K)}</path>{inner}</g>'
defs=''.join(f'<path id="g{k}" d="{text(c,0,176,165,"alegreya",700,anchor="m")[0]}" fill="{INK}"/>' for k,c in enumerate('THÉODUBUS'))
b+=f'<defs>{defs}</defs>'
for k in (3,2,1):                                  # la tranche passe d'un côté à l'autre
    bk+=f'<path d="M0 {2*k}H{BW+2*k}V{BH+k}H0z" fill="{PG}" stroke="{INK}" stroke-width="1.4">{sm("opacity","1;0;0",f"0;{qt(F0+FD*(4-k)/3.2+.2)};1",'calcMode="discrete"')}</path><path d="M0 {2*k}H{-BW-2*k}V{BH+k}H0z" fill="{PG}" stroke="{INK}" stroke-width="1.4">{sm("opacity","0;1;1",f"0;{qt(F0+FD*k/3.2+.3)};1",'calcMode="discrete"')}</path>'
bk+=''.join(lf(i,'r') for i in range(NF-1,-1,-1))+''.join(lf(i,'l') for i in range(NF))
right('fc',9.3,.4); tt=text('Théo',(BW+9)/2+4,116,50,'alegreya',700,anchor='m')[0]+text('Dubus',(BW+9)/2+4,166,50,'alegreya',700,anchor='m')[0]
front=cov(0,RED)+f'<path d="M14 -9V{BH+9}" stroke="{DR}" stroke-width="4"/><path d="{tt}" fill="{PG}"/><path d="M46 192h104" stroke="{PG}" stroke-width="3"/>'
bk+=f'<g class="fc">{front}</g>'; left('ec',14.6,.4); bk+=f'<g class="ec">{cov(-BW-9,RED)}<path d="M-14 -9V{BH+9}" stroke="{DR}" stroke-width="4"/></g>'
b+=f'<g class="bk"><g class="sp">{bk}</g></g>'
# --- les pages forment trois cahiers, qui se posent l'un après l'autre dans la couverture
fade('cs',[1,(8.62,1),(8.63,0),(16.35,0),(16.36,1)])
anim('cw',[(0,'transform:none'),(7.9,'transform:none'),(8.6,f'transform:translateX({S0-640}px)'),(8.7,f'transform:translateX({S0-640}px)'),(8.71,'transform:none'),(T,'transform:none')])
c=''; GX=[330,640,950]; K6=1.06; ZH=BW/(W*K6); LAND=[7.0,6.65,6.3]
for g in (2,1,0):
    hx,hy=GX[g]-46-9,Y0-4-9; t0=LAND[g]; ex,ey=640+2*g,TY+1.5*g; pos=lambda x,y,s:f'transform:translate({x:.1f}px,{y:.1f}px) scale({s:.4f})'
    anim(f'h{g}',[(0,pos(hx,hy,1)),(t0,pos(hx,hy,1)+';'+IN),(t0+.36,pos((hx+ex)/2+(18 if g==1 else 0),min(hy,ey)-18,1.42)+';'+OUT),(t0+.74,pos(ex,ey,ZH)),(8.7,pos(ex,ey,ZH)),(8.71,pos(hx,hy,1)),(T,pos(hx,hy,1))])
    q=''
    for k in (3,2,1,0):
        p=4*g+k+1; rx=46+(p-1)*100; row=pos(rx-hx,Y0-hy,1); cah=pos(6*k,6*k,K6); ser=pos(.5*k,.4*k,K6); bs=pos(596-hx,Y0-hy,1)
        d_=.08*k+.05*g
        anim(f'c{p}',[(0,row),(3.2+d_,row),(4.6+d_,cah),(t0+.1,cah),(t0+.7,ser),(8.7,ser),(8.71,bs),(16.5+.02*p,bs),(17.6+.02*p,row),(T,row)])
        q+=f'<g class="c{p}">{page(0,L[p-1],p,W,H,80,24)}'+(f'<path class="st" d="M5 26v18M5 57v18M5 88v18" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>' if k==0 else '')+'</g>'
    c+=f'<g class="h{g}">{q}</g>'
fade('st',[0,(4.9,0),(5.3,1),(8.6,1),(8.7,0)])
b+=f'<g class="cs"><g class="cw">{c}</g></g>'
# --- la couverture se rabat par-dessus
fade('cf',[0,(8.24,0),(8.25,1),(8.63,1),(8.64,0)])
anim('c1r',[(0,'transform:scaleX(0) skewY(-5deg)'),(8.25,'transform:scaleX(0) skewY(-5deg);'+OUT),(8.6,R0),(T,R0)])
b+=f'<g class="cf"><g class="cn"><g class="c1r">{front}</g></g></g>'
ecrire('06-livre',svg(b,css))
