# reordena bloques ya renderizados: voz, sonidos y cuadros. uso: orden.py nombre a-b a-b ... (cuadros)
import sys,json,re,wave,subprocess,numpy as np
SR=48000;nom=sys.argv[1];B=[tuple(map(int,q.split('-'))) for q in sys.argv[2:]]
P=json.load(open('F/plan.json'));C=[round(c*30) for c in P['cortes']];pos=[];p=0
for a,b in B:pos.append(p);p+=b-a
N=p
def mapa(n):
    for (a,b),q in zip(B,pos):
        if a<=n<b:return n-a+q
def au(n):
    w=wave.open(f'wav/{n}-48.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768
m=np.zeros((N+60)*1600,'f4');orden=[]
for (n,a,b),c in zip(P['tramos'],C):
    q=mapa(c)
    if q is None:continue
    e0=.02 if q else 0;x=au(n)[int((a-e0)*SR):int(b*SR)].copy();u,w=int(.015*SR),int(.05*SR);x[:u]*=np.linspace(0,1,u);x[-w:]*=np.linspace(1,0,w);o=int((q/30-e0)*SR);m[o:o+len(x)]+=x;orden.append((round(q/30,2),n))
m[:N*1600].tofile(f'F/{nom}.raw');print(nom,N/30,sorted(orden))
s=open('sonidos.py').read();s=s.replace('DUR=2042/30',f'DUR={N}/30').replace("wave.open('fx.wav'",f"wave.open('fx-{nom}.wav'")
s=s.replace('x=np.zeros(',f"BL={B};PO={pos}\ndef mp(t):\n    for (a,b),q in zip(BL,PO):\n        if a/30-.05<=t<b/30-.05:return t-a/30+q/30\nN=[(mp(z[0]),)+z[1:] for z in N if mp(z[0]) is not None]\nx=np.zeros(",1)
exec(compile(s,'son','exec'),{})
open(f'F/{nom}.txt','w').writelines(f"file '../out/{i:04d}.jpg'\nduration 0.033333333\n" for a,b in B for i in range(a,b))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-r','30','-f','concat','-safe','0','-i',f'F/{nom}.txt','-f','f32le','-ar','48000','-ac','1','-i',f'F/{nom}.raw','-i',f'fx-{nom}.wav','-filter_complex',f'[0:v]settb=1/30,setpts=N,scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1[v];[1:a]loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[a];[a][2:a]amix=inputs=2:normalize=0,volume=1.4dB,alimiter=limit=0.84:level=0,aresample=48000[m]','-map','[v]','-map','[m]','-r','30','-c:v','libx264','-preset','medium','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ac','2','-t',f'{N/30:.4f}','-movflags','+faststart',f'top3-telas-{nom}.mp4'],check=True)
