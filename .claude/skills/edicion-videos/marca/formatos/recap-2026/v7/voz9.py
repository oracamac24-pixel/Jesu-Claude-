# cada frase entera, sin estirar: (desde, hasta, en que segundo del video empieza)
SEG=[(1.30,6.50,.06),(6.95,11.25,5.29),(12.38,15.80,9.71),(15.84,17.75,13.42),(17.76,19.62,15.38),(20.12,23.64,17.47),(23.80,25.50,21.15),(25.88,27.58,23.10),(27.67,29.45,25.33)]
def out(t):   # tiempo de la grabacion -> tiempo del video
    for a,b,o in SEG:
        if a-.01<=t<=b+.01:return o+t-a
    raise ValueError(t)
if __name__=='__main__':
    import wave,numpy as np
    w=wave.open('voz/v48.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4');y=np.zeros(int(28.6*48000),'f4')
    for a,b,o in SEG:
        s=x[int(a*48000):int(b*48000)].copy();n=960;r=np.linspace(0,1,n);s[:n]*=r;s[-n:]*=r[::-1];i=int(o*48000);y[i:i+len(s)]+=s
    w=wave.open('voz/ed.wav','wb');w.setparams((1,2,48000,0,'NONE',''));w.writeframes(y.astype('<i2').tobytes())
