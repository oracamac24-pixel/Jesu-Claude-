# Un sonido por accion. t = segundo en que la accion ya se ve; el punto de sincronia del efecto cae ahi.
import json,subprocess,numpy as np,wave,sys
K='../sfx/sfx/package/';SR=48000;DUR=23.3
C={s['id']:s for s in json.load(open(K+'sounds.json'))['sounds']} if isinstance(json.load(open(K+'sounds.json')),dict) else {s['id']:s for s in json.load(open(K+'sounds.json'))}
N=[ # segundo, efecto, nivel (dB pico), duracion maxima, que pasa
(0.72,'writing-highlighter',-13,.34,'se tacha Baggy','ini'),
(1.97,'foley-card-touch',-13,None,'tarjeta 1','sync'),(2.17,'foley-card-touch',-13,None,'tarjeta 2','sync'),(2.37,'foley-card-touch',-13,None,'tarjeta 3','sync'),
(7.37,'impact-light-firm',-12,None,'cae el titulo Barrel','sync'),
(8.66,'foley-paper-slide',-17,.4,'baja el panel','ini'),
(8.88,'transform-stretch',-16,None,'se ensancha','ini'),
(10.55,'writing-marker-tick',-16,None,'marca la cadera','ini'),(11.21,'writing-marker-tick',-16,None,'marca la rodilla','ini'),
(12.64,'writing-marker-draw',-17,.6,'dibuja la curva','ini'),
(14.37,'impact-medium-firm',-9,None,'aparece el barril','sync'),(14.52,'foley-wood-touch',-13,None,'madera','sync'),
(17.39,'mechanical-shutter-heavy',-9,None,'tu foto','sync'),
(19.43,'foley-card-touch',-12,None,'tarjeta de las zapas','sync'),
(20.86,'foley-paper-touch',-14,None,'tarjeta de proporcion','ini'),
(21.23,'writing-marker-tick',-17,None,'flechas arriba','ini'),(21.84,'transform-stretch',-19,.5,'flechas abajo','ini')]
x=np.zeros(int(DUR*SR)+SR)
for t,i,db,mx,que,modo in N:
    s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',K+C[i]['file'],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    on=np.argmax(abs(s)>abs(s).max()*.06)
    if modo=='ini': s=s[on:]; off=0
    else: off=int((C[i].get('sync') or {}).get('at',0)*SR) or int(np.argmax(abs(s)))
    if mx: s=s[:int(mx*SR)].copy(); k=int(.05*SR); s[-k:]*=np.linspace(1,0,k)
    s=s/abs(s).max()*10**(db/20);a=max(0,int(t*SR)-off);x[a:a+len(s)]+=s
    print(f'{t:6.2f} {que:22s} {i} pico a {(a+np.argmax(abs(s)))/SR-t:+.3f}s')
w=wave.open('fx2.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x[:int(DUR*SR)],-1,1)*32767).astype('<i2').tobytes());w.close()
