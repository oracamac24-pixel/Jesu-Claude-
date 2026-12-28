import subprocess,json,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
V=1.065; SR=48000; FPS=30
O=[(1218,1.71,6.95),(1266,2.05,12.10),(1275,2.86,11.38),(1281,1.78,4.16),(1281,9.65,13.96),(1303,2.46,7.25),(1332,1.52,3.68),(1332,5.52,8.82),(1305,2.05,6.25),(1315,1.65,6.49),(1323,6.17,12.06),(1326,1.64,10.85)]
C={}
def au(n):
    if n not in C: C[n]=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f'hd/{n}.mov','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4')
    return C[n]
L=[]
for n,a,b in O:
    x=au(n)[int(a*SR):int(b*SR)]; k=SR//100; x=np.diff(x,prepend=0) if 0 else x
    db=20*np.log10(np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1))+1e-7); on=np.where(db>np.percentile(db,90)-19)[0]; p=a
    for i,j in zip(on,on[1:]):
        if j-i>=19: g0,g1=a+(i+1)/100,a+j/100; L.append((n,p,round(g0+.03,3))); p=round(g1-.035,3); print('hueco',n,round(g0,2),round(g1-g0,2))
    L.append((n,p,b))
N=[];pos=0;c=0
for n,a,b in L: c+=b-a; f=round(c/V*FPS); N.append(f-pos); pos=f
tot=pos/FPS; print(len(L),'tramos',round(tot,2),'s'); m=np.zeros(int((tot*V+1)*SR),'f4'); q=0; cort=[]
for i,((n,a,b),f) in enumerate(zip(L,N)):
    cort.append(round(q/FPS,3)); t=q/FPS*V; e0=.03 if i else 0; s=a-e0; d=f/FPS*V+e0+.10; x=au(n)[int(s*SR):int((s+d)*SR)].copy()
    u=int(.02*SR);w=int(.09*SR); x[:u]*=np.linspace(0,1,u); x[-w:]*=np.linspace(1,0,w)**1.5; o=int((t-e0)*SR); m[o:o+len(x)]+=x; q+=f
m[:int((tot*V+.1)*SR)].tofile('D/voz.raw')
json.dump(dict(tramos=L,cuadros=N,cortes=cort),open('D/plan.json','w')); print(cort)
def seg(z):
    i,((n,a,b),f)=z
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','2','-ss',f'{a:.3f}','-i',f'crudos/IMG_{n}.MOV','-an','-vf',f'setpts=(PTS-STARTPTS)/{V},fps=30:start_time=0,scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1','-frames:v',str(f),'-c:v','libx264','-preset','veryfast','-crf','15',f'D/s/{i:02d}.mp4'],check=True)
with ThreadPoolExecutor(4) as e: list(e.map(seg,enumerate(zip(L,N))))
open('D/l.txt','w').writelines(f"file 's/{i:02d}.mp4'\n" for i in range(len(L)))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-i','D/l.txt','-f','f32le','-ar',str(SR),'-ac','1','-i','D/voz.raw','-map','0:v','-map','1:a','-c:v','copy','-af',f'rubberband=tempo={V}:formant=preserved,loudnorm=I=-15:TP=-1.5','-ar','48000','-ac','2','-c:a','aac','-b:a','256k','-t',f'{tot:.4f}','-movflags','+faststart','D/corte.mp4'],check=True)
print('LISTO')
