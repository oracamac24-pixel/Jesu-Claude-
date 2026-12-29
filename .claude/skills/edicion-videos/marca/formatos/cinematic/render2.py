import subprocess,json,os,numpy as np,cv2
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
import color2;from color2 import cube,T
C='/tmp/claude-0/s/850910578359/scratchpad/cine/';cv2.setNumThreads(1)
FR=30000/1001;INI=1.55;W,H=1920,1080
# (golpe de la musica donde entra, toma, cuadro inicial)
E=[(1.55,'0161',4),(2.83,'0169',0),(4.11,'0181',34),(5.36,'0181',113),(6.25,'0184',2),(7.11,'0194',39),(8.41,'0197',12),(9.68,'0212',58),(10.54,'0212',101),(11.40,'0244',22),(13.10,None,0),(14.50,'fin',0)]
P=[round((e[0]-INI)*FR) for e in E]
yy,xx=np.mgrid[0:H,0:W].astype('f4');VI=(1-.16*np.clip((((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.68))**2)-.35,0,1))[...,None]
GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,1,(H,W)).astype('f4'),(0,0),.8)[...,None]*.012 for i in range(6)]
FN='/usr/share/fonts/opentype/inter/'
def capa(L):
    m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m)
    for s,f,z,x,y,tr in L:
        F=ImageFont.truetype(FN+f,z)
        if x is None: x=(W-sum(d.textlength(c,font=F)+tr for c in s)+tr)/2
        for c in s: d.text((x,y),c,font=F,fill=255,anchor='ls');x+=d.textlength(c,font=F)+tr
    return np.asarray(m).astype('f4')[...,None]/255
def seg(k):
    _,t,s=E[k];n=P[k+1]-P[k]
    if t:
        r=subprocess.run(['ffmpeg','-v','error','-i',C+f'o/{t}.mp4','-map','0:v:0','-vf',f"trim=start_frame={s}:end_frame={s+n},scale={W}:{H}:in_color_matrix=bt709:in_range=tv:flags=lanczos,format=gbrp12,lut3d=l_{t}.cube:interp=tetrahedral,format=rgb48le",'-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True);assert not r.stderr,r.stderr[-300:]
        A=np.frombuffer(r.stdout,'<u2').reshape(-1,H,W,3);assert len(A)==n,(t,len(A),n)
    if k==2: Q=capa([('CAMINO A','Inter-Medium.otf',30,130,905,9),('GALERÍAS PACÍFICO','Inter-ExtraBold.otf',62,127,975,1)])
    if t is None: Q=capa([('JESU MIKEL','Inter-SemiBold.otf',34,None,552,10)])
    for j in range(n):
        o=P[k]+j
        im=A[j].astype('f4')/65535*VI+GR[o%6] if t else np.zeros((H,W,3),'f4')
        if k==2: im=im+(np.array([.96,.94,.88],'f4')-im)*Q*float(np.clip((j-11)/5,0,1))
        if t is None: im=Q*np.array([.93,.91,.86],'f4')*min(1,(n-j)/12)
        cv2.imwrite(f'f/{o:04d}.png',(np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),[16,1])
if __name__=='__main__':
    os.makedirs('f',exist_ok=True);color2.MED.update(json.load(open('med.json')));[cube(f'l_{t}.cube',t) for t in T]
    print(P,P[-1]/FR)
    with Pool(4) as p: p.map(seg,list(map(int,__import__('sys').argv[1:])) or range(len(E)-1),chunksize=1)
