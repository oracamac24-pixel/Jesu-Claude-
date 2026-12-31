import subprocess,numpy as np,json,sys,os,cv2
from concurrent.futures import ProcessPoolExecutor as Pp
from film2 import *;from film3 import denso;from film import S as SS;from corte import S as C,FX,RAMPA
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
O='../../o/';FPS=30000/1001;w,h=1920,1080
WB={'calle':(1.02,1,.97),'local':(1,1,1),'mall':(1.01,1,.99)};OBJ={'calle':.45,'local':.42,'mall':.38};MANUAL_EV={'calle':-.08,'mall':-.05,'local':0}
def cortes():
    sys.path.insert(0,'..');b=json.load(open('../mus/beats.json'))
    import librosa
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','../mus/60days.m4a','-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,'f4')
    o=librosa.onset.onset_strength(y=x,sr=22050,hop_length=128)
    def g(p):
        i=int(p);t=b[i]+(p-i)*(b[i+1]-b[i]);k=int(t*22050/128);s=o[max(0,k-8):k+9];j=int(np.argmax(s));return (max(0,k-8)+j)*128/22050 if s[j]>o.mean()*1.5 else t
    p=0;cu=[0]
    for s in C:p+=s[2];cu.append(round(g(p)*FPS))
    json.dump(cu,open('cortes.json','w'))
def muestra(c,t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t+.2),'-i',O+f'0{c}.mp4','-frames:v','1','-vf','scale=320:180:in_color_matrix=bt709','-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,'<u2').reshape(-1,3)/65535.
def ajuste(c,t,e,ev):
    a=muestra(c,t);E=np.arange(-1.2,1.01,.05)
    if e=='casa': # misma pared en todas: mismo tono y casi el mismo brillo
        l=lineal(a);y=l@W;ch=l/np.maximum(y,1e-6)[:,None];m=np.median(a@W);k=(a@W>np.percentile(a@W,45))&(a@W<np.percentile(a@W,90))&(np.abs(ch-1).max(1)<.22)
        if k.sum()<800:k=(a@W>np.percentile(a@W,45))
        q=np.median(ch[k],0);wb=np.array([.985,1,1.02])/q;wb=tuple(np.round(np.clip(wb/wb[1],.85,1.2),3))
        z=a[k][::7];v=[abs(np.median(suave(z,x,wb,e)@W)-.70) for x in E];return float(E[np.argmin(v)]),wb
    if ev is None:
        v=[abs(np.median(suave(a[::5],x,WB[e],e)@W)-OBJ[e]) for x in E];return round(float(E[np.argmin(v)])*.75,2),WB[e]
    return ev+MANUAL_EV[e],WB[e]
