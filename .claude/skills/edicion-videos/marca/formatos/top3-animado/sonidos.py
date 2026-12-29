# Un sonido por accion. t = segundo en que la accion ya se ve; el punto de sincronia del efecto cae ahi.
import json,subprocess,numpy as np,wave,sys
K='../sfx/sfx/package/';SR=48000;DUR=68.167
C={s['id']:s for s in json.load(open(K+'sounds.json'))['sounds']} if isinstance(json.load(open(K+'sounds.json')),dict) else {s['id']:s for s in json.load(open(K+'sounds.json'))}
N=[ # segundo, efecto, nivel (dB pico), duracion maxima, que pasa
(0.72,'writing-highlighter',-13,.34,'se tacha Baggy','ini'),
(1.97,'foley-card-touch',-13,None,'tarjeta 1','sync'),(2.17,'foley-card-touch',-13,None,'tarjeta 2','sync'),(2.37,'foley-card-touch',-13,None,'tarjeta 3','sync'),
(8.66,'foley-paper-slide',-17,.4,'baja el panel','ini'),
(8.88,'transform-stretch',-16,None,'se ensancha','ini'),
(10.55,'writing-marker-tick',-16,None,'marca la cadera','ini'),(11.21,'writing-marker-tick',-16,None,'marca la rodilla','ini'),
(12.64,'writing-marker-draw',-17,.6,'dibuja la curva','ini'),
(14.37,'impact-medium-firm',-9,None,'aparece el barril','sync'),(14.52,'foley-wood-touch',-13,None,'madera','sync'),
(24.58,'impact-light-firm',-15,None,'titulo pinzado','sync'),
(26.96,'foley-paper-slide',-17,.4,'baja el panel','ini'),(27.37,'writing-marker-draw',-17,.5,'dibuja las pinzas','ini'),(28.52,'transform-stretch',-16,None,'se ensancha','ini'),(29.18,'writing-marker-draw',-17,.4,'lineas rectas','ini'),
(31.27,'foley-fabric-slide',-15,.6,'video caminando','ini'),
(41.92,'impact-light-firm',-15,None,'titulo bootcut','sync'),
(42.88,'foley-paper-slide',-17,.4,'baja el panel','ini'),(44.12,'transform-shrink',-16,None,'se ajusta','ini'),(46.26,'transform-stretch',-15,None,'se abre abajo','ini'),
(55.97,'foley-card-touch',-13,None,'tarjeta 1','sync'),(56.14,'foley-card-touch',-13,None,'tarjeta 2','sync'),(56.31,'foley-card-touch',-13,None,'tarjeta 3','sync'),(58.02,'foley-card-touch',-13,None,'tarjeta chupin','sync'),
(62.95,'click-latch-medium',-12,None,'se guarda','sync'),(65.32,'notification-message-out-soft',-15,None,'se envia','ini'),(67.52,'writing-highlighter',-13,.34,'se tacha Baggys','ini'),
(7.37,'mechanical-shutter-heavy',-10,None,'barrel','sync'),
(15.45,'mechanical-shutter-heavy',-10,None,'barrel3','sync'),
(17.39,'mechanical-shutter-heavy',-10,None,'cuerpo','sync'),
(19.43,'mechanical-shutter-heavy',-10,None,'zapas bajas','sync'),
(21.73,'mechanical-shutter-light',-12,None,'duo a','sync'),
(22.47,'mechanical-shutter-light',-12,None,'duo b','sync'),
(24.45,'mechanical-shutter-heavy',-10,None,'pinzado','sync'),
(29.91,'mechanical-shutter-light',-12,None,'pinzado 2','sync'),
(36.37,'mechanical-shutter-heavy',-10,None,'mocasin','sync'),
(37.27,'mechanical-shutter-heavy',-10,None,'zapa','sync'),
(41.01,'mechanical-shutter-light',-12,None,'duo a','sync'),
(41.41,'mechanical-shutter-light',-12,None,'duo b','sync'),
(41.81,'mechanical-shutter-heavy',-10,None,'bootcut','sync'),
(47.71,'mechanical-shutter-light',-12,None,'ancho','sync'),
(49.55,'mechanical-shutter-heavy',-10,None,'botas','sync'),
(61.21,'mechanical-shutter-light',-12,None,'g1','sync'),
(61.46,'mechanical-shutter-light',-12,None,'g2','sync'),
(61.83,'mechanical-shutter-light',-12,None,'g3','sync'),
(62.08,'mechanical-shutter-light',-12,None,'g4','sync'),
(32.89,'foley-fabric-slide',-15,.6,'video look','ini'),(18.21,'mechanical-shutter-light',-12,None,'duo b','sync'),(35.61,'foley-fabric-slide',-15,.6,'video ascensor','ini'),(33.75,'foley-fabric-touch',-16,None,'cambia de toma','sync'),(52.07,'foley-fabric-slide',-14,.8,'video botamanga','ini'),
]+{'A':[(4.19,'impact-medium-firm',-8,None,'sello 2027','sync')],'B':[(4.24,'boom-hit-medium',-9,None,'sube 2027','sync')],'C':[(3.8,'data-tick',-12,None,'2025','sync'),(4.01,'data-tick',-12,None,'2026','sync'),(4.29,'data-number-land',-9,None,'2027','ini')]}[sys.argv[1]]
x=np.zeros(int(DUR*SR)+SR)
for t,i,db,mx,que,modo in N:
    s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',K+C[i]['file'],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    on=np.argmax(abs(s)>abs(s).max()*.06)
    if modo=='ini': s=s[on:]; off=0
    else: off=int((C[i].get('sync') or {}).get('at',0)*SR) or int(np.argmax(abs(s)))
    if mx: s=s[:int(mx*SR)].copy(); k=int(.05*SR); s[-k:]*=np.linspace(1,0,k)
    s=s/abs(s).max()*10**(db/20);a=max(0,int(t*SR)-off);x[a:a+len(s)]+=s
    print(f'{t:6.2f} {que:22s} {i} pico a {(a+np.argmax(abs(s)))/SR-t:+.3f}s')
w=wave.open('fx7'+sys.argv[1]+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x[:int(DUR*SR)],-1,1)*32767).astype('<i2').tobytes());w.close()
