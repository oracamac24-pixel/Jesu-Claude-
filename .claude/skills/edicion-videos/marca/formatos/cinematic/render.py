import subprocess,numpy as np,cv2,os,sys,json
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
from color import cube,TOMA
cv2.setNumThreads(1);LOOK='A';W,H=1920,1080;DW,DH=2688,1512
# salida desde,hasta, toma, origen desde,hasta, acercamiento desde,hasta, centro x,y, efecto
E=[(0,38,'0161',4,42,1.0,1.04,.5,.5,''),(38,57,'0161',45,64,1.32,1.36,.62,.62,'golpe'),
(57,76,'0169',0,19,1.0,1.03,.5,.45,'golpe'),(76,95,'0169',19,38,1.3,1.36,.62,.2,'golpe'),
(95,104,'0161',26,35,1.45,1.35,.62,.8,'bn'),(104,114,'0184',58,68,1.12,1.0,.5,.5,'bn'),(114,124,'0194',2,12,1.12,1.0,.5,.5,'bn'),(124,133,'0197',2,11,1.1,1.0,.5,.5,'bn'),(133,139,'0244',60,66,1.1,1.0,.5,.5,'bn'),(139,145,'0212',90,96,1.3,1.2,.7,.2,'bn'),(145,152,'0212',62,69,1.1,1.0,.5,.5,'bn'),
(152,190,'0181',32,70,1.0,1.0,.5,.5,'flash'),(190,209,'0184',2,21,1.0,1.05,.5,.5,'golpe'),(209,228,'0184',98,117,1.14,1.06,.6,.5,'golpe'),
(228,266,'0194',45,83,1.0,1.0,.5,.5,'golpe'),(266,285,'0169',51,70,1.30,1.28,1,0,'golpe'),(285,304,'0197',0,19,1.75,1.65,0,.95,'golpe'),
(304,342,'0197',12,50,1.0,1.07,.5,.5,'flash'),(342,361,'0212',58,77,1.0,1.04,.45,.4,'golpe'),(361,380,'0212',109,128,1.0,1.04,.4,.4,'golpe'),
(380,418,'0244',36,74,1.0,1.0,.5,.5,'golpe'),(418,456,'0181',113,139,1.0,1.06,.6,.35,'golpe'),(456,494,None,0,0,1,1,.5,.5,'fin')]
FT=os.environ.get('ANTON','')
def fnt(s): return ImageFont.truetype(FT,s)
yy,xx=np.mgrid[0:H,0:W].astype('f4');VI=1-.20*np.clip((((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.68))**2)-.35,0,1)[...,None]
GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,1,(H,W)).astype('f4'),(0,0),.75) for i in range(6)]
def lee(t,a,b):
    p=subprocess.run(['ffmpeg','-v','error','-i',f'o/{t}.mp4','-map','0:v:0','-vf',f"trim=start_frame={a}:end_frame={b},scale={DW}:{DH}:in_color_matrix=bt709:in_range=tv:flags=lanczos,format=gbrp12,lut3d=lut_{t}.cube:interp=tetrahedral,format=rgb48le",'-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True);assert not p.stderr,p.stderr[-300:]
    return np.frombuffer(p.stdout,'<u2').reshape(-1,DH,DW,3)
def inter(A,x):
    i=int(x);f=x-i
    if f<.02 or i+1>=len(A): return A[min(i,len(A)-1)].astype('f4')/65535
    a,b=A[i],A[i+1];s=lambda q:cv2.cvtColor(cv2.resize((q>>8).astype('u1'),(DW//4,DH//4),interpolation=3),7)
    d=cv2.DISOpticalFlow_create(2);u=d.calc(s(a),s(b),None);v=d.calc(s(b),s(a),None);z=lambda q:cv2.resize(cv2.GaussianBlur(q,(0,0),3),(DW,DH))*4;u=z(u);v=z(v)
    Y,X=np.mgrid[0:DH,0:DW].astype('f4');wa=cv2.remap(a.astype('f4')/65535,X-u[...,0]*f,Y-u[...,1]*f,1,borderMode=1);wb=cv2.remap(b.astype('f4')/65535,X-v[...,0]*(1-f),Y-v[...,1]*(1-f),1,borderMode=1)
    return wa*(1-f)+wb*f
def texto(im,L):
    m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m)
    for s,z,x,y,tr,al in L:
        f=fnt(z);w=sum(d.textlength(c,font=f)+tr for c in s)-tr;px=x-w/2
        for c in s: d.text((px,y),c,font=f,fill=int(255*al),anchor='ls');px+=d.textlength(c,font=f)+tr
    a=np.asarray(m).astype('f4')[...,None]/255;q=cv2.resize(cv2.GaussianBlur(cv2.resize(a[...,0],(W//4,H//4)),(0,0),14),(W,H))[...,None];im=im*(1-np.clip(q*1.1,0,.62));return im*(1-a)+np.array([.945,.915,.86],'f4')*a
def seg(k):
    o0,o1,t,s0,s1,z0,z1,cx,cy,ef=E[k];n=o1-o0;A=lee(t,s0,min(s1+1,{'0161':115,'0169':71,'0181':140,'0184':126,'0194':127,'0197':84,'0212':128,'0244':130}[t])) if t else None
    for j in range(n):
        o=o0+j
        if ONLY and o not in ONLY: continue
        if t is None: im=np.zeros((H,W,3),'f4')
        else:
            x=j*(s1-s0)/n
            im=inter(A,x) if (s1-s0)!=n else A[min(int(round(x)),len(A)-1)].astype('f4')/65535
            u=j/max(1,n-1);z=z0+(z1-z0)*(u*u*(3-2*u))
            if ef in('golpe','flash'): z*=1+.07*(1-min(1,j/7))**3
            w,h=DW/z,DH/z;x0=(DW-w)*cx;y0=(DH-h)*cy;im=cv2.warpAffine(im,np.float32([[W/w,0,-x0*W/w],[0,H/h,-y0*H/h]]),(W,H),flags=3 if False else cv2.INTER_AREA if False else 1,borderMode=1)
            bl=cv2.GaussianBlur(im,(0,0),1.6);im=im+.35*(im-bl) # definicion suave
            hl=np.clip(im-.72,0,1);ha=cv2.resize(cv2.GaussianBlur(cv2.resize(hl,(W//4,H//4),interpolation=3),(0,0),9),(W,H));im=im+ha*np.array([.42,.20,.08],'f4')
            if ef=='bn': y=im@np.array([.2126,.7152,.0722],'f4');y=np.clip((y-.5)*1.45+.47,0,1);im=np.repeat(y[...,None],3,2)
            if ef=='flash' and j<5: im=im+(1-j/5)**2*.55
            im=im*VI
        if t is not None: 
            y=im.mean(2);im=im+(GR[o%6]*(.013+.012*(1-np.abs(2*np.clip(y,0,1)-1))))[...,None]
        if o0==304:
            L=[('GALERÍAS',285,W*.55,540,6,min(1,(j+1)/3))]+([('PACÍFICO',285,W*.55,885,6,min(1,(j-8)/3))] if j>=9 else []);im=texto(np.clip(im,0,1),L)
        if t is None: im=texto(im,[('JESU MIKEL',58,W/2,560,9,min(1,(j+1)/4)*(1 if j<26 else max(0,1-(j-26)/9)))])
        cv2.imwrite(f'{OUT}/{o:04d}.png',(np.clip(im,0,1)[...,::-1]*65535).astype('u2') if False else (np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),[16,1])
ONLY=set(map(int,sys.argv[1:]));OUT='m' if ONLY else 'fr'
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);[cube(f'lut_{t}.cube',t,LOOK) for t in TOMA]
    with Pool(4) as p: p.map(seg,[k for k in range(len(E)) if not ONLY or any(E[k][0]<=o<E[k][1] for o in ONLY)],chunksize=1)
