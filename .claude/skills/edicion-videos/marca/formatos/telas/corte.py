import wave,json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
SR=48000;FPS=30
O=[(1431,2.47,4.38),(1434,1.67,9.56),(1438,1.43,6.43),(1440,2.09,4.92),(1441,1.04,4.11),(1448,2.21,9.05),(1450,.91,5.30),(1452,1.60,12.10),(1457,1.72,6.16),(1461,1.22,7.45),(1462,2.52,7.02),(1464,.89,5.85),(1468,.81,3.79),(1467,.84,3.70)]
C={}
def au(n):
    if n not in C:
        w=wave.open(f'wav/{n}-48.wav');C[n]=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768
    return C[n]
def db(x,k=480):return 20*np.log10(np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1))+1e-7)
L=[]
for n,a,b in O:
    d=db(au(n)); i=int(round(a*100))
    while d[i-1]>-58 and a*100-i<12:i-=1
    j=int(round(b*100))
    while d[j]>-62 and j-b*100<14:j+=1
    a=i/100-.03;b=j/100+.06
    x=au(n)[int(a*SR):int(b*SR)];on=np.where(db(x)>-50)[0];p=a
    for i,j in zip(on,on[1:]):
        if j-i>=17:
            g0,g1=a+(i+1)/100,a+j/100;L.append((n,round(p,3),round(g0+.07,3)));p=g1-.04;print('hueco',n,round(g0,2),round(g1-g0,2))
    L.append((n,round(p,3),round(b,3)))
N=[];pos=0;c=0
for n,a,b in L: c+=b-a-.06;f=round(c*FPS);N.append(f-pos);pos=f
T=pos/FPS;m=np.zeros(int((T+1)*SR),'f4');q=0;cort=[]
for i,((n,a,b),f) in enumerate(zip(L,N)):
    t=q/FPS;cort.append(round(t,3));e0=.02 if i else 0;s=a-e0;x=au(n)[int(s*SR):int(b*SR)].copy()
    u,w=int(.015*SR),int(.05*SR);x[:u]*=np.linspace(0,1,u);x[-w:]*=np.linspace(1,0,w);o=int((t-e0)*SR);m[o:o+len(x)]+=x;q+=f
m=m[:int(T*SR)];m.tofile('F/voz.raw');json.dump(dict(tramos=L,cuadros=N,cortes=cort,T=T,N=pos),open('F/plan.json','w'))
for z in zip(cort,L):print(*z)
print(T,pos)
def seg(z):
    i,((n,a,b),f)=z
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','2','-ss',f'{a:.3f}','-i',f'raw/{n}.mov','-an','-vf','fps=30:start_time=0,scale=1440:-2:flags=lanczos:out_range=pc:out_color_matrix=bt601','-frames:v',str(f),'-q:v','2','-start_number',str(round(cort[i]*30)),'fr/%04d.jpg'],check=True)
subprocess.run('rm -f fr/*.jpg',shell=True)
with ThreadPoolExecutor(3) as e:list(e.map(seg,enumerate(zip(L,N))))
