# exposicion por toma: la piel queda a la misma luz en todas
import cv2,numpy as np,json,sys;sys.path.insert(0,'v4')
from plan import S;from col import *
PS=lambda c:.66 if c[0] in 'ix' and c!='x1600' else .86
E={}
for k in(1,2,3,4):
    E[k]=[]
    for i,s in enumerate(S):
        n=(s[3]-s[2])//2;a=cv2.resize(cv2.imread(f'v4/s/{i:02d}_{n:03d}.png',-1),(108,192),interpolation=3)[...,::-1].astype('f4')/65535;m=cv2.resize(cv2.imread(f'v4/s/m{i:02d}_{n:03d}.png',0),(108,192))>150
        h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);p=m&((h[...,0]<42)|(h[...,0]>345))&(h[...,1]>.18)&(h[...,1]<.75);piel=p.sum()>250
        px=a[p] if piel else a.reshape(-1,3);obj={1:.37,2:.35,3:.34,4:.40}[k] if piel else .13
        c=np.arange(-3,1.2,.1);v=[abs(np.median(film(px[None],x,k,PS(s[0]))@W)-obj) for x in c];E[k].append((round(float(c[int(np.argmin(v))]),2),bool(piel)))
    print(k,E[k])
json.dump(E,open('v4/ev.json','w'))
