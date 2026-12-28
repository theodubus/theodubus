"""Cherche, pour la bannière 10, un mauvais départ d'où le k-means retrouve quand même les neuf lettres.

python3 10_chercher_depart.py <graine> : 15 secondes d'essais ; écrit donnees/kmeans.json.
"""
import numpy as np,json,sys,time,random,glob,io
import lib
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
def points():
    ft=TTFont(glob.glob(lib.D+'archivo-black/files/archivo-black-latin-400-normal.woff2')[0]); ft.flavor=None; bio=io.BytesIO(); ft.save(bio); bio.seek(0); F=ImageFont.truetype(bio,150)
    im=Image.new('L',(1280,320),0); d=ImageDraw.Draw(im); box=[]; TR=30
    wd=lambda s:sum(d.textlength(c,font=F)+TR for c in s)-TR
    for s,x,y in (('THÉO',120,147),('DUBUS',1160-wd('DUBUS'),291)):
        for c in s: w=d.textlength(c,font=F); d.text((x,y),c,font=F,fill=255,anchor='ls'); box.append((x,x+w,y)); x+=w+TR
    px=im.load(); random.seed(3); P=[]; G=[]
    for _ in range(60000):
        a,b=random.uniform(10,1270),random.uniform(4,316)
        if px[int(a),int(b)]>128 and all((a-u)**2+(b-v)**2>72 for u,v in P): P.append((a,b)); G.append(next(i for i,(l,r,y) in enumerate(box) if l-8<=a<=r+8 and y-150<b<=y+4))
    return P,G
if __name__=='__main__':
    P,G=points(); P=np.array(P); G=np.array(G); n=len(P); best=[]; t0=time.time(); seed=int(sys.argv[1])*10**6; tot=0; ok={'amas':0,'partout':0}
    while time.time()-t0<15:
        seed+=1; tot+=1; r=np.random.default_rng(seed); kind='amas' if seed%2 else 'partout'
        if kind=='amas': c0=np.array([r.uniform(100,1180),r.uniform(40,280)]); C=c0+r.normal(0,r.uniform(12,60),(9,2))
        else: C=np.stack([r.uniform(20,1260,9),r.uniform(10,310,9)],1)
        C0=C.copy(); H=[]; good=True
        for it in range(40):
            A=((P[:,None]-C[None])**2).sum(-1).argmin(1); c=np.bincount(A,minlength=9)
            if (c==0).any(): good=False; break
            H.append((C,A))
            if it and (A==H[-2][1]).all(): break
            C=np.stack([np.bincount(A,P[:,k],9)/c for k in (0,1)],1)
        if not good or len(set(zip(H[-1][1],G)))!=9: continue
        ok[kind]+=1; F=H[-1][1]; wr=[float((a!=F).mean()) for _,a in H]; N=len(H)
        best.append((sum(min(w,.5) for w in wr[:16])-2*max(0,N-20),N,kind,seed,[round(x,2) for x in wr],[c.tolist() for c,_ in H],[a.tolist() for _,a in H]))
    best.sort(key=lambda b:-b[0]); json.dump(best[:1],open(lib.DONNEES+'kmeans.json','w')); print(n,'points',tot,'départs',ok,[b[:5] for b in best[:2]])
