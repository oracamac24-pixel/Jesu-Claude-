# Color claro y limpio: el original manda. Sin mascaras, sin desenfoques, sin curvas fuertes (cada pixel se toca igual que sus vecinos).
import cv2,numpy as np
W=np.array([.2126,.7152,.0722],'f4')
def st(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def lum(c):return c@W
from scipy.interpolate import PchipInterpolator as P
N=np.arange(4097)/4096
C=P([0,.03,.12,.30,.50,.70,.86,1],[0,.013,.082,.268,.510,.745,.900,1])(N).astype('f4')    # contraste suave, medios un poco mas claros
def film(x,ev=0,wb=(1,1,1),vio=.5,lim=.62,sat=1.0):
    x=x*np.array(wb,'f4')*2**(ev/2.2);x=np.where(x>.85,.85+.15*np.tanh((x-.85)/.15),x).astype('f4') if ev>0 else np.clip(x,0,1)
    h=cv2.cvtColor(np.clip(x,0,1).astype('f4'),cv2.COLOR_RGB2HSV);H,s=h[...,0],h[...,1]
    vi=st(H,195,245)*(1-st(H,285,330));li=st(H,50,72)*(1-st(H,110,165))
    k=(sat*(1-vi*(1-vio))*(1-li*(1-lim)))[...,None];y=lum(x)[...,None];x=np.clip(y+(x-y)*k,0,1)
    z=np.interp(x,N,C).astype('f4');y=lum(x)[...,None];q=x*(np.interp(y,N,C)/np.maximum(y,1e-3))
    return np.clip(.5*z+.5*q,0,1).astype('f4')
