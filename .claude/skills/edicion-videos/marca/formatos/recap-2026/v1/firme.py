# tramo mas quieto y nitido de 1.3 s por clip
import subprocess,numpy as np,cv2,json,sys
from concurrent.futures import ThreadPoolExecutor as T
L=[('o/IMG_%sM.mov'%c) for c in '5703 5704 5705 5948 8662 8663 8664 8665 8666 8667 8668 8670 8671 8672 8673'.split()]+['../village/o/%s.mov'%c for c in 'fach 9824 9828 9832 9833 9834 9839 9851 9852 9854'.split()]
def f(p):
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','1','-t','11','-i',p,'-an','-vf','fps=12,scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,'u1').reshape(-1,480,270);m=[0]
    for a,b in zip(F,F[1:]):
        (dx,dy),_=cv2.phaseCorrelate(np.float32(a),np.float32(b));m.append(np.hypot(dx,dy)*4*12)
    s=np.array([cv2.Laplacian(x,cv2.CV_64F).var() for x in F]);m=np.array(m);n=16
    q=sorted((round(float(m[i+1:i+n].mean()),0),round(float(m[i+1:i+n].max()),0),round(i/12,2),int(s[i:i+n].min())) for i in range(0,max(1,len(F)-n),3))
    return p.split('/')[-1],round(len(F)/12,1),q[:3]
with T(4) as t:
    for r in t.map(f,L):print(*r,flush=True)
