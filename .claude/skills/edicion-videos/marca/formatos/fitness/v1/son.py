import librosa,numpy as np,soundfile as sf,subprocess as sp
SR=48000;P=.4;L=int(40*P*SR);x=np.zeros((L,2))
def rd(p,t,d):return np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-t',str(d),'-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype(float)
def fd(s,a,b):
    s=s.copy();a=int(a*SR);b=int(b*SR);s[:a]*=np.linspace(0,1,a)[:,None];s[-b:]*=np.linspace(1,0,b)[:,None];return s
def put(s,t,g):
    i=int(round(t*SR));s=s[:L-i];x[i:i+len(s)]+=s*g
M='mus/75928.mp3';T0=77.52
m=rd(M,0,100);cut=lambda a,d:m[int(a*SR):int((a+d)*SR)]
put(fd(cut(T0,36*P+.42),.004,.12),0,.8)
put(fd(cut(80.72+.35,1.25),.1,.8),36*P+.35,.8)
def nat(c,t,d,at,pk,a=.004,b=.15):
    s=fd(rd(f'o/{c}.v',t,d),a,b);put(s/np.abs(s).max(),at,pk)
nat('d0995',12.75,.7,0,.75);nat('d0998',2.2,1.7,8*P,.22,.15,.3);nat('x87CF',9.15,1.4,36*P,.25,.1,.6);nat('i8259',40.66,.5,36*P-.05,.45)
sf.write('v1/a.wav',np.clip(x*.75,-1,1),SR)
