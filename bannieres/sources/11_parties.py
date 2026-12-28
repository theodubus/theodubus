"""Joue des paires de parties (bannière 11) : même ouverture, couleurs inversées, 60 ms par coup.

python3 11_parties.py <sortie.json> <moteur candidat> <moteur référence> <livre.epd> <graine>
Les parties affichées ont été jouées entre 98a2b1c (H1), 7bc0e61 (H0) et leur référence 9c73f99.
"""
import chess,chess.engine,random,json,sys,time
S,CA,RE,LI,GR=sys.argv[1:6]; bk=[l.strip() for l in open(LI) if l.strip()]
r=random.Random(int(GR)); t0=time.time(); out=[]
E={k:chess.engine.SimpleEngine.popen_uci(m) for k,m in (('cand',CA),('ref',RE))}
while time.time()-t0<30:
    fen=' '.join(r.choice(bk).split()[:4])+' 0 1'; pair=[]
    for w,b in (('cand','ref'),('ref','cand')):
        bd=chess.Board(fen); mv=[]
        while not bd.is_game_over(claim_draw=True) and len(mv)<170: 
            m=E[w if bd.turn else b].play(bd,chess.engine.Limit(time=.06),game=(fen,w)).move; mv.append(m.uci()); bd.push(m)
        o=bd.outcome(claim_draw=True); pair.append(dict(w=w,fen=fen,moves=mv,res=o.result() if o else '*',fin=o.termination.name if o else 'coupée'))
    out.append(pair)
for e in E.values(): e.quit()
json.dump([out],open(S,"w"))
