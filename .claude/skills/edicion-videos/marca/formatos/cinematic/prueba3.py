import json,subprocess,sys,numpy as np,cv2
from render import *;from film3 import denso;from film import S
cu=json.load(open('cortes.json'));OB={'casa':.60,'calle':.27,'local':.27,'mall':.24}
def cuadro(i,t):
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',O+f'0{C[i][0]}.mp4','-frames:v','1','-vf','scale=1920:1080:in_color_matrix=bt709:flags=lanczos','-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,'<u2').reshape(1080,1920,3)/65535.
def una(k):
    n=k/.7*30000/1001;i=max(j for j in range(len(C)) if cu[j]<=n);c,t,_,e,ev,*_r=C[i];a=cuadro(i,t+(n-cu[i])/30)
    ev0,wb=ajuste(c,t,e,ev);v4=suave(a,ev0,wb,e)
    m=a[::12,::12].reshape(-1,3);E=np.arange(-2.4,1,.05)
    v=[abs(np.median(denso(m,x,wb,e)@W)-OB[e]) for x in E];x=float(E[np.argmin(v)]);x=max(x,ev0-(.35 if e=='calle' else 1.1));x=min(x,ev0-.05);wb=(wb[0]*1.035,wb[1],wb[2]*.945) if e=='casa' else wb
    f=denso(a,x,wb,e);g=cv2.GaussianBlur(np.clip(f-.72,0,1).astype('f4'),(0,0),30);f=1-(1-f)*(1-.35*g)
    yy,xx=np.mgrid[-1:1:1080j,-1:1:1920j];f=f*(1-(.10 if e=='casa' else .16)*S(np.hypot(xx,yy),.55,1.4))[...,None]
    for q,z in(('a',v4),('n',f)):cv2.imwrite(f'p3_{k}{q}.jpg',(np.clip(z,0,1)[...,::-1]*255+.5).astype('u1'),[1,95])
    return k,i,c,e,round(ev0,2),round(x,2)
if __name__=='__main__':
    K=[int(q) for q in sys.argv[1:]]
    with Pp(4) as p:
        for r in p.map(una,K):print(*r)
    F=[np.hstack([cv2.resize(cv2.imread(f'p3_{k}{q}.jpg'),(960,540),interpolation=cv2.INTER_AREA) for q in 'an']) for k in K]
    cv2.imwrite('p3.jpg',np.vstack(F[:4]));cv2.imwrite('p3b.jpg',np.vstack(F[4:]))
