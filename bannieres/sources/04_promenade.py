"""4. La promenade, de jour et de nuit. Les sprites sont dessinés ici, en grilles de caractères."""
import sys,random
from lib import *
U=4; VW,VH=320,80; GY=66
def runs(grid,pal,ox=0,oy=0):
    d={}
    for y,l in enumerate(grid):
        x=0
        while x<len(l):
            c=l[x]; x2=x
            while x2<len(l) and l[x2]==c: x2+=1
            if c not in '. ': d.setdefault(pal[c],[]).append(f'M{(ox+x)*U} {(oy+y)*U}h{(x2-x)*U}v{U}h-{(x2-x)*U}z')
            x=x2
    return ''.join(f'<path fill="{k}" d="{"".join(v)}"/>' for k,v in d.items())
O='#1d1a26'
PT={'o':O,'G':'#3f7d3a','g':'#6fb04c','l':'#a6d36a','s':'#e3c77a','d':'#b9924c','w':'#ffffff','r':'#c0452b','k':O}
SH=['.........oooooo...............',
'.......oogGGggooo............',
'......ogggGGgggGGoo..........',
'.....oGGggggggGGGggo...ooo...',
'....ogGGGggggGGGggggo.osssoo.',
'....oggGGGgGGGGgggGGoossssso.',
'...oGgggGGGGGgggGGGGoosskkso.',
'...oGGgggGGGggggGGGgoosskwso.',
'...ollllllllllllllllosssssso.',
'.ooossssssssssssssssssssddo..',
'osssodddddddddddddddssssoo...',
'.ooo.oooooooooooooooooooo....']
L1=['......osso.......osso........','......osdo.......osdo........','......osso.......osso........','......oooo.......oooo........']
L2=['.....osso.........osso.......','....osdo...........osdo......','....osso...........osso......','....oooo...........oooo......']
KN=['......oo.......','.....oRRo......','....oRRRRoo....','...oRRRRRRRo...','..oRRkRRRRRRo..','.oRRRRRRRRRRo..','oRRRRRRRRRRRRo.','oRRRRooRRRRRRo.','.oooo.oRRRRRRo.','.....oRRRRRRRo.','....oRRRRRRRo..','....oRRRRRRRo..','...oRRRRRRRRo..','...oooooooooo..','..oDDDDDDDDDDo.','..oDDDDDDDDDDo.','.oooooooooooooo']
DOC=['ooooooooooo...','owwwwwwwwoeo..','owwwwwwwwoeeo.','owkkkkwwwoooo.','owwwwwwwwwwwo.','owkkkkkkkkkwo.','owwwwwwwwwwwo.','owkkkwkkkkkwo.','owwwwwwwwwwwo.','owkkkkkkwrrwo.','owwwwwwwwwwwo.','owkkkkkwwwwwo.','owwwwwwwwwwwo.','ooooooooooooo.']
POT=['..oooooooooooooo..','.obbbbbbbbbbbbbbo.','.oooooooooooooooo.','oooRRRRRRRRRRRRooo','o.oRhRRRRRRRRRRo.o','oooRhRRRRRRRRRRooo','..oRhRRRRRRRRRRo..','..oRRRRRRRRRRRRo..','..oDRRRRRRRRRRDo..','...oooooooooooo...','....y..yy..y......','...yfyyffyyfyy....','..oooooooooooooo..']
SO=['......oo......','......RR......','......oo......','..oooooooooo..','..osssssssso..','oooskksskksooo','odoskksskksodo','oooswwsswwsooo'.replace('w','s'),'..osssoossso..','..oooooooooo..','.ooRRRRRRRRoo.','osoRwwwwwRRoso','osoRRRRRRRRoso','.ooRwwwRRRRoo.','..oRRRRRRRRo..','..oooooooooo..','...oao..oao...','...ooo..ooo...']
BK=['.ooooooo...ooooooo.','owwwwwwwo.owwwwwwwo','owkkkkwwwowwkkkkkwo','owwwwwwwwowwwwwwwwo','owkkkkkwwowwkkkkwwo','owwwwwwwwowwwwwwwwo','owkkkwwwwowwkkkkkwo','owwwwwwwwowwwwwwwwo','oRoooooowowooooooRo','.ooRRRRRoooRRRRRoo.','...oooooo.oooooo...']
MZ=['oooooooooooooooooooooooo','ohhhhhhhhhhhhhhhhhhhhhho','ohooooooohoooooooooohhho','ohohhhhhohhhhhohhhhohhho','ohohooohooooohohooohhoho','ohohohhhhhhhohohohhhhoho','ohohohooooohohohohooooho','ohhhohohhhhhohhhohhhhhho','ohooohohoooooooohooooooo','ohhhhhohhhhhhhhhhhhhhhho','oooooooooooooooooooooooo']
P2=dict(PT,R='#c0452b',D='#7e2a1a',h='#e98a6c',b='#8d8794',y='#f3b63f',f='#e8662e',e='#d8cfbd',a='#8b8398')
MZP=dict(o='#2c5a34',h='#8cc172')
def scene(night):
    random.seed(8)
    C=dict(sky='#171b3a',sky2='#222a55',far='#2b3566',mid='#26405a',gr='#2f6146',gr2='#234a38',dirt='#3a2c35',d2='#4d3b42',ink='#f6ecd2',sh='#0c0f24') if night else dict(sky='#a9dcef',sky2='#c8ebf3',far='#9ccfc9',mid='#74b78c',gr='#5da548',gr2='#458736',dirt='#a8764a',d2='#8a5c38',ink='#2a2340',sh='#7fc0da')
    R=lambda x,y,w,h,f:f'<rect x="{x*U}" y="{y*U}" width="{w*U}" height="{h*U}" fill="{f}"/>'
    b=R(0,0,VW,VH,C['sky'])+R(0,40,VW,VH-40,C['sky2'])
    if night:
        for i in range(46):
            x,y=random.randrange(VW),random.randrange(44); b+=f'<rect {"class=q " if False else ""}x="{x*U}" y="{y*U}" width="{U}" height="{U}" fill="#fff" opacity="{random.choice([.35,.6,.95])}"/>'
        m=['...oooo..','..ooo....','.ooo.....','.ooo.....','.ooo.....','.ooo....o','..ooo..oo','...ooooo.']; b+=runs(m,{'o':'#f6e7a8'},292,8)
    else:
        m=['..oooo..','.oooooo.','oooooooo','oooooooo','oooooooo','oooooooo','.oooooo.','..oooo..']; b+=runs(m,{'o':'#ffe08a'},292,8)
    def hills(seed,base,amp,col,W):
        import math; d=f'M0 {VH*U}'
        for x in range(0,W*2):
            y=base-round(amp*(.5+.5*math.sin(2*math.pi*(x%W)/W*seed+seed)) +amp*.35*math.sin(2*math.pi*(x%W)/W*(seed+3)))
            d+=f'V{y*U}H{(x+1)*U}'
        return f'<path fill="{col}" d="{d}V{VH*U}z"/>'
    b+=f'<g class="f">{hills(2,56,9,C["far"],VW)}</g><g class="m">{hills(3,62,8,C["mid"],VW)}</g>'
    WL=400                                   # largeur du monde qui défile
    w=R(0,GY,WL*2,VH-GY,C['dirt'])+R(0,GY,WL*2,4,C['gr'])+R(0,GY,WL*2,1,C['gr2'] if night else '#7cc35c')
    d=''
    for x in range(0,WL,5):
        for k in (0,WL): d+=f'M{(x+k)*U} {(GY+4)*U}h{(2+x%3)*U}v{U}h-{(2+x%3)*U}z'
    w+=f'<path fill="{C["gr"]}" d="{d}"/>'
    d=''
    for i in range(70):
        x,y=random.randrange(WL-3),random.randrange(GY+6,VH-1)
        for k in (0,WL): d+=f'M{(x+k)*U} {y*U}h{2*U}v{U}h-{2*U}z'
    w+=f'<path fill="{C["d2"]}" d="{d}"/>'
    for g,p,x in ((KN,P2,24),(DOC,P2,84),(SO,dict(P2,s='#dfe6ea',d='#8b8398'),187),(POT,P2,240),(BK,P2,286),(MZ,MZP,348)):
        for k in (0,WL):
            w+=runs(g,p,x+k,GY-len(g))
            if g is POT:
                for j,(sx,sy) in enumerate(((5,-4),(9,-7),(12,-3))): w+=f'<rect class="v" style="animation-delay:-{j*.6}s" x="{(x+k+sx)*U}" y="{(GY-len(g)+sy)*U}" width="{2*U}" height="{2*U}" fill="#fff" opacity=".7"/>'
    b+=f'<g class="w">{w}</g>'
    tx,ty=132,GY-16+1
    b+=f'<g class="t">{runs(SH,PT,tx,ty)}</g><g class="l1">{runs(L1,PT,tx,ty+11)}</g><g class="l2">{runs(L2,PT,tx,ty+11)}</g>'
    nm,_=text('Théo Dubus',640+U*2,116+U*2,96,'silkscreen',400,anchor='m'); n2,_=text('Théo Dubus',640,116,96,'silkscreen',400,anchor='m')
    b+=f'<path d="{nm}" fill="{C["sh"]}"/><path d="{n2}" fill="{C["ink"]}"/>'
    css=f'''.w{{animation:w 40s linear infinite}}@keyframes w{{to{{transform:translateX(-{WL*U}px)}}}}.m{{animation:p 90s linear infinite}}.f{{animation:p 200s linear infinite}}@keyframes p{{to{{transform:translateX(-{VW*U}px)}}}}.t{{animation:t .7s step-end infinite}}@keyframes t{{50%{{transform:translateY(-{U}px)}}}}.l1{{animation:a .7s step-end infinite}}.l2{{opacity:0;animation:c .7s step-end infinite}}@keyframes a{{50%{{opacity:0}}}}@keyframes c{{50%{{opacity:1}}}}.v{{animation:v 1.8s steps(6) infinite}}@keyframes v{{to{{transform:translateY(-{6*U}px);opacity:0}}}}'''
    return svg(b,css)
ecrire('04-promenade',scene(False).replace('<svg ','<svg shape-rendering="crispEdges" ',1)); ecrire('04-promenade',scene(True).replace('<svg ','<svg shape-rendering="crispEdges" ',1),'.sombre')
