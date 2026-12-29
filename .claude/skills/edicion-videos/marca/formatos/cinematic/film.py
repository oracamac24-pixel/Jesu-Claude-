# Revelado tipo cine: D-Log M -> luz lineal (aprox.) -> curva de pelicula (AgX) -> matiz minimo
import numpy as np
W=np.array([.2126,.7152,.0722])
A=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]]);AI=np.linalg.inv(A)
K=9.2;X0=.46;NEG=.085
def lineal(x): f=lambda v:.18*2**(K*(v-X0));return np.maximum(f(x)-f(NEG),0)
def S(x,a,b): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def sig(x): x2=x*x;x4=x2*x2;return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
def film(c,ev=0,wb=(1,1,1),con=1.28,sat=1.04):
    l=lineal(c)*np.array(wb)*2**ev
    v=np.clip((np.log2(np.maximum(l@A.T,1e-10))+12.47393)/16.5,0,1);v=sig(v)
    v=np.clip(v,0,None)**con;y=(v@W)[...,None];v=(y+(v-y)*sat)@AI.T
    v=np.clip(v,0,1)
    y=(v@W)[...,None];v=v+np.array([-.006,.001,.008])*(1-S(y,.05,.45))+np.array([.010,.003,-.014])*S(y,.45,.95)
    return np.clip(v,0,1)
