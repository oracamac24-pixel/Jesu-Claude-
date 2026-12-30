import json,subprocess,numpy as np,wave
K='../sfx/sfx/package/';SR=48000;DUR=2398/30
J=json.load(open(K+'sounds.json'));C={s['id']:s for s in (J['sounds'] if isinstance(J,dict) else J)}
F='mechanical-shutter-heavy';G='impact-medium-firm';M='writing-pen-tick';P='foley-paper-slide';B='foley-card-touch'
N=[(.04,G,-9,None,'sync'),(.95,'writing-marker-draw',-17,0.35,'ini')]
CAM=['mechanical-shutter-light','props-page-turn','foley-card-slide','mechanical-slider-light']
N+=[(t+.01,CAM[j%4],(-10,-12,-12,-12)[j%4],(None,.45,.35,.35)[j%4],'sync' if j%4==0 else 'ini') for j,t in enumerate((7.42,11.05,15.32,16.05,26.98,27.70,28.98,46.42,48.42,51.28,52.88,59.30,60.28,61.44))]
N+=[(17.95,'data-countup-short',-20,.62,'ini'),(18.62,'data-number-land',-11,None,'ini')]
N+=[(30.99+j*.06,('foley-card-slide','pop-small-in','foley-card-touch')[j%3],-18,.2,'ini') for j in range(13)]
N+=[(t+.01,'pop-medium-in',-20,None,'ini') for t in(8.32,33.62,33.85,49.45,57.71,61.43,75.11,75.83)]
N+=[(14.42,B,-13,None,'sync'),(18.74,'foley-glass-touch',-17,None,'ini'),(37.11,G,-9,None,'sync'),(42.57,'impact-light-firm',-10,None,'sync'),(43.82,'writing-marker-draw',-17,0.32,'ini'),(54.52,'cinematic-slam-big',-13,.9,'sync'),(54.68,'foley-glass-touch',-17,None,'ini'),(63.57,G,-10,None,'sync'),(64.12,'writing-marker-draw',-17,0.3,'ini'),(64.60,'writing-highlighter',-13,.3,'ini'),
(19.46,P,-17,.4,'ini'),(19.87,'writing-marker-tick',-16,None,'ini'),(21.02,'notification-success-pluck',-20,None,'ini'),(24.51,P,-17,.4,'ini'),(24.72,'writing-marker-draw',-17,.6,'ini'),(25.45,'click-latch-medium',-13,None,'sync'),(40.28,P,-17,.4,'ini'),(40.80,'data-tick',-14,None,'sync'),(41.45,'data-tick',-13,None,'sync'),(44.41,P,-17,.4,'ini'),(44.78,'transform-shrink',-16,None,'ini'),(55.56,P,-17,.4,'ini'),(55.97,'transform-stretch',-15,None,'ini'),(57.37,'transform-stretch',-15,None,'ini'),
(66.20,B,-13,None,'sync'),(67.44,B,-13,None,'sync'),(68.50,'click-latch-medium',-12,None,'sync'),(71.54,'notification-message-out-soft',-15,None,'ini'),(78.70,G,-9,None,'sync'),(79.07,'writing-marker-draw',-18,.5,'ini')]
x=np.zeros(int(DUR*SR)+SR*2)
for t,i,db,mx,modo in N:
    s=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',K+C[i]['file'],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    if modo=='ini':s=s[np.argmax(abs(s)>abs(s).max()*.06):];off=0
    else:off=int((C[i].get('sync') or {}).get('at',0)*SR) or int(np.argmax(abs(s)))
    if mx:s=s[:int(mx*SR)].copy();k=min(int(.05*SR),len(s)//3);s[-k:]*=np.linspace(1,0,k)
    a=int(t*SR)-off
    if a<0:s=s[-a:];a=0
    s=s/abs(s).max()*10**(db/20);x[a:a+len(s)]+=s
w=wave.open('v4/fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x[:int(DUR*SR)],-1,1)*32767).astype('<i2').tobytes());w.close();print(len(N),'sonidos')