G=np.linspace(0,1,49);R=np.stack(np.meshgrid(G,G,G,indexing='ij'),-1).transpose(2,1,0,3).reshape(-1,3)
def escala(f,s): M=np.array([[s,0,(1-s)*w/2],[0,s,(1-s)*h/2]],'f4');return cv2.warpAffine(f,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def barrido(f,dx,bl):
    M=np.array([[1,0,dx],[0,1,0]],'f4');g=cv2.warpAffine(f,M,(w,h),borderMode=cv2.BORDER_REFLECT);return cv2.blur(g,(bl|1,1)) if bl>2 else g
def flash(f,m): g=cv2.GaussianBlur(cv2.resize(f,(480,270)),(0,0),14);g=cv2.resize(g,(w,h));L=np.array([1,.985,.955],'f4');v=f*(1+1.1*m)+g*m*.8;v=v/(1+np.maximum(v-1,0));v=np.minimum(v,1);return v*(1-.55*m)+L*.55*m
def titulo():
    F=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',124);A=[]
    for t in ('Cinematic','Vlog'):
        im=Image.new('L',(760,170),0);d=ImageDraw.Draw(im);x=6
        for ch in t: d.text((x,8),ch,font=F,fill=255);x+=d.textlength(ch,font=F)-6
        A.append(np.asarray(im).astype('f4')/255)
    return A
def poner(f,A,n):
    ink=np.array([.10,.10,.095],'f4')
    for j,a in enumerate(A):
        p=np.clip((n-5-j*4)/11,0,1);p=1-(1-p)**3
        if p<=0:continue
        s=int((1-p)*150);b=np.zeros_like(a);b[s:]=a[:a.shape[0]-s] if s else a
        y,x=390+j*122,110;r=f[y:y+170,x:x+760];r[:]=r*(1-b[...,None]*.94)+ink*b[...,None]*.94
    return f
def final(c,t,e,ev):
    ev0,wb=ajuste(c,t,e,ev);a=muestra(c,t);E=np.arange(-2.4,1.2,.05);L=a@W
    if e=='casa': # misma pared en todas las tomas
        wb=(wb[0]*1.035,wb[1],wb[2]*.945);k=(L>np.percentile(L,45))&(L<np.percentile(L,90));z=a[k][::7]
        return float(E[np.argmin([abs(np.median(denso(z,x,wb,e)@W)-.62) for x in E])]),wb
    z=a[::7];x=float(E[np.argmin([abs(np.median(denso(z,x,wb,e)@W)-OB3[e]) for x in E])])
    return min(max(x,ev0-(.35 if e=='calle' else .3)),ev0-.05),wb
OB3={'calle':.27,'local':.27,'mall':.24}
yy,xx=np.mgrid[-1:1:1080j,-1:1:1920j];RAD=SS(np.hypot(xx,yy),.55,1.4).astype('f4')[...,None]
def seg(i):
    c,t,_,e,ev,z,cx,cy=C[i];cu=json.load(open('cortes.json'));N=cu[i+1]-cu[i]+(24 if i==len(C)-1 else 0)
    ev,wb=final(c,t,e,ev);VI=1-(.10 if e=='casa' else .16)*RAD;L=f'lut/{i}.cube'
    with open(L,'w') as q:q.write('LUT_3D_SIZE 49\n');np.savetxt(q,denso(R,ev,wb,e),'%.5f')
    if i in RAMPA: r=RAMPA[i];u=np.linspace(0,1,N);sp=1+(r-1)*(1-u)**1.6;pos=np.concatenate([[0],np.cumsum(sp)]);
    else: pos=np.arange(N+1.)
    M=int(np.ceil(pos[-1]))+1
    cr=f'crop=iw/{z}:ih/{z}:(iw-iw/{z})*{cx}:(ih-ih/{z})*{cy},' if z>1 else ''
    vf=f"{cr}scale=1920:1080:in_color_matrix=bt709:flags=lanczos,format=gbrp16le,lut3d={L}:interp=tetrahedral,split[a][b];[b]curves=all='0/0 .78/0 1/.22',gblur=22[h];[a][h]blend=all_mode=screen:all_opacity=.35,format=rgb48le"
    d=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',str(t),'-i',O+f'0{c}.mp4','-an','-filter_complex',vf,'-frames:v',str(M),'-f','rawvideo','-'],stdout=subprocess.PIPE)
    k=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb48le','-s','1920x1080','-r','30000/1001','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p10le','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','9','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'seg/{i:03d}.mp4'],stdin=subprocess.PIPE)
    fi,fo=FX.get(i),FX.get(i+1);T=titulo() if i==0 else None;buf={};got=-1;last=None
    for n in range(N):
        a,b=pos[n],pos[n+1];I=list(range(int(a),max(int(a)+1,int(np.floor(b)))))
        while got<I[-1]:
            q=d.stdout.read(w*h*6)
            if len(q)<w*h*6:break
            got+=1;buf[got]=np.frombuffer(q,'<u2').reshape(h,w,3).astype('f4')/65535
            for o in [o for o in buf if o<I[0]]:del buf[o]
        fr=[buf[j] for j in I if j in buf];last=fr[0] if fr else last  # sin promediar: el promedio deja imagen doble;f=last*VI;m=N-1-n
        if fi=='barrido' and n<5: v=[1,.55,.28,.11,.03][n];f=barrido(f,w*.45*v,int(260*v))
        if fo=='barrido' and m<3: v=[.75,.32,.09][m];f=barrido(f,-w*.45*v,int(260*v))
        if fi=='zoom' and n<6:
            v=[1,.6,.34,.17,.07,.02][n];f=np.mean([escala(f,1+.20*v+j*.022*v) for j in range(-2,3)],0) if n<3 else escala(f,1+.20*v)
        if fo=='zoom' and m<2: v=[.10,.035][m];f=np.mean([escala(f,1+v+j*.012) for j in range(-1,2)],0)
        if fi=='flash' and n<8: f=flash(f,[1,.72,.48,.30,.18,.10,.05,.02][n])
        if fo=='flash' and m<2: f=flash(f,[.55,.2][m])
        if T:f=poner(f,T,n)
        k.stdin.write((np.clip(f,0,1)*65535+.5).astype('<u2').tobytes())
    d.kill();d.wait();k.stdin.close();k.wait();return i,c,round(ev,2),wb,N,got+1
if __name__=='__main__':
    if not os.path.exists('cortes.json'):cortes()
    I=[int(q) for q in sys.argv[1:]] or range(len(C))
    with Pp(4) as p:
        for r in p.map(seg,I):print(*r,flush=True)
    print('listo')
