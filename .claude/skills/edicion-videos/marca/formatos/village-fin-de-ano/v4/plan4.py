import json,os,numpy as np
J=json.load(open('t.json'));W=J['w'];TOTAL=22.4;MUS=82.45
def at(w,n=0):return [t for x,t in W if x==w][n]
# bloque: palabra que lo abre, [(clip, desde, velocidad, espejo, peso)]
B=[(0,[('copy',10.35,1,1,1.2),('9828',0.1,1.8,0,1)]),
(at('Village'),[('9841',1.6,2,0,1),('copy',6.05,1.3,0,1),('9832',0.8,2.2,0,1),('9831',0.6,2,0,1)]),
(at('Armás'),[('copy',0.0,1.2,0,1),('9824',0.6,2.2,0,1),('9825',0.1,1.8,0,1),('9827',2.9,1.3,0,1)]),
(at('menos'),[('9827',6.05,1.2,0,1),('9827',8.1,1.3,0,1)]),
(at('Además'),[('9833',1.0,2.2,0,1),('9830',1.0,1.5,0,1),('9828',4.3,1.2,0,1),('9834',0.9,2.2,0,1),('9829',0.2,1.8,0,1)]),
(at('desde'),[('copy',38.2,1.3,0,1),('9823',1.6,2,0,1)]),
(at('Si'),[('copy',12.34,1,1,2),('copy',7.05,1.3,0,1)]),
(at('escribinos'),[('9830',2.9,1.5,0,1),('9825',2.1,1.6,0,1),('9827',0.4,2,0,1),('9832',2.9,2,0,1)]),
(at('Te'),[('9835',1.8,2.2,0,1),('9829',2.8,1.8,0,1)]),
(at('o'),[('9828',0.9,1.3,0,2),('9824',2.4,2,0,1),('9834',2.4,2,0,1)]),
(at('Gracias'),[('copy',11.3,1,1,1),('copy',39.0,1.2,0,1)]),
(at('y',4),[('9837',7.9,1.3,0,1)])]
if not os.path.exists('cortes.json'):
    import librosa
    y,s=librosa.load('osaka.mp3',sr=22050);b=librosa.beat.beat_track(y=y,sr=s,units='time')[1]
    g=np.sort(np.r_[b,(b[1:]+b[:-1])/2])-MUS
    c=[]
    for k,(t,L) in enumerate(B):
        e=B[k+1][0] if k+1<len(B) else TOTAL;w=np.cumsum([0]+[x[4] for x in L]);w=w/w[-1]
        for j in range(len(L)):
            u=t+(e-t)*w[j];c.append(0. if u==0 else float(g[np.abs(g-u).argmin()]))
    json.dump(c,open('cortes.json','w'))
C=json.load(open('cortes.json'));P=[(c,)+x[:4] for c,x in zip(C,[x for _,L in B for x in L])]
