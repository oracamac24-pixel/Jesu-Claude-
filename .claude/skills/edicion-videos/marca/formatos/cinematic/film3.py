# Color segun referencia fedecristofari: medios bajos, negro real, luces crema que no queman, color denso (mas saturado = mas oscuro)
import numpy as np
from film import film,W,S
P={'casa':(1.22,1.22),'calle':(1.32,1.18),'local':(1.44,1.12),'mall':(1.42,1.10)}
def denso(c,ev,wb,e):
    con,s=P[e];v=film(c,ev,wb,con=con,sat=s)
    y=(v@W)[...,None];mx=v.max(-1,keepdims=True);mn=v.min(-1,keepdims=True);q=(mx-mn)/np.maximum(mx,1e-4)
    v=v*(1-.22*S(q,.15,.85))                     # densidad
    r,g,b=v[...,0:1],v[...,1:2],v[...,2:3]
    az=np.clip((b-np.maximum(r,g*.96))/np.maximum(b,1e-4),0,1);v=v+np.concatenate([-.02*az,.10*az*b,-.07*az*b],-1)  # azul hacia turquesa suave
    ve=np.clip((g-np.maximum(r,b))/np.maximum(g,1e-4),0,1);v=v+np.concatenate([.16*ve*g,-.03*ve*g,-.05*ve*g],-1)     # verde hacia oliva
    y=(v@W)[...,None];v=v+np.array([.012,.002,-.016])*S(y,.25,.7)
    v=np.clip(v-.012,0,None)/.988
    return np.clip(np.where(v>.7,.7+.235*np.tanh((v-.7)/.235),v),0,1)
