import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
D={ # salida: foto, centro x, arriba, alto (fracciones), gamma
'barrel':('1341',.5,0,1,1),'barrel2':('1344',.5,0,1,1),'barrel3':('1346',.47,.2,.8,1),
'cuerpo':('4848',.53,0,1,.72),'zapa':('1122',.485,.70,.30,.8),'zapa2':('1122',.485,.55,.45,.72),
'pinza':('1122',.485,.27,.73,.72),'pliegue':('1122',.485,.515,.27,.6),
'zapato':('9353',.44,.64,.36,.85),'mocasin':('4712',.45,0,1,.95),
'gris1':('4833',.62,0,1,.68),'gris2':('4901',.585,.34,.47,.6),'boot':('4816',.5,.08,.92,.68),
'botas':('1345',.7,.38,.57,1),'ruedo':('4815',.45,.62,.38,.62),
'mio1':('9351',.6,.2,.8,1),'mio2':('9356',.5,0,1,1),'mio3':('9359',.5,.2,.8,1)}
def f(kv):
    k,(n,cx,y,h,g)=kv;p=cv2.imread(f'../fot2/j/{n}.jpg');H,W=p.shape[:2];hh=h*H;w=hh*9/16
    if w>W: w=W;nh=w*16/9;y=min(y*H+(hh-nh)/2,H-nh)/H;hh=nh
    x=min(max(cx*W-w/2,0),W-w);q=p[int(y*H):int(y*H+hh),int(x):int(x+w)]
    q=cv2.resize(q,(1080,1920),interpolation=cv2.INTER_AREA if w>1080 else cv2.INTER_LANCZOS4);q=(255*np.interp((q/255.)**g,[0,.35,.6,.8,1],[0,.35,.565,.70,.80])).astype('u1');cv2.imwrite(f'ph/{k}.jpg',q,[1,94]);return k,round(1080/w,2),cv2.resize(q,(270,480))
R=list(ThreadPoolExecutor(3).map(f,D.items()))
for k,z,i in R: cv2.putText(i,f'{k} x{z}',(5,25),0,.7,(0,0,255),2)
I=[i for *_,i in R]+[np.zeros((480,270,3),'u1')]*(-len(R)%9);cv2.imwrite('ph.jpg',np.vstack([np.hstack(I[j:j+9]) for j in range(0,len(I),9)]))
