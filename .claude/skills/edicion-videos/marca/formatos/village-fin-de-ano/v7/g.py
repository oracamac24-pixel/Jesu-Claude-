import subprocess as sp,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as T
J=[('9828',.6),('9828',2.6),('9828',4.9),('9825',.5),('9825',2.1),('9825',3.8),('9824',.5),('9824',4.2),('9823',.4),('9823',4.5),('9827',1),('9827',4),('9827',6.4),('9827',9),('copy',.3),('copy',6.5),('9829',.8),('9829',5.5),('9830',1.5),('9830',4.7),('9831',3)]
def f(j):
    c,t=j;b=sp.run(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',f'o/{c}.mov','-frames:v','1','-vf','scale=432:768','-pix_fmt','bgr24','-f','rawvideo','-'],capture_output=True).stdout
    x=np.frombuffer(b,'u1').reshape(768,432,3).copy()
    for i in range(1,4):cv2.line(x,(108*i,0),(108*i,768),(255,255,255),1);cv2.line(x,(0,192*i),(432,192*i),(255,255,255),1)
    cv2.putText(x,f'{c[-2:]} {t}',(6,30),0,1,(0,255,255),2);return x
with T(4) as p:R=list(p.map(f,J))
cv2.imwrite('v7/g1.jpg',np.vstack([np.hstack(R[:5]),np.hstack(R[5:10])]));cv2.imwrite('v7/g2.jpg',np.vstack([np.hstack(R[10:15]),np.hstack(R[15:20])]))
# movimiento por clip: velocidad media y temblor, por ventanas
def mov(c):
    r=sp.run(['ffmpeg','-nostdin','-v','error','-i',f'o/{c}.mov','-an','-vf','fps=30,scale=180:320','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,'u1').reshape(-1,320,180);D=[]
    for p0,p1 in zip(a,a[1:]):
        q=cv2.goodFeaturesToTrack(p0,150,.01,7);n,s,_=cv2.calcOpticalFlowPyrLK(p0,p1,q,None);M,_=cv2.estimateAffinePartial2D(q[s==1],n[s==1])
        D.append([M[0,2]+M[0,0]*90+M[0,1]*160-90,M[1,2]+M[1,0]*90+M[1,1]*160-160] if M is not None else[0,0])
    D=np.array(D)*6;w=15
    return c,[(round(i/30,1),round(float(np.abs(D[i:i+w].mean(0)).max()),1),round(float(D[i:i+w].std(0).max()),1)) for i in range(0,len(D)-w,w)]
with T(4) as p:
    for r in p.map(mov,['9823','9824','9825','9827','9828','9829','9830','9831']):print(*r)
