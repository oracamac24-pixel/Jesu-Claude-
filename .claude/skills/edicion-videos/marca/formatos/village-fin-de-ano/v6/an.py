import librosa,numpy as np,json,sys
sys.path.insert(0,'..')
y,s=librosa.load('groove.mp3',sr=22050);H=256;D=len(y)/s
o=librosa.onset.onset_strength(y=y,sr=s,hop_length=H);t,b=librosa.beat.beat_track(onset_envelope=o,sr=s,hop_length=H)
b=np.array([max(0,i-4)+int(np.argmax(o[max(0,i-4):i+5])) for i in b]);T=b*H/s;S=o[b]
print(t,D);np.save('T.npy',T);np.save('S.npy',S)
S2=np.abs(librosa.stft(y))**2;f=librosa.fft_frequencies(sr=s);mel=S2[(f>400)&(f<4000)].sum(0);lo=S2[f<250].sum(0);c=s/512
print('t:rms/medios/graves', [(i,int(20*np.log10(np.sqrt((y[i*s:(i+10)*s]**2).mean())+1e-6)),int(10*np.log10(mel[int(i*c):int((i+10)*c)].mean())),int(10*np.log10(lo[int(i*c):int((i+10)*c)].mean()))) for i in range(0,int(D)-9,10)])
Q=[]
for i in range(len(T)-52):
    j=np.arange(i,i+52,2);d=np.diff(T[j]);Q.append((round(float(S[j].mean()-.5*S[j+1].mean()),2),round(float(S[j].mean()),1),round(float(T[i]),2),round(float(d.std()),3)))
u=[]
for q in sorted(Q,reverse=True):
    if all(abs(q[2]-w[2])>12 for w in u):u.append(q)
print(u[:8]);print('final',[(round(float(a),1),int(20*np.log10(np.sqrt((y[int(a*s):int((a+.3)*s)]**2).mean())+1e-6))) for a in np.arange(D-14,D-.3,.4)],T[-6:].round(2),S[-6:].round(1))
