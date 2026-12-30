# luz y blanco por toma: correccion chica. Piel a .60; el gris de la musculosa apenas menos celeste
import json,sys;sys.path.insert(0,'v6')
from plan import *;from col import *
E=[]
for i,s in enumerate(S):
    n=(s[3]-s[2])//2;a=cv2.resize(cv2.imread(f'v6/s/{i:02d}_{n:03d}.png',-1),(216,384),interpolation=3)[...,::-1].astype('f4')/65535
    h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);p=((h[...,0]<42)|(h[...,0]>350))&(h[...,1]>.2)&(h[...,1]<.7)&(h[...,2]>.25);ok=p.sum()>2500
    m=float(np.median(lum(a)[p])) if ok else .5;ev=float(np.clip(2.2*np.log2(.57/m)*.6,-.25,.6)) if ok else .15
    g=(h[...,1]<.16)&(h[...,2]>.45)&(h[...,2]<.93);w=np.median(a[g],0) if g.sum()>1500 else np.ones(3);w=w.mean()/w;w=1+(w-1)*.7;w=np.ones(3) if w[2]>w[0] else np.clip(w/(w@W),.94,1.07)
    E.append((round(ev,2),[round(float(q),3) for q in w]));print(i,s[0],'piel',round(m,2),E[-1])
json.dump(E,open('v6/ev.json','w'))
