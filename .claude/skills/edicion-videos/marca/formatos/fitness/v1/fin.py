import cv2,numpy as np,sys,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor
from plan import *
W,H=1080,1920;N=FIN*12
y,x=np.mgrid[0:H,0:W].astype('f4');V=1-.55*np.clip(np.hypot((x-540)/760,(y-900)/1250)-.35,0,1)[...,None]**1.3
G=[np.random.default_rng(i).normal(0,1,(H//2,W//2)).astype('f4') for i in range(6)];G=[cv2.resize(g,(W,H))[...,None]*3.2 for g in G]
cur=np.interp(np.arange(256)/255,[0,.12,.35,.6,.85,1],[.012,.045,.2,.47,.76,.9]).astype('f4')
def color(im):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype('f4');hue=h[...,0];d=np.minimum(hue,180-hue)          # 0 rojo; piel 5-18
    piel=np.clip((25-hue)/7,0,1)*(hue<90)+np.clip((hue-160)/8,0,1);piel=cv2.GaussianBlur(np.clip(piel,0,1).astype('f4'),(0,0),2)
    rojo=np.clip((h[...,1]-140)/50,0,1)*np.clip((7-d)/3,0,1)
    sat=.08+piel*.62+rojo*.35;f=im.astype('f4');g=(f@np.array([.13,.55,.32],'f4'))[...,None]
    # sombras de la cara: donde la piel se va a violeta, bajar azul y rojo respecto del verde (sin tocar luz ni textura)
    q=cv2.resize(cv2.GaussianBlur(cv2.resize(piel,(270,480),interpolation=3),(0,0),7),(W,H))
    w=np.clip((q-.3)/.3,0,1)*np.clip((150-g[...,0])/50,0,1)*(1-np.clip((h[...,1]-135)/30,0,1)*(d<9));w=cv2.GaussianBlur(w.astype('f4'),(0,0),6)[...,None]
    o=g+(f-g)*sat[...,None];G1=o[...,1:2];c=np.concatenate([np.minimum(o[...,:1],G1*.86),G1,np.clip(o[...,2:],G1*1.12,G1*1.3)],2)
    c=c*g/np.maximum((c@np.array([.13,.55,.32],'f4'))[...,None],1);o=o*(1-w)+c*w;L=np.clip(o,0,255);k=cur[np.clip(g[...,0],0,255).astype('u1')]*255/np.maximum(g[...,0],4);o=L*k[...,None]
    return np.clip(o*np.array([.97,.985,1.03],'f4')*V,0,255)
FT={}
def txt(im,s,cy,alto,col,ancho=None,cx=540,sy=1.45,al=1):
    f=ImageFont.truetype('v1/is.ttf',400);b=f.getbbox(s);t=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+40));ImageDraw.Draw(t).text((20-b[0],20-b[1]),s,font=f,fill=255)
    cap=f.getbbox('H');e=alto/(cap[3]-cap[1]);w=int(t.width*e/sy);h=int(t.height*e)
    if ancho and w>ancho:h=int(h*ancho/w);w=ancho
    a=np.array(t.resize((w,h),Image.LANCZOS)).astype('f4')[...,None]/255*al;X=int(cx-w/2);Y=int(cy-h/2);x0,y0=max(X,0),max(Y,0);a=a[y0-Y:H-Y,x0-X:W-X];r=im[y0:y0+a.shape[0],x0:x0+a.shape[1]];r[:]=r*(1-a)+np.array(col[::-1],'f4')*a
BL,RO=(238,232,222),(176,18,24)
# (desde, hasta, texto, centro y, alto, color, ancho max)
TX=[(1,4,'NADIE',830,330,BL,960),(2,4,'VE',1220,330,RO,960),
(5,8,'LOS DÍAS QUE',650,150,BL,900),(5.75,8,'NO TENÍAS',920,190,BL,940),(6.5,8,'GANAS',1260,380,RO,1000),
(12,16,'PERO',640,120,BL,900),(13,16,'VINISTE',880,260,BL,980),(14,16,'IGUAL',1240,400,RO,1000),
(28,29,'UNA MÁS',960,300,BL,980),(32,33,'OTRA MÁS',960,300,BL,980),(35,36,'LA ÚLTIMA',960,300,RO,980)]
sh=[(round(q[2]*12),round((q[2]+q[3])*12),i) for i,q in enumerate(S)]
def cuadro(n):
    b=n/12+1e-6;im=np.zeros((H,W,3),'f4')+np.array([7,6,7],'f4')
    for a,z,i in sh:
        if a<=n<z:
            f=cv2.imread(f'v1/s/{i:02d}_{n-a:03d}.png');u=(n-a)/12
            if a>=192:                                    # empuje corto en cada golpe
                e=1+.05*np.exp(-u*7);M=cv2.getRotationMatrix2D((540,960),0,e);f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            im=color(f)
            if n==192 or n==432:im=im+(235-im)*.55
            if a==96:im=im*min(1,.35+u*.9)
    for a,z,s,cy,al,c,w in TX:
        if a<=b<z:txt(im,s,cy,al*(1+.06*np.exp(-(b-a)*9)),c,w)
    if b>=36.5:txt(im,'Viniste igual.',1545,104,BL,None,sy=1.15,al=min(1,(b-36.5)*1.6))
    if n>=N-14:im=im*max(0,(N-1-n)/14)
    return np.clip(im+G[n%6]*(.35+.65*(im.mean()>12)),0,255).astype('u1')
if __name__=='__main__':
    if len(sys.argv)>1:
        o=[cv2.resize(cuadro(int(a)),(270,480),interpolation=3) for a in sys.argv[1:]];
        while len(o)%8:o.append(o[0]*0)
        cv2.imwrite('v1/t.jpg',np.vstack([np.hstack(o[k:k+8]) for k in range(0,len(o),8)]))
    else:
        p=sp.Popen('ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset fast -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 v1/mudo.mp4'.replace('-i -','-i pipe:0').replace('-nostdin ',''),shell=True,stdin=sp.PIPE)
        with ThreadPoolExecutor(4) as e:
            for k in range(0,N,48):
                for q in e.map(cuadro,range(k,min(N,k+48))):p.stdin.write(q.tobytes())
        p.stdin.close();p.wait()
