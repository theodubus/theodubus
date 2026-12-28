"""8. La pluie : le trajet du robot est calculé pour attraper et ranger chaque item."""
import random,math
from lib import *
BG,FL,INK,WH,RD='#dcd6f2','#b9aee0','#241f3d','#ffffff','#e0452a'
N=16; DT=1.5; T=N*DT; G=278; FALL=10.5; CATCH=G-104; SUB=8
C=[(tr('faits','facts'),150,'#4fb8a4'),(tr('décisions','decisions'),477,'#ff8a5c'),('journal',803,'#7fb0ff'),('backlog',1130,'#f7c948')]
KIND={0:['mesure','test'],1:['choix','valide'],2:['commit','message'],3:['idee','bug']}
ez=lambda u:u*u*(3-2*u)
def crossings(a,b):                         # bacs croisés sur un trajet, et l'instant du lancer
    d=1 if b>a else -1; r=[]
    for k,(_,cx,_) in enumerate(C):
        p=cx-d*62
        if (p-a)*d>25 and (b-p)*d>=0:
            u=next(i/400 for i in range(401) if (a+(b-a)*ez(i/400)-p)*d>=0); r.append((k,u))
    return r
def plan(seed):
    R=random.Random(seed); xs=[R.uniform(90,1190)]
    while len(xs)<N:
        o=[x for x in (R.uniform(90,1190) for _ in range(30)) if 210<=abs(x-xs[-1])<=640]; xs.append(o[0])
    for i in range(N):
        if not 210<=abs(xs[i]-xs[(i+1)%N])<=660: return None
    legs=[crossings(xs[i],xs[(i+1)%N]) for i in range(N)]; out=[]; cnt=[0]*4; order=list(range(N))
    for i in order:
        o=[(k,i+u) for k,u in legs[i]]+[(k,i+1+u) for k,u in legs[(i+1)%N]]
        o=[(k,t) for k,t in o if cnt[k]<5 and t-i>.12]
        if not o: return None
        k,t=min(o,key=lambda z:(cnt[z[0]],z[1])); cnt[k]+=1; out.append((k,t))
    return (xs,out) if min(cnt)>=3 else None
s=0
while True:
    s+=1; pl=plan(s)
    if pl: break
    if s>400000: raise SystemExit('aucun plan')
xs,out=pl; print('plan',s,[round(x) for x in xs]); 
rx=lambda t:(lambda i,u:xs[i%N]+(xs[(i+1)%N]-xs[i%N])*ez(u))(int(math.floor(t/DT)),t/DT-math.floor(t/DT))
rel=[(i*DT,t*DT) for i,(k,t) in enumerate(out)]           # (pris, lancé) en secondes, non repliés
def stack(i,t):                                            # rang dans la pile à l'instant t
    c=rel[i][0]; n=0
    for j,(a,b) in enumerate(rel):
        for sh in (-T,0,T):
            if j!=i or sh: n+= a+sh<c and a+sh<=t<b+sh
    return n
mx=max(stack(i,i*DT) for i in range(N)); print('pile max',mx+1)
css=''; pc=lambda t:f'{100*t/T:.2f}%'.replace('.00%','%')
def frames(f,ts,fmt):                       # clés repliées dans [0,T], linéaires
    ks={}
    for t in ts: ks[round(t%T,3)]=f(t)
    return ks
tr=lambda x,y:f'transform:translate({x:.0f}px,{y:.0f}px)'
# --- robot
ts=[i*DT+DT*k/SUB for i in range(N) for k in range(SUB)]+[T]
css+='@keyframes rx{'+''.join(f'{pc(t)}{{{tr(rx(t%T),G)}}}' for t in ts)+'}'+f'.rx{{animation:rx {T}s linear infinite}}'
css+='@keyframes rf{'+''.join(f'{pc(i*DT)}{{transform:scaleX({1 if xs[(i+1)%N]>xs[i] else -1})}}' for i in range(N))+f'100%{{transform:scaleX({1 if xs[1]>xs[0] else -1})}}}}.rf{{animation:rf {T}s step-end infinite}}'
css+='.j1,.j2{transform-box:fill-box;transform-origin:50% 0;animation:j .36s ease-in-out infinite alternate}.j2{animation-delay:-.36s}@keyframes j{from{transform:rotate(42deg)}to{transform:rotate(-42deg)}}.bo{animation:bo .18s ease-in-out infinite alternate}@keyframes bo{to{transform:translateY(-4px)}}'
# --- icônes, dans une tuile de 46
st=f'fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
IC=dict(idee=f'<path d="M-5 9h10M-3 14h6M-5 5c0-4-5-5-5-11a10 10 0 0 1 20 0c0 6-5 7-5 11z" {st}/>',
 bug=f'<ellipse cy="3" rx="7.5" ry="10" fill="{INK}"/><path d="M-4-8a4 4 0 0 1 8 0M-7-2l-7-5M7-2l7-5M-8 4h-7M8 4h7M-7 9l-6 6M7 9l6 6" {st}/>',
 mesure=f'<path d="M-13 13h26M-8 8V1M0 8V-6M8 8V-13" {st.replace("3.2","4.6")}/>',
 test=f'<path d="M-5-14h10M-3-14v9l-8 15a3 3 0 0 0 3 4h16a3 3 0 0 0 3-4l-8-15v-9M-7 5h14" {st}/>',
 choix=f'<path d="M0 14V4C0-3-9-1-9-11M0 4C0-3 9-1 9-11M-13-7l4-5 4 5M5-7l4-5 4 5" {st}/>',
 valide=f'<path d="M-11 1l7 8L11-9" {st.replace("3.2","5")}/>',
 commit=f'<circle r="6" {st}/><path d="M-15 0h9M6 0h9" {st}/>',
 message=f'<path d="M-13-11h26v17H-1l-7 7V6h-5z" {st}/><path d="M-6-3H6" {st}/>')
