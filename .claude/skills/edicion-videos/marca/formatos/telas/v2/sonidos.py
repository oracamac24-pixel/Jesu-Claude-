import json,subprocess,numpy as np,wave,re
K='../sfx/sfx/package/';SR=48000;DUR=2042/30
J=json.load(open(K+'sounds.json'));C={s['id']:s for s in (J['sounds'] if isinstance(J,dict) else J)}
N=[(.03,'impact-medium-soft',-10,None,'sync'),(.06,'props-scissors',-13,.35,'ini'),(.22,'foley-fabric-touch',-12,None,'ini'),(.48,'foley-fabric-touch',-12,None,'ini'),(.42,'writing-pencil-write',-20,.4,'ini'),(1.72,'foley-fabric-slide',-16,.3,'ini')]
FOT=[4.03,7.92,18.30,19.76,23.10,33.72,34.38,37.367,39.62,40.36,44.55,50.05,51.02,55.06,56.60,59.14,60.72]
for j,t in enumerate(FOT):
    N+=[(t+.01,('foley-fabric-touch','foley-fabric-slide','click-clap-soft','foley-paper-touch')[j%4],(-10,-13,-14,-12)[j%4],.4,'ini'),(t+.05,'mechanical-ratchet-light',-23,.32,'ini')]
for t in(12.12,15.72,21.73,28.20,36.17,43.12,52.66,66.60):N.append((t,'swipe-medium-soft',-20,.35,'ini'))
N+=[(11.42,'impact-light-soft',-9,None,'sync'),(11.60,'click-snap-medium',-18,None,'ini'),(12.24,'foley-wood-touch',-12,None,'sync'),(13.6,'mechanical-ratchet-light',-19,.9,'ini'),(15.11,'writing-pencil-draw',-19,.3,'ini'),(15.92,'foley-fabric-slide',-15,.5,'ini'),(17.0,'swish-soft',-17,None,'ini'),(22.42,'pop-medium-bubble',-19,None,'ini'),(25.18,'pop-small-bubble',-19,None,'ini'),(25.62,'data-decrease-short',-22,.55,'ini'),(27.29,'click-snap-firm',-17,None,'sync'),(28.55,'props-splash',-15,.55,'ini'),(28.82,'shimmer-short-soft',-21,.5,'ini'),(29.64,'click-clip-medium',-15,None,'ini'),(30.38,'transform-deflate',-15,.5,'ini'),(32.87,'impact-medium-soft',-9,None,'sync'),(33.03,'writing-pencil-write',-19,.4,'ini'),(36.4,'click-latch-soft',-13,None,'sync'),(36.63,'writing-marker-tick',-16,None,'ini'),(37.93,'impact-light-soft',-12,None,'sync'),(41.88,'foley-fabric-slide',-14,.55,'ini'),(42.46,'foley-fabric-touch',-14,None,'ini'),(43.2,'props-drip',-14,None,'ini'),(43.42,'props-drip',-17,None,'ini'),(43.78,'swish-soft',-17,None,'ini'),(46.76,'shimmer-short-sparkle',-18,.8,'ini'),(48.81,'impact-heavy-soft',-9,None,'sync'),(48.98,'click-snap-medium',-18,None,'ini'),(53.0,'transform-stretch',-17,.5,'ini'),(53.6,'whoosh-slow-soft',-17,1.0,'ini'),(57.80,'writing-pencil-draw',-18,None,'ini'),(66.76,'foley-glass-slide',-18,.5,'ini'),(61.64,'impact-medium-soft',-10,None,'sync'),(61.85,'writing-pencil-write',-19,.4,'ini'),(62.60,'impact-light-soft',-12,None,'sync'),(62.70,'foley-paper-slide',-15,.6,'ini'),(67.16,'writing-pencil-draw',-18,.35,'ini')]
x=np.zeros(int(DUR*SR)+SR*3)
for t,i,db,mx,modo in N:
    s=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',K+C[i]['file'],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    if modo=='ini':s=s[np.argmax(abs(s)>abs(s).max()*.06):];off=0
    else:off=int((C[i].get('sync') or {}).get('at',0)*SR) or int(np.argmax(abs(s)))
    if mx:s=s[:int(mx*SR)].copy();k=min(int(.06*SR),len(s)//3);s[-k:]*=np.linspace(1,0,k)
    a=int(t*SR)-off
    if a<0:s=s[-a:];a=0
    s=s/abs(s).max()*10**(db/20);x[a:a+len(s)]+=s
w=wave.open('fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x[:int(DUR*SR)],-1,1)*32767).astype('<i2').tobytes());w.close();print(len(N),'sonidos')
