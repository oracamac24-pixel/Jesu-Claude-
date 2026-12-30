import json,subprocess,numpy as np,wave
K='../sfx/sfx/package/';SR=48000;DUR=2398/30
J=json.load(open(K+'sounds.json'));C={s['id']:s for s in (J['sounds'] if isinstance(J,dict) else J)}
F='mechanical-shutter-heavy';G='impact-medium-firm';M='writing-pen-tick';P='foley-paper-slide';B='foley-card-touch'
N=[(.04,G,-9,None,'sync'),(.95,'writing-marker-draw',-17,.35,'ini')]
N+=[(t+.01,F,-10,None,'sync') for t in(7.42,11.05,15.32,16.05,26.98,27.70,28.98,31.06,31.76,46.42,48.42,51.28,52.88,59.30,60.28,61.44)]
N+=[(14.42,B,-13,None,'sync'),(18.14,G,-9,None,'sync'),(18.74,'writing-marker-draw',-17,.32,'ini'),(37.11,G,-9,None,'sync'),(42.57,G,-9,None,'sync'),(43.82,'writing-marker-draw',-17,.32,'ini'),(54.52,G,-9,None,'sync'),(54.68,'writing-marker-draw',-17,.32,'ini'),(63.57,G,-10,None,'sync'),(64.12,'writing-marker-draw',-18,.3,'ini'),(64.60,'writing-highlighter',-13,.3,'ini'),
(19.46,P,-17,.4,'ini'),(19.87,'writing-marker-tick',-16,None,'ini'),(21.02,'notification-success-pluck',-20,None,'ini'),(24.51,P,-17,.4,'ini'),(24.72,'writing-marker-draw',-17,.6,'ini'),(25.45,'click-latch-medium',-13,None,'sync'),(40.28,P,-17,.4,'ini'),(40.80,'data-tick',-14,None,'sync'),(41.45,'data-tick',-13,None,'sync'),(44.41,P,-17,.4,'ini'),(44.78,'transform-shrink',-16,None,'ini'),(55.56,P,-17,.4,'ini'),(55.97,'transform-stretch',-15,None,'ini'),(57.37,'transform-stretch',-15,None,'ini'),
(66.20,B,-13,None,'sync'),(67.44,B,-13,None,'sync'),(68.50,'click-latch-medium',-12,None,'sync'),(71.54,'notification-message-out-soft',-15,None,'ini'),(78.70,G,-9,None,'sync'),(79.07,'writing-marker-draw',-18,.5,'ini')]
x=np.zeros(int(DUR*SR)+SR*2)
for t,i,db,mx,modo in N:
    s=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',K+C[i]['file'],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    if modo=='ini':s=s[np.argmax(abs(s)>abs(s).max()*.06):];off=0
    else:off=int((C[i].get('sync') or {}).get('at',0)*SR) or int(np.argmax(abs(s)))
    if mx:s=s[:int(mx*SR)].copy();k=int(.05*SR);s[-k:]*=np.linspace(1,0,k)
    a=int(t*SR)-off
    if a<0:s=s[-a:];a=0
    s=s/abs(s).max()*10**(db/20);x[a:a+len(s)]+=s
w=wave.open('fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x[:int(DUR*SR)],-1,1)*32767).astype('<i2').tobytes());w.close();print(len(N),'sonidos')
