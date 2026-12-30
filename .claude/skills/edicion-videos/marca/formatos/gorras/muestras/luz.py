# luz de toda la imagen: levanta sombras y baja luces con un mapa suave. No toca formas.
import cv2,numpy as np
from numpy.lib.stride_tricks import sliding_window_view
def caja(x,r):return cv2.blur(x,(2*r+1,2*r+1))
def luz(im,f=.55):
    h,w=im.shape[:2];lab=cv2.cvtColor(im.astype('f4')/255,cv2.COLOR_BGR2LAB);L=lab[...,0]/100
    s=cv2.resize(L,(w//4,h//4),interpolation=cv2.INTER_AREA);r=28;m=caja(s,r);v=caja(s*s,r)-m*m;a=v/(v+.012);b=m-a*m
    B=np.clip(cv2.resize(caja(a,r),(w,h))*L+cv2.resize(caja(b,r),(w,h)),0,1)
    N=B+f*(.30*np.exp(-((B-.30)/.17)**2)-.10*np.exp(-((B-.90)/.16)**2))
    g=np.clip(N/np.maximum(B,.05),.8,1.9);L2=np.clip(L*g,0,1);lab[...,0]=L2*100;k=(1+.35*(g-1))[...,None];lab[...,1:]*=k
    return np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)*255,0,255).astype('u1')
