# entrada del 2027: numeros que giran y frenan en el golpe, con papelitos
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
CR=(255,252,246);S=236;BY=1122;H0,H1=814,1214;TR=-8
f1=ImageFont.truetype('ws4.ttf',S);f2=ImageFont.truetype('ws5.ttf',46)
CW=max(f1.getlength(c) for c in '0123456789')+TR;PASO=230
COL=[('2',5),('0',6),('2',7),('7',8)]                    # cifra final y cuantas pasa antes
INI=14;LLEGA=[50,58,66,74]                               # cuadros desde el corte: arranca en un golpe, el 7 cae en otro (24,12 s)
def dib(c):
    im=Image.new('L',(int(CW)+30,PASO+80),0);ImageDraw.Draw(im).text((im.width/2,PASO+10),c,font=f1,fill=255,anchor='ms');return np.asarray(im).astype('f4')/255
G={c:dib(c) for c in '0123456789'}
yy=np.arange(H1-H0)+H0;VENT=np.clip((yy-(BY-184))/22,0,1)*np.clip((BY+42-yy)/34,0,1)
def pos(n,k):   # 0 = antes de entrar, N = cifra final
    N=COL[k][1];u=np.clip((n-INI-k*2)/(LLEGA[k]-INI-k*2),0,1);v=1-(1-u)**2.3
    if n>LLEGA[k]:q=n-LLEGA[k];return N+.045*np.exp(-q/5)*np.sin(q/2.6)
    return N*v
def numeros(n):
    A=np.zeros((H1-H0,1080),'f4');X0=(1080-4*CW)/2
    for k,(c,N) in enumerate(COL):
        x=int(round(X0+k*CW-15));sub=4 if n<=LLEGA[k] else 1
        for j in range(sub):
            p=pos(n-j/sub*.7,k)
            for d in range(int(p)-1,int(p)+3):
                if d<1 or d>N+1:continue
                g=G[str((int(c)-(N-d))%10)] if d<=N else None
                if g is None:continue
                y=BY-H0+(d-p)*PASO-PASO-10;y0=int(np.floor(y));fr=y-y0
                g=cv2.warpAffine(g,np.float32([[1,0,0],[0,1,fr]]),(g.shape[1],g.shape[0]+1))
                a,b=max(0,y0),min(A.shape[0],y0+g.shape[0])
                if b>a:A[a:b,x:x+g.shape[1]]=np.maximum(A[a:b,x:x+g.shape[1]],0)+g[a-y0:b-y0]/sub
    return np.clip(A,0,1)*VENT[:,None]
im=Image.new('L',(1080,H1-H0),0);d=ImageDraw.Draw(im);t='nos vemos en el';w=sum(f2.getlength(c) for c in t)+1.5*(len(t)-1);x=540-w/2
for c in t:d.text((x,BY-196-H0),c,font=f2,fill=255,anchor='ls');x+=f2.getlength(c)+1.5
TXT=np.asarray(im).astype('f4')/255
R=np.random.default_rng(27);NP=150
lado=R.integers(0,2,NP);P0=np.c_[np.where(lado,1090,-10),R.uniform(1180,1420,NP)]
V0=np.c_[np.where(lado,-1,1)*R.uniform(3,19,NP),-R.uniform(26,56,NP)];TAM=np.c_[R.uniform(8,15,NP),R.uniform(14,27,NP)]
PAL=np.array([(255,250,240),(236,200,142),(214,168,96),(196,222,242),(178,34,44)],'f4');CO=PAL[R.choice(5,NP,p=[.33,.27,.18,.12,.10])]
G1,G2,G3,FA=R.uniform(0,6.3,NP),R.uniform(.12,.3,NP)*R.choice([-1,1],NP),R.uniform(.03,.09,NP),R.uniform(0,6.3,NP);DEL=R.integers(0,7,NP)
_q={}
def sim(n):   # con freno del aire, como papel
    p,v=P0.copy(),V0.copy()
    for i in range(n):
        on=(i>=DEL)[:,None];v2=v*np.array([.965,.955])+np.array([0,.42]);v=np.where(on,v2,v);p=p+np.where(on,v,0)+np.where(on,np.c_[np.sin(i*.09+FA)*1.1,np.zeros(NP)],0)
    return p
def papel(fr,n):
    if n<=0:return
    p=sim(n);op=np.clip(n/3,0,1)
    for i in range(NP):
        if n<=DEL[i] or not(-40<p[i,0]<1120 and -40<p[i,1]<1960):continue
        a=G1[i]+n*G3[i];gi=np.cos(G1[i]*2+n*G2[i]);w,h=TAM[i,0],TAM[i,1]*max(.12,abs(gi));c,s=np.cos(a),np.sin(a)
        q=np.array([(-w,-h),(w,-h),(w,h),(-w,h)])/1.6@np.array([(c,s),(-s,c)])+p[i];luz=.72+.28*gi if gi>0 else .62+.18*-gi
        x0,y0=np.maximum(q.min(0).astype(int)-2,0);x1,y1=np.minimum(q.max(0).astype(int)+3,(1080,1920))
        if x1<=x0 or y1<=y0:continue
        m=np.zeros((y1-y0,x1-x0),'u1');cv2.fillConvexPoly(m,np.round((q-(x0,y0))*16).astype('i4'),255,cv2.LINE_AA,4)
        k=(m/255*op)[...,None];z=fr[y0:y1,x0:x1];z[:]=(z*(1-k)+CO[i]*luz*k).astype('u1')
e3=lambda u:1-(1-min(1,max(0,u)))**3
def baja(n):   # el bloque nuevo cae y asienta: recorrido en pixeles que le falta
    u=np.clip((n-INI)/30,0,1);u=u*u*(3-2*u);return -430*(1-u)
def empuje(n):   # el contador se mueve solo cuando el 2027 lo toca; despues sigue de largo y se va
    if n<INI:return 0,1.
    toca=lambda m:max(0,BY+34+baja(m)-962)
    y=toca(n);ult=INI+24
    if n>ult:v=toca(ult)-toca(ult-1);y=max(y,toca(ult)+v*14*(1-np.exp(-(n-ult)/14)))
    return int(round(y)),float(np.clip(1-(y-70)/170,0,1))
def pinta(fr,f,c0):
    n=f-c0
    if n<0:return 0,1.
    papel(fr,n-LLEGA[-1]+2);res=empuje(n)
    if n<INI:return res
    dy=int(round(baja(n)));a=np.maximum(TXT,numeros(n))*np.clip((n-INI+1)/12,0,1)
    A=Image.fromarray((a*255).astype('u1'));bl=lambda r,g:np.asarray(A.filter(ImageFilter.GaussianBlur(r))).astype('f4')/255*g
    som=np.clip(np.maximum(bl(18,1.35),bl(5,.6)),0,.85)[...,None];R=fr[H0+dy:H1+dy];z=R.astype('f4')*(1-som)
    b=n-LLEGA[-1]
    if b>=0:z+=(bl(34,1.0)*np.exp(-b/16))[...,None]*np.array([255,205,130])*.75   # destello calido al frenar el 7
    a=a[...,None];R[:]=np.clip(z*(1-a)+np.array(CR)*a,0,255).astype('u1')
    return res
