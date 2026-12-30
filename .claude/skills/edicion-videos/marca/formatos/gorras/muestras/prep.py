import cv2,numpy as np,json,onnxruntime as ort
from concurrent.futures import ThreadPoolExecutor
from luz import luz
P=json.load(open('../F/plan.json'));T=P['tramos'];Cc=P['cortes']
SEG=[(0,49),(536,578),(917,975),(1104,1130),(1271,1332),(1633,1670),(1756,1888)];caps={}
CUT=set(range(0,49))|set(range(917,975))|{1127}|set(range(1271,1332))
o=ort.SessionOptions();o.intra_op_num_threads=1;s=ort.InferenceSession('../../mod/modnet.onnx',o);nn=s.get_inputs()[0].name
def tr(n):
    i=max(k for k,c in enumerate(Cc) if round(c*30)<=n);return i,n-round(Cc[i]*30)
J={}
for a,b in SEG:
    for n in range(a,b):i,j=tr(n);J.setdefault(i,{})[j]=n
W=[]
for i,js in J.items():
    c,a,b=T[i];v=cv2.VideoCapture(f'../prox/{c}.mp4');v.set(cv2.CAP_PROP_POS_FRAMES,round(a*30));m=max(js)
    for j in range(m+1):
        ok,im=v.read()
        if j in js:W.append((js[j],im[:,::-1].copy()))
def f(z):
    n,im=z;l=luz(im);cv2.imwrite(f'luz/{n:04d}.jpg',l,[1,96])
    if n in CUT:
        x=cv2.resize(l,(576,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype('f4')/127.5-1;m=s.run(None,{nn:x.transpose(2,0,1)[None]})[0][0,0];m=np.clip((cv2.resize(m,(1080,1920),interpolation=cv2.INTER_CUBIC)-.1)/.8,0,1);cv2.imwrite(f'cut/{n:04d}.png',np.dstack([l,(m*255).astype('u1')]),[cv2.IMWRITE_PNG_COMPRESSION,1])
with ThreadPoolExecutor(4) as e:list(e.map(f,W))
print(len(W))
