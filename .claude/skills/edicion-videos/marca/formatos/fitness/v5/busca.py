import subprocess as sp,sys,numpy as np,cv2;sys.path.insert(0,'v5')
from col import *
from concurrent.futures import ThreadPoolExecutor
def tira(q):
    c,a,b,cx,ev,n=q;o=[]
    vf=f'fps={n/(b-a)},crop=min(iw\\,ih*9/16):ih:(iw-min(iw\\,ih*9/16))*{cx}:0,scale=360:640:flags=area,format=rgb24'
    r=sp.run(['ffmpeg','-nostdin','-v','error','-threads','2','-ss',str(a),'-t',str(b-a),'-i',f'o/{c}.v','-map','0:v:0','-vf',vf,'-frames:v',str(n),'-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,'u1').reshape(-1,640,360,3)
    for i,f in enumerate(F):
        g=(film(f.astype('f4')/255,ev)*255).astype('u1')[...,::-1].copy();cv2.putText(g,f'{c} {a+(i+.5)*(b-a)/n:.1f}',(5,22),0,.65,(0,255,255),2);o.append(g)
    while len(o)<n:o.append(np.zeros((640,360,3),'u1'))
    return np.hstack(o[:n])
def hoja(L,f):
    with ThreadPoolExecutor(3) as e:cv2.imwrite(f,np.vstack(list(e.map(tira,L))))
if __name__=='__main__':
    hoja([('d0921',.5,7,.5,.5,8),('d0922',.5,8,.5,.5,8),('d0992',5,17,.35,.3,8),('d0992',17,28,.35,.3,8)],'v5/b1.jpg')
    hoja([('d0001',5,20,.6,.2,8),('d0001',28,50,.6,.2,8),('d0991',4,30,.5,.4,8),('d0990',18,42,.5,.2,8)],'v5/b2.jpg')
