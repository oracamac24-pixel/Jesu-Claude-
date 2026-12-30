import cv2,numpy as np
from scipy.interpolate import CubicSpline
F=lambda n:cv2.imread(f'v2/fr/{n:04d}.jpg')
r=cv2.cvtColor(F(928),6);T=r[1300:1570,940:1050]
M=[]
for n in range(915,974):
    g=cv2.cvtColor(F(n),6);q=cv2.matchTemplate(g[1250:1620,900:1080],T,5);_,v,_,p=cv2.minMaxLoc(q);M.append((p[0]-40,p[1]-50))
M=np.array(M,float);k=np.ones(5)/5;S=np.stack([np.convolve(np.pad(M[:,j],2,'edge'),k,'valid') for j in(0,1)],1)
P=np.array([(700,1150),(760,1190),(840,1222),(925,1254),(985,1300),(1025,1360),(1050,1430),(1066,1500),(1074,1535),(1084,1600)],float)
yy=CubicSpline(np.arange(len(P)),P)(np.linspace(0,len(P)-1,200))
o=[]
for i,n in enumerate(range(915,974)):
    im=cv2.imread(f'v2/cut/{n:04d}.png',-1);a=im[...,3].astype('f4')/255
    c=yy+S[i];pl=np.vstack([c,[(1200,1600),(1200,2000),(130,2000),(130,1880),(260,1760),(300,1500),(420,1330),(560,1250)]])
    z=np.zeros((1920,1080),'f4');cv2.fillPoly(z,[np.round(pl*16).astype('i4')],1,cv2.LINE_AA,4);z=cv2.GaussianBlur(z,(0,0),1.6)
    b=np.maximum(a,z)
    w=np.clip((np.arange(1080)-740)/50,0,1)[None]*np.clip((np.arange(1920)-1080)/30,0,1)[:,None];b=b*(1-w)+z*w
    cv2.imwrite(f'v3/cut/{n:04d}.png',np.dstack([im[...,:3],(b*255).round().astype('u1')]),[16,1])
    if n>=930 and (n-930)%4==0:o.append(cv2.resize((im[...,:3]*b[...,None]+np.array([60,220,60])*(1-b[...,None])).astype('u1')[1050:],(430,346)))
print(S.min(0),S.max(0));o=o[:10];cv2.imwrite('v3/b.jpg',np.vstack([np.hstack(o[:5]),np.hstack(o[5:])]))
