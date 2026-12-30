import cv2,numpy as np
from plan13 import P,TOTAL
import numpy as np
V=cv2.VideoCapture('village-v13.mp4');X=[]
while 1:
    o,x=V.read()
    if not o:break
    X.append(x)
b=[round(p[0]*30) for p in P]+[len(X)];R=[]
for i in range(len(P)):
    a,z=b[i],b[i+1];G=[cv2.cvtColor(cv2.resize(x,(360,640),interpolation=3),6) for x in X[a:z]];D=[]
    for g,h in zip(G,G[1:]):
        q=cv2.goodFeaturesToTrack(g,200,.01,7);n,s,_=cv2.calcOpticalFlowPyrLK(g,h,q,None);M,_=cv2.estimateAffinePartial2D(q[s==1],n[s==1]);D.append(M@[180,320,1]-[180,320])
    D=np.array(D)*3;J=np.abs(np.diff(D,axis=0)).mean();print(i,P[i][1],'temblor px',round(float(J),2),'nitidez',int(cv2.Laplacian(G[len(G)//2],6).var()),end=' | ')
    for f in(a+2,z-2):R.append(cv2.resize(X[f],(180,320),interpolation=3))
R+=[R[0]*0]*((-len(R))%12)
cv2.imwrite('todo.jpg',np.vstack([np.hstack(R[i:i+12]) for i in range(0,len(R)-11,12)]))
