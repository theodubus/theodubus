"""Recalcule la courbe du test (bannière 11) depuis les journaux de match.yml du dépôt chess.

python3 11_courbes.py <sortie.json> <journal>… : le nom de chaque journal finit par l'identifiant du run.
"""
import re,json,sys
L=lambda e:1/(1+10**(-e/400))
def llr(p,e0=0,e1=5):                      # GSPRT, approximation normale sur les paires, bornes [0 ; 5] Elo
    n=sum(p); 
    if n<2: return 0
    s=[0,.25,.5,.75,1]; m=sum(a*b for a,b in zip(p,s))/n; v=sum(a*(b-m)**2 for a,b in zip(p,s))/n
    return 0 if v==0 else n*(L(e1)-L(e0))*(2*m-L(e0)-L(e1))/(2*v)
out={}
for f in sorted(sys.argv[2:]):
    t=open(f,errors='ignore').read(); g=[int(x) for x in re.findall(r'Games: (\d+), Wins',t)]; p=[json.loads('['+x+']') for x in re.findall(r'Ptnml\(0-2\): \[([0-9, ]+)\]',t)]
    s=[]; 
    for a,b in zip(g,p):
        if not s or a>s[-1][0]: s.append((a,round(llr(b),3)))
    x=next((a for a,l in s if abs(l)>=2.944),None)
    el=re.findall(r'Elo: (\S+) \+/- (\S+),',t)
    print(f[-15:-4],len(s),'points ; franchit à',x,'; min',min(l for _,l in s),'; fin',s[-1],el[-1] if el else None); out[f[-15:-4]]=s
json.dump(out,open(sys.argv[1],'w'))
