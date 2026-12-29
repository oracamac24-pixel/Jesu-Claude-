import subprocess,numpy as np,librosa,json
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','60days.m4a','-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,'f4')
o=librosa.onset.onset_strength(y=x,sr=22050,hop_length=256)
t,b=librosa.beat.beat_track(onset_envelope=o,sr=22050,hop_length=256,units='time',start_bpm=80)
print('bpm',t,len(b),np.round(b[:12],2),'reg',np.std(np.diff(b)).round(3))
S=np.abs(librosa.stft(x,n_fft=2048,hop_length=256));f=librosa.fft_frequencies(sr=22050);lo=S[f<120].sum(0);
fr=lambda t:int(t*22050/256)
print('grave por pulso',[int(lo[max(0,fr(q)-3):fr(q)+8].max()) for q in b])
r=librosa.feature.rms(y=x,hop_length=22050)[0];print('energia/s',(r*100).round().astype(int))
print('grave/s',[int(lo[fr(k):fr(k+1)].mean()) for k in range(int(len(x)/22050))])
json.dump(list(map(float,b)),open('beats.json','w'))
