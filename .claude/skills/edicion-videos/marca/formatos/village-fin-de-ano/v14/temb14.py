import subprocess as sp,numpy as np,cv2,sys
from concurrent.futures import ThreadPoolExecutor as T
def tray(cmd,w=720,h=1280):
    b=sp.run(cmd,capture_output=True).stdout;a=np.frombuffer(b,'u1').reshape(-1,h,w);D=[]
    for p,q in zip(a,a[1:]):
        k=cv2.goodFeaturesToTrack(p,400,.01,10);n,s,_=cv2.calcOpticalFlowPyrLK(p,q,k,None,winSize=(21,21));D.append(np.median((n-k)[s==1],axis=0)*1080/w)
    return np.array(D)
from plan14 import P,TOTAL
def f(i):
    t,c,s,*_=P[i];n=round((P[i+1][0] if i+1<len(P) else TOTAL)*30)-round(t*30)
    E=['-pix_fmt','gray','-f','rawvideo','-'];B=['ffmpeg','-nostdin','-v','error']
    a=tray(B+['-i',f'seg/{i:02d}.mp4','-vf','scale=720:1280']+E)
    r=tray(B+['-ss',str(s),'-i',f'../o/{c}.mov','-frames:v',str(n),'-vf',('' if c in('copy','a6ce','fach') else "select='not(mod(n,3))',setpts=N/30/TB,")+'scale=720:1280','-fps_mode','passthrough']+E)
    q=lambda D:round(float(np.abs(np.diff(D,axis=0)).mean()),2)
    return i,c,'v9',q(a),'quietos',int((np.abs(a).max(1)<.02).sum()),'original',q(r),'mov',round(float(np.abs(r).mean()),2)
with T(4) as p:
    for r in p.map(f,range(len(P))):print(*r)
