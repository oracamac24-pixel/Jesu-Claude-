import cv2,subprocess as sp,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
C='9824 9825 9827 9829 9830 9832 9833 9834 9839 9840 9851 9852 9853 9854 9828'.split()
def f(c):
    b=sp.run(['ffmpeg','-nostdin','-v','error','-threads','2','-i',f'../o/{c}.mov','-vf',"select='not(mod(n,3))',setpts=N/30/TB,scale=360:640,format=gray",'-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(b,'u1').reshape(-1,640,360);r=[]
    for p,q in zip(F,F[1:]):
        k=cv2.goodFeaturesToTrack(p,200,.01,7)
        n,s,_=cv2.calcOpticalFlowPyrLK(p,q,k,None);M,_=cv2.estimateAffinePartial2D(k[s==1],n[s==1])
        d=M@[180,320,1]-[180,320];z=np.hypot(M[0,0],M[1,0])-1;r.append((*(d*3),z*1000))
    r=np.array(r);w=27;o=[]
    for a in range(0,len(r)-w,9):
        x=r[a:a+w];o.append(f"{a/30:.1f}:v{np.hypot(x[:,0].mean(),x[:,1].mean()):.1f} z{x[:,2].mean():.1f} t{np.abs(np.diff(x[:,:2],axis=0)).mean():.1f}")
    return c,o
with T(2) as e:
    for c,o in e.map(f,C):print(c,' | '.join(o))
