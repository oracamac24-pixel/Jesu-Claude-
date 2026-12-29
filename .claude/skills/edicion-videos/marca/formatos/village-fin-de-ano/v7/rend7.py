# fija cada toma al primer cuadro (como con tripode) y le suma un acercamiento lento y parejo
import subprocess as sp,numpy as np,cv2,sys
from concurrent.futures import ThreadPoolExecutor as T
from plan7 import *
F=30;cv2.setNumThreads(1)
def f(i):
    t,c,s,v,mi,cx,cy,w=P[i];n=round((P[i+1][0] if i+1<len(P) else TOTAL)*F)-round(t*F);SW,SH=(1080,1920) if c=='copy' else (2160,3840)
    r=sp.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(s),'-i',f'../o/{c}.mov','-an','-vf',f'setpts=(PTS-STARTPTS)/{v},fps={F}','-frames:v',str(n),'-pix_fmt','bgr24','-f','rawvideo','-'],stdout=sp.PIPE)
    o=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','-','-vf',('hflip,' if mi else '')+'eq=gamma=1.05:contrast=1.04,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','13',f'seg/{i:02d}.mp4'],stdin=sp.PIPE)
    g0=None;k=0;mx=0;vac=0;LIN=i in(3,13,19);buf=[];MM=[]
    while 1:
        b=r.stdout.read(SW*SH*3)
        if len(b)<SW*SH*3:break
        x=np.frombuffer(b,'u1').reshape(SH,SW,3);e=SW/540;g=cv2.cvtColor(cv2.resize(x,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        if g0 is None:g0=g;q0=cv2.goodFeaturesToTrack(g0,500,.008,9);q=q0.copy();M=np.float32([[1,0,0],[0,1,0]]);gp=g;ok=np.ones(len(q0),bool)
        else:
            q2,st,_=cv2.calcOpticalFlowPyrLK(gp,g,q,None,winSize=(25,25),maxLevel=4);ok&=st[:,0]==1;q=q2;gp=g
            M,_=cv2.estimateAffinePartial2D(q0[ok],q[ok],ransacReprojThreshold=1.5)
        buf.append((x,M.copy().astype('f8')))
    MM=np.array([m for _,m in buf]);kk=np.arange(len(buf))
    for k,(x,M) in enumerate(buf):
        A=M.copy()
        if LIN:
            L=np.array([[np.polyval(np.polyfit(kk,MM[:,r_,c_],1),k) for c_ in range(3)] for r_ in range(2)]);A=M@np.linalg.inv(np.vstack([L,[0,0,1]]))
        A[:,2]*=e
        ww=w*(1-.035*k/max(1,n-1));z=ww*SW/1080;B=np.array([[z,0,cx*SW-540*z],[0,z,cy*SH-960*z],[0,0,1]])
        D=A@B;K=D@np.array([[0,1080,0,1080],[0,0,1920,1920],[1,1,1,1]]);vac=max(vac,-K.min(),K[0].max()-SW,K[1].max()-SH);mx=max(mx,np.abs(A[:,2]).max()/e*2)
        y=cv2.warpAffine(x,D,(1080,1920),flags=cv2.INTER_AREA if z>1.3 else cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE) if 0 else cv2.warpAffine(x,D,(1080,1920),flags=(cv2.INTER_LINEAR if z>1 else cv2.INTER_CUBIC)|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        o.stdin.write(y.tobytes())
    k+=1
    o.stdin.close();o.wait();return i,c,n,k,round(mx),round(vac)
with T(2) as p:
    for r in p.map(f,[int(a) for a in sys.argv[1:]] or range(len(P))):print('CORTO' if r[2]!=r[3] else '',*r,'BORDE' if r[5]>2 else '',flush=True)
