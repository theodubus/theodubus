"""Commun aux bannières : texte converti en tracés, assemblage du SVG, langue, écriture."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import functools,glob,os
D=os.path.dirname(os.path.abspath(__file__))+'/node_modules/@fontsource/'
@functools.lru_cache(None)
def font(pkg,w,sub='latin'):
    return TTFont(glob.glob(f'{D}{pkg}/files/{pkg}-{sub}-{w}-normal.woff2')[0])
def text(s,x,y,size,pkg,w=400,sub='latin',track=0,anchor='l'):
    f=font(pkg,w,sub); cm=f.getBestCmap(); gs=f.getGlyphSet(); k=size/f['head'].unitsPerEm
    adv=[gs[cm[ord(c)]].width*k+track for c in s]; W=sum(adv)-track
    if anchor=='m': x-=W/2
    if anchor=='r': x-=W
    out=[]
    for c,a in zip(s,adv):
        p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')); gs[cm[ord(c)]].draw(TransformPen(p,(k,0,0,-k,x,y))); out.append(p.getCommands()); x+=a
    return ''.join(out),W
def svg(body,css='',title='Théo Dubus',W=1280,H=320):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>'

ICI=os.path.dirname(os.path.abspath(__file__))+'/'; DONNEES=ICI+'donnees/'
EN=os.environ.get('LANGUE')=='en'
def tr(fr,en): return en if EN else fr
def ecrire(nom,contenu,variante=''):
    """écrit ../<nom>.svg, ou ../<nom>.en.svg quand LANGUE=en"""
    open(f"{ICI}../{nom}{'.en' if EN else ''}{variante}.svg",'w').write(contenu)
