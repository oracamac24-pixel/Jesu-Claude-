# saca todos los silencios de la grabacion, tambien entre palabras, sin estirar ni acelerar
import wave,numpy as np
w=wave.open('voz/v48.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')
FIN={6.2,8.2,11.0,15.7,19.5,23.5,25.3,27.5}          # cierres de frase: respiro minimo
def tramos():
    h=240;r=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))/32768+1e-6);on=(r>-52);L=[];s=None
    for i,v in enumerate(np.r_[on,False]):
        if v and s is None:s=i
        if not v and s is not None:L.append([s*.005,i*.005]);s=None
    M=[]
    for a,b in L:
        if M and a-M[-1][1]<.10:M[-1][1]=b
        else:M.append([a,b])
    return [t for t in M if t[1]-t[0]>.05 and 1<t[0]<29.4]
T=tramos();SEG=[];o=.03
for i,(a,b) in enumerate(T):
    A,B=a-.025,b+.045;SEG.append((A,B,o));n=T[i+1][0]-b if i+1<len(T) else 0
    cierre=any(abs(b-q)<.2 for q in FIN);p=min(n,.17 if cierre else .09);o+=B-A+p-.07
def out(t):
    for a,b,q in SEG:
        if a-.03<=t<=b+.03:return q+t-a
if __name__=='__main__':
    y=np.zeros(int((SEG[-1][2]+4)*48000),'f4')
    for a,b,q in SEG:
        s=x[int(a*48000):int(b*48000)].copy();n=480;r=np.linspace(0,1,n);s[:n]*=r;s[-n:]*=r[::-1];i=int(q*48000);y[i:i+len(s)]+=s
    w=wave.open('voz/ed.wav','wb');w.setparams((1,2,48000,0,'NONE',''));w.writeframes(y.astype('<i2').tobytes())
    for i,(a,b) in enumerate(T):print(f'{a:.2f}-{b:.2f} pausa original {T[i+1][0]-b if i+1<len(T) else 0:.2f} -> sale en {SEG[i][2]:.2f}')
    from rend8 import seg;print('fin voz',SEG[-1][2]+SEG[-1][1]-SEG[-1][0]);print([(n,round(seg(2+n*.5-.5),2)) for n in range(25,60)])
