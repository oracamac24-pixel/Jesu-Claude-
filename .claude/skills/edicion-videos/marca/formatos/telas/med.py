import wave,numpy as np,glob,json
for f in sorted(glob.glob('wav/1*-48.wav')):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768
    k=480;d=20*np.log10(np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1))+1e-7)
    on=np.where(d>-48)[0];S=[];
    for i in on:
        if S and i-S[-1][1]<=14:S[-1][1]=i
        else:S.append([i,i])
    print(f[4:8],'piso',round(np.percentile(d,5)),[(a/100,(b+1)/100,round(d[a:b+1].max())) for a,b in S])
