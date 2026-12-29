import librosa,numpy as np,sys,json,os
from multiprocessing import Pool
C=json.load(open('cand.json'))
def f(n):
    p=n if '/' in n else f'mp/{n}.mp3'
    y,s=librosa.load(p,sr=22050,duration=150);S=np.abs(librosa.stft(y,hop_length=512))
    q=librosa.fft_frequencies(sr=s);o=librosa.onset.onset_strength(S=librosa.power_to_db(librosa.feature.melspectrogram(S=S**2,sr=s,fmin=250)),sr=s)
    t,b=librosa.beat.beat_track(onset_envelope=o,sr=s);t=float(np.atleast_1d(t)[0]);d=np.diff(b)*512/s
    on=np.mean([o[max(0,i-1):i+2].max() for i in b]);r=on/np.median(o)
    agud=(S[q>300]**2).sum()/(S**2).sum()
    # mejor ventana de 22.4s: golpes marcados
    fr=int(22.4*s/512);bs=np.array([o[max(0,i-1):i+2].max() for i in b]);best=max(((bs[(b>=a)&(b<a+fr)].mean() if ((b>=a)&(b<a+fr)).any() else 0),a*512/s) for a in range(0,max(1,len(o)-fr),43))
    return n,round(t),round(d.std()/d.mean(),3),round(float(r),1),round(float(agud),2),round(best[0],1),round(best[1],1)
N=['SWINGIN','27127','27129','131333','131336','127935','50882','111139','111332','50971','50991','111142','50890','110786','73657','132973']
import glob
N+=glob.glob('bb/*.mp3')
if __name__=='__main__':
    with Pool(4) as p:
        print('tema | bpm | irregularidad | golpe/fondo | agudos | mejor ventana')
        for r in p.imap(f,N):print(*r[1:],r[0],C.get(r[0],{}).get('title','')[:30])
