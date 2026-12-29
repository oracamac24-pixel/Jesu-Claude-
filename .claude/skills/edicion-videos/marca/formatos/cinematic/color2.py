import sys;sys.path.insert(0,'/tmp/claude-0/s/850910578359/scratchpad/cine')
import numpy as np
from color import S,sat,hsv,rng,gira,W
# negro, blanco del log ; mediana buscada ; balance ; saturacion
T={'0161':(.10,.90,.46,(1.03,1,.93),1.75),'0169':(.08,.97,.33,(1.03,1,.96),1.55),'0181':(.09,.93,.37,(1.03,1,.95),1.75),'0184':(.10,.92,.34,(1.05,1,.90),2.1),'0194':(.09,.92,.31,(1.04,1,.92),1.8),'0197':(.04,.97,.29,(1.04,1,.93),1.9),'0212':(.06,.95,.16,(1.02,1,.95),1.5),'0244':(.07,.93,.35,(1.03,1,.95),1.55)}
MED={}
def grade(c,t):
    n,b,obj,wb,s=T[t];c=np.clip((c-n)/(b-n),0,1.1)*np.array(wb);y=np.clip((c@W)[...,None],1e-4,None)
    g=np.log(obj)/np.log(MED[t]);y2=np.where(y<1,y**np.clip(g,.7,2.2),y)
    y2=np.where(y2>.55,.55+.33*np.tanh((y2-.55)/.33),y2)      # luces que nunca queman
    c=sat(c*(y2/y),s*.92);h,sa=hsv(np.clip(c,0,1));p=S(sa,.05,.22)
    az=(rng(h,215,55)*p)[...,None];ve=(rng(h,100,55)*p)[...,None];ca=(rng(h,30,30)*S(sa,.1,.3))[...,None]
    c=gira(c,az[...,0],17);c=c*(1-az)+sat(c,.80)*1.0*az
    c=c*(1-ve)+sat(c,.72)*.88*ve
    ro=(rng(h,340,50)*S(sa,.04,.14))[...,None];c=c*(1-ro)+sat(c,1.7)*np.array([1.22,.95,.95])*ro
    y=np.clip((c@W)[...,None],0,1);sh=(1-S(y,.0,.45))*(.35 if t=='0161' else 1)*(1-ro);hl=S(y,.3,.8)
    c=c+np.array([-.014,.014,-.002])*sh*(1-.7*ca)+np.array([.008,.010,-.075])*hl*(1-.4*ca)*(1-.6*az)
    return np.clip(.012+c*.975,0,1)
def cube(path,t,n=33):
    a=np.linspace(0,1,n);b,g,r=np.meshgrid(a,a,a,indexing='ij');q=grade(np.stack([r,g,b],-1).reshape(-1,3),t)
    open(path,'w').write(f'LUT_3D_SIZE {n}\n'+'\n'.join('%.5f %.5f %.5f'%tuple(x) for x in q))
