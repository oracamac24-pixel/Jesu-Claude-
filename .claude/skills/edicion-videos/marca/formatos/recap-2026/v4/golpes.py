# golpes reales de bateria (bombo/caja) sobre la grilla de semicorcheas, con su instante exacto
import librosa,numpy as np,json
from scipy.signal import butter,sosfilt
O=36;y,s=librosa.load('groove.mp3',sr=22050,offset=O,duration=40);_,p=librosa.effects.hpss(y,margin=2)
T=np.array(json.load(open('negras.json')))+.013
def env(a,b):
    x=sosfilt(butter(3,[a,b],'band',fs=s,output='sos'),p);return np.sqrt(np.convolve(x*x,np.ones(110)/110,'same'))
K,S,H=env(35,120),env(180,3500),env(6000,10500)
def atk(e,t):
    i=int((t-O)*s);a,b=i-int(.045*s),i+int(.055*s);w=e[max(0,a-220):b];g=np.maximum(0,w[220:]-w[:-220]);k=int(g.argmax());return float(g[k]),(max(0,a-220)+k+110)/s+O
G=[]
q=[i for i,t in enumerate(T) if 39<t<72.5]
for i in q:
    for m in range(4):
        t=T[i]+m/4*(T[i+1]-T[i]);k,s1,h=atk(K,t),atk(S,t),atk(H,t);G.append((i,m,t,k[0],s1[0],h[0],s1[1] if s1[0]>k[0]*.5 else k[1]))
A=np.array([[g[3],g[4],g[5]] for g in G]);N=A/np.percentile(A,95,axis=0);w=N@[1,1,.35]
k0=min(range(len(T)),key=lambda i:abs(T[i]-41.5))
print('por posicion en el compas (negra.semi): bombo caja hat');
for n in range(4):
    print(n+1,[tuple(np.round(N[[j for j,g in enumerate(G) if (g[0]-k0)%4==n and g[1]==m]].mean(0),2)) for m in range(4)])
json.dump([dict(n=g[0]-k0+g[1]/4,g=g[2],t=float(g[6]),f=float(v)) for g,v in zip(G,w)],open('golpes.json','w'))
for b in range(0,9):print(b+1,' '.join(f"{v:.1f}" for g,v in zip(G,w) if b*4<=g[0]-k0<b*4+4))
