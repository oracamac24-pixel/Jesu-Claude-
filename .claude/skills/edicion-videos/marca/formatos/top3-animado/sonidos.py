import numpy as np,wave,subprocess
SR=48000;n=int(23.3*SR);x=np.zeros(n);r=np.random.default_rng(3)
def pon(t,s,v): a=int(t*SR);s=s[:n-a];x[a:a+len(s)]+=s*v
def pop(f=520): t=np.arange(int(.09*SR))/SR;return np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t/.02))))*np.exp(-t/.022)*np.minimum(1,t/.002)
def clic(): t=np.arange(int(.03*SR))/SR;return r.normal(size=len(t))*np.exp(-t/.004)*.5
def sw(d=.38):
    m=int(d*SR);f=np.fft.rfft(r.normal(size=m));q=np.fft.rfftfreq(m,1/SR);f*=np.exp(-((np.log(q+1)-np.log(1400))/.7)**2);s=np.fft.irfft(f,m);return s/abs(s).max()*np.sin(np.pi*np.arange(m)/m)**2
pon(.74,sw(.22),.10)
for k,f in enumerate((440,520,620)): pon(1.98+.2*k,pop(f),.16)
pon(6.90,pop(330),.24);pon(8.05,sw(),.16);pon(8.95,pop(420),.13)
pon(10.48,clic(),.25);pon(11.15,clic(),.25);pon(13.88,pop(260),.26);pon(17.14,clic(),.3);pon(19.28,clic(),.3);pon(20.87,pop(480),.15);pon(21.78,pop(600),.12)
w=wave.open('fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
