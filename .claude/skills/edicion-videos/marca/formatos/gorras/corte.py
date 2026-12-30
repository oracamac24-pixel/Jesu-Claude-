import wave,json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
SR=48000;FPS=30
O=[(1370,1.44,11.93),(1379,2.66,12.30),(1380,.96,8.72),(1387,1.50,5.36),(1392,.89,8.06),(1395,.81,5.55),(1398,1.02,9.42),(1399,.84,5.28),(1402,.80,4.97),(1404,1.0,5.44),(1407,1.01,6.27),(1409,.83,6.02),(1411,.80,7.52)]
C={}
def au(n):
    if n not in C:
        w=wave.open(f'wav/{n}-48.wav');C[n]=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768
    return C[n]
L=[]
for n,a,b in O:
    x=au(n)[int(a*SR):int(b*SR)];k=480;db=20*np.log10(np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1))+1e-7)
    on=np.where(db>-50)[0];p=a
    for i,j in zip(on,on[1:]):
        if j-i>=17: g0,g1=a+(i+1)/100,a+j/100;L.append((n,p,round(g0+.05,3)));p=round(g1-.04,3);print('hueco',n,round(g0,2),round(g1-g0,2))
    L.append((n,p,b))
N=[];pos=0;c=0
for n,a,b in L: c+=b-a-.05;f=round(c*FPS);N.append(f-pos);pos=f
T=pos/FPS;m=np.zeros(int((T+1)*SR),'f4');q=0;cort=[]
for i,((n,a,b),f) in enumerate(zip(L,N)):
    t=q/FPS;cort.append(round(t,3));e0=.02 if i else 0;s=a-e0;x=au(n)[int(s*SR):int(b*SR)].copy()
    u,w=int(.015*SR),int(.05*SR);x[:u]*=np.linspace(0,1,u);x[-w:]*=np.linspace(1,0,w);o=int((t-e0)*SR);m[o:o+len(x)]+=x;q+=f
m=m[:int(T*SR)];m.tofile('F/voz.raw');json.dump(dict(tramos=L,cuadros=N,cortes=cort,T=T),open('F/plan.json','w'));print(len(L),'tramos',T,cort)
def seg(z):
    i,((n,a,b),f)=z
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','1','-ss',f'{a:.3f}','-i',f'prox/{n}.mp4','-an','-vf','fps=30:start_time=0,hflip,curves=all=0/0 0.5/0.49 0.8/0.74 1/0.88','-frames:v',str(f),'-c:v','libx264','-preset','veryfast','-crf','13',f'F/s/{i:02d}.mp4'],check=True)
with ThreadPoolExecutor(4) as e:list(e.map(seg,enumerate(zip(L,N))))
open('F/l.txt','w').writelines(f"file 's/{i:02d}.mp4'\n" for i in range(len(L)))
subprocess.run('ffmpeg -nostdin -v error -y -f concat -i F/l.txt -f f32le -ar 48000 -ac 1 -i F/voz.raw -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 48000 -ac 2 -c:a aac -b:a 256k -movflags +faststart F/corte.mp4',shell=True,check=True)
