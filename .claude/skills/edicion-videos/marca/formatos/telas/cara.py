import cv2,json,numpy as np,mediapipe as mp,sys
from multiprocessing import Pool
P=json.load(open('F/plan.json'));N=P['N'];c=[round(x*30) for x in P['cortes']]+[N]
def ini():
    global d
    from mediapipe.tasks import python as Q
    from mediapipe.tasks.python import vision as V
    d=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=Q.BaseOptions(model_asset_path='../mod/face.task'),min_face_detection_confidence=.3))
def f(n):
    i=cv2.resize(cv2.imread(f'fr/{n:04d}.jpg',cv2.IMREAD_REDUCED_COLOR_2),(540,960));r=d.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(i,4)))
    if not r.face_landmarks:return n,None
    l=r.face_landmarks[0];return n,(l[4].x*1080,(l[10].y+l[152].y)*960,l[10].x*1080,l[10].y*1920,(l[152].y-l[10].y)*1920,l[152].y*1920)
if __name__=='__main__':
    ns=sorted({n for a,b in zip(c,c[1:]) for n in list(range(a,b,4))+[b-1]})
    with Pool(4,ini) as p:R=dict(p.map(f,ns,8))
    X=np.zeros((N,6));g=np.exp(-.5*(np.arange(-30,31)/9)**2);g/=g.sum()
    for a,b in zip(c,c[1:]):
        k=[n for n in ns if a<=n<b and R[n]];v=np.array([R[n] for n in k])
        for q in range(6):X[a:b,q]=np.convolve(np.pad(np.interp(np.arange(a,b),k,v[:,q]),30,'edge'),g,'valid')
    open('cara.js','w').write('const CARA='+json.dumps(X.round(1).tolist()))
    print('sin cara',sum(R[n] is None for n in ns),'de',len(ns))
    for a,b in zip(c,c[1:]):print(a,round(a/30,2),'x',X[a:b,0].min().round(),X[a:b,0].max().round(),'frente',X[a:b,3].min().round(),X[a:b,3].max().round(),'menton',X[a:b,5].min().round(),X[a:b,5].max().round())
