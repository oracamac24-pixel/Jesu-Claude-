import cv2,numpy as np
W,H=1080,1920
Y,X=np.mgrid[0:H,0:W].astype('f4')
OBJ={0:(430,780,560),2:(560,900,560),6:(480,980,600),8:(560,900,620),10:(380,900,560),14:(560,900,640)}   # tomas de detalle: luz redonda
BG={12:.36,21:.4,11:.38,20:.42,5:.3,13:.26,0:.16,2:.16,6:.16,8:.16,10:.16,14:.16}
EX={12:.62,13:.5,20:.6,11:.6,21:.6,17:.42,0:.42,2:.42,6:.42,8:.4,10:.5,14:.38}
def bl(a,s,k=4):return cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//k,H//k),interpolation=3),(0,0),s/k),(W,H))
def st(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def curva(x):                                   # hombro suave y negros con peso
    a,b,c,d,e=2.51,.03,2.43,.59,.14;return np.clip(x*(a*x+b)/(x*(c*x+d)+e),0,1)
K=np.array([.0722,.7152,.2126],'f4')
def color(im16,m,i):
    f=im16.astype('f4')/65535
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]          # h 0-360
    m=cv2.resize(m,(W,H)).astype('f4')/255
    if i in OBJ:cx,cy,r=OBJ[i];m=np.exp(-(((X-cx)/r)**2+((Y-cy)/(r*1.25))**2))*.95
    ms=m*.7+bl(m,10)*.3
    # --- tono: violeta a azul acero, verde lima apagado, rojos firmes, piel calida
    vio=st(h,205,235)*(1-st(h,318,338));lim=st(h,48,62)*(1-st(h,165,185));rojo=np.maximum(1-st(h,8,16),st(h,335,346))*st(s,.45,.62)
    piel=np.maximum(st(h,6,12)*(1-st(h,38,50)),(1-st(h,10,18))*(1-rojo)*st(s,.08,.2))*st(s,.1,.22)*np.clip(ms*1.5,0,1);piel=bl(piel.astype('f4'),3,2)
    cara=st(bl(piel,26),.22,.5)*np.clip(ms*1.3,0,1)*(1-bl(rojo.astype('f4'),4,2))
    L=(f@K)[...,None];sat=1-.85*vio-.8*lim-.18*rojo+{12:-.4,17:-.42,11:-.28,21:-.28}.get(i,-.16)*piel-.6*st(h,170,195)*(1-st(h,228,240))*(1-st(s,.35,.6))*ms
    o=L+(f-L)*sat[...,None]
    az=(vio*s*(1-cara))[...,None];o=o*(1-az*.55)+L*np.array([1.12,1.0,.88],'f4')*az*.55
    mg=(st(h,236,258)*np.clip(ms*1.4,0,1))[...,None];B=np.minimum(o[...,:1],o[...,1:2]+.1*np.maximum(o[...,2:]-o[...,1:2],0));o=np.concatenate([o[...,:1]*(1-mg)+B*mg,o[...,1:]],2)   # rojos sin magenta
    # sombras de la piel: el violeta de los LED vuelve a tono piel (misma luz y textura)
    G=o[...,1:2];c=np.concatenate([np.minimum(o[...,:1],G*.84),G,np.clip(o[...,2:],G*1.16,G*1.5)],2);c*=L/np.maximum((c@K)[...,None],1e-3)
    azg=bl((st(h,190,205)*np.maximum((1-st(h,250,264))*st(s,.18,.32),(1-st(h,285,300))*(1-st(v,.3,.42))*st(s,.12,.22))).astype('f4'),3,2)        # la gorra azul queda azul
    w=(cara*(1-azg)*(1-st(L[...,0],.62,.82)))[...,None]*.95;o=o*(1-w)+c*w
    if i in(9,20):                                                                          # piel palida por el LED: calentar
        t=np.clip(ms*1.2,0,1)*(st(s,.03,.07)*(1-st(s,.5,.7))if i==20 else np.exp(-(((X-705)/130)**2+((Y-560)/150)**2)*1.6))*(1-st(L[...,0],.8,.95));t=(bl(t.astype('f4'),8)*(1-azg*(Y<620)))[...,None]*(.6 if i==9 else .3)
        q0=o*np.array([.72,.97,1.2],'f4');q0*=(o@K)[...,None]/np.maximum((q0@K)[...,None],1e-3);o=o*(1-t)+q0*t
    # --- luz, en lineal
    o=np.clip(o,0,1)**2.2;l=np.maximum(o@K,1e-5)
    sel=ms>.6;ref=np.percentile(l[sel],60) if sel.mean()>.02 else .2;ex=EX.get(i,np.clip(.135/ref,.3,.8))
    lado=1.22-.5*np.clip((X-W*.2)/(W*.9),0,1)-.22*np.clip((Y-900)/1000,0,1)               # luz principal desde arriba a la izquierda
    g=ex*(BG.get(i,.28)*(1-ms)+ms*lado)
    lum=st(l,.5,.95)*(1-ms);g=g*(1+2.2*lum)                                                # las lamparas siguen prendidas
    o=o*g[...,None]
    ll=np.log(np.maximum(o@K,1e-4));o*=np.exp(np.clip((ll-bl(ll,42)),-1.2,1.2)*.17*ms+np.clip(ll-cv2.GaussianBlur(ll,(0,0),2.2),-.6,.6)*.25*ms)[...,None]   # volumen y textura
    vin=1-.5*np.clip(np.hypot((X-540)/800,(Y-900)/1250)-.45,0,1);o*=vin[...,None]
    hal=np.clip(o*(1-ms*.85)[...,None]-.35,0,2);hal=np.dstack([bl(hal[...,j],34,8) for j in range(3)]);o+=hal*np.array([.2,.19,.21],'f4')
    o=curva(o*.95)**(1/2.2)
    q=(o@K)[...,None];o=(q+(o-q)*.86)
    o+=np.array([.012,.004,-.006],'f4')*(1-st(q,.0,.3))+np.array([-.022,.0,.014],'f4')*st(q,.45,.9)   # sombras frias, luces calidas
    return np.clip(o,0,1)*255
