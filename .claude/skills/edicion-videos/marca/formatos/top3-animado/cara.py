import cv2,json,sys,numpy as np,mediapipe as mp
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
d=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='../mod/face.task')))
def seg(a,b):
    k=[];X=[];Yy=[]
    for n in range(a,b,3):
        i=cv2.imread(f'fr3/{n:04d}.jpg');r=d.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(i,cv2.COLOR_BGR2RGB)))
        if r.face_landmarks:
            l=r.face_landmarks[0];k.append(n);X.append(l[4].x*1080);Yy.append((l[10].y+l[152].y)/2*1920)
    n=np.arange(a,b);g=np.exp(-.5*(np.arange(-24,25)/9)**2);g/=g.sum()
    return [np.convolve(np.pad(np.interp(n,k,v),24,'edge'),g,'valid').round(1).tolist() for v in (X,Yy)]
C={}
for a,b in ((242,352),(352,400),(800,897),(1286,1431)):
    x,y=seg(a,b)
    for j,n in enumerate(range(a,b)): C[n]=[x[j],y[j]]
open('cara2.js','w').write('const CARA='+json.dumps(C));print(len(C))
