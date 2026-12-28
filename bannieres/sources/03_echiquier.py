"""3. L'échiquier : un parcours fermé du cavalier, en coups légaux."""
from lib import *
Q=80; LT,DK,INK,RUST,HL='#e9e1cb','#8aa48f','#17241d','#b23a1f','#d9b64f'
dark=lambda c,r:(c+r)%2==1
b=f'<rect width="1280" height="320" fill="{LT}"/><path fill="{DK}" d="'+''.join(f'M{c*Q} {r*Q}h80v80h-80z' for r in range(4) for c in range(16) if dark(c,r))+'"/>'
NAME='THÉO DUBUS'; R0,C0=1,1; occ=set()
# parcours fermé du cavalier, coups légaux, sur les cases libres
let={(C0+i,R0) for i,ch in enumerate(NAME) if ch!=' '}
P={}
def put(c,r,body): P[(c,r)]=body
S1='#f7f2e4'
doc=f'<path d="M21 12h28l12 12v45H21z" fill="{S1}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><path d="M49 12v12h12" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><path d="M28 31h17v6H28zM28 42h26v6H28zM28 53h12v6H28z" fill="{INK}"/><path d="M44 53h10v6H44z" fill="{RUST}"/>'
soc=f'<g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"><path d="M40 17v-6"/><circle cx="40" cy="8" r="3.6" fill="{RUST}"/><path d="M14 27v9M66 27v9"/><rect x="19" y="17" width="42" height="29" rx="8" fill="{S1}"/><path d="M34 38h12" fill="none"/><path d="M23 43h34v27H23z" fill="{RUST}"/><path d="M30 43v27" /><path d="M36 51h14M36 58h9" stroke="{S1}" stroke-width="3"/><path d="M19 55h6M55 55h6" stroke-width="6"/></g><circle cx="32" cy="29" r="3.8" fill="{INK}"/><circle cx="48" cy="29" r="3.8" fill="{INK}"/>'
pot=f'<g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"><path d="M17 38h46v22a8 8 0 0 1-8 8H25a8 8 0 0 1-8-8z" fill="{RUST}"/><path d="M13 38h54M17 47h-7M63 47h7" fill="none"/><path class="s" d="M30 29c-5-5 5-8 0-14M41 29c-5-5 5-8 0-14M52 29c-5-5 5-8 0-14" fill="none"/></g>'
liv=f'<g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"><path d="M40 25C31 17 20 16 11 18v41c9-2 20-1 29 7 9-8 20-9 29-7V18c-9-2-20-1-29 7z" fill="{S1}"/><path d="M40 25v41" /><path d="M19 28c5 0 10 1 14 4M19 38c5 0 10 1 14 4M61 28c-5 0-10 1-14 4M61 38c-5 0-10 1-14 4" fill="none" stroke-width="2.6"/></g>'
tor=f'<g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"><path d="M20 56h9v11h-9zM45 56h9v11h-9z" fill="#c9d39a"/><path d="M57 50c2-9 4-14 9-14 6 0 8 5 6 9s-7 11-13 11z" fill="#c9d39a"/><path d="M9 57C9 35 20 24 34 24s25 11 25 33z" fill="#4c7a3f"/><path d="M34 25l-9 13 5 18M34 25l10 13-5 18M25 38h19M25 38l-13 6M44 38l12 6" fill="none" stroke-width="2.6"/><path d="M67 42h.1" stroke-width="4.5"/></g>'
put(3,3,doc); put(6,0,soc); put(9,3,pot); put(12,0,liv); put(14,2,tor)
free=lambda c,r:0<=c<16 and 0<=r<4 and (c,r) not in let and (c,r) not in P
J=[(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
import random; random.seed(3); best=None
def dfs(path,L):
    if len(path)==L: return path if any((path[-1][0]+a,path[-1][1]+d)==path[0] for a,d in J) else None
    m=J[:]; random.shuffle(m)
    for a,d in m:
        n=(path[-1][0]+a,path[-1][1]+d)
        if free(*n) and n not in path:
            q=dfs(path+[n],L)
            if q: return q
for _ in range(4000):
    p=dfs([(12,2)],10)
    if p:
        sp=max(c for c,_ in p)-min(c for c,_ in p)
        if best is None or sp>best[0]: best=(sp,p)
        if sp>=11: break
path=best[1]; print('parcours',path)
n=len(path); T=n*1.5; hop=22
kf='@keyframes n{'; hl='@keyframes h{'; 
for i,(c,r) in enumerate(path+[path[0]]):
    a=100*i/n
    if i<n: kf+=f'{a:.2f}%,{a+100/n*(1-hop/100):.2f}%{{transform:translate({c*Q}px,{r*Q}px)}}'
    else: kf+=f'100%{{transform:translate({c*Q}px,{r*Q}px)}}'
    if i<n:
        nx=100*(i+1)/n
        hl+=f'{a:.2f}%,{nx-.01:.2f}%{{transform:translate({c*Q}px,{r*Q}px)}}'
css=kf+'}'+hl+f'}}.n{{transform:translate({path[0][0]*Q}px,{path[0][1]*Q}px);animation:n {T}s cubic-bezier(.5,0,.2,1) infinite}}.h{{transform:translate({path[0][0]*Q}px,{path[0][1]*Q}px);animation:h {T}s step-end infinite}}.s{{animation:v 2.4s ease-in-out infinite alternate}}@keyframes v{{from{{transform:translateY(2px)}}to{{transform:translateY(-3px)}}}}'
b+=f'<rect class="h" width="80" height="80" fill="{HL}"/>'
for (c,r),g in P.items(): b+=f'<g transform="translate({c*Q} {r*Q})">{g}</g>'
for i,ch in enumerate(NAME):
    if ch==' ': continue
    c=C0+i; d,_=text(ch,c*Q+40,R0*Q+62,64,'zilla-slab',700,anchor='m'); b+=f'<path d="{d}" fill="{INK}"/>'
kn,_=text('♞',40,64,74,'noto-sans-symbols-2',400,'symbols',anchor='m')
b+=f'<g class="n"><path d="{kn}" fill="{RUST}"/></g>'
ecrire('03-echiquier',svg(b,css))
