import json,subprocess,numpy as np,wave
K='../../sfx/sfx/package/';SR=48000;J=json.load(open(K+'sounds.json'));C={s['id']:s for s in (J['sounds'] if isinstance(J,dict) else J)}
TL=[('a',0,49),('b',536,42),('c',917,54),('d',1104,24),('D',None,33),('e',1271,61),('f',1633,37),('g',1756,132)]
def rd(p,sr=SR):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
v=rd('../F/corte.mp4');x=np.zeros(432*1600);p=0;B={}
for k,a,n in TL:
    B[k]=p/30
    if a is not None:
        s=v[a*1600:(a+n)*1600].copy();h=480;s[:h]*=np.linspace(0,1,h);s[-h:]*=np.linspace(1,0,h);x[p*1600:p*1600+len(s)]+=s
    p+=n
N=[(B['a']+.05,'cinematic-slam-big',-13,.9),(B['a']+.95,'foley-glass-touch',-17,None),(B['b']+.02,'data-countup-short',-19,.72),(B['b']+.75,'data-number-land',-11,None)]
N+=[(B['c']+.1+j*.07,('foley-card-slide','pop-small-in','foley-card-touch')[j%3],-17,.2) for j in range(13)]
N+=[(B['D']+.01,'mechanical-shutter-light',-9,None),(B['D']+.27,'writing-pencil-draw',-14,.45),(B['e']+.01,'pop-large-in',-13,None),(B['f']+.01,'props-page-turn',-9,.6),(B['f']+.12,'foley-paper-slide',-13,.4),
(B['g']+.82,'shimmer-short-soft',-19,None),(B['g']+2.16,'transform-inflate',-15,None),(B['g']+2.88,'move-spring',-17,None),(B['g']+3.98,'click-clap-soft',-13,None)]
for t,i,db,mx in N:
    s=rd(K+C[i]['file']);s=s[np.argmax(abs(s)>abs(s).max()*.06):]
    if mx:s=s[:int(mx*SR)].copy();k=min(2400,len(s)//3);s[-k:]*=np.linspace(1,0,k)
    a=int(t*SR);s=(s/abs(s).max()*10**(db/20))[:len(x)-a];x[a:a+len(s)]+=s
w=wave.open('ef.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
