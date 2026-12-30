import sys,subprocess as sp;sys.path.insert(0,'v2')
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
from plan import *;from col import *
G=[cv2.resize(np.random.default_rng(j).normal(0,1,(960,540)).astype('f4'),(W,H))[...,None]*2.6 for j in range(6)]
BL,RO,RV=(240,235,226),(196,16,30),(232,28,42)
import functools
@functools.lru_cache(None)
def gl(s,alto,vert):
    f=ImageFont.truetype('v1/is.ttf',500);b=f.getbbox(s);t=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+40));ImageDraw.Draw(t).text((20-b[0],20-b[1]),s,font=f,fill=255)
    c=f.getbbox('H');e=alto/(c[3]-c[1]);t=t.resize((int(t.width*e/1.3),int(t.height*e)),Image.LANCZOS)
    if vert:t=t.rotate(90,expand=True)
    return np.array(t).astype('f4')/255
def txt(im,s,cx,cy,alto,col,e,vert,sobre):
    a=gl(s,alto,vert);a=cv2.resize(a,None,fx=e,fy=e,interpolation=cv2.INTER_LINEAR);h,w=a.shape;x=int(cx-w/2);y=int(cy-h/2);assert x>=20 and x+w<=W-20,(s,x,w)
    if sobre:
        P=60;d=cv2.GaussianBlur(np.pad(a,P),(0,0),18)[...,None]*.8;x0,y0=max(0,x-P),max(0,y-P);r=im[y0:y-P+h+2*P,x0:x-P+w+2*P];r*=1-d[y0-y+P:y0-y+P+r.shape[0],x0-x+P:x0-x+P+r.shape[1]]
    r=im[y:y+h,x:x+w];r[:]=r*(1-a[...,None])+np.array(col[::-1],'f4')*a[...,None]
# (entra, sale, texto, x, y, alto, color, vertical, sobre imagen)
T=[(.0,1.54,'If you',365,800,150,BL,0,0),(.56,1.54,'DON’T',760,800,150,RO,0,0),(1.02,1.54,'FAIL',540,1090,330,BL,0,0),
(3.20,4.77,'You’re not',540,740,130,BL,0,0),(3.42,4.77,'EVEN',540,950,210,RO,0,0),(3.62,4.77,'TRYING',540,1230,250,BL,0,0),
(6.03,6.52,'I’ll say it again',540,1500,92,BL,0,1),(6.52,7.74,'If you',330,1500,120,BL,0,1),(6.86,7.74,'DON’T',690,1500,120,BL,0,1),(7.2,7.74,'FAIL',540,1690,190,BL,0,1),
(7.78,8.77,'You’re not even',540,1330,96,BL,0,1),(8.26,8.77,'TRYING',540,1530,210,RV,0,1),
(10.05,11.88,'TO GET',540,690,190,BL,0,0),(10.36,11.88,'SOMETHING',540,930,195,RO,0,0),(10.84,11.88,'you never had',540,1160,130,BL,0,0),
(11.88,13.20,'YOU HAVE TO',470,300,120,BL,0,1),(12.40,13.20,'DO SOMETHING',525,500,155,BL,0,1),
(13.20,14.32,'YOU',215,960,190,BL,1,0),(13.46,14.32,'NEVER',620,820,190,BL,0,0),(13.76,14.32,'DID',620,1100,300,RO,0,0)]
def cuadro(n):
    t=(n+.5)/30;im=np.zeros((H,W,3),'f4')+np.array([5,4,5],'f4');fondo=False
    for i,s in enumerate(S):
        a,b=q(s[2]),q(s[3])
        if a<=n<b:
            k=n-a;im=color(cv2.imread(f'v2/s/{i:02d}_{k:03d}.png',-1),cv2.imread(f'v2/s/m{i:02d}_{k:03d}.png',0),i);fondo=True
            e=1+.035*np.exp(-k/2.2) if b-a<12 else 1+.05*k/(b-a);im=cv2.warpAffine(im.astype('f4'),cv2.getRotationMatrix2D((540,960),0,e),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            if a in(q(1.54),q(4.77),q(8.77)) and k<2:im=im+(230-im)*(.45 if k==0 else .15)
    for a,b,s,x,y,al,c,v,so in T:
        if q(a)<=n<q(b):txt(im,s,x,y,al,c,1+.05*np.exp(-(n-q(a))/2),v,so)
    if n>=FIN-10:im=im*max(0,(FIN-1-n)/10)
    return np.clip(im+G[n%6]*(1 if fondo else .3),0,255).astype('u1')
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='t':
        with ThreadPoolExecutor(4) as e:o=list(e.map(lambda a:cv2.resize(cuadro(int(a)),(300,533),interpolation=3),sys.argv[2:]))
        while len(o)%8:o.append(o[0]*0)
        cv2.imwrite('v2/t.jpg',np.vstack([np.hstack(o[k:k+8]) for k in range(0,len(o),8)]))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','pipe:0','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','2','-preset','fast','-crf','16','-g','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'v2/p{a:03d}.mp4'],stdin=sp.PIPE)
        for n in range(a,b):p.stdin.write(cuadro(n).tobytes())
        p.stdin.close();p.wait()
