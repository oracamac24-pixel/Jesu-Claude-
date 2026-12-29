import json,os,numpy as np
J=json.load(open('t.json'));W=J['w'];TOTAL=22.4
MUS_FIN=104.45;MUS=MUS_FIN-22.0   # el ultimo golpe del tema cae con el final
def at(w,n=0):return [t for x,t in W if x==w][n]
# ancla (palabra), clip, desde, velocidad, espejo
Q=[(0,'copy',10.25,1.0,1),(at('Village'),'9841',1.2,2.0,0),(at('con'),'9848',0.4,2.0,0),
(at('Armás'),'copy',0.0,1.0,0),(at('cuantas'),'9824',0.6,2.2,0),(at('prendas'),'9825',2.0,1.0,0),(at('menos'),'9827',8.2,0.9,0),
(at('Además'),'9833',1.0,2.2,0),(at('3'),'9850',1.6,1.8,0),(at('envío'),'9852',1.6,2.2,0),(at('desde'),'9835',1.2,2.0,0),
(at('Si'),'copy',12.33,0.8,1),(at('escribinos'),'9842',0.3,1.5,0),
(at('Te'),'9853',0.6,1.8,0),(at('o'),'9828',0.3,1.5,0),(at('Gracias'),'9847',0.3,1.8,0),(at('y',4),'9837',7.7,1.4,0)]
if not os.path.exists('cortes.json'):
    import librosa
    y,s=librosa.load('osaka.mp3',sr=22050);b=librosa.beat.beat_track(y=y,sr=s,units='time')[1]
    g=np.sort(np.r_[b,(b[1:]+b[:-1])/2])-MUS
    c=[0.]+[float(g[np.abs(g-q[0]).argmin()]) for q in Q[1:]]
    json.dump(c,open('cortes.json','w'));print('corrimiento max',max(abs(a-q[0]) for a,q in zip(c,Q)))
C=json.load(open('cortes.json'));P=[(c,)+q[1:] for c,q in zip(C,Q)]
