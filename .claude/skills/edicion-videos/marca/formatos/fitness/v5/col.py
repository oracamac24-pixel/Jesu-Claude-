# Look de la referencia DgKc1Qlubpt (ajustes de Fotos del iPhone): exposicion -50, altas luces -10, contraste +20, brillo -40, punto negro +10.
# La curva sale de medir la misma toma antes y despues. El color no se sube: solo se calman apenas LED y lima.
import cv2,numpy as np
W=np.array([.2126,.7152,.0722],'f4')
def st(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
from scipy.interpolate import PchipInterpolator as P
N=np.arange(4097)/4096
C=P([0,.035,.092,.195,.33,.40,.57,.79,1],[0,0,.004,.036,.108,.17,.33,.62,.95])(N).astype('f4')
D=P([0,.035,.092,.195,.33,.40,.57,.79,1],[0,.012,.04,.092,.165,.215,.36,.62,.95])(N).astype('f4')      # sombras abiertas: para que se lea la espalda en la remera negra
def cur(x,q=0):return np.interp(x,N,C*(1-q)+D*q).astype('f4')
def film(rgb,ev,led=.85,lima=.5,clar=.07,frio=.5,som=0):          # ev: pasos de luz antes de la curva
    x=np.clip(rgb,0,1)
    g=cv2.GaussianBlur(x,(0,0),max(x.shape[1]/180,.5)) if x.shape[0]>50 else x
    h=cv2.cvtColor(g.astype('f4'),cv2.COLOR_RGB2HSV);H,s,v=h[...,0],h[...,1],h[...,2]
    vi=st(H,205,232)*(1-st(H,296,322))*st(s,.03,.16);li=st(H,57,67)*(1-st(H,150,178))*st(s,.12,.4)
    re=st(H,170,195)*(1-st(H,255,280))*(1-st(s,.2,.36))
    k=((1-vi*(1-led))*(1-li*(1-lima))*(1-.8*re))[...,None];y=(x@W)[...,None];x=y+(x-y)*k
    x=np.clip(x*(1-.45*li[...,None]),0,1)
    fr=st(H,195,222)*(1-st(H,292,325))*st(s,.15,.32)*(1-.75*st(v,.86,.97));x=x*(1-frio*fr)[...,None]     # paredes y techo frios mas oscuros: la piel queda adelante
    if clar and x.shape[0]>50:                        # contraste local ancho: marca volumen en toda la imagen
        y=(x@W);b=cv2.GaussianBlur(y,(0,0),x.shape[1]/22);d=np.clip(y-b,-.25,.25);x=np.clip(x*((y+clar*d*1.6)/np.maximum(y,.02))[...,None].clip(.6,1.5),0,1)
    x=np.clip(x*2**(ev/2.2),0,None);x=np.where(x>.8,.8+.2*np.tanh((x-.8)/.2),x).astype('f4')
    y=(x@W)[...,None];z=cur(x,som);zy=x*(cur(y,som)/np.maximum(y,1e-3));return np.clip(.55*z+.45*zy,0,1).astype('f4')
