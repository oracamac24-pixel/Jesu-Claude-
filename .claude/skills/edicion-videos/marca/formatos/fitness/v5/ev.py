# luz por toma: la piel queda al mismo nivel (mediana .27, como la referencia pero legible en el celular)
import json,sys;sys.path.insert(0,'v5')
from plan import *;from col import *
E=[]
for i,s in enumerate(S):
    n=(s[3]-s[2])//2;a=cv2.resize(cv2.imread(f'v5/s/{i:02d}_{n:03d}.png',-1),(216,384),interpolation=3)[...,::-1].astype('f4')/65535
    h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);p=((h[...,0]<42)|(h[...,0]>350))&(h[...,1]>.2)&(h[...,1]<.7)&(h[...,2]>.2);ok=p.sum()>2500
    c=np.arange(-1.6,1.7,.1);v=[abs(np.median((film(a,x,som=SOM.get(i,0))@W)[p] if ok else film(a,x,som=SOM.get(i,0))@W)-(.27 if ok else .07)) for x in c];E.append(round(float(c[int(np.argmin(v))]),2))
print(E);E=[round(x+AJ.get(i,0),2) for i,x in enumerate(E)];print(E);json.dump(E,open('v5/ev.json','w'))
