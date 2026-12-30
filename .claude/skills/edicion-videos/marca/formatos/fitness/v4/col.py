import cv2,numpy as np,sys
sys.path.insert(0,'/home/user/Jesu-Claude-/.claude/skills/edicion-videos/marca/formatos/cinematic')
W=np.array([.2126,.7152,.0722],'f4')
A=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]],'f4');AI=np.linalg.inv(A).astype('f4')
def st(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def sig(x):x2=x*x;x4=x2*x2;return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
def lin(c):l=np.clip(c,0,1)**2.4;return l/(1.05-.93*l)*1.05                         # abre las luces para que caigan suave
# con, saturacion, balance rgb, sombras rgb, luces rgb, violeta(saturacion, giro), lima
LK={1:(1.5,.95,(1.04,1,.96),(-.002,.0,.004),(.008,.002,-.010),(.3,.8),.3),
    2:(1.7,.88,(1.09,1,.9),(.004,.0,-.004),(.018,.004,-.024),(.2,.9),.25),
    3:(1.65,.82,(.95,1,1.06),(-.012,.002,.016),(.006,.002,-.006),(.5,1.),.25),
    4:(1.6,0,(1,1,1),(0,0,0),(.0,.0,.0),(.5,0),.6)}
def film(rgb,ev,k,ps=.84):                                                                    # rgb 0-1 -> rgb 0-1
    con,sat,wb,so,lu,(vs,vg),ls=LK[k]
    # mascaras de color medidas sobre una copia suavizada: sin ruido ni bordes
    im=rgb.shape[0]>50;g=cv2.GaussianBlur(rgb,(0,0),rgb.shape[1]/180) if im else rgb
    h=cv2.cvtColor(g.astype('f4'),cv2.COLOR_RGB2HSV);H,s,v=h[...,0],h[...,1],h[...,2]
    vi=st(H,205,232)*(1-st(H,296,322))*st(s,.03,.16);li=st(H,57,67)*(1-st(H,150,178))*st(s,.12,.4)
    rj=np.maximum(st(H,322,338),1-st(H,2,6))*st(s,.40,.56);fu=st(H,296,322)*(1-st(H,352,358))*(1-rj)*st(s,.04,.15)
    re=st(H,180,200)*(1-st(H,250,275))*(1-st(s,.24,.42))*st(v,.25,.5)                    # musculosa: gris limpio
    pi=st(H,4,14)*(1-st(H,38,48))*(1-rj)
    k_=(1-vi*(1-vs)*(1-.35*(1-st(v,.2,.4))))*(1-li*(1-ls))*(1-.6*fu)*(1-.75*re)*(1-(1-ps)*pi)*(1-.24*rj)
    y=(rgb@W)[...,None];c=y+(rgb-y)*k_[...,None]                                            # baja el color sin tocar el brillo
    b=np.minimum(c[...,2:],c[...,1:2]*1.02+.0);q=rj[...,None];c=np.concatenate([c[...,:2],c[...,2:]*(1-q)+b*q],-1)    # rojo rojo, no magenta
    t=(vi*vg*.10)[...,None];c=c*(1-t)+y*np.array([.86,1.02,1.2],'f4')*t
    l=lin(np.clip(c*(1-.22*li[...,None]),0,1))*np.array(wb,'f4')*2**ev
    x=np.clip((np.log2(np.maximum(l@A.T,1e-10))+12.47393)/16.5,0,1);x=np.clip(sig(x),0,None)**con
    y=(x@W)[...,None];x=np.clip((y+(x-y)*sat)@AI.T,0,1);y=(x@W)[...,None]
    CU=np.interp(np.arange(1025)/1024,[0,.05,.12,.33,.5,.62,.75,.88,1],[0,.038,.102,.345,.58,.745,.88,.965,1]).astype('f4');CU=cv2.GaussianBlur(CU.reshape(1,-1),(0,0),30,borderType=cv2.BORDER_REPLICATE)[0]
    y2=np.interp(y,np.arange(1025)/1024,CU).astype('f4');x=np.clip(x*(y2/np.maximum(y,1e-3)),0,1);y=y2          # blancos que llegan a blanco
    return np.clip(x+np.array(so,'f4')*(1-st(y,.04,.4))+np.array(lu,'f4')*st(y,.4,.9),0,1).astype('f4')
