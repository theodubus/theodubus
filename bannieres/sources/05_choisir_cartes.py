"""Choisit les cartes de la bannière 5 dans le réseau de ShallowRed.

python3 05_choisir_cartes.py <chess>/reseaux/n10r16h512g-768x16hm-512-s8-800.bin
"""
import sys,numpy as np
from lib import DONNEES
W=np.fromfile(sys.argv[1],dtype='<i2')[:768*16*512].reshape(16,2,6,8,8,512).astype(float)
b=W[1]                              # roi en b1/g1
b=np.moveaxis(b,-1,0)[:,:,:,::-1]   # neurone, camp, pièce, rangée 8 en haut
# structure : corrélation entre cases voisines, pondérée par l'amplitude
def score(t):
    t=t-t.mean(); v=t.std()+1e-6; return ((t[1:]*t[:-1]).mean()+(t[:,1:]*t[:,:-1]).mean())/v**2, v
c=[]
for n in range(512):
    for s in range(2):
        for p in range(6):
            t=b[n,s,p]
            if p==0: t=t.copy(); t[0]=t[7]=t[1:7].mean()
            r,v=score(t); c.append((r*min(v,60)/60 if v>12 else -9,n,s,p))
c.sort(reverse=True); print(len([x for x in c if x[0]>.6]),c[0],c[300])
sel=[(n,s,p) for _,n,s,p in c[:900] if not (s==0 and p==5)][:640]      # sans la carte de notre propre roi
vus={}; top=[]
for q in sel:                                                            # au plus deux cartes par neurone
    if vus.get(q[0],0)<2: vus[q[0]]=vus.get(q[0],0)+1; top.append(q)
top=top[:256]; np.savez_compressed(DONNEES+'cartes.npz',cartes=np.array(top),poids=np.array([b[n,s,p] for n,s,p in top]).astype('int16'))