items=''; used={k:0 for k in range(4)}
bumps={k:[] for k in range(4)}
for i,(k,_) in enumerate(out):
    c,r=rel[i]; cx=C[k][1]; kind=KIND[k][used[k]%2]; used[k]+=1; x0=xs[i]; col=C[k][2]; land=r+.62; bumps[k].append((r+.5)%T)
    y=lambda t:CATCH-48*stack(i,t)
    P=[(c-FALL,x0,-34,1),(c,x0,y(c),1)]
    t=c
    while True:
        t=round((math.floor(t/(DT/SUB)+1e-6)+1)*DT/SUB,4)
        if t>=r: break
        P.append((t,rx(t),y(t),1))
    X0,Y0=rx(r),y(r-1e-4); P.append((r,X0,Y0,1))
    for q in range(1,7):
        u=q/6; P.append((r+.62*u,X0+(cx-X0)*u,Y0+(G-34-Y0)*u*u-70*u*(1-u)*1.6,1))
    P.append((land+.02,cx,G-34,0)); 
    # repli dans [0,T] avec interpolation à la couture
    a=P[0][0]; full=P+[(a+T-.04,cx,G-34,0),(a+T-.02,x0,-34,0),(a+T,x0,-34,1)]
    if a<0 or full[-1][0]>T:
        sh=[(t+z,*v) for z in (-T,0,T) for t,*v in full]
        sh.sort(key=lambda z:z[0]); ins=[z for z in sh if 0<=z[0]<=T]
        def at(t):
            l=[z for z in sh if z[0]<=t][-1]; n=[z for z in sh if z[0]>t][0]; u=(t-l[0])/(n[0]-l[0]); return (t,*[p+(q-p)*u for p,q in zip(l[1:],n[1:])])
        full=[at(0)]+[z for z in ins if .001<z[0]<T-.001]+[at(T-1e-6)]
    kfs=[];last=None
    for t,x,yy,o in full:
        d=f'{tr(x,yy)};opacity:{1 if o>.5 else 0}'; kfs.append(f'{pc(min(max(t,0),T))}{{{d}}}')
    css+=f'@keyframes i{i}{{{"".join(kfs)}}}.i{i}{{animation:i{i} {T}s linear infinite}}'
    items+=f'<g class="i{i}"><g class="sw" style="animation-delay:-{(i*.7)%3:.1f}s"><rect x="-23" y="-23" width="46" height="46" rx="11" fill="{col}" stroke="{INK}" stroke-width="3"/>{IC[kind]}</g></g>'
css+='.sw{animation:sw 3s ease-in-out infinite alternate}@keyframes sw{from{transform:rotate(-9deg)}to{transform:rotate(9deg)}}'
crates=''
for k,(n,cx,col) in enumerate(C):
    ev=sorted(bumps[k]); f='0%{transform:none}'
    for t in ev: f+=f'{pc(max(t-.02,0))}{{transform:none}}{pc(min(t+.1,T-.3))}{{transform:scale(1.05,.88)}}{pc(min(t+.32,T-.05))}{{transform:none}}'
    css+=f'@keyframes b{k}{{{f}100%{{transform:none}}}}.b{k}{{transform-box:fill-box;transform-origin:50% 100%;animation:b{k} {T}s linear infinite}}'
    d,_=text(n,cx,G-19,27,'fredoka',600,anchor='m')
    crates+=f'<g class="b{k}"><path d="M{cx-78} {G-60}h156l-8 60h-140z" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><path d="M{cx-84} {G-62}h168" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><path d="{d}" fill="{INK}"/></g>'
robot=f'''<g class="rx"><g class="rf"><g stroke="{INK}" stroke-width="7" stroke-linecap="round"><path class="j1" d="M-8 -19v15h5"/><path class="j2" d="M8 -19v15h5"/></g><g class="bo"><g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"><path d="M-17 -34L-34 -50L-22 -80M17 -34L34 -50L22 -80" fill="none" stroke-width="6"/><rect x="-18" y="-44" width="36" height="29" rx="4" fill="{RD}"/><path d="M-10 -44v29"/><rect x="-26" y="-75" width="52" height="35" rx="10" fill="{WH}"/></g><circle cx="-5" cy="-60" r="4.6" fill="{INK}"/><circle cx="14" cy="-60" r="4.6" fill="{INK}"/><path d="M-1 -49h10" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/><path d="M-3 -34h14M-3 -26h9" stroke="{WH}" stroke-width="3" stroke-linecap="round"/></g></g></g>'''
nm,_=text('Théo Dubus',640,103,114,'fredoka',700,anchor='m')
b=f'<rect width="1280" height="320" fill="{BG}"/><path d="M0 {G}h1280v{320-G}H0z" fill="{FL}"/><path d="M0 {G}h1280" stroke="{INK}" stroke-width="3.5"/>{items}<path d="{nm}" fill="{INK}"/>{crates}{robot}'
ecrire('08-pluie',svg(b,css))
