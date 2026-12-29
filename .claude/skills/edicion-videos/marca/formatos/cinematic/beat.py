# Beat original a 94,6 bpm: un pulso = 19 cuadros exactos del video
import numpy as np,subprocess,glob,json,wave
SR=48000;FR=1001/30000;B=19*FR;N=494;D=N*FR
P=glob.glob('mus/x_super*/package')[0];K='../sfx/sfx/package/';J=json.load(open(K+'sounds.json'));J={s['id']:s for s in (J['sounds'] if isinstance(J,dict) else J)}
C={}
def lee(f,r=1.0):
    if (f,r) in C: return C[f,r]
    p=(glob.glob(f'{P}/**/{f}.flac',recursive=True) or [K+J[f]['file'] if f in J else f])[0]
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-af',f'asetrate={int(SR*r)},aresample={SR}' if 0 else 'aresample=48000','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype(float)
    if r!=1: n=int(len(a)/r);x=np.linspace(0,len(a)-1,n);a=np.stack([np.interp(x,np.arange(len(a)),a[:,c]) for c in (0,1)],1)
    a=a/(abs(a).max()+1e-9);C[f,r]=a;return a
def lp(a,fc): X=np.fft.rfft(a,axis=0);f=np.fft.rfftfreq(len(a),1/SR)[:,None];return np.fft.irfft(X/(1+(f/fc)**4),len(a),axis=0)
def hp(a,fc): X=np.fft.rfft(a,axis=0);f=np.fft.rfftfreq(len(a),1/SR)[:,None];return np.fft.irfft(X*(f/fc)**4/(1+(f/fc)**4),len(a),axis=0)
T=int((D+1)*SR);bus={k:np.zeros((T,2)) for k in('mus','bat','bajo','fx')}
def pon(b,a,t,db=0,pan=0,mx=None,ini=True,out=.02):
    if ini: a=a[np.argmax(abs(a).max(1)>.05):]
    if mx: a=a[:int(mx*SR)].copy();k=min(int(out*SR),len(a));a[-k:]*=np.linspace(1,0,k)[:,None]
    i=int(round(t*SR));
    if i<0:a=a[-i:];i=0
    a=a[:T-i];bus[b][i:i+len(a)]+=a*10**(db/20)*np.array([min(1,1-pan),min(1,1+pan)])
b=lambda x:x*B
sw=.06 # swing
g=lee('guit_em9')
for k,(t0,l) in enumerate([(0,8),(8,8),(16,8)]): pon('mus',lp(g,2600) if k==0 else g,b(t0),-7 if k else -6,0,b(l)+.05,out=.12)
pon('mus',g,b(24),-8,0,None)
v=lee('vinyl_hiss');[pon('mus',v,s,-27,0,None,False) for s in np.arange(0,D-1.5,len(v)/SR*.98)]
pon('mus',lee('ambi_choir'),b(16),-17);pon('mus',lee('ambi_choir'),b(20),-18)
# bateria: entra liviana en el compas 2, entera desde el golpe (pulso 8)
def bat(t0,n,full=True):
    for c in range(n):
        for p in ([0,2.5] if full else [0]): pon('bat',lee('bd_fat'),b(t0+4*c+p),-4)
        if full and c%2: pon('bat',lee('bd_fat'),b(t0+4*c+3.5+sw),-8)
        for p in (1,3): pon('bat',lee('drum_snare_hard'),b(t0+4*c+p),-8);pon('bat',lee('perc_snap'),b(t0+4*c+p),-13)
        for h in range(8): pon('bat',hp(lee('drum_cymbal_closed'),3000),b(t0+4*c+h*.5+(sw if h%2 else 0)),-19 if h%2 else -16,.15 if h%2 else -.15,.12)
for h in range(8): pon('bat',hp(lee('drum_cymbal_closed'),3000),b(4+h*.5+(sw if h%2 else 0)),-20,.1,.1)
pon('bat',lee('bd_fat'),b(4),-7);pon('bat',lee('bd_fat'),b(5.5),-9)
for i,x in enumerate(np.arange(6,7.5,.25)): pon('bat',lee('drum_snare_soft'),b(x),-20+i*1.7)
bat(8,4);
pon('bat',lee('bd_fat'),b(24),-4)
# bajo en Mi menor
def nota(m,l):
    t=np.arange(int(l*SR))/SR;f=440*2**((m-69)/12);x=np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t);x=np.tanh(1.4*x)*np.minimum(1,t/.006)*np.exp(-t*1.1);k=int(.03*SR);x[-k:]*=np.linspace(1,0,k);return np.stack([x,x],1)
for c in range(4):
    for p,l,m in [(0,1.3,28),(1.5,.4,28),(2.5,.8,31 if c%2==0 else 33),(3.5,.45,35 if c%2 else 26)]: pon('bajo',nota(m,b(l)),b(8+4*c+p),-9,ini=False)
pon('bajo',nota(28,2.4),b(24),-9,ini=False)
# efectos pegados a lo que se ve
rev=lee('drum_cymbal_hard')[::-1][-int(b(2)*SR):];pon('fx',rev,b(8)-len(rev)/SR,-13,ini=False)
pon('fx',lee('misc_cineboom'),b(8),-12,mx=2.5,out=.8);pon('fx',lee('drum_cymbal_hard'),b(8),-17,mx=2,out=1)
pon('fx',lee('drum_cymbal_soft'),b(16),-17,mx=2,out=1);pon('fx',lee('misc_cineboom'),b(16),-16,mx=2,out=.8)
json.dump(dict(B=B),open('beat.json','w'))
F=json.load(open('fx.json')) if glob.glob('fx.json') else []
for fr,i,db,mx in F:
    a=lee(i)
    if i.startswith('amb'): pass
    pon('fx',a,fr*FR,db+4,0,mx,out=min(.4,mx*.3) if mx else .05)
# el bombo empuja un poco la musica
duck=np.ones(T)
for p in [8+4*c+q for c in range(4) for q in(0,2.5)]+[24]:
    i=int(b(p)*SR);n=int(.22*SR);duck[i:i+n]=np.minimum(duck[i:i+n],.5+.5*np.linspace(0,1,n))
m=(bus['mus']+bus['bajo']*.9)*duck[:,None]+bus['bat']+bus['fx'];m=np.tanh(m*1.25)/1.1
m=m[:int(D*SR)];k=int(.9*SR);m[-k:]*=np.linspace(1,0,k)[:,None]**1.3
w=wave.open('musica.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close()
r=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
for z in range(6): i,j=int(b(4*z)*SR),int(b(4*z+4)*SR);print('compas',z+1,{k:r(q[i:j]) for k,q in bus.items()},'total',r(m[i:j]))
print('guitarra dura',len(g)/SR,'compas',b(4))
