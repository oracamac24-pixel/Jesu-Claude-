import wave,numpy as np,subprocess
from scipy.signal import butter,sosfiltfilt
from rend11 import TOT
from voz10 import SEG
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f8').reshape(-1,w.getnchannels())/32768
v=rd('voz/v2.wav')[:,0];m=rd('voz/mus.wav');n=TOT*800;v=np.pad(v,(0,max(0,n-len(v))))[:n];m=m[:n];h=butter(4,300,'high',fs=48000,output='sos')
on=np.zeros(n,bool)
for a,b,o in SEG:on[int(o*48000):int((o+b-a)*48000)]=1
R=lambda x:10*np.log10((x**2).mean())
g=R(sosfiltfilt(h,v)[on])-13.5-R(sosfiltfilt(h,m.mean(1))[on]);print('ganancia musica',round(g,1))
t=np.arange(n)/48000;f=SEG[-1][2]+SEG[-1][1]-SEG[-1][0]-.25;D=n/48000
db=np.interp(t,[0,4.98,5.3,f,f+.5,D],[g,g,g,g,g+7,g+7]);fa=np.clip((D-t)/1.1,0,1)*np.clip(t/.03,0,1)
y=m*(10**(db/20)*fa)[:,None]+v[:,None];w=wave.open('voz/mix.wav','wb');w.setparams((2,2,48000,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());print('pico',abs(y).max())
