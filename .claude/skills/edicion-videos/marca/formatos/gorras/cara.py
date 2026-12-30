import cv2,json,numpy as np,mediapipe as mp
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
d=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='../mod/face.task'),min_face_detection_confidence=.3))
c=[round(x*30) for x in json.load(open('F/plan.json'))['cortes']]+[2398];X=np.zeros((2398,2));mal=0
for a,b in zip(c,c[1:]):
    k=[];v=[]
    for n in range(a,b,4):
        i=cv2.resize(cv2.imread(f'fr/{n:04d}.jpg'),(540,960));r=d.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(i,cv2.COLOR_BGR2RGB)))
        if r.face_landmarks:
            l=r.face_landmarks[0];k.append(n);v.append((l[4].x*1080,(l[10].y+l[152].y)*960))
        else:mal+=1
    n=np.arange(a,b);v=np.array(v);g=np.exp(-.5*(np.arange(-30,31)/12)**2);g/=g.sum()
    for q in(0,1):X[a:b,q]=np.convolve(np.pad(np.interp(n,k,v[:,q]),30,'edge'),g,'valid')
open('cara.js','w').write('const CARA='+json.dumps(X.round(1).tolist()));print('sin cara',mal,X.min(0),X.max(0),np.median(X,0))
