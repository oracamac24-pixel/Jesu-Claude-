import sys,json,subprocess as sp,functools;sys.path.insert(0,'v3')
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
from plan import *;from col import *
LOOK=2;EV=json.load(open('v3/ev.json'))[str(LOOK)];PS=lambda c:.66 if c[0] in 'ix' and c!='x1600' else .86
WW,H_=1080,1920;Y,X=np.mgrid[0:H_,0:WW].astype('f4');VI=(1-.34*np.clip(np.hypot((X-540)/800,(Y-900)/1250)-.45,0,1))[...,None]
G=[cv2.resize(np.random.default_rng(j).normal(0,1,(960,540)).astype('f4'),(WW,H_))[...,None]*2.4 for j in range(6)]
BL,RO,RV=(243,238,229),(200,18,32),(226,28,42)
@functools.lru_cache(None)
def gl(s,alto,vert):
    f=ImageFont.truetype('v1/is.ttf',500);b=f.getbbox(s);t=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+40));ImageDraw.Draw(t).text((20-b[0],20-b[1]),s,font=f,fill=255)
    c=f.getbbox('H');e=alto/(c[3]-c[1]);t=t.resize((int(t.width*e/1.3),int(t.height*e)),Image.LANCZOS)
    if vert:t=t.rotate(90,expand=True)
    return np.array(t).astype('f4')/255
def txt(im,s,cx,cy,alto,col,e,vert,so):
    a=cv2.resize(gl(s,alto,vert),None,fx=e,fy=e,interpolation=cv2.INTER_LINEAR);h,w=a.shape;x=int(cx-w/2);y=int(cy-h/2);x=min(max(x,12),WW-12-w);assert w<=WW-24,(s,w)
    if so:
        P=60;d=cv2.GaussianBlur(np.pad(a,P),(0,0),18)[...,None]*.8;x0,y0=max(0,x-P),max(0,y-P);r=im[y0:y-P+h+2*P,x0:x-P+w+2*P];r*=1-d[y0-y+P:y0-y+P+r.shape[0],x0-x+P:x0-x+P+r.shape[1]]
    r=im[y:y+h,x:x+w];r[:]=r*(1-a[...,None])+np.array(col[::-1],'f4')*a[...,None]
f=lambda t:round(t*30)
# (segundo exacto en que se oye, cuadro de salida, texto, x, y, alto, color, vertical, sobre imagen)
T=[(.185,47,'If you',365,800,150,BL,0,0),(.70,47,'DON’T',760,800,150,RO,0,0),(1.13,47,'FAIL',540,1090,330,BL,0,0),
(3.08,143,'You’re',400,740,130,BL,0,0),(3.29,143,'not',720,740,130,BL,0,0),(3.45,143,'EVEN',540,950,210,RO,0,0),(3.72,143,'TRYING',540,1230,250,BL,0,0),
(5.95,198,'I’ll say it',400,1500,100,BL,0,1),(6.39,198,'AGAIN',760,1500,100,RV,0,1),(6.61,233,'If you',330,1500,120,BL,0,1),(6.935,233,'DON’T',690,1500,120,BL,0,1),(7.30,233,'FAIL',540,1690,190,BL,0,1),
(7.765,263,'You’re not',390,1330,96,BL,0,1),(8.09,263,'EVEN',755,1330,96,BL,0,1),(8.42,263,'TRYING',540,1530,210,RV,0,1),
(10.03,358,'TO',370,690,190,BL,0,0),(10.22,358,'GET',650,690,190,BL,0,0),(10.50,358,'SOMETHING',540,930,195,RO,0,0),(10.99,358,'you',290,1160,130,BL,0,0),(11.19,358,'never',525,1160,130,BL,0,0),(11.475,358,'had',765,1160,130,BL,0,0),
(11.95,376,'YOU',540,700,190,BL,0,0),(12.12,376,'HAVE',540,950,230,BL,0,0),(12.31,376,'TO',540,1210,230,BL,0,0),
(12.53,401,'DO',500,300,190,RV,0,1),(12.72,401,'SOMETHING',500,500,150,BL,0,1),
(13.36,436,'YOU',215,960,190,BL,1,0),(13.56,436,'NEVER',620,820,190,BL,0,0),(13.905,436,'DID',620,1100,300,RO,0,0)]
def cuadro(n):
    im=np.zeros((H_,WW,3),'f4')+np.array([5,4,5],'f4');fo=False
    for i,s in enumerate(S):
        a,b=s[2],s[3]
        if a<=n<b:
            k=n-a;z=cv2.imread(f'v3/s/{i:02d}_{k:03d}.png',-1)[...,::-1].astype('f4')/65535
            if s[0]=='x1600':z=np.clip(z*np.array([1.05,1,.93],'f4'),0,1)
            if i in(10,12):m=cv2.resize(cv2.GaussianBlur(cv2.imread(f'v3/s/m{i:02d}_{k:03d}.png',0),(0,0),7),(WW,H_)).astype('f4')[...,None]/255;z=z*(.84+.16*m)      # la gente del fondo, en penumbra
            z=film(z,EV[i][0]+{9:.8,14:.4,6:.3,15:.3,16:.4,13:.2,8:.1,4:-.35,10:.35}.get(i,0),LOOK,PS(s[0]))[...,::-1]
            l=cv2.resize(np.clip(z-.78,0,1),(135,240),interpolation=3);z=z*VI+cv2.resize(cv2.GaussianBlur(l,(0,0),4),(WW,H_))*.55       # resplandor suave de las lamparas
            z=z+(z-cv2.GaussianBlur(z,(0,0),1.6))*.18;im=np.clip(z,0,1)*255;fo=True
            e=1.045+.055*np.exp(-k/1.6) if b-a<16 else 1.0+.05*np.exp(-k/1.8)+.035*k/(b-a)                                             # golpe: maximo justo en el cuadro del sonido
            im=cv2.warpAffine(im.astype('f4'),cv2.getRotationMatrix2D((540,960),0,e),(WW,H_),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    for t,b,s,x,y,al,c,v,so in T:
        a=f(t)
        if a<=n<b:
            e=1+.05*np.exp(-(n-a)/1.6)
            if s=='FAIL' and b==47:e+=.12*((n-a)/(b-a))**2                                                                              # crece con la subida hasta el golpe
            if s=='DID':e+=.12*(max(0,n-424)/11)**2
            txt(im,s,x,y,al,c,e,v,so)
    if n>=FIN-8:im=im*max(0,(FIN-1-n)/8)
    return np.clip(im+G[n%6]*(1 if fo else .3),0,255).astype('u1')
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='t':
        with ThreadPoolExecutor(4) as e:o=list(e.map(lambda a:cv2.resize(cuadro(int(a)),(300,533),interpolation=3),sys.argv[2:]))
        while len(o)%8:o.append(o[0]*0)
        cv2.imwrite('v3/t.jpg',np.vstack([np.hstack(o[k:k+8]) for k in range(0,len(o),8)]))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','pipe:0','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','2','-preset','fast','-crf','16','-g','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'v3/p{a:03d}.mp4'],stdin=sp.PIPE)
        for n in range(a,b):p.stdin.write(cuadro(n).tobytes())
        p.stdin.close();assert p.wait()==0
