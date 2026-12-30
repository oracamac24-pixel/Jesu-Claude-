# busca, dentro de una ventana, el tramo mas nitido con movimiento
import subprocess as sp,numpy as np,cv2,json
from concurrent.futures import ThreadPoolExecutor
# (toma, desde, hasta, cuadro de entrada, salida, velocidad, centro x)
C=[('d0995',2.0,5.0,47,54,1,.5),('d0990',20.5,23.5,54,59,1,.5),('d0003',1.6,3.6,59,65,1,.5),('d0999',6.5,9.5,65,71,1,.5),('d0998',16.0,20.5,71,92,1,.5),
('d0002',1.0,2.9,143,149,1,.3),('d0006',2.0,4.6,149,155,1,.55),('d0994',13.6,15.3,155,161,1,.45),('d0996',.8,3.4,161,167,1,.5),('i0311',22.5,28.5,167,233,.5,.5),
('d0922',.3,4.8,233,263,1,.5),
('i0311',9.2,10.8,263,270,1,.5),('d0995',12.6,15.5,270,275,1,.5),('i0311',53.5,55.6,275,281,1,.5),('d0999',.3,3.0,281,287,1,.5),('d0004',23.0,27.0,287,301,1,.5),
('i8259',18.0,25.0,376,401,1,.5),('x87CF',1.5,5.0,436,459,.5,.5)]
def f(z):
    i,(c,a,b,e,s,v,cx)=z;w,h=270,480;vf=f'fps=30,crop=min(iw\\,ih*9/16):ih:(iw-min(iw\\,ih*9/16))*{cx if cx==.5 else max(0,min(1,(cx*16/9-.5*9/16)/(16/9-9/16)))}:0,scale=540:960:flags=area,format=gray'
    r=sp.run(['ffmpeg','-nostdin','-v','error','-threads','2','-ss',str(a),'-t',str(b-a),'-i',f'o/{c}.v','-map','0:v:0','-vf',vf,'-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,'u1').reshape(-1,960,540);S=[];D=[0]
    for k,g in enumerate(F):
        L=np.abs(cv2.Laplacian(g.astype('f4'),cv2.CV_32F));B=cv2.resize(L[:,:528],(33,60),interpolation=3)[6:52,3:30];S.append(np.percentile(B,75))
        if k:D.append(np.abs(cv2.resize(F[k],(135,240),interpolation=3).astype('f4')-cv2.resize(F[k-1],(135,240),interpolation=3)).mean())
    n=max(2,int(np.ceil((s-e)*v)));S=np.array(S);D=np.array(D);q=[(S[k:k+n].mean()*.5+S[k:k+n].min()*.5)*(min(D[k+1:k+n].mean(),2.5)+.15)**.18 for k in range(len(S)-n)]
    k=int(np.argmax(q));return c,round(a+k/30,3),e,s,v,cx,.5,1,round(float(S[k:k+n].mean()),2),round(float(np.median(S)),2),round(float(D[k+1:k+n].mean()),2)
with ThreadPoolExecutor(3) as x:R=list(x.map(f,enumerate(C)))
for r in R:print(r)
open('v4/plan.py','w').write('# (toma, segundo, cuadro de entrada, salida, velocidad, centro x, centro y, zoom): cuadro completo, tramo mas nitido\nS='+repr([r[:8] for r in R])+'\nFIN=459\n')
