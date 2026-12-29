# Color para D-Log M de Osmo Pocket 3. Paso 1: normalizar por toma. Paso 2: look.
import numpy as np
W=np.array([.2126,.7152,.0722])
# negro, blanco, exposicion (gamma), balance (r,g,b), saturacion base
TOMA={'0161':(.12,.86,.80,(1.02,1,.97),1.55),'0169':(.10,.96,.86,(1.02,1,.98),1.25),'0181':(.10,.88,.78,(1.0,1,.99),1.30),'0184':(.12,.87,1.0,(1.02,1,.98),1.6),
'0194':(.11,.88,1.0,(1.02,1.0,.98),1.7),'0197':(.04,.93,1.25,(1.02,1,.98),1.6),'0212':(.07,.89,1.18,(1.0,1,.99),1.45),'0244':(.08,.88,.98,(1.0,1,.98),1.5)}
def S(x,a,b): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def sat(c,k): y=(c@W)[...,None];return y+(c-y)*k
def hsv(c):
    mx=c.max(-1);mn=c.min(-1);d=mx-mn+1e-6;r,g,b=c[...,0],c[...,1],c[...,2]
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60;return h,d/(mx+1e-6)
def rng(h,c,w): d=np.abs((h-c+180)%360-180);return np.clip(1-d/w,0,1)
def gira(c,peso,ang):
    # rota tono manteniendo luma aprox (YIQ)
    M=np.array([[.299,.587,.114],[.596,-.274,-.322],[.211,-.523,.312]]);I=np.linalg.inv(M);q=c@M.T;a=np.radians(ang)*peso
    i=q[...,1]*np.cos(a)-q[...,2]*np.sin(a);z=q[...,1]*np.sin(a)+q[...,2]*np.cos(a);return np.stack([q[...,0],i,z],-1)@I.T
def curva(x,k): return x+(k*(x-.5)*(1-np.abs(2*x-1)))*1.0
L={ # contraste, sat, azul(giro,sat,luz), verde(giro,sat), sombras rgb, luces rgb, piso negro, techo
'A':dict(k=.38,s=1.12,az=(15,.80,.90),ve=(16,.80),so=(-.020,.012,.006),lu=(.045,.016,-.055),p=.018,t=.97),
'B':dict(k=.62,s=1.00,az=(9,.72,.84),ve=(10,.62),so=(-.006,.002,.010),lu=(.034,.010,-.034),p=.004,t=.95),
'C':dict(k=.26,s=1.02,az=(21,.62,.95),ve=(-6,.95),so=(-.018,.020,.010),lu=(.026,.026,-.040),p=.045,t=.94)}
def grade(c,toma,look):
    n,b,g,wb,s=TOMA[toma];c=np.clip((c-n)/(b-n),0,1.15)*np.array(wb);y=np.clip((c@W)[...,None],1e-4,None)
    y2=np.where(y<1,y**g,y);c=c*(y2/y);hi=c>.85;c=np.where(hi,.85+.15*np.tanh((c-.85)/.15),c);c=sat(c,s)
    if look=='0': return np.clip(c,0,1)
    p=L[look];h,sa=hsv(np.clip(c,0,1));pes=S(sa,.06,.22)
    wa=(rng(h,215,50)*pes)[...,None];wv=(rng(h,105,55)*pes)[...,None];piel=(rng(h,22,26)*S(sa,.12,.3))[...,None]
    c=gira(c,wa[...,0],p['az'][0]);c=c*(1-wa)+sat(c,p['az'][1])*p['az'][2]*wa
    c=gira(c,wv[...,0],p['ve'][0]);c=c*(1-wv)+sat(c,p['ve'][1])*wv
    y=np.clip((c@W)[...,None],0,1);sh=1-S(y,.05,.55);hl=S(y,.35,.95)
    c=c+np.array(p['so'])*sh*(1-.6*piel)*1.6+np.array(p['lu'])*hl*(1-.5*piel)
    c=sat(curva(np.clip(c,0,1),p['k']),p['s']);return np.clip(p['p']+c*(p['t']-p['p']),0,1)
def cube(path,toma,look,n=33):
    a=np.linspace(0,1,n);b,g,r=np.meshgrid(a,a,a,indexing='ij');q=grade(np.stack([r,g,b],-1).reshape(-1,3),toma,look)
    open(path,'w').write(f'LUT_3D_SIZE {n}\n'+'\n'.join('%.5f %.5f %.5f'%tuple(x) for x in q))
