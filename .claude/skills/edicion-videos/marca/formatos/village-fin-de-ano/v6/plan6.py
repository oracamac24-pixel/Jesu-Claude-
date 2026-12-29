import json,os,numpy as np
J=json.load(open('t.json'));W=J['w']
X=[('copy',10.35,1,1),('9841',1.4,1.8,0),('copy',6.05,1.2,0),('9832',0.8,2,0),('copy',0.0,1.05,0),('9824',0.6,2,0),('9825',0.1,1.6,0),
('9827',6.0,1.1,0),('9827',8.0,1.3,0),('9833',1.0,2,0),('9831',0.5,2,0),('9830',0.9,1.2,0),('copy',38.15,1.2,0),('9823',0.2,1.8,0),('copy',12.36,1,1),
('9850',0.4,1.8,0),('9827',2.9,1.3,0),('9834',0.9,2,0),('9830',3.3,1.4,0),('9852',0.6,1.8,0),('9828',0.5,1.6,0),('9839',0.6,1.8,0),('9848',0.4,1.8,0),('9847',0.4,1.8,0),('9837',7.7,1.1,0)]
if not os.path.exists('cortes.json'):
    T=np.load('T.npy');S=np.load('S.npy');L=len(T)-1;fel=[t for w,t in W if w=='Feliz 2027'][0]
    for k in(2,3):print('final',k,'pulsos despues; fuerza de los cortes',S[L-k-48:L-k+1:2].mean().round(2),'final en',round(fel+T[L]-T[L-k],2))
    k=3 if S[L-3-48:L-2:2].mean()>=.8*S[L-2-48:L-1:2].mean() else 2
    M=float(T[L-k]-fel);g=T[:L-k+1][::-1][::2][::-1]-M;g=g[g>.1]
    if g[0]<.7:g=g[1:]
    c=[0.]+[float(x) for x in g];fin=float(T[L]-M)
    json.dump(dict(c=c,mus=M,fin=fin,tot=round(max(fin+.5,J['fin']+.15),2)),open('cortes.json','w'))
Z=json.load(open('cortes.json'));C=Z['c'];MUS=Z['mus'];TOTAL=Z['tot'];FIN=Z['fin']
if len(C)==len(X)-1:X=[x for i,x in enumerate(X) if i!=13]
if len(C)==len(X)+1:X.insert(17,('9829',4.0,1.6,0))
P=[(c,)+x for c,x in zip(C,X)]
if __name__=='__main__':
    print(len(C),len(X),Z['mus'],FIN,TOTAL)
    for p,q in zip(P,C[1:]+[TOTAL]):print(round(p[0],2),round(q-p[0],2),p[1],p[2],' '.join(w for w,t in W if p[0]-.05<=t<q-.05))
