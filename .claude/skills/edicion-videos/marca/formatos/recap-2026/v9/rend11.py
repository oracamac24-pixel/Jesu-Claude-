import json,subprocess as sp,numpy as np,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from plan11 import *
import fin27
FPS=60;W,H=1080,1920;PH=1300;CR=(255,252,246,255);AZ=(20,27,45)
T=[t+.013 for t in json.load(open('negras.json'))];k0=min(range(len(T)),key=lambda i:abs(T[i]-39.80));T0=T[k0]
st=[0]
for x in X:st.append(st[-1]+x[2])
# un solo pulso: negras alisadas (sin saltos de una a otra) y corcheas justo al medio
_i=np.arange(len(T));T=[float(np.polyval(np.polyfit(_i[max(0,a-3):a+4],np.array(T)[max(0,a-3):a+4],1),a)) for a in _i];T0=T[k0]
seg=lambda p:T[k0+int(p)]+(p%1)*(T[k0+int(p)+1]-T[k0+int(p)])-T0
C=[max(0,round(seg(n)*FPS)-1) for n in st];TOT=C[-1]+24
def F(f,s):return ImageFont.truetype(f+'.ttf',s)
def linea(d,cx,y,t,f,tr,col=CR):   # con espacio entre letras, como en las etiquetas
    w=sum(f.getlength(c) for c in t)+tr*(len(t)-1);x=cx-w/2
    for c in t:d.text((x,y),c,font=f,fill=col,anchor='ls');x+=f.getlength(c)+tr
def capa(L,somb=True):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    for a in L:linea(d,*a)
    if somb:
        al=im.getchannel('A').filter(ImageFilter.GaussianBlur(15 if somb==2 else 12)).point(lambda v:min(255,int(v*(1.9 if somb==2 else .95))))
        s=Image.merge('RGBA',[Image.new('L',im.size,0)]*3+[al]);s.alpha_composite(im);im=s
    b=im.getbbox();a=np.asarray(im.crop((0,b[1],W,b[3]))).astype('f4');return a[...,:3]*a[...,3:]/255,a[...,3:]/255,b[1]
def pega(fr,c,op):
    if op<=0:return
    y=c[2];h=c[0].shape[0];fr[y:y+h]=np.clip(fr[y:y+h]*(1-c[1]*op)+c[0]*op,0,255).astype('u1')
BE,GA=F('besley',66),F('garamond',50)
TX={'P1':capa([(540,1615,'VILLAGE POLO CLUB',BE,3)],False),
    'P2':capa([(540,1575,'50 AÑOS',BE,3),(540,1665,'HACIENDO ROPA DE HOMBRE',GA,8)],False)}
# contador como la referencia: tres renglones al centro, corre todo el tiempo
Y0=1000;WA,WN,WD=F('ws5',34),F('ws4',118),F('ns4',44)
def bloque(n):
    if n not in _N:
        if len(_N)>12:_N.pop(next(iter(_N)))
        im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
        linea(d,540,Y0,'gracias 2026',WA,1.5);linea(d,540,Y0+112,f'{n}/365',WN,-5);linea(d,540,Y0+180,'DÍAS',WD,0)
        im=im.crop((0,Y0-90,W,Y0+250));a=im.getchannel('A')
        g=a.filter(ImageFilter.GaussianBlur(16)).point(lambda v:min(255,int(v*1.15)));c2=a.filter(ImageFilter.GaussianBlur(4)).point(lambda v:int(v*.35))
        q=Image.merge('RGBA',[Image.new('L',im.size,0)]*3+[Image.fromarray(np.maximum(np.asarray(g),np.asarray(c2)))]);q.alpha_composite(im)
        z=np.asarray(q).astype('f4');_N[n]=(z[...,:3]*z[...,3:]/255,z[...,3:]/255,Y0-90)
    return _N[n]
_N={}
_tb=np.array(T[k0:k0+st[-1].__int__()+3])-T0
def cuenta(f):   # avanza siguiendo el golpe: arranca en el primer corte y llega a 365 justo en la fachada
    if f<C[1]:return 0
    if f>=C[-2]:return 365
    b=np.interp((f+1)/FPS,_tb,np.arange(len(_tb)));h=int(b*2);u=b*2-h;b=(h+1-(1-u)**2.2)/2
    return int(min(364,max(1,365*(b-st[1])/(st[-2]-st[1]))))
def foto(n):   # foto de estudio a su tamano (ancho completo), fondo continuado arriba y abajo
    im=Image.open(f'web/f/{n[1:]}.webp').convert('RGB');h=round(im.height*W/im.width);a=np.asarray(im.resize((W,h),Image.LANCZOS));o=np.zeros((H,W,3),'u1');o[:h]=a;o[h:]=AZ;return o
class Src:
    def __init__(s,j):
        c,t,_,d,m=X[j];s.im=foto(c) if m=='W' else None;s.fijo=0;s.j=j
        if m=='W':return
        p=next(q for q in(f'o/{c}.mov',f'{V}{c}.mov',f'{c}.mp4') if os.path.exists(q))
        v={'S':"select='not(mod(n,3))',setpts=N/30/TB,",'H':'hflip,','L':'setpts=2*PTS,'}.get(m,'')
        s.p=sp.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(t),*(['-t','2.86'] if m=='P1' else []),'-i',p,'-an','-vf',f'{v}fps={FPS},scale={W}:{H}:flags=lanczos:out_color_matrix=bt709:in_color_matrix=bt709,format=rgb24','-f','rawvideo','-'],stdout=sp.PIPE,bufsize=10**7);s.f=None;s.fijo=0;s.j=j
    def nx(s,q):
        if s.im is not None:
            return s.im.copy()
        r=s.p.stdout.read(W*H*3)
        if len(r)==W*H*3:s.f=np.frombuffer(r,'u1').reshape(H,W,3)
        else:s.fijo+=1
        o=s.f.copy();m=X[s.j][4]
        if m in TX:o[PH:]=AZ;pega(o,TX[m],1)
        return o
    def fin(s):
        if s.im is None:s.p.kill();s.p.wait()
ini=lambda j:C[j]-round(X[j][3]*.6)
fini=lambda j:ini(j)+X[j][3]
def main(out,a,b):
    enc=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=sp.PIPE)
    A={};av=[];z=TOT if b==len(X) else C[b]
    for f in range(C[a],z):
        viv=[j for j in range(a,b) if ini(j)<=f and (f<(fini(j+1) if j+1<b else 10**9))]
        fr=None
        for j in viv:
            if j not in A:A[j]=Src(j)
            g=A[j].nx(f-C[j])
            if fr is None:fr=g
            else:
                u=(f-ini(j)+1)/(X[j][3]+1);u=u*u*(3-2*u)
                fr=(fr*(1-u)+g*u+.5).astype('u1')
        dy,op=fin27.pinta(fr,f,C[-2]);p,al,y=bloque(cuenta(f));pega(fr,(p,al,y+dy),min(1,(f+1)/30)*op);enc.stdin.write(fr.tobytes())
        for j in list(A):
            if j not in viv:av.append((X[j][0],A[j].fijo));A.pop(j).fin()
    enc.stdin.close();enc.wait();av+=[(X[j][0],s.fijo) for j,s in A.items()]
    print('ok',out,z-C[a],'congelados:',[x for x in av if x[1]],flush=True)
    for s in A.values():s.fin()
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
