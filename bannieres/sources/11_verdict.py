"""11. Le verdict : deux vrais matchs, et des parties jouées entre les mêmes versions."""
import json,math,glob,chess
from lib import *
BG,GO,CR,GN,RD='#14211b','#e9c46a','#f3ead2','#7fc8a0','#e0664a'; TH=16.5; T=2*TH; D0,D1=.6,9.6
def serie(f,run,sg):
    s=json.load(open(DONNEES+f))[run]; k=next(i for i,(g,l) in enumerate(s) if sg*l>=2.944); return [(0,0)]+s[:k+1]
b51=json.load(open(DONNEES+'courbes-h0.json')); r51=max(b51,key=lambda r:max(l for _,l in serie('courbes-h0.json',r,-1)))
M=[(serie('courbes-h1.json','37547589346',1),1,GN,tr('H1 accepté','H1 accepted')),(serie('courbes-h0.json',r51,-1),-1,RD,tr('H0 accepté','H0 accepted'))]
X0,X1=664,1186; Y=lambda l:160-l*40; yb,yh=Y(2.944),Y(-2.944); q=lambda t:f'{t/T:.4f}'
an=lambda at,v,k,x='':f'<animate attributeName="{at}" dur="{T}s" repeatCount="indefinite" values="{v}" keyTimes="{k}" {x}/>'
pl=lambda s_,x,y,z,a='l',w=500:text(s_,x,y,z,'ibm-plex-mono',w,anchor=a)[0]
b=f'<rect width="1280" height="320" fill="{BG}"/><path d="M640 {yb:.0f}H1280" stroke="{GN}" stroke-width="3" stroke-dasharray="14 9"/><path d="M640 {yh:.0f}H1280" stroke="{RD}" stroke-width="3" stroke-dasharray="14 9"/><path d="M640 160H1280" stroke="{CR}" stroke-opacity=".22" stroke-width="2"/>'
b+=f'<path d="{pl(tr("H1  le changement est bon","H1  the change is good"),X0,yb-13,24)}" fill="{GN}"/><path d="{pl(tr("H0  il ne l’est pas","H0  it is not"),X0,yh+30,24)}" fill="{RD}"/>'
b+=f'<path d="{text("Théo",334,146,104,"alegreya",700)[0]}{text("Dubus",334,240,104,"alegreya",700)[0]}" fill="{CR}"/>'
for h,(s,sg,c,lab) in enumerate(M):
    N=s[-1][0]; o=h*TH; P=[(X0+(X1-X0)*g/N,Y(l)) for g,l in s]; d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P); cum=[0]
    print(lab,'à la partie',N,'LLR',s[-1][1],'max',max(l for _,l in s),'min',min(l for _,l in s))
    for a,z in zip(P,P[1:]): cum.append(cum[-1]+math.dist(a,z))
    L=cum[-1]; ks=[q(o+D0+(D1-D0)*g/N) for g,_ in s]; vs=[f'{1-z/L:.4f}' for z in cum]; e0,e1=o+15.4,o+16.1
    K=(["0"] if o+D0>0 else [])+ks+["1"]; VV=["1.01",*vs,"0"]; PP=[f"{P[0][0]:.0f} {P[0][1]:.0f}"]+[f"{x:.1f} {y:.1f}" for x,y in P]+[f"{P[-1][0]:.1f} {P[-1][1]:.1f}"]
    if h==0: seen=an("opacity","1;1;0;0",f"0;{q(e0)};{q(e1)};1")
    else: seen=an("opacity","0;0;1;1;0",f"0;{q(o)};{q(o+.4)};{q(e0)};{q(e1)}".replace(q(e1),q(e1))+';1' if False else f"0;{q(o)};{q(o+.4)};{q(e0)};1")
    b+=f'<g opacity="{1-h}">{seen}<path d="{d}" pathLength="1" fill="none" stroke="{GO}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="1 1.1">{an("stroke-dashoffset",";".join(VV),";".join(K))}</path><g><circle r="10" fill="{GO}" stroke="{BG}" stroke-width="3"/><animateTransform attributeName="transform" type="translate" dur="{T}s" repeatCount="indefinite" values="{";".join(PP)}" keyTimes="{";".join(K)}"/></g>'
    v,w=text(lab,0,0,34,'ibm-plex-mono',600); by=yb+54 if sg>0 else yh-34
    b+=f'<g transform="translate({1240-w-20:.0f} {by:.0f})"><g><rect x="-20" y="-35" width="{w+40:.0f}" height="50" rx="6" fill="{c}"/><path d="{v}" fill="{BG}"/>{an("opacity","0;0;1;1",f"0;{q(o+D1)};{q(o+D1+.15)};1")}</g></g></g>'
