import json,os,numpy as np
J=json.load(open('t.json'));W=J['w'];TOTAL=22.6;MUS=47.51  # el golpe final del tema cierra el video
X=[('copy',10.35,1,1),('9841',1.4,1.8,0),('copy',6.05,1.2,0),('9832',0.8,2,0),('copy',0.0,1.05,0),('9824',0.6,2,0),('9825',0.1,1.6,0),
('9827',6.0,1.1,0),('9827',8.0,1.3,0),('9833',1.0,2,0),('9831',0.5,2,0),('9830',0.9,1.2,0),('copy',38.15,1.2,0),('9823',0.2,1.8,0),('copy',12.36,1,1),
('9850',0.4,1.8,0),('9827',2.9,1.3,0),('9834',0.9,2,0),('9830',3.3,1.4,0),('9852',0.6,1.8,0),('9828',0.5,1.6,0),('9839',0.6,1.8,0),('9848',0.4,1.8,0),('9847',0.4,1.8,0),('9837',7.7,1.1,0)]
if not os.path.exists('cortes.json'):
    import librosa
    y,s=librosa.load('eye.mp3',sr=22050);H=128
    o=librosa.onset.onset_strength(y=y,sr=s,hop_length=H);b=librosa.beat.beat_track(onset_envelope=o,sr=s,hop_length=H)[1]
    b=np.array([max(0,i-9)+int(np.argmax(o[max(0,i-9):i+10])) for i in b])*H/s
    L=np.abs(b-69.207).argmin();g=b[:L+1][::-1][::2][::-1]-MUS;g=g[g>.1]   # uno de cada dos pulsos, contando desde el golpe final
    c=[0.]+[float(v) for v in g[1:-1]];print(len(c),'cortes',np.round(c,2),'golpe final',round(g[-1],2))
    json.dump(c,open('cortes.json','w'));json.dump(float(g[-1]),open('final.json','w'))
C=json.load(open('cortes.json'));P=[(c,)+x for c,x in zip(C,X)];assert len(C)==len(X),(len(C),len(X))
