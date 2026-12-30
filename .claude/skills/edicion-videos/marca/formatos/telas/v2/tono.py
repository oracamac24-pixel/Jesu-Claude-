import wave,numpy as np,librosa,json
D=json.load(open('tr.json'))
def go(n,a,b):
    w=wave.open(f'wav/{n}-16.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768;y=x[int(a*16000):int(b*16000)]
    f,v,_=librosa.pyin(y,fmin=65,fmax=350,sr=16000,frame_length=1024,hop_length=160);r=librosa.feature.rms(y=y,frame_length=1024,hop_length=160)[0];t=a+np.arange(len(f))/100
    print('==',n,'mediana',round(np.nanmedian(f)),'Hz')
    for s,e,p in D[n]:
        q=(t>=s)&(t<e)&~np.isnan(f)
        if q.sum()>3:
            g=f[q];print(f'  {p:12s} {s:.2f} ini {np.median(g[:4]):.0f} fin {np.median(g[-4:]):.0f}  vol {20*np.log10(r[(t>=s)&(t<e)].max()):.0f}')
    q=~np.isnan(f);print('  ultimo 0,5 s:',[int(z) for z in f[q&(t>b-.75)][::5]])
go('1466',1.2,3.95);go('1467',.8,3.75);go('1468',.8,3.85);go('1464',.85,5.9)
