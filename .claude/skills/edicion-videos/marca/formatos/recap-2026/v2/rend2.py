import json,subprocess as sp,numpy as np,sys,os
from plan2 import *
from letras2 import *
FPS=60;W,H=1080,1920;ESC=1
B=[b for b in json.load(open('beats.json')) if b>38.1];T0=B[0]
st=[0]
for x in X:st.append(st[-1]+x[2])
def seg(p):i=int(p);return B[i]+(p-i)*(B[i+1]-B[i])-T0
C=[round(seg(p)*FPS) for p in st[:-1]];TOT=C[-1]+200;C.append(TOT);PH=1300
SL=C[1];FI=C[-2]  # golpe 1 y golpe final
def dia(f):
    if f<SL:return 0
    if f>=FI:return 365
    t=f/FPS+T0;k=max(i for i,b in enumerate(B) if b<=t+1e-6);u=(t-B[k])/(B[k+1]-B[k]);u=min(1,u/.62);u=1-(1-u)**2
    return max(1,round(365*(k-8+u)/57))
CI=[cierre(0),cierre(1)]
def texto(fr,f):
    if f<FI:
        g=f>=C[-3]
        y=960-240 if g else 1400-215
        pega(fr,cont(dia(f),f<SL),y,min(1,f/14) if f<14 else 1)
    else:
        q=f-FI;a=min(1,q/3)
        sal=min(1,max(0,(q-52)/8))
        if sal<1:pega(fr,cont(365),960-240,1-sal)
        if q>=54:
            u=min(1,(q-54)/12);e=1-(1-u)**3;pega(fr,CI[0],125,e,None,round(60*(1-e)))
        if q>=66:
            u=min(1,(q-66)/26);pega(fr,CI[1],125,1,round(1080*u*(2-u)))
class Src:
    def __init__(s,c,t,modo='',crop='',size=(W,H)):
        p=next(q for q in(f'o/{c}.mov',f'{V}{c}.mov',f'{c}.mp4') if os.path.exists(q))
        v={'S':'setpts=N/60/TB,','H':'hflip,','F':'setpts=N/24/TB,'}.get(modo,'')
        s.w,s.h=size
        s.p=sp.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-t','4.5','-i',p,'-an','-vf',f'{v}fps={FPS},{crop}scale={s.w}:{s.h}:flags=lanczos:out_color_matrix=bt709:in_color_matrix=bt709,format=rgb24','-f','rawvideo','-'],stdout=sp.PIPE,bufsize=10**7);s.f=None;s.n=0;s.fijo=0
    def nx(s):
        r=s.p.stdout.read(s.w*s.h*3)
        if len(r)==s.w*s.h*3:s.f=np.frombuffer(r,'u1').reshape(s.h,s.w,3);s.n+=1
        else:s.fijo+=1
        return s.f
    def fin(s):s.p.kill();s.p.wait()
GR=[('c_170F4933',21.0,'crop=731:1300:170:140,',0,0),('c_224CECE1',28.4,'crop=731:1300:120:420,',540,0),('IMG_8781M',30.2,'hflip,scale=1080:1920,crop=731:1300:259:130,',0,960),('c_224CECE1',10.0,'crop=731:1300:0:400,',540,960)]
ease=lambda u:u*u*(3-2*u) if u<1 else 1
D=12  # cuadros de transicion (a 60)
def mez(a,b,u,k,i):
    e=ease(u);o=a.copy()
    if k in('arriba','sube'):
        y=round(H*e);o[:H-y]=a[y:];o[H-y:]=b[:y]
    elif k=='izq':
        x=round(W*e);o[:,:W-x]=a[:,x:];o[:,W-x:]=b[:,:x]
    elif k=='der':
        x=round(W*e);o[:,x:]=a[:,:W-x];o[:,:x]=b[:,W-x:]
    elif k=='puertas':
        x=round(W/2*e);o=b.copy();m=W//2
        if x<m:o[:,:m-x]=a[:,x:m];o[:,m+x:]=a[:,m:W-x]
    elif k=='rayas':
        n=9;w=W//n
        for q in range(n):
            v=min(1,max(0,u*1.9-q*.1));h=round(H*ease(v))
            if q%2:o[H-h:,q*w:(q+1)*w]=b[H-h:,q*w:(q+1)*w]
            else:o[:h,q*w:(q+1)*w]=b[:h,q*w:(q+1)*w]
    return o
def main(out,ini,fin):
    enc=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=sp.PIPE)
    A={};G=[None]*4;pre=D//2;av=[]
    def get(i):
        if i not in A:c,t,_,_,m=X[i];A[i]=Src(c,t,m if m in 'SFH' else '')
        return A[i]
    def full(j,f):
        if X[j][4]=='G':
            o=get(j-1).nx().copy()
            for q,(c,t,cr,x,y) in enumerate(GR):
                s=round((B[int(st[j])+q]-T0)*FPS)-(5 if q else 0)
                if f<s:continue
                if G[q] is None:G[q]=Src(c,t,'',cr,(540,960))
                g=G[q].nx();d=round(540*(1-ease((f-s+1)/12)))
                if x==0:o[y:y+960,:540-d]=g[:,d:]
                else:o[y:y+960,540+d:]=g[:,:540-d]
            return o
        g=get(j).nx()
        if X[j][4]=='P':
            o=np.empty((H,W,3),'u1');o[:PH]=g[:PH];o[PH:]=get(j+1).nx()[:H-PH];return o
        return g
    for f in range(C[ini],C[fin]):
        i=max(j for j in range(len(X)) if C[j]<=f);t=None
        for j in (i,i+1):
            if ini<j<fin and X[j][3] not in('','grid') and -pre<=f-C[j]<D-pre:t=j
        if t is None:fr=full(i,f)
        else:
            u=(f-C[t]+pre+1)/D;k=X[t][3];a=full(t-1,f)
            if k=='sube':
                y=round(PH*ease(u));b=get(t).f;fr=np.empty((H,W,3),'u1');fr[:PH-y]=a[y:PH];fr[PH-y:]=b[:H-PH+y]
            else:fr=mez(a,full(t,f),u,k,t)
        fr=np.array(fr);texto(fr,f);enc.stdin.write(fr.tobytes())
        for j in list(A):
            if j<i-1:av.append((X[j][0],A[j].fijo));A.pop(j).fin()
    enc.stdin.close();enc.wait();av+=[(X[j][0],a.fijo) for j,a in A.items()]+[('g',g.fijo) for g in G if g]
    print('ok',out,C[fin]-C[ini],'congelados:',[x for x in av if x[1]],flush=True)
    for a in list(A.values())+[g for g in G if g]:a.fin()
if __name__=='__main__':
    main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