# --- les plateaux
SQ=17; B8=8*SQ; POS=[(20,18),(20+B8+12,18),(20,18+B8+12),(20+B8+12,18+B8+12)]; RATE=50; PAUSE=.22; css=''; nid=0
pc=lambda t:f'{100*t/T:.2f}%'; xy=lambda s:(chess.square_file(s)*SQ,(7-chess.square_rank(s))*SQ); dur=lambda l:sum(len(p['moves'])/RATE+PAUSE for p in l)
fr=[[] for _ in POS]; bod=['' for _ in POS]
b+='<defs>'+''.join(f'<path id="{n}" d="{text(c,SQ/2,SQ-2.4,17,"noto-sans-symbols-2",400,"symbols",anchor="m")[0]}"/>' for n,c in zip('KQRBNP','♚♛♜♝♞♟'))+f'<g id="eb"><rect width="{B8}" height="{B8}" fill="#e9e1cb"/><path fill="#7d9a87" d="'+''.join(f'M{f*SQ} {r*SQ}h{SQ}v{SQ}h-{SQ}z' for r in range(8) for f in range(8) if (r+f)%2)+'"/></g></defs>'
for h,pat in enumerate(('parties-h1.json','parties-h0.json')):
    G=[p for lot in json.load(open(DONNEES+pat)) for pr in lot for p in pr if p['res']!='*']; G.sort(key=lambda p:-len(p['moves'])); bins=[[] for _ in POS]; jouees=0; OF=h*TH
    for p in G: min(bins,key=dur).append(p)
    assert min(map(dur,bins))>D1-D0
    for bi in range(4):
        t0=OF+D0; order=bins[bi][bi%2::2]+bins[bi][(bi+1)%2::2]; fr[bi].append((OF,'#33483e'))
        for gi,g in enumerate(order):
            if t0>=OF+D1: break
            jouees+=1; bd=chess.Board(g['fen']); pcs={s:dict(p=p,ev=[(None,s)]) for s,p in bd.piece_map().items()}; al=list(pcs.values()); tend=t0+len(g['moves'])/RATE; cut=False
            for k_,u in enumerate(g['moves'],1):
                m=chess.Move.from_uci(u); t_=t0+k_/RATE
                if t_>OF+D1: cut=True; break              # le seuil est franchi : tout s'arrête
                cap=m.to_square if not bd.is_en_passant(m) else chess.square(chess.square_file(m.to_square),chess.square_rank(m.from_square))
                if bd.is_capture(m) and cap in pcs: pcs.pop(cap)['ev'].append((t_,None))
                q=pcs.pop(m.from_square)
                if m.promotion: q['ev'].append((t_,None)); q=dict(p=chess.Piece(m.promotion,bd.turn),ev=[(None,None),(t_,m.to_square)]); al.append(q)
                else: q['ev'].append((t_,m.to_square))
                pcs[m.to_square]=q
                if bd.is_castling(m):
                    r=chess.square_rank(m.to_square); ks=chess.square_file(m.to_square)==6; a,z=chess.square(7 if ks else 0,r),chess.square(5 if ks else 3,r); rk=pcs.pop(a); rk['ev'].append((t_,z)); pcs[z]=rk
                bd.push(m)
            t1=tend+PAUSE; stop=cut or t1>=OF+D1 or gi==len(order)-1
            if not cut:
                o=g['res']; good=(o=='1-0')==(g['w']=='cand') if o!='1/2-1/2' else None; fr[bi].append((tend,GN if good else (CR if good is None else RD)))
                if not stop: fr[bi].append((t1,'#33483e'))
            nid+=1; first=gi==0; a0=OF if first else t0; a1=(OF+TH) if stop else t1
            kf=('' if a0<.001 else '0%{opacity:0}')+f'{pc(a0)}{{opacity:1}}'+(f'{pc(a1)}{{opacity:0}}' if a1<T-.001 else '')+('100%{opacity:1}' if a0<.001 else '100%{opacity:0}'); first=a0<.001
            css+=f'@keyframes z{nid}{{{kf}}}.z{nid}{{{"" if first else "opacity:0;"}animation:z{nid} {T}s step-end infinite}}'; bod[bi]+=f'<g class="z{nid}">'
            for q in al:
                e=q['ev']; wh=q['p'].color; use=f'<use href="#{q["p"].symbol().upper()}" class="{"wb"[not wh]}"/>'; tr=lambda s:f'transform:translate({xy(s)[0]}px,{xy(s)[1]}px)'
                if len(e)==1: bod[bi]+=f'<g transform="translate({xy(e[0][1])[0]} {xy(e[0][1])[1]})">{use}</g>'; continue
                nid+=1; s0=e[0][1]; kf='0%{'+(tr(s0) if s0 is not None else 'opacity:0')+'}'; lp=s0
                for tm,s in e[1:]:
                    kf+=f'{pc(tm)}{{{tr(s) if s is not None else tr(lp)+";opacity:0"}}}' if not(s0 is None and s is not None) else f'{pc(tm)}{{{tr(s)};opacity:1}}'; lp=s if s is not None else lp
                fin_=e[-1][1]; kf+='100%{'+(tr(fin_) if fin_ is not None else tr(lp)+';opacity:0')+'}'
                css+=f'@keyframes z{nid}{{{kf}}}.z{nid}{{animation:z{nid} {T}s step-end infinite}}'; bod[bi]+=f'<g class="z{nid}">{use}</g>'
            bod[bi]+='</g>'
            if stop: break
            t0=t1
    print('moitié',h,'parties montrées',jouees)
for bi,(ox,oy) in enumerate(POS):
    css+=f'@keyframes f{bi}{{0%{{fill:#33483e}}'+''.join(f'{pc(a)}{{fill:{c}}}' for a,c in sorted(fr[bi],key=lambda z:z[0]) if a>0)+f'100%{{fill:#33483e}}}}.f{bi}{{fill:#33483e;animation:f{bi} {T}s step-end infinite}}'
    b+=f'<g transform="translate({ox} {oy})"><rect class="f{bi}" x="-4" y="-4" width="{B8+8}" height="{B8+8}" rx="3"/><use href="#eb"/>{bod[bi]}</g>'
css+='.w{fill:#fffdf6;stroke:#1a1f1c;stroke-width:1.9;paint-order:stroke}.b{fill:#1a1f1c}'
ecrire('11-verdict',svg(b,css))
