# fachada: recorrido parejo a partir del tramo firme (cuadros 2 a 23 de a6ce), 52 cuadros a 30 por segundo
import cv2,subprocess as sp,numpy as np
b=sp.run(['ffmpeg','-nostdin','-v','error','-i','../n/a6ce.mp4','-t','0.85','-pix_fmt','bgr24','-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(b,'u1').reshape(-1,1024,576,3)[2:24];F=[cv2.fastNlMeansDenoisingColored(f,None,2,2,5,11) for f in F]
F=[cv2.resize(f,(1152,2048),interpolation=cv2.INTER_LANCZOS4) for f in F]
G=[cv2.cvtColor(f,6) for f in F];m=len(F)//2;A=[]
S=cv2.SIFT_create(3000);bf=cv2.BFMatcher();km,dm=S.detectAndCompute(G[m],None)
for g in G:
    k,d=S.detectAndCompute(g,None);M=[a for a,c in bf.knnMatch(d,dm,k=2) if a.distance<.7*c.distance]
    H,_=cv2.estimateAffinePartial2D(np.float32([k[a.queryIdx].pt for a in M]),np.float32([km[a.trainIdx].pt for a in M]),ransacReprojThreshold=2,maxIters=5000,confidence=.999);A.append(np.vstack([H,[0,0,1]]))
A=np.array(A);C=np.array([(a@[576,1024,1])[:2] for a in A]);print(C.round(1).tolist())
n=52;t=np.linspace(0,1,n);x=C[0]+(C[-1]-C[0])*t[:,None]    # misma direccion, velocidad constante
o=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv420p','../o/fach.mov'],stdin=sp.PIPE)
pr=(C-C[0])@(C[-1]-C[0])/((C[-1]-C[0])**2).sum()
for u,c in zip(t,x):
    f=np.interp(u,np.maximum.accumulate(pr)+np.arange(len(pr))*1e-6,np.arange(len(pr)));i=int(f);j=min(i+1,len(F)-1);w=f-i;s=0
    T=np.array([[1,0,c[0]-576],[0,1,c[1]-1024],[0,0,1]])     # sin giro ni salto de escala: solo se desliza
    for q,p in((i,1-w),(j,w)):s=s+p*cv2.warpAffine(F[q],(np.linalg.inv(T)@A[q])[:2],(1152,2048),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f4')
    y=np.clip(s,0,255).astype('u1')[64:1984,14:1094];o.stdin.write(y.tobytes())
o.stdin.close();o.wait()
